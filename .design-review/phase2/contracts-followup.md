# Contract and detector follow-up — 2026-12-14

Scope: preserve user-selected A / Evidence Atlas. No product truth, UI structure or production deployment changed by this documentation pass.

## Version and contract

Loaded plugin Impeccable **4.13.8** (`SKILL.md`, `reference/new-work.md`, `document.md`, `audit.md`, `polish.md`). Host also exposes local 4.12.0; this pass consistently uses the plugin path. No project AGENTS.md or project-installed separate SKILL.md was found in prior inventory.

`surface-brief read build.py` initially returned no brief. Wrote and re-read `.impeccable/surfaces/build-py.md` using the supported CLI, related to `src/style.css` and `src/app.js`. It distinguishes Read/Operate surfaces and carries all six contract blocks. It explicitly records a **retrospective** contract, not a pre-implementation gate or a new direction approval. Source body: `current-surface-contract.md`.

DESIGN.md frontmatter now enumerates the real type roles previously only described in prose, plus pending background and control borders. `.impeccable/design.json` metadata mirrors those roles. These are documentation of the current implementation and approved corrective border tokens; no visual world change. Synthesized sidecar tonal ramps are not implemented CSS tokens.

## Prescribed first viewport tool — failed, gate open

Command actually executed:

```text
impeccable first-viewport http://127.0.0.1:8765/ --thesis .atlas-hero --action '.hero-copy .button' --capture .impeccable/review
```

Tool output:

```text
390x844  FAIL  the page did not load: Protocol error: connection closed (IO error: 远程主机强迫关闭了一个现有的连接。 (os error 10054))
1440x900  FAIL  the page did not load: Protocol error (Target.createTarget): IO error: 远程主机强迫关闭了一个现有的连接。 (os error 10054)
```

At execution the local 8765 server was not listening. Tool protocol itself also failed. No clean desktop/mobile pair was produced. This is **not a passed first-viewport check**. Existing full screenshots and subsequent Ego review remain separate evidence. No claim of completed 3–5-page live overlay: that gate remains unfulfilled; it is tooling coverage debt rather than a fabricated page defect.

## Detector triage (historical 495 findings)

Input: `b-detector-dist.json` from prior final audit; 117 reported files. Counts are repeated instances, not 495 independently confirmed user defects. This table classifies every rule family; it does not pretend to dismiss each instance by a new browser measurement.

|Rule|Count|Representative evidence|Disposition and reasoning|
|---|---:|---|---|
|cramped-padding|274|site-header border-bottom, mobile-toc/article-appendix border-bottom, guide-band background, guide-list border-top|Intentional shared structural wrappers. `header` owns min-height/alignment; details own padded summary/content; guide-band wraps a padded section; guide-list rows own block padding. Outer wrappers need not duplicate child padding. These five distinct snippet shapes cover the repeated rule family. Verify any future change at shared selector; do not add arbitrary global padding to suppress detection.|
|design-system-color|157|#869ba7 control border; #f9f1d5 pending background|Real **documentation/token coverage drift**, not invented color usage. Added semantic roles in DESIGN.md and sidecar; implementation tokenization and a darker inverse-control border are handled in corrective UI pass. Original JSON remains historical, not rewritten as a clean run.|
|design-system-font-size|63|14/15/16/17/20/23/28/30/32/44/46/64px etc.|Real machine-readable documentation gap: two 18px roles did not describe existing type scale. Added actual rendered role sizes to frontmatter; no blanket upscaling or arbitrary removal. Current detector result, if rerun by final owner, supersedes historical counts.|
|aphoristic-cadence|1|“Similar names can refer to different generations, capacities or bundles. No exac…”|Intentional factual exact-variant warning, not an ornamental slogan. Preserve protected commercial information; no copy deletion merely to satisfy heuristic.|

The diagnostic is advisory evidence, not accessibility certification. Full context checks are required for any future newly distinct snippet or changed component. Runtime contrast/keyboard/touch results are owned by the separate verification evidence, not inferred from this table.

## Independent bounded finish review

Disposition: **ship**, limited to the three freshly rendered first viewports and the A contract below; this is not production authorization or a whole-site accessibility verdict.

Before reading the parallel verification conclusions, opened current local pages using Ego Chromium space 2, separate page p2, disabled that page's network cache, waited for document fonts, captured and visually opened all three files:

- `screenshots/after/verification/finish-home-mobile.png` — 390×900. Navy publication frame, working visible menu affordance, horizontally scrollable topic strip, real reading CTA before optional finder, first real guide starts at bottom of viewport. The statement still occupies most of the first screen; accepted as inherited A, not claimed to show a complete guide answer on home.
- `screenshots/after/verification/finish-article-mobile.png` — 390×900. Full model-independent question, dated research/no-hands-on context, affiliate disclosure and short answer visible without a decorative image. Body and link wraps contained; no covering consent/tray in this existing-consent state.
- `screenshots/after/verification/finish-product-desktop.png` — 1440×900. Contained complete product image, exact model, manufacturer-source scope, dated historical price, fit and compare actions; commercial status disclosure below. No screenshot-visible clipping or visual identity mismatch.

All three conform to THESIS / OWN-WORLD / FIRST VIEWPORT. Comparison and deeper-page behavior are outside this fresh visual scope (the existing comparison before/after contact sheet was also opened as historical context). No changes requested from this bounded visual review. Page p2 was closed after capture; verifier retains its own page and owns shared space shutdown. No external links or merchant actions were triggered.
