const task=await taskSpace(19),page=task.page('p1'),fs=await import('node:fs/promises');
const root='H:/codex/hellotendwell/screenshots/after/components';
await page.goto('http://127.0.0.1:8765/products/');if(await page.evaluate(()=>!document.querySelector('#compare-tray').hidden))await page.click('#clear-compare');
for(const [name,path] of [['article-best','/blog/best-robot-vacuum-for-pet-hair/'],['article-how','/blog/robot-vacuum-not-charging/'],['product','/products/dreame-x50-ultra/']])for(const width of [1440,768,390]){
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await page.goto('http://127.0.0.1:8765'+path);await page.evaluate(()=>document.fonts.ready);
 const shot=await page.cdp('Page.captureScreenshot',{format:'png'});await fs.writeFile(`${root}/05-${name}-${width}.png`,Buffer.from(shot.data,'base64'));
 console.log(await page.evaluate(()=>({path:location.pathname,width:innerWidth,answer:document.querySelector('.quick-answer')?.getBoundingClientRect().top,overflow:document.documentElement.scrollWidth>innerWidth,columns:document.querySelector('.article-layout')?getComputedStyle(document.querySelector('.article-layout')).gridTemplateColumns:null})));
}
await page.click('.catalog-state summary');console.log(await page.evaluate(()=>({open:document.querySelector('.catalog-state').open,affiliateLinks:document.querySelectorAll('[rel~="sponsored"]').length})));
await page.goto('http://127.0.0.1:8765/blog/best-robot-vacuum-for-pet-hair/');await page.click('.mobile-toc summary');
console.log(await page.evaluate(()=>({mobileContents:document.querySelector('.mobile-toc').open,fitCells:[...document.querySelectorAll('.decision-table td')].slice(0,2).map(e=>({label:e.dataset.label,width:e.getBoundingClientRect().width}))})));
