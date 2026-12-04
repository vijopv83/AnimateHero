# Quality gates and review

Record every test as PASS, FAIL, NOT RUN or N/A with evidence. Do not interpret a static scan as proof of visual or runtime quality.

| Gate | Required evidence |
|---|---|
| Q1 Scope and claims | Requirements traced to scenes; no unsupported quantitative claims; simulation labels |
| Q2 Offline | Static scan; runtime network interception; no external requests, dependencies or private data leaks |
| Q3 Timeline | Spec contiguous, valid frame count; same frame rendered twice (including after seeking) compares equal |
| Q4 Composition | Actual first, middle, end and boundary stills; no clipped text or unintended overlap |
| Q5 Motion | Watch actual sequence, inspect contacts, continuity, timing, focus and easing |
| Q6 Accessibility | Reduced motion, play/pause, keyboard seek, transcript or static alternative where needed, contrast check |
| Q7 Data integrity | Source values, exact final count, units, labels, no misleading interpolation |
| Q8 Performance | Measure representative frame time and memory over repeated cycles if applicable; report environment and actual numbers |
| Q9 Export | ffprobe metadata, decoding, actual frame samples, audio/video duration and synchronization if applicable |
| Q10 Revision preservation | Existing feature inventory and relevant regression results; user-approved retirements only |

For frame inspection, sample start, midpoint, end, scene changes ±1 frame, contact moments, and any text reveal. Use actual screenshot contact sheets and inspect at full size if uncertain. Flag any possible photosensitivity issue; avoid rapid flashes entirely by default. Automated luminance-change checks are screening, not a certification. For review defects record ID, time/frame, expected, observed, severity, fix and retest. Do up to three automatic improvement cycles; disclose unresolved items instead of approving by fatigue. Preserve intentional exceptions with justification. Obtain user sign-off only if actually provided.

## Release gates
Critical: offline breach, misleading claims, nonworking deliverable, unreadable critical labels, unsafe flashing, or lost functionality. Fix before declaring ready. Major: layout/physical inconsistencies, unstable playback, failed export, inaccessible key controls. Disclose unresolved major issues and do not call production-ready. Minor polish may remain with disclosure. Report coverage and limitations rather than a fabricated score.
