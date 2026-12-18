"""Record current local QA evidence without manufacturing an owner approval."""
import json
from pathlib import Path
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[1];p=R/'workflow-state.json'
s=json.loads(p.read_text(encoding='utf8'));q=json.loads((R/'reports/build/final-site-qa.json').read_text(encoding='utf8'))
entry={'at':datetime.now(timezone.utc).isoformat(),'command':'record','stage':'model-media-review','scope':'dist-research-preview only','status':'implemented-awaiting-review','evidence':'User requested verification of five remaining models, media permission/placeholder/low-resolution handling, all models retained, no invented missing facts, full QA and no deployment. Delegated field-review authorization remains applicable. No QA or production approval granted.','fingerprints':q['fingerprints'],'outputs':['reports/MODEL-MEDIA-REVIEW.md','reports/FINAL-SITE-QA.md','research/model-identity-review.json','data/media-manifest.json','reports/evidence/2026-12-18/model-media-pass/qa.json','reports/evidence/2026-12-18/model-media-pass/browser.json'],'pending':[{'rule':c['rule'],'status':c['status']} for c in q['checks'] if c['status']!='passed'],'additional_pending':['Documented image permission and sufficiently detailed exact-model assets for all 50 models; no image permission was granted by this review.'],'production_release_approved':False}
s['stages']['model-media-review']=entry;s['history'].append(entry);p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Recorded local QA evidence; approval history untouched.')
