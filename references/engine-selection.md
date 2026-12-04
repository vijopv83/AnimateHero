# Multi-engine capability routing

Use this reference for every new animation or export. Run `python scripts/probe.py` when a local execution environment exists. Availability means discovery, not successful rendering: validate the actual engine with a minimal scene before promising output. Never install packages, download browsers, load a CDN, use remote services or start telemetry. Use only locally trusted executables and assets. If isolation from network cannot be assured for optional engines, use native offline HTML instead. Do not execute arbitrary uploaded project code without inspecting it.

| Intent | Primary route if locally usable | Fallback | Required quality evidence |
|---|---|---|---|
| Product demo | Native HTML/CSS/JS | Canvas | preserve controls; inspect interactions |
| Motion graphics | Existing Remotion project | Canvas/SVG | frame timing and contact sheet |
| Explainer | Manim for math, Remotion for narrative | Canvas/SVG | readable story, correct facts |
| Infographic/chart | SVG/Canvas | Pillow | actual values, axes, units |
| Software walkthrough | Playwright on local self-contained mock or authorized offline app | scripted HTML simulation | task completion, redact sensitive data |
| 3D/camera coverage | Blender Python or existing local Three.js | native WebGL or labeled isometric 2D | perspective, occlusion, scale and motion; no false precision |
| Microinteractions | CSS/Web Animations API | native JS | keyboard/reduced motion and functional regression |
| MP4 | local HTML frame capture + ffmpeg | HTML | ffprobe + decode + frame inspection |
| GIF | local ffmpeg from rendered MP4 | animated HTML/SVG (not GIF) | frame count, playback, loop, legibility |
| Photorealistic generated video | unavailable in baseline | offer procedural illustration only if accepted | do not mislabel as photorealistic footage |

## Engine recipes (optional adapters, not bundled engines)
- **Remotion:** inspect supplied local project, use frame-based React components, composition metadata and integer frame intervals; use the project's existing local executable (`node_modules/.bin/remotion`) only after checking for remote assets and network-dependent configuration. Do not use npx, install or download. Render an initial frame and short test, then full export. No browser download. Disable any known analytics in the local configuration; if network isolation cannot be enforced, fall back.
- **Manim:** when installed, create a local Scene with meaningful axes, labels and transitions. Use existing `python -m manim` or local CLI with local media output and low-quality smoke test. Avoid MathTex if a local TeX toolchain is absent; use Text or native SVG. Never fetch fonts/assets. Check exact numbers and transformations.
- **Blender:** use preinstalled `blender -b -t 2 --python scene.py` with an original local scene, explicit cameras/lights/materials, fps and frame bounds; save to a local blend file and PNG sequence, then encode locally. Avoid add-ons, external textures, simulation caches outside output directory. Verify geometry, camera coverage and contact frames. Use low sample preview first. Camera lab simulation must distinguish estimated vs measured FOV, lens, sensor and mounting inputs.
- **Three.js:** only existing vetted local distribution; inline/bundle local code if license permits and no remote imports remain. Use seeded timeline, explicit frame evaluation, stable camera and lighting; no CDN. WebGL may be blocked by environment; fall back to native 2D and label approximation.
- **Native WebGL:** optional authoring route, not a bundled 3D engine. Test context availability, shader compilation and context-loss behavior. Use correct depth, projection and aspect. Preserve 2D fallback.
- **Playwright:** use local HTML and existing Chromium, block remote requests, service workers and WebSockets where supported. Do not navigate to external sites; avoid real customer credentials or data. Record user actions and timestamped states; verify each step and capture at a reproducible viewport. Never claim a mock walkthrough proves production functionality.
- **Pillow/FFmpeg:** generate local frames from explicit frame index, fixed dimensions and local fonts; pipe or encode using ffmpeg. For GIF use bundled `scripts/export_gif.py` on an existing local MP4. Preserve original video and disclose reduced frame rate, palette, resolution and absent audio.

## Decision and delivery
Record intent, chosen engine, discovered prerequisites, smoke-test result, fallback reason and final files. Multiple output formats may be generated from one story but each needs independent validation. Do not claim optional engine compatibility based on a CLI or module discovery alone. If runtime execution is unavailable, deliver source/spec only and mark render Not Run. No external generative video service in scope.
