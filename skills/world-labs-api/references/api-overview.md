# World Labs API Overview

## Auth and defaults

- Use the `WLT-Api-Key` request header for every API call.
- In this workspace, prefer `WORLDLABS_API_KEY` and fall back to `WLT_API_KEY` for backward compatibility.
- Use the base URL `https://api.worldlabs.ai/marble/v1`.

## Core endpoints

- `POST /worlds:generate`: Start an async world-generation operation.
- `GET /operations/{operation_id}`: Poll operation state until `done` is `true`.
- `GET /worlds/{world_id}`: Fetch the freshest full world record.
- `POST /worlds:list`: List generated worlds with pagination and filters.
- `POST /media-assets:prepare_upload`: Prepare a signed upload for local image or video files.

## Main request shape

The generation request can include:

- `display_name`
- `tags`
- `seed`
- `model`
- `permission`
- `world_prompt`

Supported models in the local Python client:

- `Marble 0.1-mini`: Faster and cheaper iteration.
- `Marble 0.1-plus`: Higher-quality generation.

## Input modes

### Text

```json
{
  "type": "text",
  "text_prompt": "A mystical forest with glowing mushrooms",
  "disable_recaption": false
}
```

### Image

```json
{
  "type": "image",
  "text_prompt": "Optional guidance",
  "disable_recaption": false,
  "image_prompt": {
    "source": "uri",
    "uri": "https://example.com/image.jpg"
  }
}
```

`image_prompt.source` can be `uri`, `data_base64`, or `media_asset`.

### Multi-image

```json
{
  "type": "multi-image",
  "multi_image_prompt": [
    {
      "azimuth": 0,
      "content": {
        "source": "uri",
        "uri": "https://example.com/front.jpg"
      }
    }
  ],
  "reconstruct_images": false
}
```

### Video

```json
{
  "type": "video",
  "video_prompt": {
    "source": "media_asset",
    "media_asset_id": "..."
  }
}
```

`disable_recaption` requires `text_prompt`.

## Local file upload flow

Use direct base64 only for small quick examples. For durable local-file workflows:

1. Call `POST /media-assets:prepare_upload` with `file_name`, `kind`, and `extension`.
2. Upload the bytes to the returned signed URL with the required headers.
3. Reference the uploaded asset in a generation request with:

```json
{
  "source": "media_asset",
  "media_asset_id": "..."
}
```

## Response handling

Operation objects include:

- `done`
- `error`
- `metadata`
- `response`

Important behavior:

- `metadata.world_id` may appear before the operation completes.
- `response` contains a snapshot of the resulting world at operation completion time.
- Call `GET /worlds/{world_id}` if you need the latest world metadata or asset URLs.

Important world asset fields:

- `assets.splats.spz_urls`
- `assets.mesh.collider_mesh_url`
- `assets.imagery.pano_url`
- `assets.thumbnail_url`
- `assets.caption`

## Recommended implementation choices

- Use raw HTTP or the minimal example scripts for small integrations and request debugging.
- Use the Python client when you want typed models, sync/async helpers, listing, SPZ downloads, or render/export utilities.
- Poll with explicit timeouts and surface `operation.error` details instead of retrying blindly.
