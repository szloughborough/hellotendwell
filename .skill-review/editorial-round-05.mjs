const task=await useTaskSpace('Tendwell editorial reading review');
const page=task.page('p1');
await page.cdp('Emulation.setDeviceMetricsOverride',{width:390,height:1000,deviceScaleFactor:1,mobile:false});
await page.goto('http://127.0.0.1:20845/blog/roborock-saros-10r-robot-vacuum/');
console.log(await page.evaluate(async()=>({loadedStyles:[...document.styleSheets].map(s=>({href:s.href,rules:s.cssRules.length,readingRules:[...s.cssRules].filter(r=>r.cssText.includes('reading-brief')).map(r=>r.cssText)})),display:getComputedStyle(document.querySelector('.reading-route li')).display,border:getComputedStyle(document.querySelector('.reading-brief')).borderTop,fetchHasRules:(await(await fetch('/assets/style.css',{cache:'reload'})).text()).includes('.reading-brief')})));
