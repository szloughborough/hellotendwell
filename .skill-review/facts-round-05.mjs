const task=await useTaskSpace('Tendwell verified facts review');
const page=task.page('p1');
await page.cdp('Emulation.setDeviceMetricsOverride',{width:1440,height:1000,deviceScaleFactor:1,mobile:false});
await page.goto('https://www.amazon.com/dp/B08JWZZ7QG');
console.log(await page.snapshot());
