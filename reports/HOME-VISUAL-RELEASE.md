# Visual homepage release — 2026-12-18

Authorization: user explicitly requested “推送到 GitHub 并部署到 Cloudflare” after reviewing the local image-led homepage changes.

Scope: compact lifestyle hero, seven whole-card household-scene links, one all-guides link, and a separate editorial recommendation strip. Existing URLs, SEO metadata, heading contracts, affiliate parameters, analytics and all 50 products remain protected. Generated images are identified as fictional household scenes, not branded product photographs. Two unresolved models and all unlicensed product-photo exclusions remain unchanged.

Fresh evidence: 116 pages × 1440/768/390 viewport widths = 348 browser states, no overflow, one H1 and no broken visible images. Twelve newly executed interactions passed: seven scene destinations, hero anchor, mobile menu, directory search, directory FAQ and comparison persistence. Screenshots: screenshots/after/home-visual-release/. Evidence: reports/evidence/2026-12-18/home-visual-release/.

`npm run verify` passed: original protected-data/SEO/affiliate/link regression plus 25 tests. Static review has 18 passing checks and the same three explicitly disclosed missing-data exceptions for Aiper B0HF51H3FS and GarveeLife B0F83L872B; no new content exception. Physical device, full screen-reader and field CWV remain untested. The artifact hash was rebound only after the new actual browser run; prior browser records remain archived separately.

Production upload directory: dist-release/. SHA256: 6c1aef4a80bd9454c90c0ee289edca53f8cdd0cb24e20591f997f4a738718cd3. The matching ZIP was read back and byte-verified by the promotion script. Previous deployment ad3ac25a-f5ad-4a6f-9b73-19cd11c3c1b8 remains the rollback target. No Cloudflare security or DNS change is part of this release.

## Stylesheet cache correction

The first production upload (a4099ac6-40ec-4aa0-9fc1-9b885b509d61, source 676bf50) returned correct files over HTTP, but an existing browser retained the previous stylesheet for the same asset URL. Visual inspection caught unstyled scene links, so this was not accepted as the final result. The shared stylesheet URL now includes a SHA256 content version query; changing CSS invalidates browser caching without changing page URLs or SEO metadata. After this fix, all 348 viewport states and 12 interactions were executed again, not carried forward from the earlier run.

Final upload artifact SHA256: 2154bbdfd5dbb78fb8d3db65341bbfee31e2435fa50e1cd9ba34c05b2b862b11. The earlier artifact hash above describes the first attempt, not the final upload. Final deployment result and live checks will be appended after completion.

## Completed production release

- GitHub main and codex/affiliate-v2-adoption contain deployed code acfc1a61ef29495cae81f0ad0c716a7a5013efc2.
- Cloudflare production deployment: 320abbb1-caeb-44e7-9662-cae82f925f23, main, source acfc1a6. Deployment completed successfully; immutable URL https://320abbb1.hellotendwell.pages.dev . Public domain https://hellotendwell.com .
- Live HTTP verification passed for all 181 tested files: 114 normal HTML pages plus static assets and generated images. Metadata, canonical, Schema, affiliate links and asset bytes match the final package. Evidence: live-check.json in the evidence directory.
- Final live browser check at 1440/768/390: grid layout active, scene image URL present, hero natural width 1536, eight whole-card links, index,follow and no horizontal overflow. Clicked pool scene and confirmed https://hellotendwell.com/categories/pools/ . Stylesheet URL now /assets/style.css?v=e7779c674290. Actual photo grid visually confirmed and screenshot saved at screenshots/after/home-visual-release/live-final.jpg.
- No DNS/security settings changed. Previous stable production deployment ad3ac25a-f5ad-4a6f-9b73-19cd11c3c1b8 retained for rollback. Two model-data exceptions and withheld product images remain unchanged.
