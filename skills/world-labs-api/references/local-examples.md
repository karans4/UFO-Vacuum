# Local Example Repo Guide

Use this reference when the workspace includes the cloned World Labs docs and example repositories under `world_labs_api/`.

## Documentation snapshots

- `world_labs_api/quickstart.md`: Exported quickstart covering auth, text generation, image inputs, local uploads, polling, and fetching the latest world.
- `world_labs_api/examples.md`: Index page pointing to the example repos and SparkJS.

## Raw API examples

Use `world_labs_api/worldlabs-api-examples/` for the smallest possible implementations.

- `README.md`: Setup and run instructions.
- `generate-world-from-text.py` and `generate-world-from-text.js`: Minimal text-to-world flow using raw HTTP.
- `generate-world-from-image.py` and `generate-world-from-image.js`: Read a local image, encode it, submit generation, poll, and fetch the world.
- `web-generate-world/`: Demo-only browser UI plus static server. Treat this as an insecure illustration because it expects the API key to be pasted into the page.

Use these files when you need to port the API flow into another language or verify request payloads quickly.

## Python client repo

Use `world_labs_api/worldlabs-api-python/` for typed models and post-processing helpers.

- `README.md`: Install and usage overview.
- `src/worldlabs_api/client.py`: Sync and async clients plus polling helpers.
- `src/worldlabs_api/models.py`: Request and response models, prompt types, and list filters.
- `examples/generate_world.py`: Sync generation flow.
- `examples/generate_world_async.py`: Async generation flow.
- `examples/list_worlds.py`: Pagination and asset inspection.
- `examples/load_splat.py`: Download and load SPZ output.
- `examples/render_video.py`: Render a turntable video from SPZ output.
- `examples/export_ply.py` and `examples/export_usdz.py`: Convert splats into downstream asset formats.

## Recommended reading order

1. Read `references/api-overview.md` first.
2. Choose the raw example repo for minimal endpoint wiring.
3. Choose the Python client repo for typed integrations or asset-processing tasks.
4. Read `src/worldlabs_api/models.py` before adding non-text prompts so the request shape stays consistent with the local client.
