"""Local full-article and directory-FAQ presentation; no release-builder side effects."""
import json
import re
from html import escape,unescape
from pathlib import Path

ROOT=Path(__file__).resolve().parent
LABELS={'robots':'robot vacuum','floors':'wet dry vacuum','lawns':'robot lawn mower','pools':'robotic pool cleaner','laundry':'washer and dryer','windows':'window cleaning robot','dishes':'dishwasher'}

def render_articles(b):
 articles=json.loads((ROOT/'data/editorial-articles.json').read_text(encoding='utf8'))['articles']
 by_id={a['page_id']:a for a in articles}
 original_by_id={a['page_id']:a for a in b.A}
 e=escape
 for a in articles:
  original=original_by_id[a['page_id']];k=b.category(original);category=b.C[k][0]
  related=[original_by_id[pid] for pid in a['related_page_ids']]
  ps=[b.BY[pid] for pid in a['product_asins'] if pid in b.BY][:3]
  topic=a['primary_keyword']
  titles={'answer':f'{topic[0].upper()+topic[1:]}: start here',
          'sources':f'Sources for {topic}',
          'models':f'Model profiles for {topic}',
          'related':f'Related guides for {topic}'}
  toc=''.join('<a href="#'+s['key']+'">'+e(s['heading'])+'</a>' for s in a['sections'])
  body='<div class="wrap breadcrumbs"><a href="/guides/">Guides</a><span>/</span><a href="/categories/'+k+'/">'+e(category)+'</a></div>'
  body+='<section class="article-head wrap"><h1>'+e(a['h1'])+'</h1><div class="article-meta"><span>Research-based guide</span><span>Revised December 17, 2026</span><span>No hands-on testing</span></div>'+b.disclosure()+'</section>'
  body+='<div class="article-layout wrap"><article class="prose article-copy" data-editorial-page="'+a['page_id']+'">'
  body+='<section class="quick-answer" aria-label="Quick answer"><h2 data-heading-key="answer">'+e(titles['answer'])+'</h2><p>'+e(a['quick_answer'])+'</p></section>'
  body+='<details class="mobile-toc"><summary>In this guide</summary><nav aria-label="Article sections">'+toc+'</nav></details>'
  for i,s in enumerate(a['sections']):
   body+=''.join('<span id="'+anchor+'" class="legacy-anchor" aria-hidden="true"></span>' for anchor in s['legacy_anchors'])
   body+='<section id="'+s['key']+'"><h2 data-heading-key="'+s['key']+'">'+e(s['heading'])+'</h2>'+''.join('<p>'+e(p)+'</p>' for p in s['paragraphs'])
   if i==1 and ps:
    body+='<p class="context-links">Model context: '+' · '.join('<a href="'+b.purl(p)+'">'+e(p['name'])+'</a>' for p in ps[:2])+'</p>'
   if i==3:
    body+='<p class="context-links">Read next: '+' · '.join('<a href="'+x['url']+'">'+e(x['title'])+'</a>' for x in related[:2])+'</p>'
   body+='</section>'
  body+='<section id="sources" class="source-panel"><h2 data-heading-key="sources">'+e(titles['sources'])+'</h2><p>Manufacturer descriptions identify model features and conditions. They are not a controlled cleaning test. Household checklists are editorial guidance; use the exact model instructions for operation and installation.</p><ul class="sources">'
  body+=''.join('<li><a href="'+e(s['url'],quote=True)+'" rel="noopener" target="_blank">'+e(s['title'].strip())+'</a></li>' for s in a['sources'])+'</ul><a href="/method/">How we research</a></section>'
  # Preserve existing illustrations as optional supporting material, without copying legacy model claims.
  offers=b.holiday_offers(ps)
  if offers:offers=offers.replace('<h2>Compare the fit before the promotion</h2>','<h2 data-heading-key="offers">'+e('Historical offer context for '+topic)+'</h2>')
  body+='<details class="article-appendix"><summary>Topic planning illustration</summary>'+b.article_visual(original,k)+'</details>'+offers
  body+='</article><aside class="toc" aria-label="Guide navigation and evidence"><div class="evidence-summary"><p><strong>Read with the source in view.</strong></p><p>Documentation-based research. No hands-on testing.</p><a href="#sources">Sources and scope</a></div><p>In this guide</p><nav aria-label="Article sections">'+toc+'</nav></aside></div>'
  if ps and a['show_products']:
   body+='<section class="wrap section"><div class="section-head"><h2 data-heading-key="models">'+e(titles['models'])+'</h2></div>'+b.grids(ps)+'</section>'
  body+='<section class="guide-band"><div class="wrap section"><div class="section-head"><h2 data-heading-key="related">'+e(titles['related'])+'</h2></div>'+b.grids(related,'guide')+'</div></section>'
  b.write(a['url'],original['title'],body,original.get('dek',''))


