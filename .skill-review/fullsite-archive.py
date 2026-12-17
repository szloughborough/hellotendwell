"""Archive completed browser rounds against the current review artifact."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from final_site_audit import review_fingerprints
fp=review_fingerprints();states=[]
for width in [1440,768,390]:
 round=json.loads((ROOT/f'reports/build/final-render-{width}.json').read_text(encoding='utf8'))
 assert round['fingerprints']==fp,'Render round is stale'
 assert len(round['states'])==116
 states.extend(round['states'])
interactions=json.loads((ROOT/'reports/build/final-interactions.json').read_text(encoding='utf8'))
required={'faq_keyboard','menu','search','search_empty_reset','finder','compare_limit','compare_remove','legacy_anchor','toc','image_keyboard','narrow320','reduced_motion'}
assert set(interactions)==required and all(t['passed'] for t in interactions.values())
images={}
for folder in ['before','after']:
 for path in (ROOT/'screenshots'/folder).glob('final-*.png'):
  if folder=='after' and (path.name.startswith('final-first-') or path.name=='final-faq-390.png'):continue
  images[path.relative_to(ROOT).as_posix()]=hashlib.sha256(path.read_bytes()).hexdigest()
result={'date':'2026-12-18','fingerprints':fp,'states':states,'interactions':interactions,'screenshot_sha256':images,
 'scope':{'pages':116,'viewport_states':348,'viewports':[1440,768,390],'input_methods':['keyboard','mouse'],'additional_checks':['320px reflow','reduced motion'],'environment':'Desktop Chromium viewport emulation; local noindex artifact',
 'not_tested':['physical touch','screen reader','native browser zoom','real-user CWV','production deployment']}}
(ROOT/'reports/build/final-browser.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(ROOT/'reports/evidence/2026-12-18').mkdir(parents=True,exist_ok=True)
(ROOT/'reports/evidence/2026-12-18/final-browser.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Archived current browser evidence:',len(states),'states,',len(images),'images,',len(interactions),'interaction checks')
