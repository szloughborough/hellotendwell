"""Read-only production check against the built candidate; never follows affiliate links."""
import argparse, concurrent.futures, hashlib, json, urllib.request
from html.parser import HTMLParser
from pathlib import Path

root=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.meta=[];self.canonical=[];self.affiliate=[];self.title='';self.schemas=[];self.mode=None;self.buffer='';self.h1=0;self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='meta':self.meta.append(a)
  if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href'))
  if tag=='a' and 'sponsored' in a.get('rel','').split():self.affiliate.append(a)
  if tag=='h1':self.h1+=1
  if tag=='title' or tag=='script' and a.get('type')=='application/ld+json':self.mode=tag;self.buffer=''
 def handle_data(self,data):
  if self.mode:self.buffer+=data
 def handle_endtag(self,tag):
  if tag==self.mode:
   if tag=='title':self.title=self.buffer
   else:self.schemas.append(json.loads(self.buffer))
   self.mode=None
 def signature(self):
  return {'meta':sorted(json.dumps(x,sort_keys=True) for x in self.meta),'canonical':self.canonical,'affiliate':sorted(json.dumps(x,sort_keys=True) for x in self.affiliate),'title':self.title,'schemas':self.schemas,'h1':self.h1}

parser=argparse.ArgumentParser();parser.add_argument('--base',default='https://hellotendwell.com');parser.add_argument('--commit',required=True);args=parser.parse_args()
files=[p for p in (root/'dist-release').rglob('*') if p.is_file() and not p.name.startswith('_') and p.relative_to(root/'dist-release').as_posix() not in ['404.html','404/index.html']]
def check(p):
 rel=p.relative_to(root/'dist-release').as_posix();path='/' if rel=='index.html' else '/'+rel.removesuffix('index.html') if rel.endswith('index.html') else '/'+rel
 try:
  req=urllib.request.Request(args.base+path+'?release='+args.commit,headers={'User-Agent':'Tendwell-owner-release-check/1.0','Cache-Control':'no-cache'})
  with urllib.request.urlopen(req,timeout=20) as r:body=r.read();status=r.status
  local=p.read_bytes();errors=[]
  if rel.endswith('.html'):
   a=Page(local.decode('utf8')).signature();b=Page(body.decode('utf8')).signature();errors=[k+' mismatch' for k in a if a[k]!=b[k]]
  elif body!=local:errors.append('asset bytes mismatch')
  return {'file':rel,'status':status,'errors':errors}
 except Exception as e:return {'file':rel,'errors':[str(e)]}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:results=list(pool.map(check,files))
out={'base':args.base,'commit':args.commit,'checked_files':len(results),'html_files':sum(x['file'].endswith('.html') for x in results),'failures':[r for r in results if r['errors']],'results':results}
dest=root/'.deployment-check'/('release-'+args.commit[:8]+'.json');dest.write_text(json.dumps(out,indent=2),encoding='utf8')
print(json.dumps({k:v for k,v in out.items() if k!='results'},indent=2));raise SystemExit(bool(out['failures']))

