"""Build an opt-in, noindex research preview; never changes dist or release flags."""
import csv
import hashlib
import json
import re
import shutil
import sys
from functools import partial
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import build
from reviewed_presentation import present_product,fact_list
from editorial_render import render_articles,append_directory_faq,apply_heading_contract
from media_policy import image,sanitize_head,finish_review_media,blocked_paths

TARGET=ROOT/'dist-research-preview'
assert TARGET.resolve().parent==ROOT.resolve() and TARGET.name=='dist-research-preview'
library=json.loads((ROOT/'data/verified-product-facts.json').read_text(encoding='utf8'))
session_path=ROOT/'research/field-review-session.json'
assert hashlib.sha256(session_path.read_bytes()).hexdigest()==library['review_session_sha256'], 'Review session changed; do not reuse a stale fact library'
for name,expected in json.loads(session_path.read_text(encoding='utf8'))['reviewed_inputs'].items():
 assert hashlib.sha256((ROOT/'research'/name).read_bytes()).hexdigest()==expected, 'Reviewed input changed: '+name
with (ROOT/'research/product-summaries.tsv').open(encoding='utf8',newline='') as f:rows=list(csv.DictReader(f,delimiter='\t'))
summaries={r['asin']:r['summary'] for r in rows}
assert len(summaries)==len(rows)==48
assert all(45<=len(summary.split())<=65 for summary in summaries.values())
assert set(summaries)=={asin for asin,p in library['products'].items() if p['facts']}
shutil.copytree(ROOT/'dist',TARGET,dirs_exist_ok=True)
build.DIST=TARGET
build.P=[present_product(p,library['products'][p['asin']]) for p in build.P]
build.BY={p['asin']:p for p in build.P}
build.image=image
build.fact_list=partial(fact_list,limit=3)
build.render_fact_list=fact_list
build.hero_summary=lambda p,fallback:summaries.get(p['asin'],fallback)
rewrites={a['page_id']:a for a in json.loads((ROOT/'data/editorial-articles.json').read_text(encoding='utf8'))['articles']}
# Visible guide cards follow the rewritten task; the original metadata is restored below.
build.A=[{**a,'title':rewrites[a['page_id']]['h1'],'dek':rewrites[a['page_id']]['quick_answer']} for a in build.A]
build.GUIDE_BY_ID={a['page_id']:a for a in build.A}
build.articles=lambda:render_articles(build)
build.main()
append_directory_faq(TARGET)
apply_heading_contract(TARGET)
editorial_by_url={a['url']:a for a in json.loads((ROOT/'data/editorial-articles.json').read_text(encoding='utf8'))['articles']}
# Retain protected metadata/schema as historical contract, with indexing explicitly disabled.
for path in TARGET.rglob('*.html'):
 original=(ROOT/'dist'/path.relative_to(TARGET)).read_text(encoding='utf8')
 head=re.search(r'<head>.*?</head>',original,re.S).group().replace('content="index,follow"','content="noindex,nofollow"')
 route='/' + path.relative_to(TARGET).as_posix().removesuffix('index.html')
 if route in editorial_by_url:
  article=editorial_by_url[route]
  def synchronize_article(match):
   value=json.loads(match[1])
   def visit(node):
    if isinstance(node,dict):
     if node.get('@type')=='Article':
      node['headline']=article['h1'];node['citation']=[s['url'] for s in article['sources']]
     for child in node.values():visit(child)
    elif isinstance(node,list):
     for child in node:visit(child)
   visit(value)
   return '<script type="application/ld+json">'+json.dumps(value,ensure_ascii=False,separators=(',',':'))+'</script>'
  head=re.sub(r'<script type="application/ld\+json">(.*?)</script>',synchronize_article,head,flags=re.S)
 head=sanitize_head(head)
 text=re.sub(r'<head>.*?</head>',lambda _:head,path.read_text(encoding='utf8'),count=1,flags=re.S)
 text=text.replace('<body>','<body><div class="research-preview-notice" role="status">Local research preview · pending final review · not for publication</div>',1)
 # Only Article headline/citation follow the authorized full rewrite. No product facts are injected into schema.
 path.write_text(text,encoding='utf8')
finish_review_media(TARGET)
catalog_path=TARGET/'assets/products.json'
catalog=json.loads(catalog_path.read_text(encoding='utf8'))
for product in catalog:
 if product.get('image') in blocked_paths():product['image']=''
catalog_path.write_text(json.dumps(catalog,ensure_ascii=False),encoding='utf8')
(TARGET/'robots.txt').write_text('User-agent: *\nDisallow: /\n',encoding='utf8')
(TARGET/'sitemap.xml').write_text('<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"/>',encoding='utf8')
(TARGET/'_headers').write_text('/*\n  X-Robots-Tag: noindex, nofollow\n  X-Content-Type-Options: nosniff\n',encoding='utf8')
(TARGET/'assets/analytics.js').write_text('/* Research preview: optional analytics disabled. */\nwindow.tendwellAnalyticsPreferences=()=>{};\n',encoding='utf8')
for css in [TARGET/'assets/style.css']:
 with css.open('a',encoding='utf8') as f:f.write('\n.research-preview-notice{padding:12px 20px;background:#17384a;color:#fff;font:600 14px/1.5 sans-serif;text-align:center}\n')
inputs=['data/verified-product-facts.json','research/product-summaries.tsv','research/delegation.json','reviewed_presentation.py','scripts/research_preview.py']
manifest={'purpose':'local research adaptation only','production_approval':False,'fields':sum(len(p['facts']) for p in library['products'].values()),'models_with_accepted_fields':sum(bool(p['facts']) for p in library['products'].values()),'local_schema_content_updates':['Article.headline','Article.citation'],
 'source_inputs':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in inputs}}
out=ROOT/'reports/build/research-preview-manifest.json'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf8')
print('Research preview only:',TARGET,'; 48 sourced summaries; 2 model identities isolated; uncleared photos withheld; dist unchanged')
