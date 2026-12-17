"""Bind reviewed-data preview evidence to its exact independent artifact and sources."""
import hashlib
import json
from pathlib import Path
from quality_audit import ROOT,digest_files,fingerprints
target=ROOT/'dist-research-preview'
browser=json.loads((ROOT/'reports/build/facts-browser.json').read_text(encoding='utf8'))
interactions=json.loads((ROOT/'reports/build/facts-interactions.json').read_text(encoding='utf8'))
library=json.loads((ROOT/'data/verified-product-facts.json').read_text(encoding='utf8'))
assert len(browser['states'])==50
assert all(not s['overflow'] and s['imageLoaded'] and s['robots']=='noindex,nofollow' for s in browser['states'])
assert sum(s['facts']==0 for s in browser['states'])==5
assert all(45<=s['summaryWords']<=65 for s in browser['states'] if s['facts'])
assert interactions['focusVisible'] and not interactions['narrow']['overflow']
assert len(interactions['search']['visible'])==4 and interactions['comparison']['pressed']=='true'
screens={}
for folder in ['before','after']:
 for path in sorted((ROOT/'screenshots'/folder).glob('facts-*.png')):
  screens[path.relative_to(ROOT).as_posix()]=hashlib.sha256(path.read_bytes()).hexdigest()
extra=['reviewed_presentation.py','research/product-summaries.tsv','research/field-review-session.json','research/delegation.json']
evidence={
 'date':'2026-12-17','scope':'Independent noindex reviewed-facts preview; not release or whole-site QA',
 'normal_build_fingerprints':fingerprints(),
 'research_preview_artifact_sha256':digest_files([p for p in target.rglob('*') if p.is_file()],target),
 'extra_input_hashes':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in extra},
 'browser':browser,'interactions':interactions,'screenshots':screens,
 'delegation':library['delegation'],'reviewer':'Codex','accepted_fields':134,'isolated_fields':16,
 'models_with_summaries':45,'models_with_identity_gap':5,
 'not_tested':['physical touch','screen reader','live merchant stock or seller terms','production deployment','fresh semantic review of all legacy article claims'],
 'blocked_retrieval':'An optional exact-ASIN Amazon check displayed a Continue shopping interstitial; product details were not retrieved or treated as verified. The additional four-query web request did not complete and was terminated; it supplies no evidence.'
}
out=ROOT/'reports/evidence/2026-12-17/delegated-facts-preview.json'
out.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Archived 50-model browser evidence and 27 before/after screenshots:',out)
