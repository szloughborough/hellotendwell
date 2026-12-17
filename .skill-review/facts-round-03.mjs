const task=await useTaskSpace('Tendwell verified facts review');
const page=task.page('p1');
const fs=await import('node:fs/promises');
await page.cdp('Network.enable');
await page.cdp('Network.setCacheDisabled',{cacheDisabled:true});
for(const [name,path] of [['saros','products/roborock-saros-10r/'],['maxv','products/roborock-qrevo-maxv/'],['pending','products/midea-4-4-cu-ft-heat-pump-dryer/'],['directory','products/']]){
 for(const width of [1440,768,390]){
  await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});
  await page.goto('http://127.0.0.1:20846/'+path);
  await page.evaluate(()=>document.fonts.ready);
  await page.screenshot({path:`H:/codex/hellotendwell/screenshots/before/facts-${name}-${width}.png`,fullPage:true});
 }
}
await page.cdp('Emulation.setDeviceMetricsOverride',{width:1440,height:1000,deviceScaleFactor:1,mobile:false});
await page.goto('http://127.0.0.1:20845/products/roborock-qrevo-maxv/');
await page.screenshot({path:'H:/codex/hellotendwell/screenshots/after/facts-maxv-hero-1440.png'});
await page.cdp('Emulation.setDeviceMetricsOverride',{width:390,height:1000,deviceScaleFactor:1,mobile:false});
await page.goto('http://127.0.0.1:20845/products/roborock-saros-10r/');
await page.screenshot({path:'H:/codex/hellotendwell/screenshots/after/facts-saros-hero-390.png'});
await page.goto('http://127.0.0.1:20845/products/midea-4-4-cu-ft-heat-pump-dryer/');
await page.screenshot({path:'H:/codex/hellotendwell/screenshots/after/facts-pending-hero-390.png'});
await page.goto('http://127.0.0.1:20845/products/');
console.log(await page.snapshot());
