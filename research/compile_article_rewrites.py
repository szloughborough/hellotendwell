"""Compile authored full articles for the local review build, preserving original data."""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
HERE=ROOT/'research'
def read(path):return json.loads(path.read_text(encoding='utf8'))

HEADING_FIXES={
 'p08:3':'Compare the work left by Roborock and Dreame',
 'p09:2':'Compare Roborock and ECOVACS mop systems for your floor task',
 'p09:4':'Confirm support and package terms for Roborock and ECOVACS',
 'p02:2':'Separate robot floor mopping from dock pad washing',
 'p14:4':'Compare robot mower upkeep across a one-acre property',
 'p16:2':'Distinguish robot mower working slope from boundary slope',
 'p17:2':'Compare wire-free mower RTK, LiDAR and vision requirements',
 'p12:2':"Check the robot vacuum's external power using its instructions",
 'p20:4':'Compare LUBA 3 AWD alternatives on shared requirements',
 'p24:4':'Check above-ground pool compatibility before comparing price',
 'p26:2':'Check Beatbot and Aiper pool coverage and filtration',
 'p26:3':'Compare Beatbot and Aiper charging and retrieval',
 'p26:4':"Choose Beatbot or Aiper around your pool's constraints",
 'p27:3':'Compare Beatbot and Dolphin filtration and retrieval',
 'p27:2':'Compare Beatbot and Dolphin cordless and corded routines',
 'p27:4':'Choose a Beatbot or Dolphin ownership routine for your pool',
 'p28:3':'Compare robotic and suction pool-cleaner debris handling',
 'p29:2':'Separate washer dryer combo washing and drying capacities',
 'p29:4':'Fit washer dryer combo cycles into your weekly laundry routine',
 'p32:2':'Confirm the compact washer, dryer and stacking kit match',
 'p21:3':'Compare pool-cleaner filtration, retrieval and cycle conditions',
 'p35:2':'Compare heat pump and vented dryer cycles on the same load basis',
 'p38:3':'Compare cordless wet dry vacuum battery and tank conditions',
 'p40:3':'Plan carpet-cleaner water handling, drying and storage',
 'p34:3':'Plan combo and separate-machine laundry downtime',
 'p41:1':'Choose pet-mess carpet extraction for the affected material',
 'p41:2':'Separate pet-stain extraction from ordinary carpet vacuuming',
 'p43:2':'Check floor-care permission for wet dry or steam cleaning',
 'p43:3':'Plan preparation and cleanup for wet dry and steam methods',
 'p37:2':'Separate vacuum mop floor washing from carpet extraction',
 'p33:4':'Plan apartment combo installation with the property owner',
 'p34:2':'Measure space for combo and separate laundry layouts',
 'p47:3':'Measure portable dishwasher delivery and door-opening space',
 'p48:2':'Measure countertop dishwasher counter and drain-route clearance',
 'p49:4':'Confirm drawer dishwasher panels and installation accessories',
 'p48:3':'Check countertop dishwasher racks against everyday dishes',
 'p50:4':'Plan built-in dishwasher delivery and ownership costs',
 'p50:3':'Check built-in dishwasher racks against everyday dishes',
 'p44:2':'Plan window robot access and anchoring from exact instructions'
}
LEGACY_GROUPS={
 'p01':[1,2,3,4,3,4],'p02':[1,2,3,3,3,4],
 'p03':[1,2,3,4,1,2,1,1,2,1,2,3,4],
 'p04':[1,2,3,4,1,2,1,2,4,3],'p05':[1,2,3,3,3,4],
 'p06':[1,2,3,4,3,2,1,2,3,3],'p07':[1,2,3,3,4,4],
 'p08':[1,2,3,4,2,3,1,2,4,4],'p09':[1,2,3,4,2,4],
 'p10':[3,1,2,3,4,4,1,2,3,4],'p11':[4,4,3,1,4,3,2],
 'p12':[1,2,3,4,4,3],'p21':[1,2,3,4,4,1],
 'p37':[1,2,3,4,3,4],'p38':[1,2,3,4,3,4],
 'p39':[1,2,3,4,3,4],'p40':[1,2,3,4,2,4],
 'p41':[1,2,3,4,2,4],'p42':[1,2,3,4,3,4],
 'p43':[1,2,3,4,2,4],'p44':[1,2,3,4,2,4]
}
RAW_SOURCES={
 'robots':['saros-10r-global','x50'], 'lawns':['a3awd','a3pro','goat-rtk'],
 'pools':['aquasense2','iskim','scuba-v3'],
 'laundry':['full-laundry-guide','midea25'],
 'floors':['f25-combo','f25-ultra','carpetflex','full-carpet'],
 'windows':['w3','w2s','w2pro'],'dishes':['full-portable','full-drawer-dishwasher']
}
EXTRA={'p12':['full-charging'],'p20':['full-mammotion'],
       'p27':['full-pool-types'],'p28':['full-pool-types'],
       'p42':['full-tineco-manuals']}

