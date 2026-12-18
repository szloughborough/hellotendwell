const task=await useTaskSpace('Tendwell full editorial QA');const page=task.page('p1');
await page.cdp('Emulation.setDeviceMetricsOverride',{width:390,height:1000,deviceScaleFactor:1,mobile:false});
await page.goto('http://127.0.0.1:20845/products/homelabs-18-inch-built-in-dishwasher/');await page.evaluate(()=>document.fonts.ready);
await page.screenshot({path:'H:/codex/hellotendwell/.skill-review/model-media-mobile-check.png'});
console.log(await page.snapshot());
