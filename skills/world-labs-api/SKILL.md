---
name: world-labs-api
description: Integrate and troubleshoot World Labs public API workflows and the local World Labs example repos. Use when building or debugging text, image, multi-image, or video world generation, polling operations, fetching world assets such as SPZ or pano outputs, preparing media uploads, or using the local Python client and rendering examples in `world_labs_api/`.
---

# World Labs API

## Overview

Use this skill to wire up World Labs world generation end to end without rereading the full docs every time. Prefer the local example repos and the bundled references over copying long documentation excerpts.

## Start Here

1. Read [references/api-overview.md](./references/api-overview.md) to choose the input mode and the minimal endpoint flow.
2. Read [references/local-examples.md](./references/local-examples.md) if the workspace contains the cloned example repos or if the task needs Python client, SPZ, or rendering workflows.
3. Choose the narrowest implementation path that satisfies the task.

## Choose A Path

- Use raw HTTP or the minimal JS/Python scripts for one-off generation, endpoint debugging, or framework-agnostic integrations.
- Use the Python client for repeated workflows, typed request models, or post-processing tasks such as listing worlds, downloading SPZ files, exporting PLY/USDZ, or rendering turntable videos.
- Use text-to-world first when validating auth or request wiring. Add image, multi-image, or video inputs only after the base flow works.

## Follow The Core Workflow

1. Send `POST /marble/v1/worlds:generate`.
2. Poll `GET /marble/v1/operations/{operation_id}` until `done` is `true`.
3. Read `metadata.world_id` if it appears early, but treat `response` as a snapshot.
4. Fetch `GET /marble/v1/worlds/{world_id}` when you need complete or freshest world metadata.
5. Extract assets from `world.assets`, especially SPZ, mesh, pano, thumbnail, and caption fields.

## Apply These Defaults

- Send the API key in the `WLT-Api-Key` header.
- Read `WORLDLABS_API_KEY` first and fall back to `WLT_API_KEY` for compatibility with the local example repos.
- Prefer `Marble 0.1-mini` for fast iteration and `Marble 0.1-plus` for higher-quality runs.
- Use base64 inputs only for small direct examples. Use `media-assets:prepare_upload` plus a signed upload URL for durable local file workflows.
- Keep API keys on the server side. Do not embed them in browser code.

## Use Local Workspace References

- Read `world_labs_api/quickstart.md` for the exported quickstart and upload flow.
- Read `world_labs_api/examples.md` for the example-repo index and SparkJS pointer.
- Read `world_labs_api/worldlabs-api-examples/` for minimal raw API scripts.
- Read `world_labs_api/worldlabs-api-python/` for the typed Python client and asset-processing examples.

## Watch For These Pitfalls

- Pass `text_prompt` whenever `disable_recaption` is `true`.
- Expect long-running operations and set explicit polling timeouts.
- Handle missing asset variants gracefully; not every world exposes every SPZ resolution.
- Inspect `operation.error` and `metadata.progress` before retrying or regenerating.
- Distinguish between the snapshot embedded in an operation response and the latest world returned by `GET /worlds/{id}`.
