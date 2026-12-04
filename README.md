# AnimateHero

**Create animations, product demos, animated GIFs and videos with ChatGPT and Codex — without external animation APIs.**

AnimateHero is a standalone, offline-first animation skill. It combines visual storytelling, motion design, reusable components, deterministic rendering and quality checks. It works from your instructions, local files and already installed tools.

## What you can create

| Use case | Output | Support |
| --- | --- | --- |
| Product feature demonstrations | GIF, interactive HTML, MP4 | Bundled GIF and HTML examples |
| Animated business workflows | GIF, HTML, MP4 | Bundled workflow preset |
| UI/UX and software walkthroughs | GIF, HTML, MP4 | Simulated GIF preset; actual walkthrough requires local input and custom capture |
| Animated infographics and charts | GIF, SVG, Canvas | Bundled bar chart preset |
| Logo animations | GIF, HTML | Bundled text wordmark; custom logo assets require authoring |
| Loading animations and UI motion | GIF, CSS, JavaScript | Bundled loader; UI motion guidance |
| Explainer videos and motion graphics | HTML, MP4 | Native web route; optional local Remotion or Manim |
| 2D and isometric animation | GIF, HTML, MP4 | Bundled isometric 2D preset |
| Genuine 3D animation | Local WebGL, Three.js or Blender | Conditional; custom authoring and local engine required |
| Screen recording or existing video to GIF | GIF | Local FFmpeg converter |
| Photorealistic generative video | — | Not included in the offline skill |

The seven GIF presets are executable starting points. Other styles and specialized engines are guidance, not a library of prebuilt renderers.

## Use with Codex (CLI, IDE or desktop)

AnimateHero is packaged as a portable Agent Skill. Its registered name in [SKILL.md](SKILL.md) is `animation-hero` (the repository name is AnimateHero). Codex can use it to create new animations, add motion to existing applications and render local deliverables.

### Option A — Install for all local projects (recommended)

