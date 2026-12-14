const task=await taskSpace(19),page=task.page('p1'),fs=await import('node:fs/promises');
for(const width of [1440,768,390]){
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await page.goto('http://127.0.0.1:8765/');await page.evaluate(()=>document.fonts.ready);
 if(await page.evaluate(()=>!!document.querySelector('[data-choice="no"]')))await page.click('[data-choice="no"]');
 const shot=await page.cdp('Page.captureScreenshot',{format:'png'});await fs.writeFile(`H:/codex/hellotendwell/screenshots/after/components/02-header-hero-${width}.png`,Buffer.from(shot.data,'base64'));
}
await page.click('.menu-toggle');console.log(await page.snapshot());await page.keyboard.press('Escape');
console.log(await page.evaluate(()=>({menu:document.querySelector('.menu-toggle').getAttribute('aria-expanded'),fonts:document.fonts.check('18px "Source Sans 3"'),overflow:document.documentElement.scrollWidth>innerWidth})));
