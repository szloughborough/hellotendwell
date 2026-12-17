"""Create an explicit local-only noindex copy without changing the release candidate."""
import shutil,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];target=ROOT/'dist-preview'
assert target.resolve().parent==ROOT.resolve()
shutil.copytree(ROOT/'dist',target,dirs_exist_ok=True)
for p in target.rglob('*.html'):
 s=p.read_text(encoding='utf8').replace('content="index,follow"','content="noindex,nofollow"');p.write_text(s,encoding='utf8')
(target/'robots.txt').write_text('User-agent: *\nDisallow: /\n',encoding='utf8')
(target/'sitemap.xml').write_text('<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"/>',encoding='utf8')
(target/'assets/analytics.js').write_text('/* Local review: optional analytics disabled. */\nwindow.tendwellAnalyticsPreferences=()=>{};\n',encoding='utf8')
print('Local review copy: dist-preview; noindex, empty sitemap, analytics disabled. Serve only on 127.0.0.1.')
