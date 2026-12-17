const task=await useTaskSpace('Tendwell editorial reading review');
const page=task.page('p1');
const fs=await import('node:fs/promises');
const states=[];
for(const [name,path] of [['guide','best-robot-vacuum'],['saros','roborock-saros-10r-robot-vacuum'],['x50','dreame-x50-ultra-robot-vacuum']]){
 for(const width of [1440,768,390]){
  await page.cdp('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});
  await page.goto('http://127.0.0.1:20845/blog/'+path+'/');
  await page.evaluate(()=>document.fonts.ready);
  await page.screenshot({path:`H:/codex/hellotendwell/screenshots/before/editorial-${name}-${width}.png`,fullPage:true});
  states.push({name,width,...await page.evaluate(()=>({viewport:innerWidth,overflow:document.documentElement.scrollWidth>innerWidth,h1:document.querySelector('h1').textContent}))});
 }
}
await fs.mkdir('H:/codex/hellotendwell/reports/build',{recursive:true});
await fs.writeFile('H:/codex/hellotendwell/reports/build/editorial-before.json',JSON.stringify(states,null,2));
console.log(states);
