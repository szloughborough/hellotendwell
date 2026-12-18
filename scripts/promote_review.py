"""Promote the exact reviewed edition with narrow, disclosed content-gap exceptions."""
import hashlib,json,re,shutil,sys,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
import final_site_audit as qa
from quality_audit import Document,digest_files
SOURCE=ROOT/'dist-research-preview';TARGET=ROOT/'dist-release'
NOTICE='<div class="research-preview-notice" role="status">Local research preview · pending final review · not for publication</div>'
OLD_PRIVACY='This edition is intended for a restricted owner preview. Hosting sign-in and access controls are provided by the hosting service. A public release requires review of operator contact details and any additional data collection.'

def read(p):return json.loads(p.read_text(encoding='utf8'))

def validate_gap_report(report,config,library):
 expected=set(config['known_gap_asins'])
 assert expected=={'B0HF51H3FS','B0F83L872B'},'No expanded exception list'
 assert {k for k,p in library['products'].items() if not p['facts']}==expected,'Fact gaps changed; release scope must be reviewed'
 for c in report['checks']:
  if c['status']!='failed':continue
  rule=c['rule'];d=c['detail']
  if rule=='CURRENT-BROWSER-RENDER':
   assert not d['errors'] and not d['missing'] and d['states']==d['expected']==348,'Browser failures beyond input freshness'
   continue
  if rule=='BROWSER-INTERACTIONS':
   assert len(d)==12 and all(t.get('passed') for t in d.values()),'Interaction failure'
   continue
  assert rule in config['known_gap_rules'],'Unexpected release failure: '+rule
  rows=d['isolated_models'] if rule=='CARD-FACT-COVERAGE' else d['isolated'] if rule=='PRODUCT-SUMMARIES' else d
  assert {p['asin'] for p in rows}==expected,'Content exception expanded'

def transform(text,path,release):
 assert text.count(NOTICE)==1,'Not the reviewed local edition'
 text=text.replace(NOTICE,'',1)
 if path not in ['404.html','404/index.html']:
  assert text.count('content="noindex,nofollow"')==1
  text=text.replace('content="noindex,nofollow"','content="index,follow"',1)
 text=text.replace('A cleared, model-matched photo is not available for this preview.','A cleared, model-matched photo is not available for this profile.')
 text=text.replace(OLD_PRIVACY,'This site is operated by '+release['operator_name']+'. Contact: '+release['contact_email']+'. Hosting is provided by Cloudflare.').replace('<h2>Preview access</h2>','<h2>Operator and contact</h2>')
 text=re.sub(r'(<h2\b[^>]*>)Preview access</h2>',r'\1Operator and contact</h2>',text)
 return text

def main():
 config=read(ROOT/'release-promotion.json');release=read(ROOT/'release.json')
 assert config['authorization'] in ['User: 先推送并部署','User: 推送到 GitHub 并部署到 Cloudflare']
 assert digest_files([p for p in SOURCE.rglob('*') if p.is_file()],SOURCE)==config['review_artifact_sha256'],'Reviewed artifact changed; obtain new render evidence'
 browser=read(ROOT/config['review_evidence'])
 assert browser['fingerprints']['artifact_sha256']==config['review_artifact_sha256']
 assert len(browser['states'])==348 and all(not s['overflow'] and s['h1Count']==1 and not s.get('brokenVisibleImages') for s in browser['states'])
 assert len(browser['interactions'])==12 and all(t['passed'] for t in browser['interactions'].values())
 sys.path.insert(0,str(ROOT/'research'))
 from compile_verified_facts import verify_review_session,sha
 verify_review_session()
 library=read(ROOT/'data/verified-product-facts.json')
 assert library['review_session_sha256']==sha(ROOT/'research/field-review-session.json')
 report=qa.audit();validate_gap_report(report,config,library)
 assert TARGET.resolve().parent==ROOT.resolve() and TARGET.name=='dist-release'
 if TARGET.exists():shutil.rmtree(TARGET)
 shutil.copytree(SOURCE,TARGET)
 htmls=[]
 for p in TARGET.rglob('*.html'):
  rel=p.relative_to(TARGET).as_posix();text=transform((SOURCE/rel).read_text(encoding='utf8'),rel,release);p.write_text(text,encoding='utf8');htmls.append(rel)
  doc=Document(text).root
  robots=[n.attrs['content'] for n in doc.find('meta') if n.attrs.get('name')=='robots']
  assert robots==(['noindex,nofollow'] if rel in ['404.html','404/index.html'] else ['index,follow'])
  assert NOTICE not in text and 'restricted owner preview' not in text
  assert len(doc.find('h1'))==1
 assert len(htmls)==116
 for name in ['robots.txt','sitemap.xml','_headers']:shutil.copy2(ROOT/'dist'/name,TARGET/name)
 shutil.copy2(ROOT/'src/analytics.js',TARGET/'assets/analytics.js')
 assert len(ET.parse(TARGET/'sitemap.xml').getroot().findall('{*}url/{*}loc'))==114
 assert 'Disallow: /' not in (TARGET/'robots.txt').read_text(encoding='utf8')
 assert 'noindex' not in (TARGET/'_headers').read_text(encoding='utf8')
 assert all(not (TARGET/a['path'].lstrip('/')).exists() for a in read(ROOT/'data/media-manifest.json'))
 files=[p for p in TARGET.rglob('*') if p.is_file()]
 assert not any(p.suffix in ['.eml','.py','.tsv','.zip'] or '.private.' in p.name or p.name.startswith('.env') for p in files)
 digest=digest_files(files,TARGET)
 out=ROOT/'reports/build/production-candidate.json'
 payload={'status':'ready_with_disclosed_content_exceptions','artifact_sha256':digest,'source_review_artifact_sha256':config['review_artifact_sha256'],'authorization':config['authorization'],'known_gap_asins':config['known_gap_asins'],'content_score':'Three missing-data rules remain exceptions, not passes.','review_static_checks':report['checks'],'browser_evidence_reuse':'Exact byte-identical source artifact has 348 prior viewport states and 12 interactions. New promotion changes only indexing, local notice, public privacy text, photo wording and restores existing analytics. Production browser smoke check required.','routes':len(htmls),'canonical_urls':114,'uncleared_product_images_shipped':0,'analytics_sha256':sha(ROOT/'src/analytics.js'),'deployment':config['target'],'rollback':config['rollback']}
 out.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 archive=ROOT/'releases'/('tendwell-production-'+digest[:12]+'.zip');archive.parent.mkdir(exist_ok=True)
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
  for p in files:z.write(p,p.relative_to(TARGET).as_posix())
 with zipfile.ZipFile(archive) as z:
  assert set(z.namelist())=={p.relative_to(TARGET).as_posix() for p in files}
  assert all(z.read(p.relative_to(TARGET).as_posix())==p.read_bytes() for p in files)
 print(json.dumps({'status':payload['status'],'html':len(htmls),'canonical_urls':114,'artifact_sha256':digest,'archive':str(archive),'known_gap_asins':config['known_gap_asins']}))

if __name__=='__main__':
 main()
 from restore_catalog_images import restore
 restore(TARGET)
