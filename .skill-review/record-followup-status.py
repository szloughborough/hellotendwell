import hashlib,json
from pathlib import Path
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[1]
q=json.loads((R/'reports/build/final-site-qa.json').read_text(encoding='utf8'))
files=['research/remaining-models-followup.json','research/media-cleared/media-manifest.json','reports/REMAINING-MODELS-AND-LICENSED-MEDIA.md','reports/BRAND-VERIFICATION-REQUESTS.md']
record={'at':datetime.now(timezone.utc).isoformat(),'command':'record','stage':'remaining-models-and-licensed-media','status':'research-completed-with-unresolved-identities','scope':'Local research only; no site data or rendering changes','authorization':'User requested continued verification, explicitly licensed high-resolution product media, all model retention, no invented information and no deployment.','accepted_new_product_fields':0,'retained_models':50,'scoped_press_assets':2,'generic_catalog_photos_approved':0,'pending':['Aiper B0HF51H3FS ASIN/model-year correspondence','Garvee B0F83L872B manufacturer SKU/manual and listing conflicts','Model-matched image permission for these two listings','Final owner page QA and production approval'],'site_fingerprints':q['fingerprints'],'outputs':files,'output_sha256':{f:hashlib.sha256((R/f).read_bytes()).hexdigest() for f in files},'messages_sent':False,'deployed':False}
p=R/'workflow-state.json';state=json.loads(p.read_text(encoding='utf8'));state['stages'][record['stage']]=record;state['history'].append(record);p.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
out=R/'reports/evidence/2026-12-18/licensed-media-followup.json';out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Recorded research result and asset scope; owner approvals untouched.')
