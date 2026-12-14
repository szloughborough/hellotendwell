const task=await taskSpace(18),page=task.page('p2'),fs=await import('node:fs/promises'),out=[];
for(const path of ['/guides/','/blog/best-robot-vacuum-for-pet-hair/','/products/dreame-x50-ultra/']){
await page.goto('http://127.0.0.1:8765'+path);
out.push({path,...await page.evaluate(()=>({visible:document.visibilityState,cardLabels:[...document.querySelectorAll('.card-body .eyebrow')].slice(0,3).map(e=>({text:e.textContent,color:getComputedStyle(e).color,bg:getComputedStyle(e.closest('.product-card')).backgroundColor,font:getComputedStyle(e).fontSize})),headings:[...document.querySelectorAll('h1,h2,h3')].slice(0,8).map(e=>e.tagName+': '+e.textContent.trim()),css:[...document.styleSheets].map(s=>s.href),imgs:[...document.images].slice(0,5).map(e=>({src:e.src,complete:e.complete,natural:e.naturalWidth,loading:e.loading}))}))});
}
await fs.writeFile('H:/codex/hellotendwell/.design-review/browser-b-extra.json',JSON.stringify(out,null,2));console.log(out);
await page.close();
