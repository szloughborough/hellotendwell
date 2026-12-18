"""Compile explicit Codex field decisions. Matching is a transcription guard, never approval."""
import csv
import hashlib
import json
from pathlib import Path
from compile_candidates import normalized

ROOT=Path(__file__).resolve().parents[1]
HERE=ROOT/'research'
def read(path):return json.loads(path.read_text(encoding='utf8'))
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def verify_review_session(base=HERE):
 session=read(base/'field-review-session.json')
 for name,expected in session['reviewed_inputs'].items():
  assert sha(base/name)==expected, 'Reviewed input changed; a new semantic review session is required: '+name
 return session

def main():
 session=verify_review_session()
 candidates=read(HERE/'product-candidates.json')['products']
 overrides=read(HERE/'review-overrides.json')
 delegation=read(HERE/'delegation.json')
 with (HERE/'field-review-decisions.tsv').open(encoding='utf8',newline='') as f:decisions=list(csv.DictReader(f,delimiter='\t'))
 assert len(decisions)==len(candidates)==50
 by_id={d['asin']:d for d in decisions}
 assert len(by_id)==50 and set(by_id)=={p['asin'] for p in candidates}
 products={};reviewed=[]
 for product in candidates:
  d=by_id[product['asin']]
  accepted={int(i) for i in d['accepted_indices'].split(',') if i}
  assert accepted<=set(range(len(product['facts'])))
  raw_path=HERE/'raw'/(product['source_key']+'.json')
  assert sha(raw_path)==product['source_sha256'], 'Source changed; decisions must be re-reviewed'
  source=read(raw_path)['markdown']
  facts=[]
  for i,candidate in enumerate(product['facts']):
   override=overrides.get(f"{product['asin']}:{i}",{})
   quote=override.get('quote',candidate['source_search_excerpt'])
   approved=i in accepted
   if approved:
    assert normalized(quote) in normalized(source), (product['asin'],i,'Reviewed quote not found')
    if override.get('additional_evidence'):assert normalized(override['additional_evidence']) in normalized(source)
   fact={
    'id':f"{product['asin']}:manufacturer:{i}",
    'statement':override.get('statement',candidate['candidate_statement']),
    'source_quote':quote,'additional_evidence':override.get('additional_evidence'),
    'conditions':override.get('conditions'),
    'source_url':product['source_url'],'source_sha256':product['source_sha256'],
    'retrieved_at':product['retrieved_at'],'market':product['region'],
    'model_variant':product['name'],'reviewed_by':'Codex',
    'review_status':'accepted_for_local' if approved else 'needs_review',
    'publishable':False,'local_presentation_allowed':approved,
    'review_note':d['review_note'],
   }
   if approved:facts.append(fact)
   reviewed.append(fact)
  products[product['asin']]={'name':product['name'],'market':product['region'],
    'scope':'Model-level manufacturer description; exact seller package, stock and warranty not verified.',
    'review_note':d['review_note'],'source_url':product['source_url'],
    'source_kind':product['source_kind'],'facts':facts,
    'quarantined_fields':len(product['facts'])-len(facts)}
 payload={'schema_version':1,'status':'delegated_semantic_review_for_local_adaptation',
  'reviewed_by':'Codex','reviewed_at':session['date'],'delegation':delegation['user_confirmation'],
  'delegation_sha256':sha(HERE/'delegation.json'),'candidate_sha256':sha(HERE/'product-candidates.json'),
  'decisions_sha256':sha(HERE/'field-review-decisions.tsv'),'overrides_sha256':sha(HERE/'review-overrides.json'),
  'review_session_sha256':sha(HERE/'field-review-session.json'),
  'production_release_approved':False,'products':products}
 (ROOT/'data/verified-product-facts.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 (HERE/'field-review-ledger.json').write_text(json.dumps({'delegation':delegation,'fields':reviewed},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print(json.dumps({'models':len(products),'accepted_local_fields':sum(len(p['facts']) for p in products.values()),'quarantined_fields':sum(p['quarantined_fields'] for p in products.values()),'models_without_accepted_fields':[k for k,p in products.items() if not p['facts']]}))

if __name__=='__main__':main()
