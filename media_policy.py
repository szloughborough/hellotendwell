"""Fail-closed media policy for the isolated review build; originals stay archived."""
import json,re
from html import escape
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def allowed(asset):
 return (asset.get('review_status')=='approved' and bool(asset.get('source_url'))
  and bool(asset.get('license_basis')) and bool(asset.get('permission_evidence'))
  and asset.get('model_status')=='verified' and asset.get('quality_status')=='approved')

def blocked_paths():
 return {a['path'] for a in json.loads((ROOT/'data/media-manifest.json').read_text(encoding='utf8')) if not allowed(a)}

def blocked_url(value):
 return isinstance(value,str) and any(value==p or value.endswith('hellotendwell.com'+p) for p in blocked_paths())

def sanitize_schema(node):
 if isinstance(node,dict):return {k:sanitize_schema(v) for k,v in node.items() if not (k=='image' and (blocked_url(v) or isinstance(v,list) and any(blocked_url(x) for x in v)))}
 if isinstance(node,list):return [sanitize_schema(v) for v in node]
 return node

def sanitize_head(head):
 def meta(m):
  return '' if re.search(r'(?:property="og:image"|name="twitter:image")',m[0]) and any(p in m[0] for p in blocked_paths()) else m[0]
 head=re.sub(r'<meta\b[^>]*>',meta,head)
 def schema(m):return '<script type="application/ld+json">'+json.dumps(sanitize_schema(json.loads(m[1])),ensure_ascii=False,separators=(',',':'))+'</script>'
 return re.sub(r'<script type="application/ld\+json">(.*?)</script>',schema,head,flags=re.S)

def image(product,cls='',lazy=True):
 refs=json.loads((ROOT/'data/catalog-image-references.json').read_text(encoding='utf8')) if (ROOT/'data/catalog-image-references.json').exists() else {}
 if product.get('asin') in refs:
  return f'<img class="{escape(cls)}" src="{escape(refs[product["asin"]]["url"])}" alt="{escape(product["name"])}" width="560" height="560" loading="{"lazy" if lazy else "eager"}">'
 if product.get('image') and not blocked_url(product['image']):
  return f'<img class="{escape(cls)}" src="{escape(product["image"])}" alt="{escape(product["name"])}" width="560" height="560" loading="{"lazy" if lazy else "eager"}">'
 return '<span class="media-unavailable">Product photo unavailable<span>Model details remain available below.</span></span>'

def finish_review_media(target):
 for path in target.rglob('*.html'):
  text=path.read_text(encoding='utf8')
  text=re.sub(r'<div class="detail-art">.*?</div>',lambda m:'<div class="detail-art media-withheld"><p class="media-unavailable">Product photo unavailable<span>A cleared, model-matched photo is not available for this preview. Read the verified details and source notes.</span></p></div>' if any(p in m[0] for p in blocked_paths()) else m[0],text,flags=re.S)
  path.write_text(text,encoding='utf8')
 # Exclude blocked binaries from the review artifact, preserving every original in public/products.
 for relative in blocked_paths():
  path=target/relative.lstrip('/')
  assert path.resolve().is_relative_to(target.resolve())
  if path.is_file():path.unlink()
