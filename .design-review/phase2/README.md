# Evidence and reproducibility

The protected baseline is `../protected-baseline.json` (production commit 86ed249).
Reports named `assessment-*`, `b-*`, `phase1-*`, and `interactions.json` describe the previous review, not the follow-up run. `*-followup` artifacts describe the 2026-12-14 verification. Intermediate component screenshots may show defects subsequently fixed; consult the screenshot indexes before comparing.

Build locally with `python release_build.py`, then `python regression_check.py`. These commands generate local `dist` files; they do not publish. The regression checks route and canonical sets, sitemap membership, metadata and structured data, article source content, affiliate attributes, tracking invariants, local files and cross-page fragments. Runtime tracking is separately exercised by the retained interaction scripts.

`http.server` returns 404 for unknown files but does not reproduce Cloudflare Pages routing, headers, cache or redirects. Local 404 markup/noindex checks do not prove production HTTP behavior.

Source scripts retain browser task/page identifiers as a record of the actual session. For a new run create a task and substitute its identifiers; do not assume old tasks still exist. Do not execute historical `rewrite_*.py` scripts against the current source.