For macOS/Linux or a WSL shell, download the repository directly into the user skill directory:

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/vijopv83/AnimateHero.git "$HOME/.agents/skills/animation-hero"
```

If you already have this repository downloaded, copy its complete skill contents into `~/.agents/skills/animation-hero/` instead. Do not overwrite a different skill with that name. Open or restart Codex in your target project after installation.

### Option B — Install for a specific repository

From the root of the application repository where you want to use AnimateHero:

```bash
mkdir -p .agents/skills
git clone https://github.com/vijopv83/AnimateHero.git .agents/skills/animation-hero
```

The clone is appropriate for personal use. If the skill must be committed with a team repository, copy the skill files from a separate checkout instead of adding a nested Git repository (or deliberately manage it as a submodule). Follow your team's dependency and confidentiality policies.

Both options should produce this structure:

```text
.agents/skills/animation-hero/
├── SKILL.md
├── references/
├── scripts/
├── templates/
├── examples/
└── tests/
```

For Codex Cloud, make the skill folder available within the checked-out project before starting the task; local home-directory skills are not necessarily present in the cloud environment. Rendering depends on tools already present in that environment.

### Invoke the skill

In a Codex session, select the skill through `/skills` where available, or explicitly include `$animation-hero` in your prompt. Codex can also select it based on its description.

```text
$animation-hero Create a six-second animated GIF showing
Detect → Review → Close. Use only local tools and bundled references.
Save the GIF, editable source and QA findings in output/.
```

If automatic discovery is unavailable, explicitly ask Codex to read the installed `SKILL.md` and relevant references, then execute the task. For Codex CLI, when installed and authenticated, launch `codex` from the target project directory and enter the prompt interactively.

### Codex use cases

| Goal | Prompt after selecting `$animation-hero` |
| --- | --- |
| Existing HTML prototype | Inspect the existing app. Add purposeful UI transitions and reduced-motion support. Preserve workflows, data, navigation and accessibility. Run regression tests and report changes. |
| Product feature demo | Create a 20-second self-contained HTML demo and render an MP4 if local tools permit. Save editable source and a contact sheet. |
| Animated GIF | Create a 6-second workflow GIF under 5 MiB using the bundled direct GIF engine or custom local frame code. |
| Software walkthrough | Use the existing local application and synthetic data to demonstrate a task. Capture frames only in an authorized local environment. Export MP4 and GIF if supported. |
| Architecture diagram | Animate service-to-service flows using SVG or Canvas. Keep architecture facts grounded in repository documentation. |
| Camera simulation | Build an interactive camera coverage visualization using native web graphics or an available local 3D engine. Label assumptions and distinguish simulation from validated coverage. |
| UI motion audit | Review animation timing, layout stability, keyboard accessibility, reduced motion, and cleanup of animation loops. Fix defects and rerun relevant tests. |
| Existing video conversion | Convert a supplied local MP4 to a silent GIF with the requested size and duration. |
| Regression-safe revision | Update an existing animation without removing scenes or interactions. Compare before/after outputs and run the capability preservation gate. |

### Codex execution and verification

Run the bundled commands from the installed skill directory (or use its absolute path). For a user-scoped installation:

```bash
SKILL_DIR="$HOME/.agents/skills/animation-hero"
python "$SKILL_DIR/scripts/probe.py" --project "$PWD"
python "$SKILL_DIR/scripts/create_gif.py" "$SKILL_DIR/examples/gif/workflow.json" --out workflow.gif --seconds 6 --fps 10
```

For a project-scoped installation, use `SKILL_DIR="$PWD/.agents/skills/animation-hero"` instead. Run the commands with `python3` if required. The GIF command assumes the output file does not already exist and compatible Pillow is installed.

Ask Codex to inspect the repository first, work within authorized paths, preserve existing behavior, use local renderer discovery, review actual frames and run relevant tests. Keep generated artifacts in a separate output folder, and do not commit or publish them unless requested. Do not weaken sandbox restrictions or download missing engines to work around a failure.

**Offline scope:** initial acquisition of the repository requires a download unless you already have a local copy. Codex itself may require connectivity and authentication to use its model; the AnimateHero production workflow does not require external animation APIs, remote assets, third-party skills or runtime dependency downloads. Native skill discovery and rendering in Codex have not been independently tested for this package.

References: [OpenAI skill documentation](https://developers.openai.com/codex/skills), [Codex skill evaluation guidance](https://developers.openai.com/blog/eval-skills), [OpenAI CLI skill installation paths](https://developers.openai.com/api/reference/cli).

## Quick start: use with ChatGPT

1. [Download the repository ZIP](https://github.com/vijopv83/AnimateHero/archive/refs/heads/main.zip).
2. Upload the ZIP to a ChatGPT conversation or Project with file and code execution access.
3. Ask ChatGPT to extract it, read [SKILL.md](SKILL.md) and load the relevant bundled references.
4. Describe the animation you want. Ask for a downloadable GIF, HTML or MP4, together with editable source and a short QA report.

If your environment offers custom skill import, follow its import instructions with the skill folder containing `SKILL.md`, `references/`, `scripts/`, `templates/` and `examples/`. Native installation has not been verified. Uploading the ZIP is a file-based workflow, not automatic skill installation. Keep the complete package available; `SKILL.md` alone does not contain the reference material or tools.

### Copy this activation prompt

```text
Use AnimateHero for this task. Extract the uploaded package and read
SKILL.md. Load only the relevant bundled references.

Create the animation using local tools and supplied assets only.
Do not browse, call external APIs or skills, use CDNs, install packages
or download dependencies.

Choose the simplest suitable renderer. Produce the requested output
as an actual downloadable file, with editable source.
Inspect rendered frames and verify timing, readability, offline
operation and factual accuracy. Report any limitations or blockers.

