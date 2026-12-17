// Called with a single width via a small per-round wrapper. Files are not site inputs.
export async function renderWidth(width){
 const task=await useTaskSpace('Tendwell full editorial QA');const page=task.page('p1');
 const fs=await import('node:fs/promises');
 const qa=JSON.parse(await fs.readFile('H:/codex/hellotendwell/reports/build/final-site-qa.json','utf8'));
 await page.cdp('Network.enable');await page.cdp('Network.setCacheDisabled',{cacheDisabled:true});
 await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});
 const states=[];
 for(const item of qa.pages){
  const path=item.file==='index.html'?'/':'/'+item.file.replace(/index\.html$/,'');
  await page.goto('http://127.0.0.1:20845'+path);await page.evaluate(()=>document.fonts.ready);
  states.push({file:item.file,width,...await page.evaluate(()=>({viewport:innerWidth,contentWidth:document.documentElement.clientWidth,overflow:document.documentElement.scrollWidth>document.documentElement.clientWidth,h1Count:document.querySelectorAll('h1').length,main:!!document.querySelector('main'),robots:document.querySelector('meta[name=robots]')?.content,article:document.querySelector('[data-editorial-page]')?.getAttribute('data-editorial-page')??null,faqCount:document.querySelectorAll('.directory-faq details').length,brokenVisibleImages:[...document.images].filter(i=>i.getBoundingClientRect().top<innerHeight&&i.getBoundingClientRect().bottom>0&&i.complete&&!i.naturalWidth).length}))});
 }
 await fs.writeFile(`H:/codex/hellotendwell/reports/build/final-render-${width}.json`,JSON.stringify({fingerprints:qa.fingerprints,states},null,2));
 console.log({width,pages:states.length,overflow:states.filter(s=>s.overflow),brokenImages:states.filter(s=>s.brokenVisibleImages),badH1:states.filter(s=>s.h1Count!==1)});
}
