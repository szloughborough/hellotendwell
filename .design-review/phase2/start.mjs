const task=await taskSpace('Tendwell Evidence Atlas implementation');const page=task.page('p1');
await page.goto('http://127.0.0.1:8765/method/');
await page.cdp('Emulation.setDeviceMetricsOverride',{width:1440,height:900,deviceScaleFactor:1,mobile:false});
await page.evaluate(()=>document.fonts.ready);
await page.screenshot({path:'H:/codex/hellotendwell/screenshots/after/components/01-tokens-1440.png'});
console.log({spaceId:task.spaceId});console.log(await page.snapshot());
