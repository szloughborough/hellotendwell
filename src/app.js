(() => {
  'use strict';
  const $ = s => document.querySelector(s);
  const all = s => [...document.querySelectorAll(s)];
  const key = 'home-handled-comparison-v1';
  let saved=[];
  try {const value=JSON.parse(localStorage.getItem(key)||'[]');if(Array.isArray(value)) saved=value.filter(x=>typeof x==='string'&&/^B[A-Z0-9]{9}$/.test(x)).slice(0,3);} catch {}
  const announce = text => {$('#notice').textContent=text;setTimeout(()=>{$('#notice').textContent='';},3500);};
  const persist = () => {try{localStorage.setItem(key,JSON.stringify(saved));}catch{announce('Your browser could not save the comparison between pages.');}};
  function sync(){all('.compare-btn').forEach(b=>{const yes=saved.includes(b.dataset.asin);b.setAttribute('aria-pressed',String(yes));b.textContent=yes?'Added · remove':'+ Compare';const name=b.closest('.product-card')?.querySelector('h2,h3')?.textContent||document.querySelector('h1')?.textContent||'product';b.setAttribute('aria-label',`${yes?'Remove':'Add'} ${name} ${yes?'from':'to'} comparison`);});$('#compare-tray').hidden=!saved.length||!!$('#comparison');$('#compare-count').textContent=`${saved.length} of 3 selected`;}
  all('.compare-btn').forEach(b=>b.addEventListener('click',()=>{const id=b.dataset.asin;if(saved.includes(id))saved=saved.filter(x=>x!==id);else if(saved.length<3)saved.push(id);else return announce('Your comparison has three products. Remove one to add another.');persist();sync();}));
  $('#clear-compare').addEventListener('click',()=>{saved=[];persist();sync();renderCompare();($('#comparison')?$('#main'):all('.compare-btn').find(b=>b.getClientRects().length)||$('#main')).focus();});
  const menu=$('.menu-toggle');menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));$('#main-nav').classList.toggle('open',open);});
  document.addEventListener('keydown',e=>{if(e.key==='Escape'){const nav=$('#main-nav'),returnFocus=menu.getAttribute('aria-expanded')==='true'&&nav.contains(document.activeElement);menu.setAttribute('aria-expanded','false');nav.classList.remove('open');if(returnFocus)menu.focus();}});
  const form=$('.filters');
  if(form){
    const type=form.dataset.kind;const cards=all(type==='products'?'.product-card':'.guide-card');
    function filter(){let count=0;const search=$('#search').value.trim().toLowerCase();const cat=$('#category').value;const budget=$('#budget')?.value;const brand=$('#brand')?.value;
      cards.forEach(c=>{const n=Number(c.dataset.price);const priceMatch=!budget||(budget==='300'&&n>=300&&n<500)||(budget==='500'&&n>=500&&n<1000)||(budget==='1000'&&n>=1000);const show=(!search||c.dataset.search.includes(search))&&(!cat||c.dataset.cat===cat)&&(!brand||c.dataset.brand===brand)&&priceMatch;c.hidden=!show;if(show)count++;});
      $('#result-count').textContent=`${count} ${type==='products'?'products':'guides'} shown`;$('#empty-state').hidden=count!==0;
      all('[data-guide-group]').forEach(group=>{const visible=[...group.querySelectorAll('.guide-card')].filter(c=>!c.hidden).length;group.hidden=visible===0;group.querySelector('.guide-group-heading span').textContent=`${visible} guides`;});
      all('[data-product-group]').forEach((group,index)=>{const visible=[...group.querySelectorAll('.product-card')].filter(c=>!c.hidden).length;group.hidden=visible===0;group.querySelector('summary>span').textContent=`${visible} profiles`;group.open=!!(search||cat||budget||brand)||index===0;});
    }
    const preset=new URLSearchParams(location.search).get('category');
    if(preset&&[...$('#category').options].some(o=>o.value===preset))$('#category').value=preset;
    form.addEventListener('input',filter);form.addEventListener('change',filter);form.addEventListener('reset',()=>setTimeout(filter,0));filter();
  }
  const safe=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  let products;
  async function renderCompare(focusIndex){const target=$('#comparison');if(!target)return;
    const restoreFocus=()=>{if(!Number.isInteger(focusIndex))return;const buttons=all('[data-remove]');(buttons[Math.min(focusIndex,buttons.length-1)]||$('#reset-comparison')||$('#main')).focus();};
    if(!saved.length){target.innerHTML='<div class="empty-comparison"><h2>Your shortlist starts here.</h2><p>Choose “+ Compare” on a product card to add up to three products.</p></div>';restoreFocus();return;}
    target.setAttribute('aria-busy','true');target.innerHTML='<p role="status">Loading your selected product profiles…</p>';
    try{if(!products){const response=await fetch('/assets/products.json');if(!response.ok)throw new Error();products=await response.json();}
      const selected=saved.map(id=>products.find(p=>p.asin===id)).filter(Boolean);
      if(!selected.length){target.innerHTML='<div class="empty-comparison"><h2>These profiles are no longer in this edition.</h2><p>Clear the old selection and choose products from the directory.</p><button class="reset" id="reset-comparison">Clear old selection</button></div>';$('#reset-comparison').onclick=()=>{saved=[];persist();sync();renderCompare(0);};return;}
      const dimensions=[['US listing / ASIN',p=>safe(p.asin)],['Catalog budget range',p=>p.budget_snapshot<500?'$300–499':p.budget_snapshot<1000?'$500–999':'$1,000+'],['Snapshot date',p=>safe(p.price_date)],['Catalog-listed configuration',p=>safe(p.catalog_title)],['Evidence scope',()=> 'Catalog profile; no hands-on test.'],['Checks still to confirm',p=>'<ul>'+p.checks.map(t=>`<li>${safe(t)}</li>`).join('')+'</ul>']];
      target.innerHTML=`<div class="comparison-toolbar"><p><strong>${selected.length} of 3 products selected</strong><br>Read the same buying question across each model.</p>${selected.length<3?'<a class="text-link" href="/products/">Add another product</a>':'<span class="small-note">Three-product limit reached. Remove one to change your shortlist.</span>'}<button id="reset-comparison">Clear selection</button></div><p class="small-note">Checks are shared by category; this comparison does not measure performance.</p><div class="comparison-board" style="--compare-count:${selected.length}"><div class="compare-models"><p class="compare-corner">Your shortlist</p>${selected.map(p=>`<section class="compare-model">${p.image?`<img src="${safe(p.image)}" alt="${safe(p.name)}" width="400" height="400">`:'<p class="media-unavailable">Product photo unavailable</p>'}<h2><a href="/products/${safe(p.slug)}/">${safe(p.name)}</a></h2><p class="record-scope">${safe(p.category_label)}</p><a class="text-link" href="/products/${safe(p.slug)}/">Read profile</a><button data-remove="${p.asin}" aria-label="Remove ${safe(p.name)} from comparison">Remove</button></section>`).join('')}</div>${dimensions.map(([label,value])=>`<section class="compare-dimension"><h3>${label}</h3>${selected.map(p=>`<div class="compare-value"><strong>${safe(p.name)}</strong>${value(p)}</div>`).join('')}</section>`).join('')}</div><div class="comparison-scope"><strong>Shared checks, not measured differences.</strong><p>Products in the same category can share these checks. Catalog descriptions identify the listing; they do not establish comparative performance. Follow each exact model’s manual.</p></div>`;
      $('#reset-comparison').onclick=()=>{saved=[];persist();sync();renderCompare(0);};
      all('[data-remove]').forEach((b,index)=>b.addEventListener('click',()=>{saved=saved.filter(x=>x!==b.dataset.remove);persist();sync();renderCompare(index);}));
    }catch{target.innerHTML='<p>We couldn’t load the comparison. Your saved selection is still available.</p><button class="reset" id="retry-comparison">Try loading again</button>';$('#retry-comparison').onclick=()=>renderCompare(0);}finally{target.removeAttribute('aria-busy');restoreFocus();}
  }
  all('[data-chore]').forEach(button=>button.addEventListener('click',()=>{
    all('[data-chore]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
    all('.situation-panel').forEach(p=>p.hidden=p.id!=='situations-'+button.dataset.chore);
    $('#finder-hint').hidden=true;
  }));
  all('[data-situation]').forEach(button=>button.addEventListener('click',()=>{
    const panel=button.closest('.situation-panel');
    [...panel.querySelectorAll('[data-situation]')].forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
    [...panel.querySelectorAll('.finder-result')].forEach(r=>r.hidden=r.id!=='route-'+button.dataset.situation);
  }));
  all('.fit-checks').forEach(panel=>{
    const boxes=[...panel.querySelectorAll('input')];
    const update=()=>{const n=boxes.filter(b=>b.checked).length;panel.querySelector('progress').value=n;panel.querySelector('.check-status').textContent=n===3?'3 of 3 checked — confirm the exact offer and return terms next.':`${n} of 3 checked — ${3-n} still to confirm.`;};
    boxes.forEach(b=>b.addEventListener('change',update));
    panel.querySelector('.reset-checks').addEventListener('click',()=>{boxes.forEach(b=>b.checked=false);update();});
  });
  sync();renderCompare();
})();
