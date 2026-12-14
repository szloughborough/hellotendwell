# Phase 2 · Independent Assessment A

2026-12-12. Evidence Atlas is the approved direction. Independent visual/UX assessment; no Phase 2 detector or Assessment B was read. Read PRODUCT.md, direction A in DESIGN-REFERENCES.md, critique-rubric.md, craft-floor.md; compared Phase 1 findings only after forming the new assessment. Production files were read, never edited. No deployment.

## Evidence and scope

Reviewed actual rendered component captures at 1440/768/390 for header/home, article, guide index, category, products, product detail and compare; full after captures for home desktop, best article desktop/mobile, guides mobile, product mobile, compare three/empty mobile, and 404 mobile. Source checks: build.py product-card markup; src/style.css reading, card and responsive rules; src/app.js comparison/status/filter/checklist behavior. Full tall images are rescaled by the image viewer, so component viewport images provide legibility evidence. No browser session was opened and no interaction success is inferred solely from screenshots.

## Final verdict pass

**SHIP for the reviewed visual/UX scope; 30/40 (Good).** No deployment authorization is implied. Final full PNGs in screenshots/after/ supersede the component/process captures. Rechecked home-1440/768, article-best-1440/390, category-1440, compare-three-390, products-390, product-390 and 404-390 after fixes, plus corresponding source changes. A01–A06 are resolved in these samples: product images fit completely inside their panels, identity/copy are clear; duplicated article dek is removed while the answer remains; max-three copy provides removal guidance; shared-check qualification precedes the comparison; historical offer panel has moved into price/status disclosure so the adjacent lower duplicate CTA is gone; 404 offers a direct guide link. The native category disclosures in the product directory reduce the default 50-profile stack while leaving category names/counts recognizable.

Final heuristic scores: status 3, real-world match 3, control 3, consistency 3, prevention 3, recognition 3, efficiency 3, aesthetic/minimalist **3** (was 2 before A01 repair), error recovery **3 provisional**, help 3 = **30/40**. The table below preserves the pre-fix independent assessment, not outstanding defects. Its next-point references A01–A06 are now closed. No remaining P0/P1/P2 finding is asserted within the reviewed visual samples. Residual P3: product source status chip is placed above its title; its semantic value makes this nonblocking. Generic/shared catalog fields remain a stated data limitation, not something design should disguise.

Further visual rework is not needed for this phase. Technical/functional acceptance stays with independent measured QA. Real-device touch, full screen-reader/keyboard paths, online CWV and every URL/data variant remain untested here.

## Initial judgment and resolved findings

**Finish verdict: FIX, then recapture affected product-card placements.** The reconstruction is substantive and coherent. Article answers precede tables and illustrations; the 768 layout abandons the cramped reading sidebar; guides are grouped editorial rows; product facts start with home-fit claims and research limits; compare is now arranged by dimension and repeats model names on mobile. These are genuine information architecture changes, not a palette pass. Keep Evidence Atlas. No rebuild or new direction is justified.

There is one release-blocking visual defect in the reviewed captures: desktop product pictures overrun their image region and cover identity and copy. Resolve A01 before approving visual finish. All other findings below are bounded P2/P3 follow-ups, not grounds for endless refinement.

## Findings

