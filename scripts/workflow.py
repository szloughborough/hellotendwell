"""Hash-bound workflow record for the existing Python site; approvals are never automatic."""
import argparse,hashlib,json,sys
from datetime import datetime,timezone
from pathlib import Path
from quality_audit import ROOT,fingerprints,load
FILE=ROOT/'workflow-state.json'
def scope_hash(stage):
 paths={'research':['data/products.json','data/media-manifest.json','research/decision-context.json','research/claim-plan.json','research/product-candidates.json','research/field-isolation-policy.json','research/delegation.json','research/field-review-session.json','data/verified-product-facts.json'],
        'planning':['data/page-contract.json','reports/keyword-url-map.csv','research/seo-seeds.json','research/heading-plan-draft.json','research/sitemap-plan.txt'],
        'visual':['build.py','src/style.css','product_presentation.py','editorial_briefs.py','DESIGN.md']}
 if stage=='qa':return hashlib.sha256(json.dumps(fingerprints(),sort_keys=True).encode()).hexdigest()
 h=hashlib.sha256()
 for file in paths[stage]:
  h.update(file.encode());h.update((ROOT/file).read_bytes() if (ROOT/file).exists() else b'MISSING')
 return h.hexdigest()
parser=argparse.ArgumentParser();parser.add_argument('command',choices=['status','record','approve']);parser.add_argument('stage',nargs='?');parser.add_argument('evidence',nargs='?');args=parser.parse_args()
state=load(FILE) if FILE.exists() else {'schema_version':1,'adapter':'tendwell-python','approvals':{},'stages':{},'history':[]}
if args.command=='status':
 print(json.dumps({**state,'current_hashes':{s:scope_hash(s) for s in ['research','planning','visual','qa']},'valid_approvals':[s for s,a in state['approvals'].items() if a['hash']==scope_hash(s)]},ensure_ascii=True,indent=2));sys.exit()
if not args.stage:parser.error('stage required')
entry={'at':datetime.now(timezone.utc).isoformat(),'command':args.command,'stage':args.stage,'evidence':args.evidence,'fingerprints':fingerprints()}
entry['outputs']=[name for name in ['reports/product-research.md','reports/product-research-continuation.md','research/product-candidates.json','reports/keyword-url-map.csv','reports/visual-proposal.md','reports/content-qa-report.md','reports/website-update-report.md','reports/build/quality-audit.json','reports/build/browser-evidence.json','screenshots/affiliate-v2/README.md'] if (ROOT/name).exists()]
entry['outputs'] += [name for name in ['reports/seo-planning-review.md','research/article-outlines.json','reports/editorial-implementation-review.md','reports/evidence/2026-12-17/editorial-reading.json'] if (ROOT/name).exists()]
entry['outputs'] += [name for name in ['reports/delegated-fact-review.md','data/verified-product-facts.json','research/field-review-ledger.json','reports/evidence/2026-12-17/delegated-facts-preview.json'] if (ROOT/name).exists()]
report_path=ROOT/'reports/build/quality-audit.json'
entry['pending']=[{'rule':c['rule'],'status':c['status']} for c in load(report_path)['checks'] if c['status']!='passed'] if report_path.exists() else [{'rule':'quality-audit','status':'not_tested'}]
if args.command=='approve':
 if args.stage not in ['research','planning','visual','qa'] or not args.evidence:parser.error('Actual user confirmation evidence and supported stage required')
 previous={'planning':'research','visual':'planning','qa':'visual'}.get(args.stage)
 if previous and state['approvals'].get(previous,{}).get('hash')!=scope_hash(previous):parser.error('Previous approval is missing or stale')
 if args.stage=='qa' and load(ROOT/'reports/build/quality-audit.json')['status']!='automated_checks_passed_human_approval_pending':parser.error('Quality report still has failures or untested requirements')
 state['approvals'][args.stage]={'hash':scope_hash(args.stage),'evidence':args.evidence,'at':entry['at']}
else:state['stages'][args.stage]={**entry,'status':'implemented-awaiting-review'}
state['history'].append(entry);FILE.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