My animation requirement:
[Describe the subject, audience, style and desired output.]
```

### Example prompts

| Goal | Prompt |
| --- | --- |
| Product demo | Create a 20-second animated product demo showing how an alert becomes a resolved incident. Deliver HTML and MP4 if the local renderer is available. |
| Direct GIF | Create a 6-second looping GIF showing Detect → Review → Close. Use an enterprise visual style and keep it under 5 MiB. |
| iVISION | Create an illustrative vault SOP exception animation showing detection, evidence and human review. Do not imply verified production accuracy. |
| Architecture | Animate a multi-branch on-premise video analytics architecture. Use SVG or Canvas and label each data flow. |
| UI walkthrough | Use my uploaded HTML prototype to create a short walkthrough. Preserve all existing functionality and use only local assets. |
| Infographic | Animate the supplied dataset as a chart. Preserve actual values and units; do not invent data. |
| Branding | Animate my supplied logo with a subtle reveal. Preserve its proportions and colors. Deliver a GIF and editable source. |
| Video conversion | Convert my uploaded MP4 to a silent 640-pixel-wide GIF, using the first five seconds. |
| Training | Explain a gold appraisal process through an animated storyboard. Label any simulation and avoid unsupported claims. |
| 3D | Build a rotating isometric or genuine 3D product demonstration. Probe the local engines and state which route was used. |

For best results specify the audience, message, duration, aspect ratio (16:9, 9:16 or 1:1), format, style, loop behavior, size budget, and any approved local assets. Missing noncritical settings can be inferred. The bundled direct GIF generator has a fixed landscape resolution; other layouts require custom authoring or video conversion.

## Use locally

Obtain the package once, then run the examples offline. All commands below run from the repository root. Use `python3` instead of `python` if that is your local Python command.

```bash
git clone https://github.com/vijopv83/AnimateHero.git
cd AnimateHero
python scripts/probe.py
```

Cloning is an initial download, not a runtime dependency. You can also extract the downloaded ZIP instead. The probe reports discovered engines; a successful probe is not proof of renderability.

### Local prerequisites

| Output | Already available tools required |
| --- | --- |
| Interactive HTML | Modern browser; no additional libraries for the bundled demo |
| Static HTML/spec validation | Python |
| Direct GIF | Python and Pillow with support for `ImageFont.load_default(size=...)` |
| Video-to-GIF | Python, FFmpeg, FFprobe |
| HTML-to-MP4 | Python, Playwright, Chromium or Chrome, FFmpeg with libx264 |
| MP4 contact sheet | Pillow in addition to the MP4 prerequisites |
| Specialized motion or 3D | Suitable preinstalled engine and assets; see [engine selection](references/engine-selection.md) |

No script installs or downloads missing tools. If a renderer is unavailable, use a supported local alternative or report the blocker.

### 1. Generate a GIF directly

```bash
python scripts/create_gif.py examples/gif/workflow.json --out workflow.gif
```

This creates a 640 × 360, four-second looping GIF at 10 FPS without an intermediate MP4 or external service.

| Preset | Example specification |
| --- | --- |
| Feature demo | [feature.json](examples/gif/feature.json) |
| UI walkthrough | [walkthrough.json](examples/gif/walkthrough.json) |
| Workflow | [workflow.json](examples/gif/workflow.json) |
| Text logo | [logo.json](examples/gif/logo.json) |
| Infographic | [infographic.json](examples/gif/infographic.json) |
| Loading indicator | [loading.json](examples/gif/loading.json) |
| Isometric layers | [isometric.json](examples/gif/isometric.json) |

Use any example path with `create_gif.py` and choose a new output filename.

### 2. Customize the animation

Save the following as `my-workflow.json` in the repository root:

```json
{
  "preset": "workflow",
  "title": "Incident management",
  "labels": ["Detect", "Review", "Close"],
  "footer": "Illustrative workflow"
}
```

```bash
python scripts/create_gif.py my-workflow.json --out my-workflow.gif --seconds 6 --fps 10 --loop 0 --max-kb 5000
```

| Option | Direct generator limits |
| --- | --- |
| `--seconds` | 0.4–15 seconds; subject to frame limit |
| `--fps` | 5, 10, 20 or 25 |
| Frames | 2–300 requested frames; identical frames may merge |
| Resolution | 640 × 360 |
| `--loop` | 0 infinite, -1 play once, positive GIF loop count |
| `--max-kb` | Default 5000 KiB; rejects oversized output |
| Title / labels | Title up to 34 characters; labels up to 14 each |
| Workflow, feature, walkthrough, infographic | 2–3 labels |
| Logo / footer | Wordmark up to 24 characters; footer up to 75 |
| Infographic values | One finite nonnegative value per label |
| Existing output | Direct generator refuses overwrite |

GIFs are silent and have limited colors. For longer sequences, rich gradients, audio or different dimensions, select a suitable custom rendering route.

### 3. Open the interactive HTML demo

Open [examples/ivision-demo.html](examples/ivision-demo.html) from your downloaded local folder in a browser. It includes playback and timeline controls and illustrates an iVISION incident workflow; it is not real customer footage.

Validate the HTML and scene specification:

```bash
python scripts/validate.py examples/ivision-demo.html --spec examples/ivision-demo.json
```

### 4. Render an MP4

```bash
python scripts/render.py examples/ivision-demo.html --out demo.mp4 --contact
```

If Chromium is installed at a nonstandard location, add `--chromium /path/to/chromium`. Use `--audio /path/to/authorized.wav` to request local audio muxing. The HTML must implement the capture contract: `#stage`, `getAnimationMeta()`, `renderFrame(frame)`. The `--max-frames` option is for diagnostic clips only.

