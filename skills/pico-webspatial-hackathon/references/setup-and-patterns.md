# Fastest Path To A Demo

## Minimum Stack

- Start with React + Vite + TypeScript unless the repo already uses another supported React stack.
- Make the project a minimal PWA first. A valid web app manifest is the key requirement.
- The public WebSpatial quick example currently uses the package set below. Verify the latest PICO-specific build path before scripting against it, because public examples are still centered on a visionOS packaging flow.
- Install the runtime dependencies from the public quick example:

```bash
npm install @webspatial/react-sdk @webspatial/core-sdk @google/model-viewer three
```

- Install the build-time dependencies used in the public quick example:

```bash
npm install -D @webspatial/builder @webspatial/platform-visionos @webspatial/vite-plugin vite-plugin-html
```

- Add `jsxImportSource: "@webspatial/react-sdk"` to the relevant TypeScript configs.
- Add the WebSpatial Vite plugin to `vite.config.ts`.

## Minimum Manifest Shape

Use a standard PWA manifest plus the WebSpatial-specific start scene config.

```json
{
  "name": "Your App",
  "short_name": "Your App",
  "display": "standalone",
  "start_url": "/",
  "scope": "/",
  "icons": [],
  "xr_main_scene": {
    "default_size": {
      "width": 500,
      "height": 900
    }
  }
}
```

## Core WebSpatial APIs To Reach For First

- Mark spatialized HTML:
  - `enable-xr`
  - `__enableXr__`
  - `style={{ enableXr: true }}`
- Mark custom interaction regions:
  - `cursor: pointer`
- Add material-style backgrounds:
  - `--xr-background-material`
- Push UI forward into space:
  - `--xr-back`
  - `translateZ(...)`
  - `rotateX(...)`
  - `rotateY(...)`
- Manage scenes:
  - `xr_main_scene.default_size`
  - `window.open(...)`
  - `initScene(...)`
  - `window.xrCurrentSceneDefaults`
- Pass data between scenes:
  - `postMessage`
  - `BroadcastChannel`
  - `localStorage`

## Recommended MVP Shape

- `/` or `/history`: history list, thumbnails, prompt text, model selector.
- `/assembly`: the main workbench scene.
- Optional `/preview/:id`: a dedicated model preview scene if the main scene gets crowded.

Keep one shared store with:

```ts
type HistoryItem = {
  id: string
  imageUrl: string
  prompt: string
  modelUrl: string
  parts: Part[]
}

type Part = {
  id: string
  label: string
  modelUrl: string
  snapSlot?: string
}
```

## Tony Stark Style Pattern

- Left panel: history records with image, prompt, and open actions.
- Center panel: one active 3D model viewer.
- Right panel: extracted parts tray.
- Second scene: translucent assembly workbench with snap slots.

Implement part extraction as selection of pre-authored parts, not arbitrary mesh surgery. Move descriptors between scenes, then load the corresponding part assets in the assembly scene.

## Scope Discipline

- Keep active parts to roughly 6 to 10.
- Favor one polished flow over many incomplete interactions.
- Treat "place on desk" as a visual metaphor unless you verify real-world anchoring support in the latest docs.
