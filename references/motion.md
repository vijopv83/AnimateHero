# Motion principles and interaction design

Use these twelve concepts as a diagnostic matrix, not a mandatory effect checklist:

| Principle | Operational application |
|---|---|
| Squash/stretch | Express flexibility; preserve apparent volume; avoid distorting data/UI text. |
| Anticipation | Preview an action with a short preparatory cue. |
| Staging | Direct attention to one meaningful event, preserve visual hierarchy. |
| Pose-to-pose / straight-ahead | Define key states for reproducibility; use procedural continuous motion for texture or particles. |
| Follow-through / overlap | Secondary parts settle after primary movement; maintain readable end states. |
| Slow in/out | Ease starts/stops; linear movement for honest progress or constant speed. |
| Arcs | Natural body/object trajectories; use straight paths where constrained by rails or rules. |
| Secondary action | Reinforce main action without competition. |
| Timing | Weight, emotion and pacing via duration and spacing. |
| Exaggeration | Clarify motion; never exaggerate quantitative results or control efficacy. |
| Solid drawing | Maintain perspective, volume, anatomy and consistent object identity. |
| Appeal | Clear silhouettes, balanced composition and audience-appropriate style. |

## Motion token defaults (design heuristics)
- Immediate feedback 80–150 ms; hover/focus 120–180 ms; small state change 150–250 ms; panel 200–350 ms; major transitions 300–500 ms. Do not delay input or essential feedback for animation. Use ease-out for arrivals, ease-in for departures, ease-in-out for repositioning; interrupt and retarget gracefully.
- Charts: interpolate values only if explicitly explanatory, never imply missing data. Maintain axes, units, zero baseline where needed, direct labels and final value. Use real series; straight interpolation is the default.
- Video: hold important text long enough to read aloud; use ~0.35–0.5 seconds per word plus context as a review heuristic. Keep visual and sound emphasis aligned. Use purposeful pauses, not perpetual movement.
- Enterprise/fintech: quiet motion, no celebration for high-risk financial actions, no bouncing critical alerts; status uses text/icon as well as color. Avoid hiding content until scroll-trigger animation plays.
- Accessibility: respect `prefers-reduced-motion`, provide pause/seek controls for ongoing motion, keyboard access and visible focus. Avoid flashing; do not rely on color or sound alone. Provide an equivalent static state or transcript. Do not claim WCAG compliance without testing.

## Math primitives
Clamp progress to [0,1]; smoothstep p*p*(3-2*p), cubic ease-out 1-(1-p)^3, lerp a+(b-a)*p. Use seeded randomness per object/frame; do not consume global mutable RNG in seekable scenes. For frame-driven export, reset canvas state and render every pixel from the input frame. Springs should be analytic or simulated with fixed time steps; clamp or settle when needed.

## Diagnostics
If motion looks robotic: inspect spacing, easing and pose transitions. If distracting: reduce competing movement, contrast and motion amplitude. If unreadable: slow the beat, shorten text, increase size and contrast. If unstable: check frame invariance, device scaling, layout shifts and cleanup of timers/listeners. If misleading: remove decorative interpolations and unjustified visual emphasis.
