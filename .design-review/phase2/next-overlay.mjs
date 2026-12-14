const task=await taskSpace(8),p=task.page('p1'),fs=await import('node:fs/promises');let results=[];
await p.cdp('egoAutomated.disable');await p.cdp('Runtime.enable');
for(const [path,width] of [['/guides/',390],['/blog/best-robot-vacuum-for-pet-hair/',390],['/products/dreame-x50-ultra/',1440]]){
 await p.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await p.goto('http://127.0.0.1:8765'+path);
 await p.evaluate(()=>{document.title+=' [Human]';scrollTo(0,0);window.__overlayLogs=[];for(const method of ['log','warn','error','info']){const old=console[method].bind(console);console[method]=(...a)=>{window.__overlayLogs.push({method,text:a.map(String).join(' ')});old(...a);};}let s=document.createElement('script');s.src='http://localhost:8401/detect.js';s.onerror=()=>window.__overlayLogs.push({method:'error',text:'detect.js load failed'});document.head.append(s);});
 await p.waitForTimeout(2800);
 results.push({path,width,...await p.evaluate(()=>({logs:window.__overlayLogs,overlayNodes:[...document.querySelectorAll('*')].filter(e=>String(e.id).includes('impeccable')||String(e.className).includes('impeccable')).slice(0,15).map(e=>({tag:e.tagName,id:e.id,cls:String(e.className)}))})),events:await p.events()});
 await p.screenshot({path:`H:/codex/hellotendwell/screenshots/after/verification/overlay-${path.startsWith('/guides')?'guides':path.startsWith('/blog')?'article':'product'}-${width}.png`});
}
await fs.writeFile('H:/codex/hellotendwell/.design-review/phase2/overlay-next.json',JSON.stringify(results,null,2));console.log(results.map(x=>({path:x.path,width:x.width,logs:x.logs,nodes:x.overlayNodes})));
