const task=await taskSpace(18),page=task.page('p1'),fs=await import('node:fs/promises');
const root='H:/codex/hellotendwell/screenshots/before';
async function capture(name,width){
 const m=await page.cdp('Page.getLayoutMetrics');const height=Math.ceil(m.cssContentSize.height),contentWidth=Math.round(m.cssContentSize.width);const parts=[];
 for(let y=0;y<height;y+=6000){const h=Math.min(6000,height-y);const shot=await page.cdp('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y,width:contentWidth,height:h,scale:1}});const file=`${root}/.tiles/${name}-${width}-${y}.png`;await fs.mkdir(`${root}/.tiles`,{recursive:true});await fs.writeFile(file,Buffer.from(shot.data,'base64'));parts.push({file,y});}
 await fs.writeFile(`${root}/.tiles/${name}-${width}.json`,JSON.stringify({name,width,contentWidth,height,parts}));
}


console.log(await page.snapshot());
await page.goto('http://127.0.0.1:8765/compare/');await page.waitForSelector('[data-remove]');
for(const width of [1440,768,390]){await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await capture('compare-selected',width);}
console.log(await page.snapshot());
