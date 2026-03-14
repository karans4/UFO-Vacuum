#!/usr/bin/env python3
"""Generate an empty clean room world and export SPZ, PLY, and GLB assets."""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys

import httpx

ROOT = pathlib.Path(__file__).resolve().parent
WORLDLABS_PYTHON_ROOT = ROOT / "world_labs_api" / "worldlabs-api-python"
WORLDLABS_SRC = WORLDLABS_PYTHON_ROOT / "src"
CACHE_ROOT = ROOT / ".cache"

CACHE_ROOT.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("XDG_CACHE_HOME", str(CACHE_ROOT))
os.environ.setdefault("MPLCONFIGDIR", str(CACHE_ROOT / "matplotlib"))

if str(WORLDLABS_SRC) not in sys.path:
    sys.path.insert(0, str(WORLDLABS_SRC))

from worldlabs_api.client import WorldLabsClient
from worldlabs_api.models import World, WorldTextPrompt, WorldsGenerateRequest


DEFAULT_PROMPT = (
    "An empty clean room interior, pristine white walls, white floor, white ceiling, "
    "soft neutral lighting, minimal industrial detailing, no furniture, no props, "
    "no clutter, no people"
)
DEFAULT_DISPLAY_NAME = "Empty Clean Room"
DEFAULT_MODEL = "Marble 0.1-plus"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate an empty clean room with World Labs and export SPZ/PLY/GLB."
    )
    parser.add_argument(
        "--prompt",
        default=DEFAULT_PROMPT,
        help="Text prompt for world generation.",
    )
    parser.add_argument(
        "--display-name",
        default=DEFAULT_DISPLAY_NAME,
        help="Display name to attach to the generated world.",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        choices=["Marble 0.1-mini", "Marble 0.1-plus"],
        help="World Labs model to use.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional deterministic seed.",
    )
    parser.add_argument(
        "--poll-interval",
        type=float,
        default=5.0,
        help="Seconds between operation status checks.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=900.0,
        help="Maximum seconds to wait for world generation.",
    )
    parser.add_argument(
        "--output-root",
        type=pathlib.Path,
        default=ROOT / "outputs",
        help="Directory where result files will be written.",
    )
    return parser.parse_args()


def get_api_key() -> str:
    api_key = os.environ.get("WORLDLABS_API_KEY") or os.environ.get("WLT_API_KEY")
    if not api_key:
        raise RuntimeError("Set WORLDLABS_API_KEY (preferred) or WLT_API_KEY")
    return api_key


def require_world_id(operation_world: World | None, metadata: dict[str, object] | None) -> str:
    metadata = metadata or {}
    metadata_world_id = metadata.get("world_id")
    if isinstance(metadata_world_id, str) and metadata_world_id:
        return metadata_world_id
    if operation_world and operation_world.id:
        return operation_world.id
    raise RuntimeError("Operation completed without a world_id")


def require_spz_url(world: World) -> str:
    spz_urls = world.assets.splats.spz_urls if world.assets and world.assets.splats else None
    if not spz_urls:
        raise RuntimeError("World does not include SPZ assets")
    return spz_urls.get("full_res") or next(iter(spz_urls.values()))


def require_glb_url(world: World) -> str:
    glb_url = world.assets.mesh.collider_mesh_url if world.assets and world.assets.mesh else None
    if not glb_url:
        raise RuntimeError("World does not include a GLB mesh asset")
    return glb_url


def download_file(url: str, output_path: pathlib.Path) -> pathlib.Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with httpx.stream("GET", url, timeout=300.0, follow_redirects=True) as response:
        response.raise_for_status()
        with output_path.open("wb") as file_obj:
            for chunk in response.iter_bytes():
                file_obj.write(chunk)
    return output_path


def save_manifest(
    world: World,
    operation_id: str,
    prompt: str,
    model: str,
    output_dir: pathlib.Path,
    spz_path: pathlib.Path,
    ply_path: pathlib.Path,
    glb_path: pathlib.Path,
) -> pathlib.Path:
    payload = {
        "operation_id": operation_id,
        "world_id": world.id,
        "display_name": world.display_name,
        "prompt": prompt,
        "model": model,
        "world_marble_url": world.world_marble_url,
        "assets": world.model_dump(mode="json", exclude_none=False).get("assets"),
        "files": {
            "spz": str(spz_path.resolve()),
            "ply": str(ply_path.resolve()),
            "glb": str(glb_path.resolve()),
        },
    }
    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return manifest_path


def main() -> None:
    args = parse_args()
    api_key = get_api_key()
    from worldlabs_api.helpers.export import save_ply
    from worldlabs_api.helpers.spz import load_spz

    request = WorldsGenerateRequest(
        display_name=args.display_name,
        model=args.model,
        seed=args.seed,
        world_prompt=WorldTextPrompt(text_prompt=args.prompt),
    )

    with WorldLabsClient(api_key=api_key) as client:
        operation = client.generate_world(request)
        print(f"Started operation: {operation.operation_id}")

        done = client.poll_operation(
            operation.operation_id,
            interval_seconds=args.poll_interval,
            timeout_seconds=args.timeout,
        )
        if done.error:
            raise RuntimeError(
                f"World generation failed: code={done.error.code} message={done.error.message}"
            )

        world_id = require_world_id(done.response, done.metadata)
        world = client.get_world(world_id)

    spz_url = require_spz_url(world)
    glb_url = require_glb_url(world)

    output_dir = args.output_root / world.id
    output_dir.mkdir(parents=True, exist_ok=True)

    spz_path = download_file(spz_url, output_dir / f"{world.id}.spz")
    glb_path = download_file(glb_url, output_dir / f"{world.id}.glb")

    gaussians = load_spz(spz_path)
    ply_path = output_dir / f"{world.id}.ply"
    save_ply(gaussians, ply_path)

    manifest_path = save_manifest(
        world=world,
        operation_id=operation.operation_id,
        prompt=args.prompt,
        model=args.model,
        output_dir=output_dir,
        spz_path=spz_path,
        ply_path=ply_path,
        glb_path=glb_path,
    )

    print(f"World ID: {world.id}")
    print(f"SPZ: {spz_path.resolve()}")
    print(f"PLY: {ply_path.resolve()}")
    print(f"GLB: {glb_path.resolve()}")
    print(f"Manifest: {manifest_path.resolve()}")
    if world.world_marble_url:
        print(f"World URL: {world.world_marble_url}")


if __name__ == "__main__":
    main()