|ID / priority|Evidence|Impact and precise repair|
|---|---|---|
|A01 P1|screenshots/after/home-1440.png product section; article-best-1440.png products-to-research section; src/style.css `.product-art` grid with percentage-sized image|Large photo extends below the pale image panel over category, model name and fit text. Identifying and comparing products becomes materially difficult. Give the grid a shrinkable track/min-height:0 child or explicit inner image block-size constrained to available panel height; preserve object-fit:contain and full SKU. Verify all shared card placements at 1440/768 plus mobile after correction. Merely clipping without ensuring the full product fits would hide content.|
|A02 P2|components/05-article-best-390.png; 05-article-how-768.png|The lead sentence is repeated verbatim inside “The short answer.” On 390 the answer heading begins near y700 after the long title/metadata/disclosure. This is far better than the old y1706 answer but still asks the reader to scan the same sentence twice. Prefer one canonical answer block; retain title/date/research boundary/disclosure but tighten repeated introductory presentation. Do not rewrite factual content without editorial authorization.|
|A03 P2|compare-three-390.png; src/app.js comparison-toolbar|“Add another product” remains presented at 3 of 3, yet the catalog refuses a fourth until removal. Use “Replace a product” or hide the add action at capacity and explicitly point to Remove. Existing maximum-three notice mitigates the problem; no claim that the cap is broken.|
|A04 P2|compare-three-390.png; src/app.js dimensions|The crucial qualification “Shared checks, not measured differences” occurs after six dimensions, including three identical checklists. Move that qualification before the board/check dimension and mark shared content there. This reduces false expectation before users spend time looking for differences. Keep all factual fields, do not invent performance differences or winners.|
|A05 P2|product-390.png lower third|Three repeated “Buy on Amazon” actions occur across customer reviews, historical price context and final offer panels. On a long profile the final two are near each other and compete with the source/fit narrative. Consolidate the adjacent bottom actions into one contextual merchant action while preserving historical price, promotion caveat and all commercial facts. This is optional editorial hierarchy work, not a broken flow.|
|A06 P3|404-390.png|Recovery copy promises directory/guides but the main local action is only “Back to home”; directory/guides are available in footer. Add a direct relevant recovery link beside Home. Existing navigation is usable.|

No additional P0/P1 visual defect found within the reviewed samples. Absence here is not proof that all 114 URLs or technical states pass.

## Nielsen heuristic score

Expert review, not user-study measurement. Source-inspected behavior is distinguished from interaction testing. A 4 is deliberately reserved for exceptional completeness.

|Heuristic|0–4|Evidence and next-point condition|
|---|---:|---|
|Visibility of system status|3|Selected counts, result count, pressed state, progress and comparison loading status exist. A03 leaves capacity/action mismatch; live feedback not exercised.|
|Match with the real world|3|Home fit, remaining maintenance, version and dated price language match the task. A04 asks readers to infer shared versus distinctive checks too late.|
|User control and freedom|3|Clear selection, per-model Remove, filter Reset and menu Escape are implemented. Checklist explicitly resets when leaving; that limitation is disclosed, not hidden. Full keyboard path untested.|
|Consistency and standards|3|Publication frame, labels, border hierarchy, typography and source language repeat coherently. A01 violates the shared card contract across placements.|
|Error prevention|3|Maximum-three guard, exact variant warnings, dated price and no-test language prevent misleading interpretation. A03/A04 remain next-point conditions.|
|Recognition rather than recall|3|Mobile comparison repeats names per dimension; four product jump groups; early source link and article rail. A04 still forces interpretation of identical entries.|
|Flexibility and efficiency|3|Grouped guides, category anchors, search/filter and article jumps permit several routes. A02 slows the first answer slightly; no need to invent app-style shortcuts for a publisher.|
|Aesthetic and minimalist design|2|Article and guide structure is calm; A01 compromises key lower-page sections. A02/A05 add avoidable repetition. After A01 correction this can become 3 pending visual recheck.|
|Recognize/diagnose/recover from errors|3*|Source provides retry preserving saved selection, clear stale selections, maximum-three explanation and 404. A06 is minor. Network/storage failures were not injected: provisional, low confidence.|
|Help and documentation|3|Early research scope, linked methods, exact-version instructions and contextual home checks. A04 should put its key help before the decision, not after it.|
|**Total**|**29/40**|**Good foundation; FIX due to A01.** Not directly a measured conversion or accessibility score.|

Phase 1 was 26/40. The conservative gain reflects a real answer/recognition improvement offset by the newly visible desktop card defect. Do not inflate the score simply because the direction is attractive.

## Cognitive load and personas

