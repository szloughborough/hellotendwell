const task=await taskSpace(18), page=task.page('p1');
const fs=await import('node:fs/promises');
const root='H:/codex/hellotendwell/screenshots/before';
await fs.mkdir(root,{recursive:true});
const routes=[['home','/'],['guides','/guides/'],['products','/products/'],['category','/categories/robots/'],['article-best','/blog/best-robot-vacuum-for-pet-hair/'],['article-versus','/blog/roborock-vs-dreame/'],['article-how','/blog/robot-vacuum-not-charging/'],['product','/products/dreame-x50-ultra/'],['method','/method/'],['privacy','/privacy/'],['disclosure','/disclosure/'],['404','/404/'],['compare-empty','/compare/']];
const metrics=[];
async function capture(name,width){
 const m=await page.cdp('Page.getLayoutMetrics');const height=Math.ceil(m.cssContentSize.height),contentWidth=Math.round(m.cssContentSize.width);const parts=[];
 for(let y=0;y<height;y+=6000){const h=Math.min(6000,height-y);const shot=await page.cdp('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y,width:contentWidth,height:h,scale:1}});const file=`${root}/.tiles/${name}-${width}-${y}.png`;await fs.mkdir(`${root}/.tiles`,{recursive:true});await fs.writeFile(file,Buffer.from(shot.data,'base64'));parts.push({file,y});}
 await fs.writeFile(`${root}/.tiles/${name}-${width}.json`,JSON.stringify({name,width,contentWidth,height,parts}));
}

for(const width of [1440,768,390]) {
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});
 for(const [name,path] of routes){
  await page.goto('http://127.0.0.1:8765'+path);
  if(name==='home'){
   const exists=await page.evaluate(()=>!!document.querySelector('#analytics-choice'));
   if(exists){await capture('home-consent',width);await page.click('button[data-choice="no"]');}
  }
  await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(im=>{im.loading='eager';return im.decode().catch(()=>{});}));});
  await capture(name,width);
  const m=await page.evaluate(()=>({title:document.title,width:innerWidth,scrollWidth:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,h1:document.querySelector('h1')?.innerText,quickAnswerY:document.querySelector('.quick-answer')?.getBoundingClientRect().top,articleSectionY:document.querySelector('#section-0')?.getBoundingClientRect().top,smallTargets:[...document.querySelectorAll('a,button,summary')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&r.height<24}).length,bodyFont:getComputedStyle(document.body).font,articleFont:document.querySelector('.article-copy')?getComputedStyle(document.querySelector('.article-copy')).font:null,imagesBroken:[...document.images].filter(i=>!i.naturalWidth).length,resources:performance.getEntriesByType('resource').map(e=>({name:e.name,transferSize:e.transferSize,duration:e.duration}))}));
  metrics.push({name,path,...m});console.log({name,width,height:m.height,overflow:m.scrollWidth-width,quickAnswerY:m.quickAnswerY});
 }
}
await page.goto('http://127.0.0.1:8765/products/');
await page.click('.compare-btn >> nth=0');await page.click('.compare-btn >> nth=1');await page.click('.compare-btn >> nth=2');
await page.goto('http://127.0.0.1:8765/compare/');await page.waitForSelector('[data-remove]');
for(const width of [1440,768,390]){await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await capture('compare-selected',width);}
await fs.writeFile(`${root}/metrics.json`,JSON.stringify(metrics,null,2));
console.log({done:true,spaceId:18});
