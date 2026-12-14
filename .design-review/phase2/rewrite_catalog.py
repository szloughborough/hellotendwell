from pathlib import Path
import ast
p=Path('build.py');s=p.read_text(encoding='utf8')
def replace(name,body):
 global s
 node=next(n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name==name);lines=s.splitlines(keepends=True)
 s=''.join(lines[:node.lineno-1])+body.strip()+'\n\n'+''.join(lines[node.end_lineno:])
replace('card',r'''def card(p,level=3):
 c=C[p['category']];scope='Manufacturer sources linked' if p.get('evidence') else 'Catalog profile · verify specifications'
 return f''' + "'''" + r'''<article class="product-card" data-cat="{p['category']}" data-brand="{E(p['brand'])}" data-price="{p['budget_snapshot']}" data-search="{E((p['name']+' '+c[0]).lower())}"><a class="product-art" href="{purl(p)}" aria-label="View {E(p['name'])} profile">{image(p)}</a><div class="card-body"><div class="card-meta"><span>{E(c[0])}</span><span>{E(p['brand'])}</span></div><h{level}><a href="{purl(p)}">{E(p['name'])}</a></h{level}><p class="card-check">Before choosing: {E(c[4][0])}</p><p class="budget">{band(p)} <span>historical catalog range</span></p><p class="record-scope">{E(scope)}<br>Snapshot: {E(p['price_date'])}</p><div class="card-bottom"><a href="{purl(p)}">Read profile</a><button class="compare-btn" data-asin="{p['asin']}" aria-label="Add {E(p['name'])} to comparison" aria-pressed="false">+ Compare</button></div></div></article>''' + "'''" + r'''
''')
replace('guidecard',r'''def guidecard(a,level=3):
 cat=category(a)
 return f'<article class="guide-card" data-cat="{cat}" data-search="{E((a["title"]+" "+a.get("dek","")).lower())}"><div class="entry-meta"><span>{E(C[cat][0])}</span><span>Research guide</span></div><h{level}><a href="{aurl(a)}">{E(a["title"])}</a></h{level}><p>{E(a.get("dek",""))}</p><a class="read-link" href="{aurl(a)}" aria-label="Read {E(a["title"])}">Read the guide</a></article>'
''')
replace('grids',r'''def grids(items,kind='product',level=3):
 return '<div class="'+('product-grid' if kind=='product' else 'guide-grid')+'">'+''.join(card(x,level) if kind=='product' else guidecard(x,level) for x in items)+'</div>'
''')
replace('directories',r'''def directories():
 body=heading('','Choose your kind of help.','Explore 50 home-care products selected from US catalogs at $300 and up. Compare the fit before checking the current offer.')
 body+='<section class="wrap directory" aria-label="Product directory">'+filters('products')+'<p class="small-note">Budget ranges reflect catalog snapshots from October 24–26, 2026, not current prices. Check the retailer for the exact variant and final total.</p>'+grids(P,level=2)+'</section>'+holiday_offers(P)
 write('/products/','Explore home-care products',body,active='Explore products')
 body=heading('','A little research goes a long way.','Practical buying guides, model comparisons and the questions worth asking before a major home purchase.')
 body+='<section class="wrap guide-directory" aria-label="Buying guide directory"><nav class="group-index" aria-label="Jump to a guide topic">'+''.join('<a href="#guides-'+k+'">'+c[0]+'</a>' for k,c in C.items())+'</nav>'+filters('guides')
 for k,c in C.items():
  aa=[a for a in A if category(a)==k]
  body+='<section class="guide-group" data-guide-group="'+k+'" id="guides-'+k+'"><div class="guide-group-heading"><h2>'+c[0]+'</h2><span>'+str(len(aa))+' guides</span></div><div class="guide-list">'+''.join(guidecard(a) for a in aa)+'</div></section>'
 body+='</section>'
 write('/guides/','Home-care buying guides',body,active='Buying guides')
 for k,c in C.items():
  ps=[p for p in P if p['category']==k];aa=[a for a in A if category(a)==k]
  body=heading('',c[1],c[2])+'<section class="wrap category-intro"><div class="category-image">'+image(BY[c[3]])+'</div><div><h2>Three checks worth making.</h2><ol>'+''.join('<li>'+E(x)+'</li>' for x in c[4])+'</ol><a class="text-link" href="/compare/">Compare your choices</a></div></section>'
  body+='<section class="wrap section category-reading"><div class="section-head"><h2>Read before you buy</h2><a class="text-link" href="/guides/">All guides</a></div>'+grids(aa,'guide')+'</section>'+routine(k)
  body+='<section class="wrap section"><div class="section-head"><h2>Explore the products</h2><span>'+str(len(ps))+' catalog profiles</span></div>'+grids(ps)+'</section>'
  write('/categories/'+k+'/',c[0]+' buying guides & products',body)
''')
replace('decision_table',r'''def decision_table(rows):
 labels=['Your home','What matters','Before you choose']
 return '<div class="decision-table" role="region" aria-label="Home fit checklist"><table><thead><tr>'+''.join('<th scope="col">'+label+'</th>' for label in labels)+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+E(row[0])+'</th>'+''.join('<td data-label="'+labels[i]+'">'+E(v)+'</td>' for i,v in enumerate(row[1:],1))+'</tr>' for row in rows)+'</tbody></table></div>'
''')
p.write_text(s,encoding='utf8')
