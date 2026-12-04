# Offline GIF production

Load for any GIF, animated logo, short looping motion, recording conversion or animated product example. Deliver the actual GIF when tools permit, not only code or a storyboard. Never require an external AI API or download. Use supplied local media only; do not record an active user screen without authorization. If no recording is provided, create a clearly labelled simulated walkthrough or use a supplied local HTML prototype.

## Route
| Task | Executable baseline | Extension route |
|---|---|---|
| Feature demonstration | feature preset | custom SVG/Canvas or Pillow frames |
| UI walkthrough | walkthrough preset (illustrative) | local HTML capture via render.py, then export_gif.py |
| Workflow | workflow preset | custom graph layout |
| Logo animation | logo preset (text wordmark concept) | animate authorized local logo geometry or raster asset using custom code; preserve proportions and colors |
| Infographic | infographic preset | custom charts using supplied data |
| Loading | loading preset | CSS for actual web UI, GIF for portable preview |
| Screen recording | export_gif.py with local recording | crop/redact locally before export |
| 2D / isometric | isometric or custom frame drawing | true 3D only with verified local Blender/WebGL etc. |
| Existing video | export_gif.py | trim/crop locally as appropriate |

## Commands
`python scripts/create_gif.py examples/gif/workflow.json --out workflow.gif --seconds 4 --fps 10 --loop 0 --max-kb 5000`
`python scripts/export_gif.py recording.mp4 --out recording.gif --seconds 5 --fps 12 --width 640`

Direct generator requires existing Pillow; fixed 640x360, 0.4–15 seconds, 5/10/20/25 fps, 2–300 requested frames, default 5 MiB cap, no overwrite. GIF timing is in centiseconds; direct fps choices have exact delays. Loop 0 infinite; -1 no looping extension, positive loop counts encoded by format. Consecutive identical frames may merge; verify total duration rather than demanding exact encoded count. GIF has no audio and limited palette; for gradients, high resolution, long clips or audio prefer MP4. Size cap is an explicit planning default, not a platform limit. If it fails, reduce duration/fps or choose MP4; don't silently degrade a user requirement.

## Build and review
1. Establish target audience, aspect ratio, duration, loop and file-size budget. Use the sample JSON matching the task; edit title, short labels, values, footer or wordmark. Templates are simple demonstrators, not full brand production engines. For longer or portrait formats write custom local frame code or use the existing video exporter.
2. Design a clear opening and end pose, with enough time for reading. For seamless loaders, sample one periodic cycle without duplicating the terminal pose. For narrative GIFs, a deliberate restart is acceptable; hold the final message when needed. Provide a static alternative for motion-sensitive viewers and avoid flashing.
3. Render from deterministic time; check opening/midpoint/end and boundaries. Decode every frame, verify duration, size, loop metadata, visual change, palette legibility, clipping, file size, privacy and claims. Automated decoding does not prove visual quality. Preserve supplied data; sample values must be labelled synthetic.
4. Deliver GIF link, editable source/spec, and brief QA status. Only claim actual screen recording or true 3D if those inputs/engines were used. For user-provided photos and videos, check authorization and redact sensitive data before any public-facing artifact.

No external calls, package installation, telemetry, external fonts or services. Local rendering is conditional on installed tools. Existing video converter needs FFmpeg and FFprobe, direct GIF needs only Pillow. Actual logo asset animation and genuine 3D require custom authoring; the bundled text logo and isometric recipes are not those capabilities.
