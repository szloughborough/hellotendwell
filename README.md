# Tendwell

US household-upkeep research site. Python standard library, no paid APIs required to build.

## Build
Current authorized release (2026-12-18): run `npm run verify`, then upload only `dist-release/` with `npx wrangler pages deploy dist-release --project-name hellotendwell --branch main --commit-hash <full-commit-sha>`. See [release record](reports/PRODUCTION-RELEASE-2026-12-18.md) and `release-promotion.json` for the two disclosed model-data exceptions. All unlicensed product photos remain withheld. The older instructions below describe the previous release and review paths; `dist/` is not this release's upload artifact.

`python release_build.py` creates `dist/` according to the existing `release.json` sign-off. For local review, run `npm run preview:build` after building, then `npm run preview:start`: `dist-preview/` has noindex HTML, an empty sitemap and disabled optional analytics.

The current Affiliate Site Builder adoption is local work on `codex/affiliate-v2-adoption`, not a new release approval. See `reports/editorial-implementation-review.md` for the latest article changes and remaining gates. Run `python scripts/editorial_test.py` after building to check the new reading routes. Research candidates and article outlines in `research/` are review material, not automatic content inputs; `editorial_briefs.py` uses existing article advice only.

For the separately delegated fact review, see `reports/delegated-fact-review.md`. After the normal build, run `python scripts/research_preview.py` then `python scripts/research_preview_test.py`. Serve `dist-research-preview/` on `127.0.0.1` only. This opt-in noindex output uses reviewed model fields and 45 authored summaries; five unresolved identities stay isolated. It must not be uploaded as production. New source/decision/summary input invalidates the bound review session and requires semantic re-review.

## Public release gate

The full editorial iteration adds 50 rewritten articles, six directory FAQs and an implemented heading contract to the local research output. Use `npm run review:build`, `npm run review:test`, `npm run review:qa`, and `npm run review:start`. The QA command intentionally returns a nonzero status while release blockers remain. Only local Article `headline` and `citation` follow the new text; canonical, SEO title/description, schema entities and affiliate attributes remain protected. See `reports/FINAL-SITE-QA.md` for the current whole-site evidence and limitations. Original article/product data files remain untouched.

Do not set `public_release_approved` until content/keyword review, exact affiliate checks, operator/contact details, domain ownership and browser QA are complete. Fill real operator and contact details in `release.json`. This flag is an operational sign-off, not an automated factual validation.

## Cloudflare Pages
The existing `hellotendwell` Pages project uses Direct Upload, with `main` as its production branch and `hellotendwell.com` as the custom domain. Pushing GitHub does not automatically deploy this project. Build with `python release_build.py`, validate with `python regression_check.py`, then use the pinned local Wrangler: `npx wrangler pages deploy dist --project-name hellotendwell --branch main --commit-hash <full-commit-sha>`. Upload only `dist`, not the repository or review evidence. Confirm the deployment through the Cloudflare API and run `.deployment-check/verify_release.py --commit <full-commit-sha>` against the custom domain.

Before the Evidence Atlas release, the production deployment was `83cf623a-f8b9-4d37-8ea3-22dd1805478a` (source `86ed249`). Keep the `rollback/production-86ed249` branch. Rollback through Pages restores the static deployment, not unrelated account settings. Deployment credentials and `.wrangler` state must remain outside version control.

Build output is `dist`. Do not enable public release before the gate above passes. Manage custom domains through the account-provided DNS records; do not invent DNS targets.

Never upload `dist-preview/` as production. The established release flag is preserved for regression comparison; it is not approval of the new Affiliate Site Builder adoption. New final QA is required. No secrets, API credentials or Sites hosting identity belong in this repository. Product images are catalog assets already used by the site; their continued usage permissions remain those of their source programs.

## Affiliate Site Builder v2 adaptation

This existing Python/Cloudflare site selectively adopts the installed `affiliate-site-builder` 2.0.0 principles. `quality.config.json` records the established multi-category, URL, interaction, tracking and A-direction exceptions. It is not an Astro template migration. `template-version.json` records the source ZIP hash. The installed skill is not a runtime dependency.

Run `npm run quality:audit` for the current hash-bound report and `npm run quality:test` for negative guards. `npm run verify` combines build, the previous production-contract regression and the new audit; it intentionally fails while research/content requirements are unmet. `npm run workflow -- status` reports actual approval state. No prior decision is fabricated as a new skill-stage approval. `npm run package` refuses stale reports, unmet checks or missing current approvals, and verifies static ZIP membership and extracted bytes when export is allowed.

Read [reports/website-update-report.md](reports/website-update-report.md) for implemented changes and remaining research. The URL CSV is an inventory with blank unverified keyword metrics, not an approved keyword plan. Manufacturer facts are preserved or rendered as literal excerpts with their full source quote; unknown specifications stay unknown. The public data and affiliate targets remain protected.
