# AnimationHero 1.2.0

A standalone, offline-first ChatGPT-compatible animation skill package. The core skill routes to local references only. It ships an original Canvas player, reusable spec templates, an offline scanner and optional local MP4 renderer. It is not an installation of the five inspiration repositories, nor does it include their full animation engines.

## Use
1. If your ChatGPT environment supports custom skill import, use the `animation-hero` folder/ZIP following that environment's import flow. Native import availability has not been verified for your account.
2. Otherwise upload this ZIP to a ChatGPT project/conversation with file access, ask it to extract/read `animation-hero/SKILL.md` and the relevant local references, and follow them. Or use the standalone `SKILL.md` plus the reference files in a compatible agent workspace.
3. Prompt: “Use AnimationHero. Create a 20-second offline iVISION demo showing a simulated vault door duration exception, evidence and human review. Provide self-contained HTML and MP4 only if locally renderable.”
4. Open `examples/ivision-demo.html` locally for an immediate demo. No network required.

## Local validation and export
From this folder, run `python scripts/validate.py examples/ivision-demo.html --spec examples/ivision-demo.json`. For local MP4 rendering see `references/rendering.md`; prerequisites must already be installed. No installation script or external API calls are included. The local source review links are informational only. Do not upload confidential data to public repos.

## Contents
`SKILL.md` entry point; `references/` selectively loaded knowledge; `templates/` brief/spec/review; `scripts/` local tooling; `examples/` original demo; `tests/` evaluation prompts and recorded baseline tests. See `references/source-analysis.md` for provenance and coverage limitations.

## Multi-engine routing
Run `python scripts/probe.py --project /path/to/local/project` to discover local engines. Read `references/engine-selection.md` for optional Remotion, Manim, Blender, Three.js, native WebGL and walkthrough workflows. Export GIF from a rendered local MP4 using `python scripts/export_gif.py input.mp4 --out output.gif`. No engines are downloaded or bundled. Discovery is not a render test.

## Direct animated GIFs
Seven executable Pillow presets are bundled. Run `python scripts/create_gif.py examples/gif/workflow.json --out workflow.gif` for a downloadable GIF without an intermediate video. See `references/gif-production.md` for parameters, conversion, safe loops, validation and limitations.
