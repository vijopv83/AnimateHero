# Story, styles and procedural animation

Select a style by communication goal, not trend. These recipes are design guidance, not bundled full engines or verified upstream replicas. Use original styling; user-supplied references may inform palette, composition, geometry, density, rhythm and texture without copying protected assets.

| Style family | Construction recipe | Review emphasis |
|---|---|---|
| Enterprise motion graphics | Flat geometry, consistent grid, muted palette, single accent, readable labels | clarity, factual status |
| Minimal line art / branching | SVG strokes, path drawing, nodes and growth, restrained contrast | stroke consistency, endpoints |
| Whiteboard / sketch | layered strokes, line reveal, subtle paper grain | no distracting jitter |
| Cut paper | flat silhouettes, soft offset shadows, deterministic edge irregularity | layering, contacts |
| Risograph / print | few spot inks, halftone grid, intentional misregistration | legibility and texture |
| Ink / engraving | hatching by light direction, paper, tapered line work | tonal depth, avoid shimmer |
| Pixel / retro / voxel | limited palette, grid geometry, nearest-neighbor scale, stepped motion | pixel alignment |
| Isometric / low-poly | fixed projection, shaded facets, depth sort, block assembly | stable perspective, occlusion |
| Cartoon / stick figure | pose library, joint hierarchy, facial cues, readable silhouette | anatomy, contact, eye direction |
| Scientific / flat vector | truthful labels and scale when known, motion explains mechanism | avoid inaccurate physical inference |
| Clay / felt / tabletop | rounded shapes, grain and contact shadow, limited camera movement | material consistency |
| Blueprint / exploded view | technical silhouettes, orthographic view, ordered separation, leader lines | component identity and assembly order |
| Abstract / cinematic light | layered gradients, restrained bloom, focus and depth | no flashes, text contrast |
| Custom reference-based | derive visual tokens, compare local keyframes, document differences | fidelity to authorized references |

## Shot grammar
Establish context → focus → action → result; use match cuts, morphs, wipes, crossfades, camera pans or hard cuts only if they improve meaning. Use continuity of screen direction, shape, color or movement to connect beats. For character interactions, define root, shoulders, elbows, wrists, hips, knees, feet; test reach, contact, hand orientation, occlusion and grounded feet at key frames. Do not make hands penetrate objects or pass through each other unless explicitly stylized. Use pose-to-pose keyframes with arcs, follow-through and settle. For 3D, prefer 2.5D projected SVG/Canvas if sufficient. True WebGL scenes require implementation and testing; no external 3D engine is shipped.

## Audio
Default silent unless requested. Use supplied licensed local audio or original synthesized tones, with a purposeful cue sheet. Voiceover: use user recording, timed script, or an already installed local speech tool only if permitted; no download or external service. If exact word timings are absent, mark estimated and do not promise lip-sync. Provide transcript and captions. Avoid sound-only communication. Use beat-aligned cues only where they support the scene.
