# Component registry and engineering

Treat these as reusable contracts. Use the bundled baseline player for a simple diagram; author additional components as needed. No third-party JS libraries are required.

| Component | Inputs / behavior |
|---|---|
| Scene container | frame range, local progress, theme, safe bounds, layered background |
| Animated text | text, x/y, width, font size, alignment, reveal/hold/exit; wrap and measure |
| Caption | exact text, frame interval, safe area, contrast, transcript |
| Node / card | position, bounds, label, state, icon; stable IDs |
| Connector | source/target anchors, path, direction, progress; do not cover labels |
| Timeline | time scale, steps, current position, events, seek behavior |
| Chart | real values/labels, scale, units, animation window, final point |
| Counter | start/end value and units, formatting, clamp, actual final value |
| Route | local supplied path and points, direction, timing; not a navigation service |
| Exploded assembly | part geometry, depth, displacement vectors, order, label leaders |
| Character rig | root transform, joints, poses, facial state, props, contacts |
| Camera / projection | position, zoom, focal target; consistent depth and scale |
| Alert / status | severity and text/icon, evidence status, non-color cue |
| Dashboard | data state, filter and selection, live vs mock labeling |
| Transition | progress, effect, duration, deterministic endpoints |
| UI interaction | semantic state and focus, cancel/retarget, reduced motion |

## Implementation rules
- SVG for crisp geometry, DOM/CSS for semantic controls and layout, Canvas for procedural frame rendering. Native WebGL only when needed. For UI, favor transform and opacity to avoid needless layout work; do not use animation to conceal slow computation.
- State and timeline are independent. Render from frame, not accumulated mutations. `renderFrame(frame)` must clamp or reject invalid indices consistently. `getAnimationMeta()` returns width, height, fps, frames. Renderer takes screenshot of `#stage` with exact dimensions. Keep export content independent from controls.
- For responsive previews, fit to viewport without changing exported dimensions. Adapt composition per aspect ratio explicitly. Avoid remote URL references. Use system fonts; if portability of typography matters, use an approved local font and license.
- For existing apps, integrate with existing design tokens and event lifecycle. Clean up animation frame callbacks, observers, listeners, timers and graphics resources. Avoid overlapping loops. No arbitrary rewrite of forms or workflows.
- Reuse components only after checking that semantics, performance, accessibility and ownership match. Promote stable patterns after regression tests, not during a rushed one-off.
