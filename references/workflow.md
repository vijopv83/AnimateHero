# Creative production and specification

## Intake and gates
Capture purpose, audience, desired action, deliverable, aspect ratio, duration, data, claim evidence, reference assets and privacy. Default to an original professional visual identity and 30 fps for videos. Quick mode skips formal approval for reversible choices. Directed mode presents three checkpoints: story (beats), look (2–4 keyframes if possible), storyboard (scene/timing/transition). Proceed if explicitly requested or if producing a best-effort draft, but mark unapproved decisions. Revision mode inventories the existing behavior, assets, states and tests before editing.

## Story design
Choose a narrative engine: problem → consequence → mechanism → proof → action; chronological transformation; process walkthrough; comparison; mystery → reveal; data trend; exploded assembly; route; character goal → obstacle → resolution. Use one focal action per beat. Open with concrete stakes rather than generic slogans. End with one memorable takeaway and a readable hold. Use visual cause and effect rather than narration duplicating every label. Product marketing: show the workflow, not unsupported promises. Training: normal case, exception, response, recap.

## Spec and state
Record dimensions, fps, total frames, theme, audio mode, facts/assumptions, scenes, shot direction, exact narration, captions, asset provenance, foreground/background, transition, key poses and acceptance checks. Integer frame intervals are half-open, contiguous unless explicitly layered. For 30 fps, 15 frames = 0.5 seconds. Convert all timings once; avoid per-segment rounding drift. Use a deterministic pure `scene(frame, spec)` function. Separate interaction state from export time. For alternate formats adapt safe margins, line breaks and focus; review each independently.

## Evidence ledger
For each on-screen claim, include exact statement, source (local file, user statement, calculation or none), verification status and approval. Never substitute fabricated numbers to fill a chart. A model-generated example is not proof. If the output demonstrates an unimplemented capability, display “Illustrative simulation” or “Proposed workflow” on screen. For training, distinguish policy thresholds from examples. Maintain source assets locally, and omit secrets or personal data.

## Revision policy
Record baseline screenshots/behavior or disclose if not available. Identify precise changes and regression risks. Reuse existing UI and logic; add motion as progressive enhancement. Confirm no broken forms, keyboard interaction, navigation, persistence, themes or responsive behavior. Compare before/after and report test status.
