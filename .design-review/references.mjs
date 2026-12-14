const task=await taskSpace(18),page=await task.newPage(),fs=await import('node:fs/promises');
const root='H:/codex/hellotendwell/.design-review/references';await fs.mkdir(root,{recursive:true});
const refs=[['rtings','https://www.rtings.com/robot-vacuum'],['ifixit','https://www.ifixit.com/Troubleshooting'],['ikea','https://www.ikea.com/us/en/rooms/living-room/']];
for(const [name,url] of refs){try{await page.cdp('Emulation.setDeviceMetricsOverride',{width:1440,height:1000,deviceScaleFactor:1,mobile:false});await page.goto(url,{timeout:45000});await page.screenshot({path:`${root}/${name}.png`});await fs.writeFile(`${root}/${name}.txt`,await page.snapshot({scope:'full_page'}));console.log({name,title:await page.title(),url:await page.url()});}catch(e){console.log({name,error:String(e)});}}
console.log({page:page.label});
