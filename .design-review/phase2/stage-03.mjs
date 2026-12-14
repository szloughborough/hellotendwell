const task=await taskSpace(19),page=task.page('p1'),fs=await import('node:fs/promises');
const root='H:/codex/hellotendwell/screenshots/after/components';
for(const [name,path] of [['products','/products/'],['guides','/guides/'],['category','/categories/robots/']])for(const width of [1440,768,390]){
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await page.goto('http://127.0.0.1:8765'+path);await page.evaluate(()=>document.fonts.ready);
 if(await page.evaluate(()=>!document.querySelector('#compare-tray').hidden))await page.click('#clear-compare');
 const shot=await page.cdp('Page.captureScreenshot',{format:'png'});await fs.writeFile(`${root}/03-${name}-${width}.png`,Buffer.from(shot.data,'base64'));
}
await page.goto('http://127.0.0.1:8765/guides/');await page.fill('#search','no-such-guide-xyz');
console.log(await page.evaluate(()=>({empty:!document.querySelector('#empty-state').hidden,visibleGroups:[...document.querySelectorAll('[data-guide-group]')].filter(x=>!x.hidden).length,count:document.querySelector('#result-count').textContent})));
await page.click('button[type="reset"]');await page.waitForFunction(()=>document.querySelector('#result-count').textContent==='50 guides shown');
await page.selectOption('#category','pools');console.log(await page.evaluate(()=>({groups:[...document.querySelectorAll('[data-guide-group]')].filter(x=>!x.hidden).map(x=>x.dataset.guideGroup)})));
await page.goto('http://127.0.0.1:8765/products/');
await page.click('.compare-btn >> nth=0');await page.click('.compare-btn >> nth=1');await page.click('.compare-btn >> nth=2');await page.click('.compare-btn >> nth=3');
console.log(await page.evaluate(()=>({count:document.querySelector('#compare-count').textContent,notice:document.querySelector('#notice').textContent})));
await page.goto('http://127.0.0.1:8765/compare/');await page.waitForSelector('[data-remove]');
for(const width of [1440,768,390]){await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});const shot=await page.cdp('Page.captureScreenshot',{format:'png'});await fs.writeFile(`${root}/04-compare-${width}.png`,Buffer.from(shot.data,'base64'));}
console.log(await page.evaluate(()=>({models:document.querySelectorAll('.compare-model').length,trayHidden:document.querySelector('#compare-tray').hidden,overflow:document.documentElement.scrollWidth>innerWidth})));
