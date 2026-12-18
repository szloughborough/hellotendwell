export async function run(width){
 const task=await useTaskSpace('Tendwell full editorial QA');const page=task.page('p1');const fs=await import('node:fs/promises');
 const R='H:/codex/hellotendwell';const qa=JSON.parse(await fs.readFile(R+'/reports/build/final-site-qa.json','utf8'));
 await page.cdp('Network.enable');await page.cdp('Network.setCacheDisabled',{cacheDisabled:true});
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});
 const states=[];
 for(const item of qa.pages){
  const path=item.file==='index.html'?'/':'/'+item.file.replace(/index\.html$/,'');
  await page.goto('http://127.0.0.1:20845'+path);await page.evaluate(()=>document.fonts.ready);
  states.push({file:item.file,width,...await page.evaluate(()=>({viewport:innerWidth,contentWidth:document.documentElement.clientWidth,overflow:document.documentElement.scrollWidth>document.documentElement.clientWidth,h1Count:document.querySelectorAll('h1').length,main:!!document.querySelector('main'),robots:document.querySelector('meta[name=robots]')?.content,productPhotos:[...document.images].filter(i=>i.src.includes('/assets/products/')).length,emptyImageSources:[...document.images].filter(i=>!i.getAttribute('src')).length,brokenVisibleImages:[...document.images].filter(i=>i.getBoundingClientRect().top<innerHeight&&i.getBoundingClientRect().bottom>0&&i.complete&&!i.naturalWidth).length}))});
 }
 await fs.mkdir(R+'/reports/evidence/2026-12-18/model-media-pass',{recursive:true});
 await fs.writeFile(R+`/reports/evidence/2026-12-18/model-media-pass/render-${width}.json`,JSON.stringify({fingerprints:qa.fingerprints,states},null,2));
 console.log({width,states:states.length,errors:states.filter(s=>s.overflow||s.h1Count!==1||s.productPhotos||s.emptyImageSources||s.brokenVisibleImages)});
}
