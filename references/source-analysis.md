# Source review and capability mapping (2026-12-04)

Reviewed public GitHub repository READMEs, recursive file listings and selected core instructions. This is an original synthesis, not a full code audit, upstream installation or exhaustive review of each skill. Snapshot tree identifiers from GitHub:

| Source | Tree identifier | Reviewed |
|---|---|---|
| https://github.com/artemnovitckii/claude-animation-skills | 86f70106c9aeae1334184467da5776c533ada3bc | README, skill list, graph skill |
| https://github.com/cth9191/animate | 7e5eb56feb2dd573f890e1b7b34748af43d58263 | README, skill list, core animate skill |
| https://github.com/RinDig/Animation-Workflow | f9c8b804d29da789a1c1be00e70bb3d1c8244b81 | README, skill list, spec-writing and component-registry |
| https://github.com/illodev/drawn-by-code | f72e57d0bf755f0e0d5e8ea35a3d2e1434ca1970 | README, skill list, review skill |
| https://github.com/dylantarre/animation-principles | 83597134ba8ff59838270f94d7ac7282ffa3b54d | README, skill list (listing sampled) |

## Capability coverage (not parity)
| Upstream concept | Local replacement | Status |
|---|---|---|
| Quick graph, route, exploded view, minimal art | Components + style recipes | Guidance; new scenes must be authored |
| Low-poly, voxel, flat space/vector, cartoon/stick figure | Story-styles and physical QA | Guidance; no upstream renderer |
| Voice/timing, safe area, contact sheets | Rendering and review, local audio mux | Partial executable (no TTS/transcription engine) |
| Story/look/storyboard check-ins, custom style | Workflow, story-styles | Guidance |
| Deterministic procedural Canvas | Original baseline HTML | Executable baseline |
| Single-file build and aspect ratios | Offline HTML; reflow instructions | Executable baseline landscape; other ratios require authoring |
| Production specs and reusable components | Spec template, registry | Guidance + example |
| Remotion frame-based engineering | Native frame renderer contract | Equivalent concept, not Remotion engine |
| Visual QA and continuous improvement | Quality gates, validator, renderer, tests | Partial executable; visual review by agent/user |
| Procedural material/3D, reference matching, hands | Style recipes and physical QA | Guidance only; no specialized engines |
| Animation principles, domain/emotion/role routing | Motion reference, intent router, domain recipes | Condensed guidance, not 144 individual skills |
| Accessibility, motion performance | Motion and QA | Guidance + baseline controls |
| Enterprise BFSI/iVISION | Domain reference + original demo | Added |

## Licensing and dependency decision
Upstream code, media, style kits, prompts and models are not redistributed. The first repository's README identifies MIT licensing, while GitHub metadata reported an unclassified license; not independently reconciled. The `animate` metadata and animation-principles README identify MIT. Licensing of other upstream components is not independently audited. Only independently authored text/code is packaged. Source URLs are for provenance, never runtime dependencies. No external repository writes or installations were performed.