def main():
 old=read(ROOT/'data/articles.json');plans=read(HERE/'heading-plan-draft.json')['pages']
 with (HERE/'article-outlines.tsv').open(encoding='utf8',newline='') as f:outlines={r['page_id']:r for r in csv.DictReader(f,delimiter='\t')}
 blocks={}
 for path in sorted((HERE/'rewrites').glob('*.md')):
  for match in re.finditer(r'^@@(p\d+)\n(.*?)(?=^@@p\d+\n|\Z)',path.read_text(encoding='utf8'),re.M|re.S):
   pid,body=match.groups()
   if pid in blocks:raise ValueError('Duplicate article '+pid)
   blocks[pid]=body
 assert set(blocks)=={a['page_id'] for a in old}
 result=[]
 for original in old:
  pid=original['page_id'];parts=re.split(r'^@@([1-4])\n',blocks[pid],flags=re.M)
  assert len(parts)==9,pid
  quick=parts[0].strip().removeprefix('> ').strip()
  plan=plans[original['url']];cluster=plan['cluster']
  sections=[]
  legacy=LEGACY_GROUPS.get(pid,[1,2,3,4]);assert len(legacy)==len(original['sections']),pid
  for i in range(1,5):
   assert int(parts[i*2-1])==i
   paragraphs=[p.strip() for p in parts[i*2].strip().split('\n\n') if p.strip()]
   assert len(paragraphs)>=2,pid
   heading=HEADING_FIXES.get(f'{pid}:{i}',outlines[pid][f'h2_{i}'])
   sections.append({'key':f'question-{i}','heading':heading,'paragraphs':paragraphs,
     'legacy_anchors':[f'section-{j}' for j,group in enumerate(legacy) if group==i],
     'heading_reason':'Retains the article model, category or distinctive task while answering this section\'s separate question.'})
  refs=[]
  for key in RAW_SOURCES[cluster]+EXTRA.get(pid,[]):
   path=HERE/'raw'/(key+'.json');source=read(path)
   assert source.get('status')==200 and source.get('markdown'),key
   refs.append({'title':source.get('title') or key.replace('-',' ').title(),'url':source['url'],'retrieved_at':source.get('retrieved_at','2026-12-17'),'snapshot_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'source_key':key})
  article={'page_id':pid,'url':original['url'],'primary_keyword':plan['keyword'],
    'h1':plan['proposed_h1'][0].upper()+plan['proposed_h1'][1:],
    'quick_answer':quick,'sections':sections,'sources':refs,
    'product_asins':original.get('product_asins',[]),
    'show_products':original.get('show_products',True),
    'related_page_ids':read(ROOT/'data/guide-routes.json')[pid],
    'legacy_source_urls':[s['url'] for s in original.get('sources',[])],
    'source_article_sha256':hashlib.sha256(json.dumps(original,sort_keys=True).encode()).hexdigest(),
    'status':'local_rewrite_pending_final_page_approval','reviewed_by':'Codex',
    'original_metadata_preserved':True}
  article['body_words']=len((' '.join([quick]+[p for s in sections for p in s['paragraphs']])).split())
  assert article['body_words']>=320,(pid,article['body_words'])
  result.append(article)
 paragraphs=[p for a in result for s in a['sections'] for p in s['paragraphs']]
 assert len(paragraphs)==len(set(paragraphs)),'Duplicated filler paragraph'
 payload={'version':1,'scope':'50 full authored rewrites for local review; original articles and metadata retained on disk',
  'intent_plan_sha256':hashlib.sha256((HERE/'heading-plan-draft.json').read_bytes()).hexdigest(),
  'articles':result}
 (ROOT/'data/editorial-articles.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print(json.dumps({'articles':len(result),'sections':sum(len(a['sections']) for a in result),'body_word_range':[min(a['body_words'] for a in result),max(a['body_words'] for a in result)],'total_body_words':sum(a['body_words'] for a in result)}))

if __name__=='__main__':main()
