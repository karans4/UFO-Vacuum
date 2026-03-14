---
name: pico-webspatial-hackathon
description: Scope, assess, and build PICO OS 6 spatial web demos using WebSpatial, React, PWA manifests, multi-scene flows, spatialized HTML, and lightweight 3D containers. Use when tasks mention PICO, PICO OS 6, WebSpatial, spatial web apps, XR web prototypes on PICO headsets, hackathon MVPs, or feasibility questions about shared-space web experiences versus native spatial SDKs.
---

# PICO WebSpatial Hackathon

Use this skill to turn a rough PICO idea into a buildable hackathon plan and, when feasible, into a working React/WebSpatial prototype. Prefer the narrowest demo that proves the interaction and preserves a browser fallback.

## Workflow

1. Confirm the request is for a web-based PICO OS 6 experience, not a native spatial app.
2. Read [references/constraints.md](references/constraints.md) before promising AR anchoring, real-table placement, or arbitrary 3D grabbing/editing.
3. Read [references/setup-and-patterns.md](references/setup-and-patterns.md) for the minimum supported stack and the fastest MVP shape.
4. Read [references/official-links.md](references/official-links.md) when exact manifest fields, setup commands, or API names are needed.
5. Build the core user illusion first. For hackathons, a convincing guided interaction beats a broad but brittle system.

## Decision Rules

- Default stack: React + Vite + TypeScript + PWA + WebSpatial + Three.js.
- Use spatialized HTML for panels, history lists, trays, prompts, and controls.
- Use 3D content containers only for a small number of models that actually need 3D viewing or picking.
- Use named window scenes plus `window.open()` or `initScene()` for multi-scene flows.
- Keep data flow web-native. Prefer `postMessage`, `BroadcastChannel`, or shared app state instead of inventing a custom transport.

## Escalate To Native Instead

Recommend PICO Spatial SDK, Unity, or Unreal when the core value depends on:

- full-space or AR capabilities
- real-world surface anchoring
- unrestricted 3D manipulation as the primary interaction
- capabilities that current docs mark unsupported, incomplete, or testing-only

## Hackathon Heuristics

- Fake the desk. Use a translucent spatial workbench instead of real table anchoring unless the latest official docs explicitly support it.
- Pre-split models into parts. Do not promise automatic semantic decomposition of arbitrary AI-generated meshes.
- Use snap points and guided assembly. Freeform part fitting is expensive and fragile.
- Limit the number of live scenes and models. Two scenes and one active assembly target are usually enough.
- Keep a desktop/mobile fallback. WebSpatial is designed to degrade to ordinary HTML.

## Verification

- Verify the app is installable or packageable.
- Verify the start scene opens with the expected size.
- Verify secondary scenes open inside the app scope.
- Verify the interaction still works without spatial features in a normal browser.
- Record every unsupported requirement explicitly so the user can trade scope for certainty.

## References

- Read [references/constraints.md](references/constraints.md) for capability boundaries and feasibility calls.
- Read [references/setup-and-patterns.md](references/setup-and-patterns.md) for the fastest path to a demo.
- Read [references/official-links.md](references/official-links.md) for grouped official docs.
