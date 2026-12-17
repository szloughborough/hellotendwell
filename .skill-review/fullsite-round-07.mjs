const task=await useTaskSpace('Tendwell full editorial QA');const page=task.page('p1');
await page.cdp('Network.enable');await page.cdp('Network.setCacheDisabled',{cacheDisabled:true});
const routes=[['home','/'],['directory','/products/'],['category','/categories/robots/'],['article','/blog/best-robot-vacuum/'],['troubleshooting','/blog/robot-vacuum-not-charging/'],['comparison-guide','/blog/beatbot-vs-aiper/'],['product','/products/roborock-saros-10r/'],['pending-product','/products/midea-4-4-cu-ft-heat-pump-dryer/'],['shortlist','/compare/'],['method','/method/'],['privacy','/privacy/'],['404','/404/']];
for(const [name,path] of routes){for(const width of [1440,768,390]){
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});
 await page.goto('http://127.0.0.1:20845'+path);await page.evaluate(()=>document.fonts.ready);
 await page.screenshot({path:`H:/codex/hellotendwell/screenshots/after/final-${name}-${width}.png`,fullPage:true});
}}
console.log({afterScreenshots:36});
console.log(await page.snapshot());
