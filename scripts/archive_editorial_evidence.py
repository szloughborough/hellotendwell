"""Archive scoped browser results without replacing the older whole-site QA claim."""
import hashlib
import json
from pathlib import Path
from quality_audit import ROOT,fingerprints

def load(name):return json.loads((ROOT/'reports/build'/name).read_text(encoding='utf8'))
states=load('editorial-after.json')
interactions=load('editorial-interactions.json')
metrics=load('editorial-metrics.json')
assert len(states)==9
assert all(not s['overflow'] and s['stepDisplay']=='grid' and s['routeTargetsValid'] and s['robots']=='noindex,nofollow' for s in states)
assert all(i.get('visible',True) and i.get('targetVisible',True) and not i.get('overflow',False) for i in interactions)
assert next(i for i in interactions if i['action']=='mobile menu escape')['focusReturned']
assert metrics['loaded_css_sha256']==hashlib.sha256((ROOT/'dist/assets/style.css').read_bytes()).hexdigest()
screens={}
for folder in ['before','after']:
 for path in sorted((ROOT/'screenshots'/folder).glob('editorial-*.png')):
  screens[path.relative_to(ROOT).as_posix()]=hashlib.sha256(path.read_bytes()).hexdigest()
evidence={
 'date':'2026-12-17','fingerprints':fingerprints(),
 'scope':{'articles':['p01','p10','p11'],'viewports':[1440,768,390],
          'extra_reflow_check':320,'environment':'Chromium desktop emulation; local noindex preview; optional analytics disabled',
          'not_tested':['physical touch','screen reader','native browser zoom','real-user performance','whole-site current visual QA','source validity of legacy product claims']},
 'states':states,'interactions':interactions,'metrics':metrics,'screenshots':screens,
 'mechanical_detector':{'command':'impeccable detect --json --changed','observed_findings':[]},
 'notes':['Round 04 stopped on an ambiguous menu selector; rounds 06–08 provide the completed evidence.',
          'Round 05 identified stale CSS. Round 06 overwrote after full-page captures with cache disabled; round 07 overwrote focus captures. Loaded CSS hash verified.',
          'Full-page captures are evidence for the reading component and layout, not a claim that all below-fold lazy images were inspected.']
}
target=ROOT/'reports/evidence/2026-12-17/editorial-reading.json'
target.parent.mkdir(parents=True,exist_ok=True)
target.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Archived current, scoped editorial evidence:',target)