### 5. Convert a local video to GIF

```bash
python scripts/export_gif.py demo.mp4 --out demo.gif --seconds 5 --fps 12 --width 640
```

The same command works with a compatible local screen recording. It does not capture your active screen automatically.

## Production workflow

| Step | Action |
| --- | --- |
| Understand | Identify audience, objective, source material and deliverable |
| Direct | Select story, visual style, motion principles and engine |
| Storyboard | Define scenes, timing, narration and transitions |
| Build | Compose reusable elements using deterministic frame timing |
| Render | Produce local HTML, GIF or video when the required engine is available |
| Review | Inspect actual frames, legibility, continuity, accuracy and technical checks |
| Refine | Correct defects while preserving existing functionality |
| Deliver | Return output, editable source, assumptions and QA findings |

Use Quick mode for small animations, Directed mode for larger storyboards, Revision mode for existing work and Audit mode for quality review.

## Offline and quality rules

- No external runtime APIs, skills, remote models, CDNs, telemetry or automatic package installation.
- Use original drawings and approved local assets; protect confidential data and authorized audio.
- Do not invent statistics, product capabilities or customer outcomes. Clearly label simulations.
- Use deterministic frame timing, inspect actual frames, verify playback and file properties, and support reduced motion where applicable.
- Preserve existing product functionality when animating a prototype.
- A static validation pass is not a security proof or a visual quality guarantee. Report untested capabilities rather than claiming success.

## Package guide

| Resource | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Main instruction and task router |
| [Workflow](references/workflow.md) | Intake, planning and delivery |
| [Motion principles](references/motion.md) | Timing, easing, attention and accessibility |
| [Story and styles](references/story-styles.md) | Visual direction and style recipes |
| [Components](references/components.md) | Reusable motion primitives |
| [Domain guidance](references/domain.md) | Business, technical and product animation |
| [Engine selection](references/engine-selection.md) | Local renderer choice and fallback |
| [GIF production](references/gif-production.md) | Direct GIFs, conversions and limitations |
| [Rendering](references/rendering.md) | HTML and video export |
| [Quality](references/quality.md) | Review and acceptance criteria |
| [Templates](templates/) | Brief, scene specification and QA report |
| [Scripts](scripts/) | Discovery, validation, rendering and GIF creation |
| [Examples](examples/) | Runnable HTML and GIF specifications |
| [Evaluation](tests/evaluation.md) | Test scenarios |
| [Source analysis](references/source-analysis.md) | Inspiration, provenance and coverage boundaries |

## License

[Apache License 2.0](LICENSE). The skill is an original consolidation of animation production concepts; it does not bundle the upstream projects' full rendering engines.
