import hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
from quality_audit import fingerprints,load,digest_files
raw=load(R/'reports/build/browser-raw.json');component=load(R/'reports/build/component-evidence.json')
passed=all(s['scroll']<=s['client'] and s['h1']==1 and s['robots']=='noindex,nofollow' and s['broken']==0 and not s['optionalAnalytics'] for s in raw['states']) and all(c['pass'] for c in raw['checks']) and component['keyboard_popup']
out={**fingerprints(),'passed':bool(passed),'scope':{'templates':4,'viewport_states':len(raw['states']),'viewports':[1440,768,390,320],'input_methods':['keyboard','mouse'],'not_tested':['physical touch','screen reader','native browser zoom','live field performance','production deployment']},'preview_artifact_sha256':digest_files([p for p in (R/'dist-preview').rglob('*') if p.is_file()],R/'dist-preview'),'preview_differences':['noindex HTML','empty sitemap','robots disallow','optional analytics disabled'],'screenshots':[s for s in raw['screenshots'] if s['success']],'manually_viewed':['card-1440.png','card-390.png','directory-1440.png','saros-390.png','image-focus-390.png']}
out['screenshot_sha256']={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in (R/'screenshots/affiliate-v2').glob('*.png')}
(R/'reports/build/browser-evidence.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps({'passed':passed,'scope':out['scope']}))
