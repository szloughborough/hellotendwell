"""Whole-site QA for the explicit noindex editorial review artifact, not production sign-off."""
import csv
import hashlib
import json
import posixpath
import re
import sys
from collections import Counter,deque
from pathlib import Path
from urllib.parse import urlsplit,unquote
from html import unescape

from quality_audit import ROOT,Document,digest_files,exact_set,prohibited_faq,source_questions
sys.path.insert(0,str(ROOT))
from reviewed_presentation import public_fact_text
from media_policy import sanitize_head,sanitize_schema,blocked_paths
TARGET=ROOT/'dist-research-preview'
def load(path):return json.loads(path.read_text(encoding='utf8'))

def review_fingerprints():
 inputs=[ROOT/p for p in ['build.py','interactive.py','product_presentation.py','reviewed_presentation.py','media_policy.py','editorial_briefs.py','editorial_render.py','seo_enrich.py','release_build.py','quality.config.json','release.json','package.json']]
 inputs += [p for folder in ['data','src','scripts','research/rewrites'] for p in (ROOT/folder).rglob('*') if p.is_file() and p.suffix in ['.json','.py','.css','.js','.md','.svg']]
 inputs += [ROOT/'research'/p for p in ['directory-faq.json','product-summaries.tsv','heading-plan-draft.json','field-review-session.json','delegation.json']]
 return {'artifact_sha256':digest_files([p for p in TARGET.rglob('*') if p.is_file()],TARGET),
         'input_sha256':digest_files(list(set(inputs)),ROOT)}

def tokens(text):
 words=re.findall(r'[a-z0-9]+',text.lower())
 stop={'a','an','the','for','and','or','of','to','in','with','without','vs','versus','buying','guide','guides','review','reviews','how','your','what','models','model'}
 return {w[:-1] if w.endswith('s') and len(w)>3 else w for w in words if w not in stop}

def heading_issues(page,plan,doc):
 errors=[];h1=[n.text() for n in doc.find('h1')]
 if h1!=[plan['h1']]:errors.append('H1 differs from authored contract')
 if plan['page_type'] not in ['legal','trust'] and not tokens(plan['primary_keyword'])<=tokens(plan['h1']):errors.append('H1 loses primary intent words')
 nodes=doc.find('h2');actual={n.attrs.get('data-heading-key'):n.text() for n in nodes}
 if len(actual)!=len(nodes) or actual!=plan['h2']:errors.append('H2 keys/text differ from authored contract')
 generic=re.compile(r'^(?:features|models|specifications|related reading|key differences|learn more|explore your options|questions|sources and scope)$',re.I)
 directory_topics={'robot','vacuum','floor','laundry','washer','dryer','lawn','mower','pool','cleaner','skimmer','window','dishwasher'}
 for key,heading in plan['h2'].items():
  if generic.fullmatch(heading.strip()):errors.append('Generic H2 loses task: '+key)
  if plan['page_type'] in ['legal','trust']:continue
  overlap=tokens(heading)&tokens(plan['primary_keyword'])
  # A multi-category directory may name an actual child equipment category.
  child_category=(page=='/products/' and key.startswith('category-')) or (page=='/guides/' and key.startswith('topic-'))
  if not overlap and not (child_category and tokens(heading)&directory_topics):errors.append('H2 loses topic: '+key+' '+heading)
 return errors

def strip_article_copy(value):
 if isinstance(value,dict):return {k:strip_article_copy(v) for k,v in value.items() if not (value.get('@type')=='Article' and k in ['headline','citation'])}
 if isinstance(value,list):return [strip_article_copy(v) for v in value]
 return value

