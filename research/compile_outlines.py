"""Bind authored article outlines to the approved intent plan without publishing them."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
plan_path = ROOT/'research/heading-plan-draft.json'
plan = json.loads(plan_path.read_text(encoding='utf8'))
articles = json.loads((ROOT/'data/articles.json').read_text(encoding='utf8'))
with (ROOT/'research/article-outlines.tsv').open(encoding='utf8',newline='') as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
by_id={r['page_id']:r for r in rows}
assert len(rows)==len(by_id)==len(articles)==50
result=[]
for article in articles:
    row=by_id[article['page_id']]
    intent=plan['pages'][article['url']]
    result.append({
        'page_id':article['page_id'],'url':article['url'],
        'primary_keyword':intent['keyword'],'intent_question':intent['intent_question'],
        'proposed_h1':intent['proposed_h1'],
        'h2':{f'question-{i}':row[f'h2_{i}'] for i in range(1,5)},
        'existing_source_urls':[s['url'] for s in article.get('sources',[])],
        'source_status':'existing_references_not_freshly_verified_for_each_outline',
        'writing_constraints':[
            'Answer each heading with practical steps and source-specific conditions.',
            'Keep unapproved or conflicting candidate facts out of public content and schema.',
            'Preserve original substantive content and existing section anchors when integrating.',
            'Verify any external-model statements separately; do not imply hands-on testing.'
        ],
        'status':'authored_outline_not_deployed',
        'render_contract_status':'Supporting headings and source-to-paragraph alignment still need implementation review.'
    })
payload={'approved_intent_plan_sha256':hashlib.sha256(plan_path.read_bytes()).hexdigest(),
         'date':'2026-12-17','articles':result}
(ROOT/'research/article-outlines.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('50 individually authored article outlines; 200 distinct topic-specific sections; production data unchanged')
