"""Compare a redesign release against the recorded production contract."""
import hashlib, html, json, re
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from collections import Counter
import posixpath
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent
BASE=json.loads((ROOT/'.design-review/protected-baseline.json').read_text(encoding='utf8'))
D=ROOT/'dist';errors=[]

class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.ids=set();self.refs=[];self.resources=[];self.sponsored=[];self.h1=0;self.meta={};self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id'):self.ids.add(a['id'])
  if tag=='h1':self.h1+=1
  if tag=='meta':self.meta[a.get('name')]=a.get('content')
  if tag=='a' and a.get('href'):self.refs.append(a['href'])
  for attr in (['src'] if tag in ['img','script','source','iframe'] else ['href'] if tag=='link' else []):
   if a.get(attr):self.resources.append(a[attr])
  if tag=='a' and 'sponsored' in a.get('rel','').split():self.sponsored.append(a)

pages={p.relative_to(D).as_posix():p.read_text(encoding='utf8') for p in D.rglob('*.html')}
expected={p['file'] for p in BASE['pages']}
parsed={name:Page(s) for name,s in pages.items()}
domain=urlsplit(json.loads((ROOT/'release.json').read_text(encoding='utf8'))['domain']).netloc
checked_refs=0
for name,page in parsed.items():
 for ref in page.refs+page.resources:
  u=urlsplit(ref)
  if u.scheme not in ['', 'http','https'] or (u.netloc and u.netloc!=domain):continue
  path=unquote(u.path)
  target=posixpath.normpath(path.lstrip('/') if path.startswith('/') else posixpath.join(posixpath.dirname(name),path)) if path else name
  if path.endswith('/') or target=='.':target=posixpath.join(target,'index.html')
  if target not in pages and (D/target/'index.html').is_file():target=posixpath.join(target,'index.html')
  checked_refs+=1
  if not (D/target).is_file():errors.append(name+': missing local resource '+ref)
  elif u.fragment and target in parsed and unquote(u.fragment) not in parsed[target].ids:errors.append(name+': missing cross-page anchor '+ref)
if set(pages)!=expected:errors.append('HTML route set changed')
for item in BASE['pages']:
 name=item['file'];s=pages.get(name,'');page=Page(s)
 for field,pattern in [('title',r'<title>(.*?)</title>'),('canonical',r'<link rel="canonical" href="([^"]+)"'),('meta_description',r'<meta name="description" content="([^"]*)"')]:
  if re.findall(pattern,s)!=item[field]:errors.append(name+': '+field+' changed')
 actual=[json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s)]
 if actual!=[json.loads(x) for x in item['jsonld']]:errors.append(name+': JSON-LD changed')
 original=Page(''.join(item['sponsored_links'])).sponsored
 signature=lambda attrs:sorted(json.dumps(a,sort_keys=True) for a in attrs)
 if signature(page.sponsored)!=signature(original):errors.append(name+': affiliate attributes/count/placements changed')
 if page.h1!=1:errors.append(name+': H1 count')
 for ref in page.refs:
  if ref.startswith('#') and ref[1:] not in page.ids:errors.append(name+': missing '+ref)
 if name not in ['404.html','404/index.html'] and page.meta.get('robots')!='index,follow':errors.append(name+': index policy')
 if name in ['404.html','404/index.html'] and 'noindex' not in page.meta.get('robots',''):errors.append(name+': 404 must remain noindex')
canonical=[html.unescape(x) for s in pages.values() for x in re.findall(r'<link rel="canonical" href="([^"]+)"',s)]
if any(n!=1 for n in Counter(canonical).values()):errors.append('Duplicate canonical URLs')
sitemap=[e.text for e in ET.parse(D/'sitemap.xml').getroot().iter() if e.tag.endswith('}loc')]
if set(sitemap)!=set(canonical) or len(sitemap)!=len(canonical):errors.append('Sitemap/canonical mismatch')
for path,digest in BASE['files'].items():
 if path=='src/analytics.js':continue # Presentation changed; behavioral contract checked below.
 if hashlib.sha256((ROOT/path).read_bytes()).hexdigest()!=digest:errors.append(path+': protected data changed')
articles=json.loads((ROOT/'data/articles.json').read_text(encoding='utf8'))
for a in articles:
 name=a['url'].strip('/')+'/index.html';s=html.unescape(pages[name])
 for i,sec in enumerate(a['sections']):
  if f'id="section-{i}"' not in s:errors.append(name+': section anchor missing')
  for value in [sec['heading']]+sec.get('paragraphs',[])+sec.get('bullets',[]):
   if value not in s:errors.append(name+': source content missing')
 for source in a.get('sources',[]):
  if source['url'] not in s:errors.append(name+': source link missing')
tracking=(ROOT/'src/analytics.js').read_text(encoding='utf8')
for invariant in ['G-952F72ZS1J','z4kitwgybe',"'affiliate_click'",'link.dataset.productId','link.dataset.placement',"read()!=='yes'","if(read()==='yes')start();else if(read()!=='no')preferences();"]:
 if invariant not in tracking:errors.append('Tracking contract missing: '+invariant)
out={'baseline':BASE['commit'],'html_routes':len(pages),'canonical_urls':len(canonical),'sitemap_urls':len(sitemap),'local_references_checked':checked_refs,'articles':len(articles),'protected_data_files':sum(p!='src/analytics.js' for p in BASE['files']),'affiliate_pages':sum(bool(i['sponsored_links']) for i in BASE['pages']),'errors':errors}
print(json.dumps(out,indent=2));raise SystemExit(bool(errors))
