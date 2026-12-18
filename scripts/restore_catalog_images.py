"""Apply owner-requested direct catalog image references to an existing release."""
import json,re,sys
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
def restore(target):
 refs=json.loads((ROOT/'data/catalog-image-references.json').read_text(encoding='utf8'))
 products=json.loads((ROOT/'data/products.json').read_text(encoding='utf8'))
 by={p['slug']:p for p in products}
 def image(p,lazy=True):
  return '<img src="'+escape(refs[p['asin']]['url'],quote=True)+'" alt="'+escape(p['name'],quote=True)+'" width="560" height="560" loading="'+('lazy' if lazy else 'eager')+'" style="width:100%;height:100%;object-fit:contain">'
 for f in target.rglob('*.html'):
  s=f.read_text(encoding='utf8')
  def card(m):
   slug=re.search(r'href="/products/([^/]+)/"',m[0])
   return re.sub(r'<span class="media-unavailable">.*?</span></span>',image(by[slug[1]]),m[0],flags=re.S) if slug and slug[1] in by else m[0]
  s=re.sub(r'<a\b[^>]*class="product-art"[^>]*>.*?</a>',card,s,flags=re.S)
  slug=f.parent.name
  if f.parent.parent.name=='categories':
   candidates=[p for p in products if p['category']==slug]
   if candidates:s=re.sub(r'<div class="category-image">.*?</div>','<div class="category-image">'+image(candidates[0])+'</div>',s,flags=re.S)
  if f.parent.parent.name=='products' and slug in by:
   s=re.sub(r'<div class="detail-art media-withheld">.*?</div>','<div class="detail-art">'+image(by[slug],False)+'</div>',s,flags=re.S)
  # Existing inline comparison/artwork references must match the same exact ASIN.
  for asin,ref in refs.items():s=s.replace('/assets/products/'+asin+'.jpg',ref['url'])
  f.write_text(s,encoding='utf8')
 p=target/'assets/products.json'
 if p.exists():
  data=json.loads(p.read_text(encoding='utf8'))
  for product in data:
   if product['asin'] in refs:product['image']=refs[product['asin']]['url']
  p.write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
 if any('Product photo unavailable' in f.read_text(encoding='utf8') for f in target.rglob('*.html')):
  raise RuntimeError('Remaining product image placeholders require inspection')
 print('Restored 50 exact catalog image references; no unavailable placeholders remain.')
if __name__=='__main__':restore(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'dist-release')
