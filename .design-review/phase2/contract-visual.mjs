const fs=await import('node:fs/promises');
const task=await taskSpace(2);const p=await task.newPage();
console.log({space:2,page:p.label});
await p.cdp('Network.enable');await p.cdp('Network.setCacheDisabled',{cacheDisabled:true});
for(const [name,path,w] of [['home-mobile','/',390],['article-mobile','/blog/best-robot-vacuum-for-pet-hair/',390],['product-desktop','/products/dreame-x50-ultra/',1440]]){
 await p.cdp('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:false});
 await p.goto('http://127.0.0.1:8765'+path);await p.evaluate(()=>document.fonts.ready.then(()=>true));
 await p.screenshot({path:'H:/codex/hellotendwell/screenshots/after/verification/finish-'+name+'.png'});
 console.log({name,title:await p.title()});
}
await p.close();