def append_directory_faq(target):
 research=json.loads((ROOT/'research/directory-faq.json').read_text(encoding='utf8'))
 html='<section id="faq" class="wrap section prose directory-faq" aria-labelledby="directory-faq-title"><h2 id="directory-faq-title" data-heading-key="directory-faq">Home-care equipment directory questions</h2>'
 for q in research['questions']:
  sources=' · '.join('<a href="'+escape(url,quote=True)+'"'+(' rel="noopener" target="_blank"' if url.startswith('https:') else '')+'>Source '+str(i+1)+'</a>' for i,url in enumerate(q['sources']))
  html+='<details><summary>'+escape(q['question'])+'</summary><p>'+escape(q['answer'])+'</p><p class="faq-sources">'+sources+'</p></details>'
 html+='</section>'
 path=target/'products/index.html';text=path.read_text(encoding='utf8')
 if 'id="directory-faq-title"' in text:raise ValueError('Directory FAQ already rendered')
 path.write_text(text.replace('</main>',html+'</main>',1),encoding='utf8')


def apply_heading_contract(target):
 """Apply explicit template copy decisions, not aliases accepting old generic headings."""
 intents=json.loads((ROOT/'research/heading-plan-draft.json').read_text(encoding='utf8'))['pages']
 products=json.loads((ROOT/'data/products.json').read_text(encoding='utf8'))
 by_route={'/products/'+p['slug']+'/':p for p in products}
 product_ids={p['asin'] for p in products}
 article_records={a['url']:a for a in json.loads((ROOT/'data/editorial-articles.json').read_text(encoding='utf8'))['articles']}
 pages={}
 global_h1={'/':'Home-care equipment guides for everyday living.','/products/':'Home-care equipment directory','/guides/':'Home-care buying guides','/compare/':'Compare home-care equipment'}
 product_copy={
  'A dated reference for your budget':('price','Historical price context for {model}'),
  'Is the Saros 10R a fit for your home?':('fit','Planning a home for Saros 10R'),
  'Match this model to your home':('decision','Your routine with {model}'),
  'Key benefits to evaluate':('benefits','Where {model} fits your routine'),
  'Key specifications':('specs','{model}: identity and configuration'),
  'Product features':('features','Manufacturer-listed {model} details'),
  'Application & usage scenarios':('usage','Planning daily use of {model}'),
  'Product details & version checks':('details','Choose the correct {model} version'),
  'What’s included':('included','Check the {model} package'),
  'Customer reviews':('reviews','Reading feedback about {model}'),
  'Frequently asked questions':('faq','Questions about {model}'),
  'Read this profile with context':('scope','Research context for {model}'),
  'Related products to compare':('alternatives','Alternatives to {model}'),
  'Guides for your decision':('guides','Buying context for {model}'),
  'Check the exact offer before you buy':('purchase','Confirm the {model} offer')}
 home_copy=dict(zip(['start','topics','guides','finder','models','method'],['Start your home-care equipment research','Find home-care equipment by task','Home-care equipment buying decisions','Choose your home-care equipment reading route','Home-care equipment model profiles','How we research home-care equipment']))
 directory_groups=['Robot vacuum profiles','Wet-dry floor-care equipment','Laundry washers and dryers','Robot lawn mower profiles','Pool cleaners and surface skimmers','Window-cleaning robots','Dishwashers for different kitchens']
 trust={'/method/':['Start with the job','Separate facts from performance','Keep variants separate','Explain commercial relationships','Understand this edition','Sources and updates'],
        '/privacy/':['Browsing this site','Your comparison list','External websites','Preview access'],
        '/disclosure/':['Our affiliate links','Your purchase','Our content']}
 for path in sorted(target.rglob('*.html')):
  relative=path.relative_to(target).as_posix()
  if relative in ['404.html','404/index.html']:continue
  route='/' if relative=='index.html' else '/'+relative.removesuffix('index.html')
  intent=intents[route];text=path.read_text(encoding='utf8');items={}
  if route in article_records:
   a=article_records[route]
   h1=a['h1']
   topic=a['primary_keyword']
   items={'answer':f'{topic[0].upper()+topic[1:]}: start here',**{s['key']:s['heading'] for s in a['sections']},'sources':f'Sources for {topic}'}
   article_products=[p for p in products if p['asin'] in a['product_asins']][:3]
   if any(p.get('seasonal_offer') and p.get('offer_snapshot',{}).get('checked_at')=='2026-11-27' for p in article_products):items['offers']='Historical offer context for '+topic
   if a['show_products'] and any(pid in product_ids for pid in a['product_asins']):items['models']=f'Model profiles for {topic}'
   items['related']=f'Related guides for {topic}'
  else:
   h1=global_h1.get(route)
   if route.startswith('/categories/'):
    cat=route.split('/')[2];label=LABELS[cat];h1=label[0].upper()+label[1:]+' guides'
   if h1 is None:h1=unescape(re.search(r'<h1[^>]*>(.*?)</h1>',text,re.S)[1])
   # Expectations come from authored template decisions and source data, never from observed HTML.
   if route in by_route:
    p=by_route[route];keys=[]
    if p.get('offer_snapshot'):keys.append('price')
    if p['slug']=='roborock-saros-10r':keys.append('fit')
    if p.get('decision_rows'):keys.append('decision')
    keys+=['benefits','specs','features','usage','details','included','reviews','faq','scope','alternatives','guides','purchase']
    patterns={key:pattern for key,pattern in product_copy.values()}
    items={key:patterns[key].format(model=p['name']) for key in keys}
   elif route.startswith('/categories/'):
    items=dict(zip(['checks','reading','routine','models'],[label.capitalize()+' fit checks',label.capitalize()+' buying questions','Life with a '+label,label.capitalize()+' model profiles']))
   elif route=='/':items=home_copy.copy()
   elif route=='/products/':
    items={f'category-{i}':title for i,title in enumerate(directory_groups)}
    items['reading']='Buying guides for home-care equipment'
    if any(p.get('seasonal_offer') and p.get('offer_snapshot',{}).get('checked_at')=='2026-11-27' for p in products):items['promotion']='Compare home-care equipment before a promotion'
    items['directory-faq']='Home-care equipment directory questions'
   elif route=='/guides/':items={f'topic-{i}':name+' buying guides' for i,name in enumerate(['Robot vacuums','Floor care','Laundry','Lawn care','Pool care','Window care','Dishwashers'])}
   elif route in trust:items={f'section-{i}':heading for i,heading in enumerate(trust[route])}
   elif route=='/compare/':items={}
   text=re.sub(r'<h1[^>]*>.*?</h1>',lambda _:'<h1>'+escape(h1)+'</h1>',text,count=1,flags=re.S)
   counter=[0]
   def replace_heading(match):
    attrs,inner=match.groups();old=unescape(re.sub('<[^>]*>','',inner)).strip();old=' '.join(old.split())
    i=counter[0];counter[0]+=1
    key='section-'+str(i);new=old
    if route in by_route:
     if old not in product_copy:raise ValueError('Unplanned product heading: '+old)
     key,pattern=product_copy[old];new=pattern.format(model=by_route[route]['name'])
    elif route.startswith('/categories/'):
     key=['checks','reading','routine','models'][i]
     new=[label.capitalize()+' fit checks',label.capitalize()+' buying questions','Life with a '+label,label.capitalize()+' model profiles'][i]
    elif route=='/':
     key=['start','topics','guides','finder','models','method'][i]
     new=home_copy[key]
    elif route=='/products/':
     key='category-'+str(i) if i<7 else 'reading' if i==7 else 'promotion' if old=='Compare the fit before the promotion' else 'directory-faq'
     new=directory_groups[i] if i<7 else 'Buying guides for home-care equipment' if i==7 else 'Compare home-care equipment before a promotion' if old=='Compare the fit before the promotion' else old
    elif route=='/guides/':key='topic-'+str(i);new=old+' buying guides'
    if key not in items or items[key]!=new:raise ValueError('Unexpected heading outside authored plan: '+route+' '+key)
    attrs=re.sub(r'\sdata-heading-key="[^"]*"','',attrs)
    return '<h2'+attrs+' data-heading-key="'+key+'">'+escape(new)+'</h2>'
   text=re.sub(r'<h2\b([^>]*)>(.*?)</h2>',replace_heading,text,flags=re.S)
  plan={'primary_keyword':intent['keyword'],'page_type':intent['page_type'],'h1':h1,'h2':items,
    'h2_variants':[{'phrase':heading,'reason':'Explicit module copy retaining the model, category or differentiated task; legal/trust headings retain their real purpose.'} for heading in items.values()],
    'status':'implemented_local_pending_final_page_approval'}
  pages[route]=plan
  path.write_text(text,encoding='utf8')
 (ROOT/'data/implemented-heading-plan.json').write_text(json.dumps({'scope':'Local review build; metadata unchanged','pages':pages},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
