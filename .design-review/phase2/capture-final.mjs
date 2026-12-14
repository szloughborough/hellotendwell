const task=await taskSpace(19),page=task.page('p1'),fs=await import('node:fs/promises');
const root='H:/codex/hellotendwell/screenshots/after';await fs.mkdir(root+'/.tiles',{recursive:true});
async function capture(name,width){
 const m=await page.cdp('Page.getLayoutMetrics');const height=Math.ceil(m.cssContentSize.height),contentWidth=Math.round(m.cssContentSize.width),parts=[];
 for(let y=0;y<height;y+=6000){const shot=await page.cdp('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y,width:contentWidth,height:Math.min(6000,height-y),scale:1}});const file=`${root}/.tiles/${name}-${width}-${y}.png`;await fs.writeFile(file,Buffer.from(shot.data,'base64'));parts.push({file,y});}
 await fs.writeFile(`${root}/.tiles/${name}-${width}.json`,JSON.stringify({name,width,contentWidth,height,parts}));
}
await page.goto('http://127.0.0.1:8765/products/');if(await page.evaluate(()=>!document.querySelector('#compare-tray').hidden))await page.click('#clear-compare');
const routes=[['home','/'],['guides','/guides/'],['products','/products/'],['category','/categories/robots/'],['article-best','/blog/best-robot-vacuum-for-pet-hair/'],['article-versus','/blog/roborock-vs-dreame/'],['article-how','/blog/robot-vacuum-not-charging/'],['product','/products/dreame-x50-ultra/'],['method','/method/'],['privacy','/privacy/'],['disclosure','/disclosure/'],['404','/404/'],['compare-empty','/compare/']];
const metrics=[];
for(const width of [1440,768,390]){
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});
 for(const [name,path] of routes){
  await page.goto('http://127.0.0.1:8765'+path);await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(im=>{im.loading='eager';return im.decode().catch(()=>{});}));});
  const m=await page.evaluate(()=>({width:innerWidth,clientWidth:document.documentElement.clientWidth,scrollWidth:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,title:document.title,answerY:document.querySelector('.quick-answer')?.getBoundingClientRect().top,firstSectionY:document.querySelector('#section-0')?.getBoundingClientRect().top,columns:document.querySelector('.article-layout')?getComputedStyle(document.querySelector('.article-layout')).gridTemplateColumns:null,brokenImages:[...document.images].filter(x=>x.complete&&!x.naturalWidth).length,bodyFont:getComputedStyle(document.body).font,readFont:document.querySelector('.article-copy')?getComputedStyle(document.querySelector('.article-copy')).font:null}));
  await capture(name,width);metrics.push({name,path,...m});console.log({name,width,answerY:m.answerY,overflow:m.scrollWidth>m.width,height:m.height});
 }
}
await page.goto('http://127.0.0.1:8765/products/');await page.click('.compare-btn >> nth=0');await page.click('.compare-btn >> nth=1');
await page.goto('http://127.0.0.1:8765/compare/');await page.waitForSelector('[data-remove]');
for(const width of [1440,768,390]){await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await capture('compare-selected',width);}
await page.goto('http://127.0.0.1:8765/products/');await page.click('.compare-btn >> nth=2');await page.goto('http://127.0.0.1:8765/compare/');await page.waitForSelector('[data-remove]');
for(const width of [1440,768,390]){await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await capture('compare-three',width);}
await fs.writeFile(`${root}/metrics.json`,JSON.stringify(metrics,null,2));console.log({done:true});
