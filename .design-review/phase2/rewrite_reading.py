from pathlib import Path
import ast
p=Path('build.py');s=p.read_text(encoding='utf8')
def replace(name,body):
 global s
 node=next(n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name==name);lines=s.splitlines(keepends=True)
 s=''.join(lines[:node.lineno-1])+body.strip()+'\n\n'+''.join(lines[node.end_lineno:])
replace('articles',r'''def articles():
 for a in A:
  k=category(a);c=C[k];secs=a['sections'];related=[GUIDE_BY_ID[x] for x in GUIDE_ROUTES[a['page_id']]]
  exact=[BY[x] for x in a.get('product_asins',[]) if x in BY];ps=exact[:3]
  contents=''.join(f'<a href="#section-{i}">{E(sec["heading"])}</a>' for i,sec in enumerate(secs))
  body=f'<div class="wrap breadcrumbs"><a href="/guides/">Guides</a><span>/</span><a href="/categories/{k}/">{c[0]}</a></div><section class="article-head wrap"><h1>{E(a["title"])}</h1><p class="lead">{E(a.get("dek",""))}</p><div class="article-meta"><span>Research-based guide</span><span>Updated {E(a.get("updated_at","October 26, 2026"))}</span><span>No hands-on testing</span></div>{disclosure()}</section>'
  body+='<div class="article-layout wrap"><article class="prose article-copy">'
  body+='<section class="quick-answer" aria-label="Quick answer"><h2>The short answer</h2><p>'+E(a.get('dek',''))+'</p><ul>'+''.join('<li><a href="#section-'+str(i)+'">'+E(sec['heading'])+'</a></li>' for i,sec in enumerate(secs[:3]))+'</ul></section>'
  body+='<div class="scope-inline"><span>'+str(len(a.get('sources',[])))+' source links · research, not a product test</span><a href="#sources">Check sources & scope</a></div><details class="mobile-toc"><summary>In this guide</summary><nav aria-label="Article sections">'+contents+'</nav></details>'
  if a.get('decision_rows'):body+='<section><h2>'+E(a.get('decision_title','Choose for your home'))+'</h2>'+decision_table(a['decision_rows'])+'</section>'
  for i,sec in enumerate(secs):
   body+=f'<section id="section-{i}"><h2>{E(sec["heading"])}</h2>'+''.join('<p>'+E(t)+'</p>' for t in sec.get('paragraphs',[]))
   if sec.get('bullets'):body+='<ul>'+''.join('<li>'+E(t)+'</li>' for t in sec['bullets'])+'</ul>'
   if sec.get('internal_links'):body+='<p class="context-links">'+' · '.join('<a href="'+E(link['url'])+'">'+E(link['label'])+'</a>' for link in sec['internal_links'])+'</p>'
   body+='</section>'
  body+='<section class="source-panel" id="sources"><h2>Sources & scope</h2><p>We use manufacturer information to describe stated features. It does not prove real-world performance or make every version equivalent. Confirm current US specifications and the exact bundle before buying.</p><ul class="sources">'+''.join('<li><a href="'+E(source['url'])+'" rel="noopener" target="_blank">'+E(source['title'])+'</a></li>' for source in a.get('sources',[]))+'</ul><a href="/method/">Read our research approach</a></section>'
  region,context,source,source_label=REGIONAL_CONTEXT[k]
  body+='<details class="article-appendix"><summary>Illustrative household scenario</summary><section class="regional-context"><h2>'+E(region)+'</h2><p>'+E(context)+'</p><p class="small-note">An illustrative household scenario, not a local product test. Conditions vary by home and season.</p>'
  if source:body+='<a href="'+source+'" rel="noopener" target="_blank">'+E(source_label)+'</a>'
  if ps and a.get('show_products',True):
   lead=ps[0]
   body+='<figure class="article-product-visual"><a href="'+purl(lead)+'">'+image(lead)+'</a><figcaption>'+E(lead['name'])+' — product reference image, not a photo of testing in this region.</figcaption></figure><p>For the exact model, available source details and version checks, see <a href="'+purl(lead)+'">'+E(lead['name'])+' buying guide</a>. Match its manual to the conditions above before ordering.</p>'
  else:body+='<div class="scenario-steps" role="img" aria-label="Planning sequence: identify the household job, check compatibility, confirm maintenance"><span>1 · Identify the job</span><span>2 · Check compatibility</span><span>3 · Plan upkeep</span></div>'
  body+='</section></details><details class="article-appendix"><summary>Topic illustration</summary>'+article_visual(a,k)+'</details>'+holiday_offers(ps)
  body+='</article><aside class="toc" aria-label="Guide navigation and evidence"><div class="evidence-summary"><p><strong>Know the evidence.</strong></p><p>'+str(len(a.get('sources',[])))+' source links. Research-based, with no hands-on testing.</p><a href="#sources">Sources & scope</a><a href="/method/">How we research</a></div><p>In this guide</p><nav aria-label="Article sections">'+contents+'</nav></aside></div>'
  if ps and a.get('show_products',True):body+='<section class="wrap section"><div class="section-head"><div><h2>Products to research further</h2><p>Check the exact version. These are catalog examples, not a ranked test result.</p></div></div>'+grids(ps)+'</section>'
  body+='<section class="guide-band"><div class="wrap section"><div class="section-head"><h2>Related reading</h2></div>'+grids(related,'guide')+'</div></section>'
  write(aurl(a),a['title'],body,a.get('dek',''))
''')
# Preserve the factual product body and every commercial placement, changing its frame.
node=next(n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name=='products')
lines=s.splitlines(keepends=True);text=''.join(lines[node.lineno-1:node.end_lineno])
old=next(line for line in text.splitlines() if line.startswith('  body=f'))
new='''  scope='Manufacturer sources linked' if e else 'Catalog identity · specifications still to confirm'
  fit=facts[0] if facts else c[4][0]
  body=f'<div class="wrap breadcrumbs"><a href="/products/">Products</a><span>/</span><a href="/categories/{p["category"]}/">{c[0]}</a></div><section class="wrap product-detail" id="product-hero"><div class="detail-art">{image(p,lazy=False)}<p class="small-note">Product image. Confirm the selected variant on Amazon.</p></div><div class="detail-summary"><span class="evidence-tag {"" if e else "pending"}">{E(scope)}</span><h1>{E(p["name"])}</h1><p class="product-fit-intro">{E(fit)}</p><p class="small-note">Source-based buying check, not a measured performance verdict.</p><p class="small-note">Historical catalog range: {band(p)} · {E(p["price_date"])}. This is not a live offer.</p><div class="actions"><a class="button" href="#benefits">Check home fit</a><button class="compare-btn" data-asin="{p["asin"]}" aria-pressed="false">+ Compare</button></div>{disclosure()}<details class="catalog-state"><summary>Price, rating & listing status</summary><dl class="product-metrics"><dt>Rating</dt><dd>Not independently verified</dd><dt>Review count</dt><dd>See current Amazon listing</dd><dt>Current price</dt><dd>Check Amazon for the live price</dd><dt>US ASIN</dt><dd>{E(p["asin"])}</dd></dl>{buy("product_summary")}</details></div></section>'
'''
text=text.replace(old+'\n',new)
# Keep the entire dated-price module, but place it after the research content.
text=text.replace("  snapshot=p.get('offer_snapshot')","  snapshot=p.get('offer_snapshot');price_context=''",1)
start=text.index('  if snapshot:');end=text.index("  body+='<nav",start)
block=text[start:end].replace('body+=','price_context+=')
text=text[:start]+block+text[end:]
nav=next(line for line in text.splitlines() if line.startswith("  body+='<nav"))
text=text.replace(nav,"  body+='<nav class=\"wrap product-jumps\" aria-label=\"Product sections\"><a href=\"#benefits\">Home fit</a><a href=\"#specs\">Specifications & version</a><a href=\"#features\">Evidence</a><a href=\"#related\">Alternatives</a><details><summary>All sections</summary><div>'+''.join(f'<a href=\"#{key}\">{title}</a>' for key,title in [('benefits','Benefits'),('specs','Specifications'),('features','Features'),('usage','Use at home'),('details','Details'),('included','In the box'),('reviews','Reviews'),('faq','FAQ'),('related','Alternatives')])+'</div></details></nav>'")
text=text.replace("</section></article></div>'","</section></article><aside class=\"detail-evidence\"><h2>Read this profile with context</h2><p>Exact US listing: '+E(p['asin'])+'</p><p>'+E(scope)+'. No hands-on testing.</p><a href=\"#features\">Manufacturer sources</a><a href=\"/method/\">Our research approach</a><a href=\"#details\">Check the version</a></aside></div>'")
text=text.replace("  body+='<section class=\"wrap section final-product-cta\"", "  body+=price_context\n  body+='<section class=\"wrap section final-product-cta\"")
s=''.join(lines[:node.lineno-1])+text+'\n'+''.join(lines[node.end_lineno:])
p.write_text(s,encoding='utf8')
