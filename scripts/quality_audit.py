"""Affiliate Site Builder quality adapter for Tendwell's existing Python SSG."""
import hashlib,json,re,sys
from collections import Counter,deque
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from product_presentation import source_facts
VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
class Node:
 def __init__(self,tag='',attrs=(),parent=None):self.tag=tag;self.attrs=dict(attrs);self.parent=parent;self.children=[]
 def text(self):return ' '.join(c if isinstance(c,str) else c.text() for c in self.children).strip()
 def find(self,tag=None,cls=None):
  result=[]
  for c in self.children:
   if isinstance(c,Node):
    if (tag is None or c.tag==tag) and (cls is None or cls in c.attrs.get('class','').split()):result.append(c)
    result.extend(c.find(tag,cls))
  return result
class Document(HTMLParser):
 def __init__(self,text):super().__init__();self.root=Node();self.current=self.root;self.feed(text)
 def handle_starttag(self,tag,attrs):
  n=Node(tag,attrs,self.current);self.current.children.append(n)
  if tag not in VOID:self.current=n
 def handle_startendtag(self,tag,attrs):self.handle_starttag(tag,attrs);self.handle_endtag(tag)
 def handle_data(self,data):self.current.children.append(data)
 def handle_endtag(self,tag):
  n=self.current
  while n.parent:
   if n.tag==tag:self.current=n.parent;return
   n=n.parent
def load(path):return json.loads(path.read_text(encoding='utf8'))
def digest_files(paths,root):
 h=hashlib.sha256()
 for p in sorted(paths):h.update(p.relative_to(root).as_posix().encode());h.update(b'\0');h.update(p.read_bytes());h.update(b'\0')
 return h.hexdigest()
def fingerprints(root=ROOT):
 generated=[p for p in (root/'dist').rglob('*') if p.is_file()]
 inputs=[root/x for x in ['build.py','interactive.py','product_presentation.py','editorial_briefs.py','seo_enrich.py','release_build.py','release.json','quality.config.json','template-version.json']]
 inputs += [p for d in ['data','src'] for p in (root/d).rglob('*') if p.is_file()]
 inputs += list((root/'scripts').glob('*.py'))+[root/'package.json']
 return {'artifact_sha256':digest_files(generated,root/'dist'),'input_sha256':digest_files(inputs,root),'config_sha256':hashlib.sha256((root/'quality.config.json').read_bytes()).hexdigest()}
def exact_set(expected,actual):return {'missing':sorted(set(expected)-set(actual)),'unexpected':sorted(set(actual)-set(expected)),'duplicates':[k for k,v in Counter(actual).items() if v>1]}
def valid_fact(product,text,url,quote=None):
 quote=quote if quote is not None else text
 return bool(text) and text in quote and (quote,url) in source_facts(product)
def current_evidence(evidence,fingerprint):return all(evidence.get(k)==v for k,v in fingerprint.items())
def prohibited_faq(question):return bool(re.search(r'\b(scam|fraud(?:ulent)?|legit(?:imate)?|trustworthy|reputation)\b',question,re.I))
def source_questions(value,in_faq=False):
 found=[]
 if isinstance(value,dict):
  for key,child in value.items():
   scoped=in_faq or 'faq' in key.lower() or key in ['question_research','questions']
   if isinstance(child,str) and (key=='question' or scoped and key in ['name','text']):found.append(child)
   else:found.extend(source_questions(child,scoped))
 elif isinstance(value,list):
  for child in value:
   if isinstance(child,str) and in_faq:found.append(child)
   else:found.extend(source_questions(child,in_faq))
 return found
