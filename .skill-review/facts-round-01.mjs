const task=await createTaskSpace('Tendwell verified facts review');
const page=task.page('p1');
await page.cdp('Network.enable');
await page.cdp('Network.setCacheDisabled',{cacheDisabled:true});
await page.cdp('Emulation.setDeviceMetricsOverride',{width:1440,height:1000,deviceScaleFactor:1,mobile:false});
await page.goto('http://127.0.0.1:20845/products/roborock-saros-10r/');
console.log(await page.snapshot());
