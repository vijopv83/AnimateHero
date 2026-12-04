# Offline rendering and export

## Supported baseline
The bundled `examples/ivision-demo.html` is a self-contained Canvas player with play/pause, seek and a reduced-motion default. Open it directly in a modern browser; no server or network required. The reference video renderer uses Python + already installed Playwright, local Chromium, ffmpeg and optionally Pillow for a contact sheet. No dependency is installed automatically. If unavailable, provide HTML and note that MP4 is not rendered. No remote browser service is permitted.

## Commands (from skill directory)
```sh
python scripts/validate.py examples/ivision-demo.html --spec examples/ivision-demo.json
python scripts/render.py examples/ivision-demo.html --out output/demo.mp4 --chromium /path/to/chromium
```
The renderer loads standalone HTML from local disk into a blank browser document and rejects all page network requests except data/blob/about; embed all assets before rendering. It captures `#stage` after deterministic `renderFrame(n)` calls and pipes PNG frames to ffmpeg. Optional `--contact` creates a contact sheet; `--audio /local/authorized.wav` muxes supplied audio with a video-length cap. `--max-frames` produces a diagnostic clip, not a final render. Do not install software if missing. Use `ffprobe` to verify dimensions, frame count, duration, codec, streams; inspect actual frames. Local browser tools may need operating-system permission; disclose any sandbox blocker.

## Other output paths
- SVG/CSS/JS HTML preview: standalone, no external dependencies.
- PNG/keyframes: capture selected frame indices locally; contact sheets for review.
- GIF: `python scripts/export_gif.py input.mp4 --out output.gif --fps 12 --width 640`. Local palette generation, frame-count verification and decode test. Inspect visually; GIF is silent.
- MP4: H.264 yuv420p for typical playback; audio optional AAC. MOV/WebM or image sequences can be separately authored if supported locally; do not claim they are implemented by the baseline exporter.
- Remotion/GSAP/Three.js: only when user already provides an installed local project and explicitly asks to use it; no fetch, npm, CDN or dependency upgrades. Retain the same deterministic frame contract in the adapter.

## Safe zones and variants
Default general margin 5–8%; portrait social overlays vary, so use user-provided platform templates if available, otherwise conservatively keep important content clear of top/bottom/right overlay areas. Never claim guaranteed platform-safe layout without actual target verification. Portrait/square/landscape each need reflow and separate inspection.

See `engine-selection.md` for all conditional engines, including Manim and Blender. Use `scripts/probe.py` before choosing an engine.