def audit():
 contract=load(ROOT/'data/page-contract.json');plans=load(ROOT/'data/implemented-heading-plan.json')['pages']
 products=load(ROOT/'data/products.json');library=load(ROOT/'data/verified-product-facts.json')
 articles=load(ROOT/'data/editorial-articles.json')['articles'];original_articles=load(ROOT/'data/articles.json')
 faq=load(ROOT/'research/directory-faq.json');fp=review_fingerprints();checks=[]
 pages={p.relative_to(TARGET).as_posix():p.read_text(encoding='utf8') for p in TARGET.rglob('*.html')}
 docs={name:Document(text).root for name,text in pages.items()}
 def add(rule,status,detail):checks.append({'rule':rule,'status':status,'detail':detail})
 delta=exact_set([p['file'] for p in contract['pages']],list(pages))
 add('ROUTE-SET','failed' if any(delta.values()) else 'passed',delta)
 canonical=[];titles=[];descriptions=[];metadata_errors=[];affiliate_errors=[];heading_errors=[];schema_errors=[];link_errors=[];noindex_errors=[];duplicate_ids=[];graph={};measurements=[]
 allowed_schema_changes=[]
 for name,text in pages.items():
  doc=docs[name];route='/' if name=='index.html' else '/'+name.removesuffix('index.html')
  links=[n.attrs.get('href','') for n in doc.find('a')]
  ids=[n.attrs['id'] for n in doc.find() if n.attrs.get('id')]
  if len(ids)!=len(set(ids)):duplicate_ids.append(name)
  for node in doc.find():
   attrs=node.attrs
   refs=[attrs['href']] if node.tag=='a' and attrs.get('href') else []
   if node.tag in ['img','script'] and attrs.get('src'):refs.append(attrs['src'])
   if node.tag=='link' and attrs.get('href'):refs.append(attrs['href'])
   for ref in refs:
    u=urlsplit(ref)
    if u.scheme not in ['','http','https'] or u.netloc and u.netloc!='hellotendwell.com':continue
    path=unquote(u.path)
    dest=posixpath.normpath(path.lstrip('/') if path.startswith('/') else posixpath.join(posixpath.dirname(name),path)) if path else name
    if path.endswith('/') or dest=='.':dest=posixpath.join(dest,'index.html')
    if (TARGET/dest/'index.html').is_file():dest=posixpath.join(dest,'index.html')
    if not (TARGET/dest).is_file():link_errors.append({'file':name,'href':ref})
    elif u.fragment and dest in docs and not any(n.attrs.get('id')==unquote(u.fragment) for n in docs[dest].find()):link_errors.append({'file':name,'href':ref,'reason':'missing fragment'})
  robots=[n.attrs.get('content') for n in doc.find('meta') if n.attrs.get('name')=='robots']
  if robots!=['noindex,nofollow']:noindex_errors.append(name)
  c=[n.attrs['href'] for n in doc.find('link') if n.attrs.get('rel')=='canonical'];canonical+=c
  if c:
   titles += [n.text() for n in doc.find('title')]
   descriptions += [n.attrs.get('content','') for n in doc.find('meta') if n.attrs.get('name')=='description']
  if c:graph[c[0]]=['https://hellotendwell.com'+urlsplit(ref).path for ref in links if ref.startswith('/')]
  base=(ROOT/'dist'/name).read_text(encoding='utf8')
  original_head=sanitize_head(re.search(r'<head>.*?</head>',base,re.S)[0].replace('content="index,follow"','content="noindex,nofollow"'))
  actual_head=re.search(r'<head>.*?</head>',text,re.S)[0]
  strip=lambda h:re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
  if strip(original_head)!=strip(actual_head):metadata_errors.append(name)
  original_schema=[json.loads(s) for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>',original_head,re.S)]
  try:actual_schema=[json.loads(s) for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>',actual_head,re.S)]
  except ValueError:schema_errors.append(name+': invalid JSON-LD');actual_schema=[]
  if strip_article_copy(original_schema)!=strip_article_copy(actual_schema):schema_errors.append(name+': protected schema structure changed')
  if original_schema!=actual_schema:allowed_schema_changes.append(name)
  affiliate=lambda d:sorted(json.dumps(n.attrs,sort_keys=True) for n in d.find('a') if 'sponsored' in n.attrs.get('rel','').split())
  if affiliate(doc)!=affiliate(Document(base).root):affiliate_errors.append(name)
  if name not in ['404.html','404/index.html']:
   if route not in plans:heading_errors.append({'file':name,'reason':'missing plan'})
   else:heading_errors += [{'file':name,'reason':message} for message in heading_issues(route,plans[route],doc)]
  elif len(doc.find('h1'))!=1:heading_errors.append({'file':name,'reason':'404 H1 count'})
  measurements.append({'file':name,'headings':{tag:[n.text() for n in doc.find(tag)] for tag in ['h1','h2','h3']},'html_bytes':len(text.encode())})
 add('LOCAL-NOINDEX','failed' if noindex_errors or '<loc>' in (TARGET/'sitemap.xml').read_text() else 'passed',{'pages_without_noindex':noindex_errors,'sitemap':'empty by design; local preview only'})
 expected=[url for p in contract['pages'] for url in p['canonical']]
 delta=exact_set(expected,canonical);add('CANONICAL-SET','failed' if any(delta.values()) else 'passed',delta)
 duplicates={key:[s for s,n in Counter(values).items() if n>1] for key,values in [('titles',titles),('descriptions',descriptions)]}
 add('METADATA-PRESERVATION','failed' if metadata_errors or any(duplicates.values()) else 'passed',{'changed_heads':metadata_errors,'duplicates':duplicates})
 add('SCHEMA-PROTECTION','failed' if schema_errors else 'passed',{'errors':schema_errors,'article_copy_sync_pages':len(allowed_schema_changes),'allowed_fields':['Article.headline','Article.citation']})
 add('AFFILIATE-INTEGRITY','failed' if affiliate_errors else 'passed',affiliate_errors)
 add('LOCAL-LINKS-AND-ANCHORS','failed' if link_errors or duplicate_ids else 'passed',{'errors':link_errors,'duplicate_id_pages':duplicate_ids})
 add('KEYWORD-HEADING-CONTRACT','failed' if heading_errors else 'passed',{'pages':len(plans),'errors':heading_errors})
 reached={'https://hellotendwell.com/'};queue=deque(reached)
 while queue:
  for link in graph.get(queue.popleft(),[]):
   if link in graph and link not in reached:reached.add(link);queue.append(link)
 add('HOME-REACHABILITY','passed' if set(expected)<=reached else 'failed',{'orphans':sorted(set(expected)-reached)})
 rewrite_errors=[];legacy_errors=[];schema_article_errors=[]
 by_original={a['page_id']:a for a in original_articles}
 for a in articles:
  doc=docs[a['url'].strip('/')+'/index.html'];ids={n.attrs.get('id') for n in doc.find()}
  for s in a['sections']:
   if s['key'] not in ids:rewrite_errors.append(a['page_id']+': missing authored section')
   for p in s['paragraphs']:
    if p not in doc.text():rewrite_errors.append(a['page_id']+': missing authored paragraph')
  for i in range(len(by_original[a['page_id']]['sections'])):
   if 'section-'+str(i) not in ids:legacy_errors.append(a['page_id']+': section-'+str(i))
  for script in doc.find('script'):
   if script.attrs.get('type')!='application/ld+json':continue
   value=json.loads(script.text());stack=[value]
   while stack:
    node=stack.pop()
    if isinstance(node,dict):
     if node.get('@type')=='Article' and (node.get('headline')!=a['h1'] or node.get('citation')!=[s['url'] for s in a['sources']]):schema_article_errors.append(a['page_id'])
     stack.extend(node.values())
    elif isinstance(node,list):stack.extend(node)
 add('FULL-ARTICLE-REWRITE','failed' if rewrite_errors or legacy_errors else 'passed',{'articles':len(articles),'sections':sum(len(a['sections']) for a in articles),'total_words':sum(a['body_words'] for a in articles),'body_word_range':[min(a['body_words'] for a in articles),max(a['body_words'] for a in articles)],'errors':rewrite_errors,'legacy_anchor_errors':legacy_errors})
 add('ARTICLE-SCHEMA-COPY-SYNC','failed' if schema_article_errors else 'passed',schema_article_errors)
 directory=docs['products/index.html'];faq_nodes=[n for n in directory.find('section') if n.attrs.get('id')=='faq'];faq_errors=[]
 if len(faq_nodes)!=1:faq_errors.append('Expected exactly one directory FAQ section')
 else:
  details=faq_nodes[0].find('details')
  if len(details)!=len(faq['questions']) or not 5<=len(details)<=6:faq_errors.append('Wrong FAQ count')
  for node,q in zip(details,faq['questions']):
   if [n.text() for n in node.find('summary')]!=[q['question']] or q['answer'] not in node.text():faq_errors.append(q['id']+': rendered content mismatch')
   if not 40<=len(q['answer'].split())<=100 or not q['sources']:faq_errors.append(q['id']+': answer/source contract')
  main=directory.find('main')[0];sections=main.find('section')
  if sections[-1] is not faq_nodes[0]:faq_errors.append('FAQ is not the final main section')
 lead=directory.find('section','page-head')[0].find('p','lead')[0].text();intro_words=len(lead.split())
 if not 80<=intro_words<=100:faq_errors.append('Directory introduction word count')
 bad_questions=[q for q in source_questions(faq) if prohibited_faq(q)]
 for doc in docs.values():bad_questions.extend(n.text() for n in doc.find('summary') if prohibited_faq(n.text()))
 add('DIRECTORY-FAQ','failed' if faq_errors else 'passed',{'count':len(faq['questions']),'answer_words':[len(q['answer'].split()) for q in faq['questions']],'intro_words':intro_words,'errors':faq_errors})
 add('FAQ-RESEARCH-AND-INTENT','failed' if bad_questions else 'passed',{'method':faq['method'],'ahrefs':faq['ahrefs']['status'],'prohibited_questions':bad_questions})
 accepted={f['id']:f for p in library['products'].values() for f in p['facts']};fact_errors=[];coverage={}
 for doc in docs.values():
  for card in doc.find('article','product-card'):
   pid=card.attrs.get('data-product-id');facts=[n for n in card.find('li') if n.attrs.get('data-fact-id')];coverage[pid]=max(coverage.get(pid,0),len(facts))
  for node in doc.find('li'):
   if not node.attrs.get('data-fact-id'):continue
   fact=accepted.get(node.attrs['data-fact-id'])
   if fact is None or node.text()!=public_fact_text(fact) or node.attrs.get('data-fact-source')!=fact['source_url'] or node.attrs.get('data-fact-quote')!=fact['source_quote']:fact_errors.append(node.attrs.get('data-fact-id'))
 add('REVIEWED-FACT-IDENTITY','failed' if fact_errors else 'passed',fact_errors)
 gaps=[{'asin':p['asin'],'name':p['name'],'facts':coverage.get(p['asin'],0)} for p in products if coverage.get(p['asin'],0)<2]
 add('CARD-FACT-COVERAGE','failed' if gaps else 'passed',{'isolated_models':gaps,'explanation':'Preserving the model and an honest evidence gap is allowed locally; missing core specifications still block production.'})
 summaries=[];feature_gaps=[]
 for p in products:
  doc=docs['products/'+p['slug']+'/index.html'];hero=next(n for n in doc.find('section') if n.attrs.get('id')=='product-hero')
  words=len(hero.find('p','product-fit-intro')[0].text().split())
  if not 45<=words<=65:summaries.append({'asin':p['asin'],'words':words})
  fields=len([n for n in hero.find('li') if n.attrs.get('data-fact-id')])
  if not 3<=fields<=5:feature_gaps.append({'asin':p['asin'],'fields':fields})
 add('PRODUCT-SUMMARIES','failed' if summaries else 'passed',{'valid':50-len(summaries),'isolated':summaries})
 add('PRODUCT-HERO-FEATURES','failed' if feature_gaps else 'passed',feature_gaps)
 image_errors=[];form_errors=[]
 for name,doc in docs.items():
  for img in doc.find('img'):
   if 'alt' not in img.attrs or not img.attrs.get('width') or not img.attrs.get('height'):image_errors.append(name)
  for node in doc.find():
   if node.tag not in ['input','select','textarea']:continue
   parent=node.parent;label=False
   while parent:
    if parent.tag=='label':label=True;break
    parent=parent.parent
   if not label and not node.attrs.get('aria-label') and not any(n.attrs.get('for')==node.attrs.get('id') for n in doc.find('label')):form_errors.append(name)
 add('STATIC-A11Y','failed' if image_errors or form_errors else 'passed',{'image_errors':image_errors,'form_label_errors':form_errors,'scope':'Alt/dimensions and labels only; not a complete accessibility conformance claim.'})
 media=load(ROOT/'data/media-manifest.json')
 blocked=blocked_paths()
 leaked=[name for name,text in pages.items() if any(p in text for p in blocked)]
 catalog=load(TARGET/'assets/products.json')
 leaked_catalog=[p['asin'] for p in catalog if p.get('image') in blocked]
 exposed=[p for p in blocked if (TARGET/p.lstrip('/')).exists()]
 add('MEDIA-RIGHTS','failed' if leaked or leaked_catalog or exposed else 'passed',{'unlicensed_references':leaked,'comparison_leaks':leaked_catalog,'exposed_binaries':exposed,'withheld_assets':len(blocked),'note':'Permission remains unverified; blocked in HTML, social/schema, comparison data and review artifact files. Original assets retained.'})
 add('GALLERY-COVERAGE','advisory',{'profiles_without_cleared_photos':len(blocked),'note':'Text fallback only until model-matched, sufficiently detailed images have documented permission. No duplicated or invented views.'})
 evidence_path=ROOT/'reports/build/final-browser.json'
 if evidence_path.exists():
  browser=load(evidence_path);current=browser.get('fingerprints')==fp;states=browser.get('states',[])
  expected_states={(name,width) for name in pages for width in [1440,768,390]}
  measured={(s['file'],s['width']) for s in states}
  state_errors=[s for s in states if s.get('overflow') or s.get('h1Count')!=1 or s.get('robots')!='noindex,nofollow' or not s.get('main')]
  add('CURRENT-BROWSER-RENDER','passed' if current and measured==expected_states and not state_errors else 'failed',{'current':current,'states':len(states),'expected':len(expected_states),'errors':state_errors,'missing':sorted(expected_states-measured)})
  interactions=browser.get('interactions',{})
  add('BROWSER-INTERACTIONS','passed' if current and interactions and all(i.get('passed') for i in interactions.values()) else 'failed',interactions)
 else:
  add('CURRENT-BROWSER-RENDER','not_tested','Current 116-page x three-viewport evidence is pending.')
  add('BROWSER-INTERACTIONS','not_tested','Current FAQ, menus, search, finder, comparison and keyboard checks are pending.')
 add('PHYSICAL-AND-ASSISTIVE-TESTING','not_tested','No physical touch device, full screen reader or real-user CWV measurement; viewport and keyboard results are recorded separately.')
 counts=Counter(c['status'] for c in checks)
 return {'scope':'Full local editorial review artifact; never production authorization','fingerprints':fp,'status':'blocked' if counts['failed'] else 'needs_human_review','counts':dict(counts),'checks':checks,'pages':measurements,'human_approval':'Pending actual owner page acceptance','release':'Not deployed; normal dist remains separate'}

if __name__=='__main__':
 report=audit();out=ROOT/'reports/build/final-site-qa.json';out.parent.mkdir(exist_ok=True,parents=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print(json.dumps({'status':report['status'],'counts':report['counts'],'failures':[c['rule'] for c in report['checks'] if c['status']=='failed']},ensure_ascii=True));sys.exit(bool(report['counts'].get('failed')))
