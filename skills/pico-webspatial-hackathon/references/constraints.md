# Capability Boundaries

This file captures the capability boundaries used by this skill as of 2026-03-13. Re-check the latest official docs before making strong claims about current support.

## Safe To Promise

- Shared-space style app design with multiple spatial windows or scenes.
- A React-based WebSpatial setup on top of a normal web app.
- Spatialized HTML elements via `enable-xr`, `__enableXr__`, or inline `enableXr`.
- Material-style backgrounds and Z-axis elevation for spatialized 2D elements.
- Cross-platform behavior where the site still behaves like normal HTML outside the WebSpatial app shell.
- Scene-to-scene flows using `window.open()`, `initScene()`, and same-origin web messaging.
- Custom 2D interaction regions by marking non-native elements with `cursor: pointer`.

## Constrained But Usable

- The docs currently show only a React SDK. Do not plan around non-React WebSpatial APIs unless you verify them.
- Only Window Scenes are documented as supported right now. Do not design around volume scenes without verifying newer docs.
- Scene size can be suggested during creation, but after creation the OS and the user control scene size and placement.
- Spatial APIs do not work correctly when you bypass React and mutate spatialized elements through `querySelector`-style direct DOM access. Use React refs.
- Pure CSS animations do not currently support WebSpatial spatial APIs. Use JS animation libraries instead.

## Unsupported Or Incomplete In Current Docs

- Full Space and AR capabilities are marked as not supported in the current WebSpatial SDK docs.
- The 3D content page is still marked "In testing. Documentation coming soon."
- Interaction with 3D elements and elevated spatialized elements depends on high-level spatial gesture APIs, but the public docs still say more documentation is coming.

## Feasibility Calls

- If the request says "put it on the real table," treat that as unsupported on the current WebSpatial path and either fake a floating workbench or recommend native spatial SDKs.
- If the request says "grab any part from any generated mesh," reduce the scope to pre-authored parts or recommend a native stack.
- If the request says "show panels in space, open scenes, preview models, move selected parts between scenes," green-light a WebSpatial MVP.
- If the request's wow factor comes mainly from visual composition and guided assembly, WebSpatial is a good hackathon fit.