def audit(root=ROOT):
 config=load(root/'quality.config.json');contract=load(root/config['route_contract']);products=load(root/'data/products.json');by_id={p['asin']:p for p in products}
 pages={p.relative_to(root/'dist').as_posix():Document(p.read_text(encoding='utf8')).root for p in (root/'dist').rglob('*.html')}
 fp=fingerprints(root);checks=[]
 def add(rule,status,detail):checks.append({'rule':rule,'status':status,'detail':detail})
 delta=exact_set([p['file'] for p in contract['pages']],list(pages));add('URL-EXACT','failed' if any(delta.values()) else 'passed',delta)
 expected_canonical=[url for p in contract['pages'] for url in p['canonical']]
 sitemap=[e.text for e in ET.parse(root/'dist/sitemap.xml').getroot().iter() if e.tag.endswith('}loc')]
 delta=exact_set(expected_canonical,sitemap);add('SITEMAP-EXACT','failed' if any(delta.values()) else 'passed',delta)
 measurements=[];titles=[];descriptions=[];graph={};bad_facts=[];card_counts={};faq_groups={};card_prices=[];bad_questions=[];schema_errors=[]
 for filename in ['data/products.json','data/articles.json']:
  bad_questions.extend({'file':filename,'question':q} for q in source_questions(load(root/filename)) if prohibited_faq(q))
 for name,doc in pages.items():
  canon=[n.attrs.get('href') for n in doc.find('link') if n.attrs.get('rel')=='canonical'];url=canon[0] if canon else None
  hs={tag:[n.text() for n in doc.find(tag)] for tag in ['h1','h2','h3']}
  desc=[n.attrs.get('content','') for n in doc.find('meta') if n.attrs.get('name')=='description']
  title=[n.text() for n in doc.find('title')]
  if url:titles.extend(title);descriptions.extend(desc)
  links=[]
  for n in doc.find('a'):
   target=urlsplit(n.attrs.get('href',''))
   if target.path.startswith('/') and (not target.netloc or target.netloc=='hellotendwell.com'):links.append('https://hellotendwell.com'+target.path)
  if url:graph[url]=list(dict.fromkeys(links))
  for card in doc.find('article','product-card'):
   pid=card.attrs.get('data-product-id');p=by_id.get(pid);facts=[n for n in card.find('li') if n.attrs.get('data-fact-source')]
   card_counts[pid]=max(card_counts.get(pid,0),len(facts))
   if card.find('p','budget'):card_prices.append({'file':name,'product_id':pid})
   for fact in facts:
    if p is None or not valid_fact(p,fact.text(),fact.attrs['data-fact-source'],fact.attrs.get('data-fact-quote')):bad_facts.append({'file':name,'product_id':pid,'text':fact.text()})
  faqs=[n for n in doc.find('section') if n.attrs.get('id')=='faq']
  if faqs:faq_groups[name]=[n.text() for n in faqs[0].find('summary')]
  questions=[n.text() for n in doc.find('summary')]
  for script in doc.find('script'):
   if script.attrs.get('type')!='application/ld+json':continue
   try:objects=json.loads(script.text())
   except (ValueError,TypeError):schema_errors.append(name+': invalid JSON-LD');continue
   pending=objects if isinstance(objects,list) else [objects]
   while pending:
    obj=pending.pop()
    if not isinstance(obj,dict):continue
    if obj.get('@type')=='FAQPage':
     for q in obj.get('mainEntity',[]):
      text=q.get('name','');questions.append(text)
      if text not in [n.text() for n in doc.find('summary')]:schema_errors.append(name+': FAQ schema question missing from visible disclosures')
      answer=q.get('acceptedAnswer',{}).get('text','')
      if answer and answer not in doc.text():schema_errors.append(name+': FAQ schema answer missing from HTML')
    for value in obj.values():
     if isinstance(value,dict):pending.append(value)
     elif isinstance(value,list):pending.extend(value)
  bad_questions.extend({'file':name,'question':q} for q in questions if prohibited_faq(q))
  measurements.append({'file':name,'url':url,'headings':hs,'description_length':len(desc[0]) if desc else 0,'title_length':len(title[0]) if title else 0,'h1_count':len(hs['h1'])})
 add('CARD-FACT-IDENTITY','failed' if bad_facts else 'passed',bad_facts)
 add('FAQ-TOPIC-EXCLUSIONS','failed' if bad_questions else 'passed',bad_questions)
 add('SCHEMA-PARSE-AND-FAQ-VISIBILITY','failed' if schema_errors else 'passed',schema_errors)
 gap=[{'product_id':p['asin'],'model':p['name'],'rendered_facts':card_counts.get(p['asin'],0),'required':config['product_cards']['minimum_sourced_facts']} for p in products if card_counts.get(p['asin'],0)<config['product_cards']['minimum_sourced_facts']]
 add('CARD-FACT-COVERAGE','failed' if gap else 'passed',gap)
 add('CARD-PRICE-POLICY','failed' if card_prices and not config['product_cards']['show_price'] else 'passed',card_prices)
 bad_headings=[p['file'] for p in measurements if p['h1_count']!=1];add('ONE-H1','failed' if bad_headings else 'passed',bad_headings)
 duplicates={name:[t for t,c in Counter(values).items() if c>1] for name,values in [('titles',titles),('descriptions',descriptions)]};add('UNIQUE-METADATA','failed' if any(duplicates.values()) else 'passed',duplicates)
 distances={'https://hellotendwell.com/':0};q=deque(distances)
 while q:
  parent=q.popleft()
  for child in graph.get(parent,[]):
   if child in graph and child not in distances:distances[child]=distances[parent]+1;q.append(child)
 orphan=sorted(set(expected_canonical)-set(distances));add('HOME-REACHABILITY','failed' if orphan else 'passed',{'orphans':orphan,'maximum_depth':max(distances.values())})
 add('CONTEXTUAL-RELEVANCE','not_tested','Global navigation reachability is measured separately; semantic relevance needs editorial review.')
 add('KEYWORD-HEADING-PLAN','not_tested','The editorial intent map and outline proposals do not yet constitute a complete rendered heading contract. Full H1/H2/H3 deployment and source-to-section alignment remain unverified; intent approval is not automatic content acceptance.')
 summaries=[]
 for p in products:
  doc=pages.get('products/'+p['slug']+'/index.html');nodes=doc.find('p','product-fit-intro') if doc else [];words=len(nodes[0].text().split()) if nodes else 0
  if not config['product_summary']['minimum_words']<=words<=config['product_summary']['maximum_words']:summaries.append({'product_id':p['asin'],'model':p['name'],'words':words})
 add('PRODUCT-SUMMARY','failed' if summaries else 'passed',summaries)
 directory=pages.get('products/index.html');lead=directory.find('section','page-head')[0].find('p','lead')[0];words=len(lead.text().split())
 add('DIRECTORY-INTRO','passed' if config['product_directory']['introduction_minimum_words']<=words<=config['product_directory']['introduction_maximum_words'] else 'failed',{'words':words})
 count=len(faq_groups.get('products/index.html',[]));add('DIRECTORY-FAQ-MODULE','passed' if config['product_directory']['faq_minimum']<=count<=config['product_directory']['faq_maximum'] else 'failed',{'actual':count,'required':[config['product_directory']['faq_minimum'],config['product_directory']['faq_maximum']],'reason':'Research and content approval are missing; do not manufacture questions to satisfy a count.'})
 add('DIRECTORY-FAQ-RESEARCH','not_tested','No approved question research found; no filler FAQs or schema were added.')
 duplicated_faqs=[{'question':question,'pages':sum(question in qs for qs in faq_groups.values())} for question in sorted({q for qs in faq_groups.values() for q in qs}) if sum(question in qs for qs in faq_groups.values())>1]
 add('MODEL-FAQ-SPECIFICITY','advisory',duplicated_faqs)
 media=load(root/'data/media-manifest.json');add('MEDIA-RIGHTS','not_tested',{'unverified':sum(m['rights_status']!='verified' for m in media),'basis':'Existing source/model associations inventoried; no new usage-rights claim.'})
 add('GALLERY-COVERAGE','advisory',{'single_image_products':len(media),'basis':'One existing image per product; no duplicate or invented extra views.'})
 evidence_path=root/config['browser_evidence']
 if evidence_path.exists():
  evidence=load(evidence_path);images=evidence.get('screenshot_sha256',{});images_current=bool(images) and all((root/name).is_file() and hashlib.sha256((root/name).read_bytes()).hexdigest()==value for name,value in images.items())
  add('CURRENT-BROWSER-EVIDENCE','passed' if current_evidence(evidence,fp) and evidence.get('passed') and images_current else 'failed',{'path':config['browser_evidence'],'current':current_evidence(evidence,fp),'screenshots_current':images_current,'scope':evidence.get('scope')})
 else:add('CURRENT-BROWSER-EVIDENCE','not_tested','No fingerprint-bound browser evidence for this build.')
 counts=Counter(c['status'] for c in checks)
 return {'skill':config['skill'],'fingerprints':fp,'exceptions':config['exceptions'],'status':'blocked' if counts['failed'] else 'needs_review' if counts['not_tested'] else 'automated_checks_passed_human_approval_pending','counts':dict(counts),'checks':checks,'pages':measurements,'link_depth':distances,'approval':'No new skill-stage approval has been fabricated.'}

if __name__=='__main__':
 report=audit();out=ROOT/'reports/build/quality-audit.json';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps({'status':report['status'],'counts':report['counts'],'report':str(out)},ensure_ascii=True));raise SystemExit(bool(report['counts'].get('failed')))
