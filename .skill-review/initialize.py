"""Record the published migration baseline before changing generated templates."""
import csv,hashlib,json,re,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def write(path,value):
 p=R/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()=='01c26c715bab3e207d006b5e532d77752b800d7d'
pages=[]
for p in sorted((R/'dist').rglob('*.html')):
 text=p.read_text(encoding='utf8');canonical=re.findall(r'<link rel="canonical" href="([^"]+)"',text)
 pages.append({'file':p.relative_to(R/'dist').as_posix(),'canonical':canonical,'observed_h1':re.findall(r'<h1[^>]*>(.*?)</h1>',text),'observed_h2':re.findall(r'<h2[^>]*>(.*?)</h2>',text)})
write('data/page-contract.json',{'source_commit':'01c26c715bab3e207d006b5e532d77752b800d7d','basis':'Previously user-authorized published routes, not a new keyword approval','pages':pages})
products=json.loads((R/'data/products.json').read_text(encoding='utf8'))
write('data/media-manifest.json',[{'product_id':p['asin'],'path':p['image'],'sha256':hashlib.sha256((R/'dist'/p['image'].lstrip('/')).read_bytes()).hexdigest(),'source':'Existing catalog image already used by this site; original source URL not recorded','rights_status':'legacy_asset_rights_not_reverified','model_status':'legacy_mapping_not_newly_verified'} for p in products])
with (R/'reports/keyword-url-map.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['keyword','cluster','intent_question','page_type','url','source','volume','difficulty','status'])
 for p in pages:
  if not p['canonical']:continue
  url=p['canonical'][0];kind='product' if '/products/' in url and not url.endswith('/products/') else 'article' if '/blog/' in url else 'existing_page'
  w.writerow(['','','',kind,url,'Existing published URL inventory; not keyword research','','','needs_keyword_research'])
write('template-version.json',{'skill':'affiliate-site-builder','skill_version':'2.0.0','archive_sha256':'c34ea220e66cb02ead2f3ef610f43fa1c97d22d6ddf49863230913b2443a6330','implementation':'tendwell-python-adapter-1','framework_migration':False})
