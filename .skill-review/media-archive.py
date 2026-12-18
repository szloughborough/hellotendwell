"""Bind only fresh model/media browser observations to the reviewed artifact."""
import hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
from final_site_audit import review_fingerprints
E=R/'reports/evidence/2026-12-18/model-media-pass';fp=review_fingerprints();states=[]
for width in [1440,768,390]:
 d=json.loads((E/f'render-{width}.json').read_text(encoding='utf8'));assert d['fingerprints']==fp,'Stale viewport observations';assert len(d['states'])==116;states+=d['states']
assert all(not any(s.get(k) for k in ['overflow','productPhotos','emptyImageSources','brokenVisibleImages']) and s['h1Count']==1 for s in states)
tests=json.loads((E/'interactions.json').read_text(encoding='utf8'))
required={'faq_keyboard','menu','search','search_empty_reset','finder','compare_limit','compare_remove','legacy_anchor','toc','media_fallback','narrow320','reduced_motion'}
assert set(tests)==required and all(t['passed'] for t in tests.values())
images={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in (R/'screenshots/after').glob('model-media-*.png')}
assert len(images)==46,len(images)
d={'date':'2026-12-18','fingerprints':fp,'states':states,'interactions':tests,'screenshot_sha256':images,'scope':{'pages':116,'viewport_states':348,'viewports':[1440,768,390],'input_methods':['keyboard','mouse'],'not_tested':['physical touch','screen reader','native zoom','real-user CWV','production deployment'],'media':'No uncleared product photo is rendered or shipped in the review artifact; originals retained.'}}
for path in [E/'browser.json',R/'reports/build/final-browser.json']:path.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Archived 348 fresh states,',len(tests),'interactions,',len(images),'screenshots.')
