const task=await taskSpace(18),page=task.page('p1'),fs=await import('node:fs/promises');
const root='H:/codex/hellotendwell/screenshots/before';
await page.cdp('Emulation.setDeviceMetricsOverride',{width:390,height:900,deviceScaleFactor:1,mobile:false});
await page.goto('http://127.0.0.1:8765/guides/');
await page.evaluate(async()=>{await Promise.all([...document.images].map(im=>{im.loading='eager';return im.decode().catch(()=>{});}));});
const m=await page.cdp('Page.getLayoutMetrics');console.log(m);
const shot=await page.cdp('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width:390,height:m.cssContentSize.height,scale:1}});
await fs.writeFile(root+'/guides-390.png',Buffer.from(shot.data,'base64'));
console.log({done:true});
