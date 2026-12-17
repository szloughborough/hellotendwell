# Adoption evidence and scripts

The local ZIP was installed as a host skill, not copied into the production project. Its version and SHA256 are recorded in template-version.json. The installed package's 116 files are separate from this site's source.

`initialize.py` captured the previously published 01c26c7 URL inventory before editing. It deliberately refuses other commits: do not rerun it to redefine the baseline. `update_product_hero.py` and `finalize_sources.py` are one-time migration records, not build steps. `.mjs` files record actual browser rounds; they require a new browser space when rerun after the original task closes.

Current supported commands live in package.json and scripts/. Only the protected data, existing source statements and literal excerpts were used; no current external research, new rights clearance or skill-stage human approvals are claimed. Browser evidence applies to the noindex, analytics-disabled preview copy with differences recorded in reports/build/browser-evidence.json.

Read reports/website-update-report.md before continuing. The current full quality gate is blocked by documented content/research gaps; it is not a defect in the export guard to reject the candidate.
