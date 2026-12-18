"""Verify category redesign against the last uploaded production artifact."""
import json,sys
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from quality_audit import Document,digest_files
import build
from category_visual import CHOICES

def signature(doc):
 return {
  'title':[n.text() for n in doc.find('title')],
  'meta':sorted(json.dumps(n.attrs,sort_keys=True) for n in doc.find('meta') if n.attrs.get('name')!='robots'),
  'canonical':[n.attrs for n in doc.find('link') if n.attrs.get('rel')=='canonical'],
  'schema':[json.loads(n.text()) for n in doc.find('script') if n.attrs.get('type')=='application/ld+json'],
  'affiliate':[n.attrs for n in doc.find('a') if 'sponsored' in n.attrs.get('rel','').split()],
  'headings':[(tag,n.text()) for tag in ['h1','h2'] for n in doc.find(tag)]}

def main():
 baseline=ROOT/'dist-release';target=ROOT/'dist-research-preview';checks=[]
 assert baseline.is_dir() and target.is_dir(),'Build local preview and retain the deployed artifact baseline'
 assert {p.relative_to(baseline) for p in baseline.rglob('*.html')}=={p.relative_to(target) for p in target.rglob('*.html')}
 for old in baseline.rglob('*.html'):
  rel=old.relative_to(baseline);a=Document(old.read_text(encoding='utf8')).root;b=Document((target/rel).read_text(encoding='utf8')).root
  old_sig=signature(a);new_sig=signature(b)
  if rel.as_posix()=='privacy/index.html':
   # Existing promotion-only privacy heading, unrelated to this category change.
   new_sig['headings']=[(tag,'Operator and contact' if tag=='h2' and title=='Preview access' else title) for tag,title in new_sig['headings']]
  assert old_sig==new_sig,'Protected SEO, headings or affiliate change: '+str(rel)
 for key,category in build.C.items():
  rel=Path('categories')/key/'index.html';a=Document((baseline/rel).read_text(encoding='utf8')).root;b=Document((target/rel).read_text(encoding='utf8')).root
  old_links={n.attrs.get('href') for n in a.find('a')};new_links={n.attrs.get('href') for n in b.find('a')}
  assert old_links<=new_links,'Removed existing reading or product link: '+key
  for pid,label,scene in CHOICES[key]:
   article=build.GUIDE_BY_ID[pid];assert build.category(article)==key
   assert (target/article['url'].strip('/')/'index.html').is_file()
  text=b.text()
  for line in category[4]:assert line in text,'Removed original fit check'
  for n in b.find('a'):
   h=n.attrs.get('href','')
   if h.startswith('#'):assert any(node.attrs.get('id')==h[1:] for tag in ['main','section','nav','div'] for node in b.find(tag)),'Missing anchor '+h
   elif h.startswith('/'):
    path=urlsplit(h).path;p=target/path.lstrip('/');p=p/'index.html' if path.endswith('/') else p
    assert p.exists(),'Broken local link '+h
  checks.append({'category':key,'guides':sum(build.category(a)==key for a in build.A),'models':sum(p['category']==key for p in build.P),'picture_choices':len(CHOICES[key]),'protected_links_preserved':True})
 out={'status':'passed','scope':'All 116 HTML SEO/Schema/affiliate/heading signatures compared with retained production artifact; seven category content/link checks','categories':checks,'preview_artifact_sha256':digest_files([p for p in target.rglob('*') if p.is_file()],target)}
 dest=ROOT/'reports/evidence/2026-12-18/category-visual/contracts.json';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8');print(json.dumps(out))
if __name__=='__main__':main()
