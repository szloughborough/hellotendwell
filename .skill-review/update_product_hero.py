from pathlib import Path
p=Path(__file__).resolve().parents[1]/'build.py'
s=p.read_text(encoding='utf8')
replacements={
 '<div class="detail-art">{image(p,lazy=False)}<p class="small-note">Product image. Confirm the selected variant on Amazon.</p></div>':'<div class="detail-art"><a class="single-product-image" href="{E(p["image"])}" target="_blank" rel="noopener" aria-label="Open image of {E(p["name"])}">{image(p,lazy=False)}</a><p class="small-note">One product image available. Open the full image; confirm the selected variant on Amazon.</p></div>',
 '<p class="product-fit-intro">{E(fit)}</p><p class="small-note">Source-based buying check, not a measured performance verdict.</p>':'<p class="product-fit-intro">{E(fit)}</p>{fact_list(p)}<p class="small-note">Source-based buying check, not a measured performance verdict.</p>'}
for old,new in replacements.items():
 assert s.count(old)==1,old
 s=s.replace(old,new)
p.write_text(s,encoding='utf8',newline='\n')
