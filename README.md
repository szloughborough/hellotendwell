# Tendwell

US household-upkeep research site. Python standard library, no paid APIs required to build.

## Build
`python release_build.py` creates `dist/`. Default is a noindex release candidate.

## Public release gate
Do not set `public_release_approved` until content/keyword review, exact affiliate checks, operator/contact details, domain ownership and browser QA are complete. Fill real operator and contact details in `release.json`. This flag is an operational sign-off, not an automated factual validation.

## Cloudflare Pages
The existing `hellotendwell` Pages project uses Direct Upload, with `main` as its production branch and `hellotendwell.com` as the custom domain. Pushing GitHub does not automatically deploy this project. Build with `python release_build.py`, validate with `python regression_check.py`, then use the pinned local Wrangler: `npx wrangler pages deploy dist --project-name hellotendwell --branch main --commit-hash <full-commit-sha>`. Upload only `dist`, not the repository or review evidence. Confirm the deployment through the Cloudflare API and run `.deployment-check/verify_release.py --commit <full-commit-sha>` against the custom domain.

Before the Evidence Atlas release, the production deployment was `83cf623a-f8b9-4d37-8ea3-22dd1805478a` (source `86ed249`). Keep the `rollback/production-86ed249` branch. Rollback through Pages restores the static deployment, not unrelated account settings. Deployment credentials and `.wrangler` state must remain outside version control.

Build output is `dist`. Do not enable public release before the gate above passes. Manage custom domains through the account-provided DNS records; do not invent DNS targets.

Preview branches must leave public_release_approved false. No secrets, raw research, API credentials or Sites hosting identity belong in this repository. Product images are catalog assets already used by the site; their continued usage permissions remain those of their source programs.
