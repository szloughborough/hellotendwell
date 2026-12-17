const task = await createTaskSpace('Tendwell editorial reading review');
const page = task.page('p1');
await page.cdp('Emulation.setDeviceMetricsOverride',{width:1440,height:1000,deviceScaleFactor:1,mobile:false});
await page.goto('http://127.0.0.1:20845/blog/best-robot-vacuum/');
console.log(await page.snapshot());
help('page.screenshot');
