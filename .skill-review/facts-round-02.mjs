const task=await useTaskSpace('Tendwell verified facts review');
const page=task.page('p1');
const fs=await import('node:fs/promises');
await page.cdp('Network.enable');
await page.cdp('Network.setCacheDisabled',{cacheDisabled:true});
const products=JSON.parse(await fs.readFile('H:/codex/hellotendwell/data/products.json','utf8'));
const states=[];
await page.cdp('Emulation.setDeviceMetricsOverride',{width:390,height:1000,deviceScaleFactor:1,mobile:false});
for(const p of products){
 await page.goto('http://127.0.0.1:20845/products/'+p.slug+'/');
 await page.evaluate(()=>document.fonts.ready);
 const state=await page.evaluate(()=>({viewport:innerWidth,overflow:document.documentElement.scrollWidth>innerWidth,summaryWords:document.querySelector('.product-fit-intro').textContent.trim().split(/\s+/).length,facts:document.querySelectorAll('#product-hero [data-fact-id]').length,robots:document.querySelector('meta[name=robots]').content,imageLoaded:document.querySelector('.detail-art img').complete&&document.querySelector('.detail-art img').naturalWidth>0}));
 states.push({asin:p.asin,...state});
}
const pictures=[];
for(const [name,path] of [['saros','products/roborock-saros-10r/'],['maxv','products/roborock-qrevo-maxv/'],['pending','products/midea-heat-pump-dryer/'],['directory','products/']]){
 // Resolve the pending model from protected data rather than guessing its slug.
 const route=name==='pending'?'products/'+products.find(p=>p.asin==='B0BJ6ZCHWX').slug+'/':path;
 for(const width of [1440,768,390]){
  await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});
  await page.goto('http://127.0.0.1:20845/'+route);
  await page.evaluate(()=>document.fonts.ready);
  await page.screenshot({path:`H:/codex/hellotendwell/screenshots/after/facts-${name}-${width}.png`,fullPage:true});
  pictures.push({name,width,route,...await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth}))});
 }
}
await fs.writeFile('H:/codex/hellotendwell/reports/build/facts-browser.json',JSON.stringify({states,pictures},null,2));
console.log({models:states.length,overflow:states.filter(s=>s.overflow),pending:states.filter(s=>!s.facts).map(s=>s.asin),badSummaries:states.filter(s=>s.facts&&!(s.summaryWords>=45&&s.summaryWords<=65)),imageFailures:states.filter(s=>!s.imageLoaded),pictures});
console.log(await page.snapshot());
