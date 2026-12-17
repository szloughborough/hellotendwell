const task=await useTaskSpace('Tendwell full editorial QA');const page=task.page('p1');
await page.cdp('Network.enable');await page.cdp('Network.setCacheDisabled',{cacheDisabled:true});
for(const [name,path] of [['home','/'],['article','/blog/best-robot-vacuum/']]){for(const width of [1440,390]){
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});
 await page.goto('http://127.0.0.1:20845'+path);await page.evaluate(()=>document.fonts.ready);
 await page.screenshot({path:`H:/codex/hellotendwell/screenshots/after/final-first-${name}-${width}.png`});
}}
await page.goto('http://127.0.0.1:20845/products/');
await page.evaluate(()=>{document.documentElement.style.scrollBehavior='auto';document.querySelector('#faq').scrollIntoView({behavior:'instant'});});
await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
await page.screenshot({path:'H:/codex/hellotendwell/screenshots/after/final-faq-390.png'});
console.log(await page.snapshot());