Intrinsic load remains substantial: buyers must distinguish floor conditions, model/package, clearance, maintenance and uncertain claims. The new fit table/card pattern is useful scaffolding. Extraneous load falls sharply by moving the answer early, removing repeated topic illustrations from guide rows, collapsing tablet navigation, and replacing whole-product comparison cards with dimension groups. Germane load is supported by repeated “what matters / before you choose” and explicit research boundaries. Eight checklist judgments: single focus mostly passes (A05 exception); chunking passes; grouping passes; recognition passes; progressive disclosure passes; minimal choices mostly passes (A03); consistent patterns passes except A01; one decision at a time mostly passes (A04). Lists exceeding four items are not automatically failures when their task grouping is clear.

**Jordan, first-time researcher:** The page now immediately supplies fit questions and acknowledges uncertainty. The old unknown-rating hero no longer suggests a broken store. Red flag: compare says “fit” while much of the table is identity and shared checks (A04); clarify before reading.

**Casey, interrupted mobile reader:** Answer appears before the table, tables become labeled condition blocks, compare repeats model names and actions are visibly separated. The long guide index still takes scrolling, but search, chore filter, topic disclosure and grouping provide routes. Checklist reset is explicit. No false claim that progress persists or that touch behavior was tested.

**Sam, accessibility-dependent reader:** Larger visible text, a single tablet reading column, labeled menu and native details are promising. Source has visible focus rules and native controls. Screen-reader announcements, table/card reading order, 200% zoom and keyboard end-to-end behavior require technical verification; screenshots cannot establish WCAG conformity.

**Search landing researcher (derived from PRODUCT):** Wants an English answer to a specific home-maintenance question, then conditions and source scope. Answer/table/body order now serves that path. A02 is the remaining editorial friction; the research/no-hands-on language accurately sets expectation. No invented demographic or research data.

## Design specificity and craft

The observed vocabulary is internally consistent: serif question headings, blue publication frame, source summary rail, thin rules, practical fit labels and date/variant cautions. The product's own specificity comes from “fit / upkeep / exact version / known evidence,” not generic badges or imaginary test scores. The small four-pane mark is neutral and unobtrusive. Homepage remains a familiar two-column editorial opening, but the adjacent real guide titles and task-first directory earn that arrangement; no need to replace it to chase novelty.

The new system meets the broad craft intent in visible hierarchy and responsive reading. A01 is a mechanical containment failure, not an art-direction weakness. No ornamental gradients, fake charts, invented statistics or laboratory claims observed. Product source chip above the title is semantic status, although moving it after the title would avoid an eyebrow-shaped hierarchy; this is P3 at most and not a finish gate. This assessment does not certify color ratios, font licensing, semantic HTML, image rights, motion preferences or online performance.

## Phase 1 follow-through

After independent assessment: F01 answer order, F02 tablet reading, F03 unrelated scenario interruption, F04/F05 guide grouping/image density, F07 product fit-first, F08 task jumps, F10 button consistency, F11 mobile card density, F12 early source scope, F13 mobile condition tables, F14/F15 compare layout and F16 shared-check labeling are visibly improved. F16 still has A04 placement friction. F06 finder is optional and follows guide entries; category navigation is still present for a different purpose, not the old forced double choice. F09 adopts the previously allowed explicit-reset disclosure instead of adding unapproved persistence. R1 tray interception is not interaction-tested here, though source uses document-flow tray and suppresses it on compare. Technical B issues require independent measured verification and are not assumed resolved.

## Initial finish boundary (completed by final verdict pass above)

Required: fix A01 and recapture shared product cards at representative widths; inspect full identity, copy and actions with no overlap/cropping. Then a limited ship verdict for the reviewed visual system is reasonable if no new major defect appears. A02–A06 can be tracked without delaying the entire design. No deployment authorized. No real-device touch, iOS/Android browser, screen reader, live online CWV, analytics outcome, every-URL visual review or fault injection was performed.
