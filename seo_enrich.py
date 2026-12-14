"""Enrich the public release with evidence-bounded metadata."""
import json,re,html
from pathlib import Path
from datetime import datetime
import xml.etree.ElementTree as ET

def enrich(root,base):
 d=root/'dist';articles=json.loads((root/'data/articles.json').read_text(encoding='utf8'));products=json.loads((root/'data/products.json').read_text(encoding='utf8'))
 aa={a['url']:a for a in articles};pp={'/products/'+p['slug']+'/':p for p in products};dates={}
 descriptions={'/':'Compare robot vacuums, pool cleaners and home appliances with research-based buying guides. Check home fit, upkeep and model differences before you buy.', '/method/':'Learn how Tendwell researches home-care products, checks manufacturer sources and explains buying trade-offs. We do not claim hands-on testing or invent ratings.', '/guides/':'Explore research-based home-care buying guides, model comparisons and practical checklists for floors, pools, lawns, laundry, windows and dishwashers.', '/products/':'Compare home-care product profiles by task, brand and catalog budget. Check model specifications, home fit and available purchase links before ordering.'}
 labels={'robots':'robot vacuums','floors':'floor-care machines','laundry':'washers and dryers','lawns':'robot lawn mowers','pools':'robotic pool cleaners','windows':'window cleaning robots','dishes':'dishwashers'}
 def dateval(v):
  for fmt in ['%Y-%m-%d','%B %d, %Y']:
   try:return datetime.strptime(str(v),fmt).date().isoformat()
   except ValueError:pass
  return None
 for f in d.rglob('index.html'):
  rel=f.relative_to(d).as_posix();path='/' if rel=='index.html' else '/'+rel.removesuffix('index.html')
  if path=='/404/':continue
  s=f.read_text(encoding='utf8');a=aa.get(path);p=pp.get(path)
  title=html.unescape(re.search(r'<title>(.*?)</title>',s,re.S)[1]);desc=descriptions.get(path)
  if path=='/':title='Home-Care Buying Guides & Product Comparisons | Tendwell'
  if a:
   title=a.get('seo_title',a['title'])+' | Tendwell'
   desc=a.get('dek','')+' Check fit, upkeep and model limitations before buying.'
  if p:title=p['name']+' Buying Guide | Tendwell';desc='Explore '+p['name']+' specifications, home-fit checks, upkeep, package details and purchase options. Research-based guidance without invented test scores.'
  if path.startswith('/categories/'):
   cat=path.strip('/').split('/')[-1];desc='Compare '+labels.get(cat,cat)+' for your home. Review space, compatibility, upkeep and buying trade-offs, then explore model profiles and related guides.'
  if desc is None:desc=html.unescape(re.search(r'<meta name="description" content="([^"]*)"',s)[1])
  s=re.sub(r'<title>.*?</title>','<title>'+html.escape(title)+'</title>',s,count=1,flags=re.S)
  s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+html.escape(desc,quote=True)+'">',s,count=1)
  image=base+('/assets/guide-'+a['page_id']+'.svg' if a else p.get('image','/assets/products/B0DHCJ571Z.jpg') if p else '/assets/products/B0DHCJ571Z.jpg')
  org={'@type':'Organization','@id':base+'/#organization','name':'Tendwell','url':base+'/'}
  web={'@type':'WebSite','@id':base+'/#website','name':'Tendwell','url':base+'/','publisher':{'@id':base+'/#organization'}}
  page={'@type':'CollectionPage' if path.startswith('/categories/') or path in ['/guides/','/products/'] else 'WebPage','@id':base+path+'#webpage','url':base+path,'name':title,'description':desc,'isPartOf':{'@id':base+'/#website'}}
  graph=[org,web,page]
  if path!='/':
   parts=[('Home','/')]
   if a:parts.append(('Buying guides','/guides/'))
   if p:parts.append(('Products','/products/'))
   parts.append((a['title'] if a else p['name'] if p else title.split(' | ')[0],path))
   graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':base+u} for i,(n,u) in enumerate(parts)]})
  if a:
   article={'@type':'Article','headline':a['title'],'mainEntityOfPage':{'@id':base+path+'#webpage'},'author':{'@id':base+'/#organization'},'publisher':{'@id':base+'/#organization'},'image':image,'citation':[x['url'] for x in a.get('sources',[]) if x.get('url')]}
   modified=dateval(a.get('updated_at'))
   if modified:article['dateModified']=modified;dates[base+path]=modified
   graph.append(article)
  if p:
   graph.append({'@type':'Product','name':p['name'],'url':base+path,'image':image,'brand':{'@type':'Brand','name':p['brand']},'description':desc})
  if page['@type']=='CollectionPage':
   links=list(dict.fromkeys(re.findall(r'href="((?:/products/|/blog/)[^"#?]+/)"',s)))
   # Preserve the published item order independently of visual section order.
   order={u:i for i,u in enumerate(list(pp)+list(aa))}
   links.sort(key=lambda u:order.get(u,len(order)))
   if links:graph.append({'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'url':base+u} for i,u in enumerate(links)]})
  extra=''.join('<meta property="og:'+k+'" content="'+html.escape(v,quote=True)+'">' for k,v in {'title':title,'description':desc,'url':base+path,'image':image,'type':'article' if a else 'website','site_name':'Tendwell'}.items())
  extra+=''.join('<meta name="twitter:'+k+'" content="'+html.escape(v,quote=True)+'">' for k,v in {'card':'summary_large_image','title':title,'description':desc,'image':image}.items())
  extra+='<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('<','\\u003c')+'</script>'
  f.write_text(s.replace('</head>',extra+'</head>'),encoding='utf8')
 tree=ET.parse(d/'sitemap.xml');ns='{http://www.sitemaps.org/schemas/sitemap/0.9}'
 for u in tree.getroot():
  loc=u.find(ns+'loc').text
  if loc in dates:ET.SubElement(u,ns+'lastmod').text=dates[loc]
 tree.write(d/'sitemap.xml',encoding='utf-8',xml_declaration=True)
 (d/'_redirects').write_text('/blog/ /guides/ 301\n',encoding='utf8')
 with (d/'_headers').open('a',encoding='utf8') as h:h.write('\n/assets/*\n  Cache-Control: public, max-age=3600, must-revalidate\n')
