const task=await taskSpace(18),page=task.page('p3'),fs=await import('node:fs/promises');
help('page.goto');
const root='H:/codex/hellotendwell/.design-review/references';
for(const [name,url] of [['rtings','https://www.rtings.com/robot-vacuum'],['ifixit','https://www.ifixit.com/Troubleshooting']]){
 try{await page.goto(url,{timeout:15000,waitUntil:'domcontentloaded'});}catch(e){console.log({name,error:String(e)});}
 console.log({name,title:await page.title(),url:await page.url()});
 await fs.writeFile(`${root}/${name}.txt`,await page.snapshot({scope:'full_page'}));
 try{await page.screenshot({path:`${root}/${name}.png`});}catch(e){console.log({name,screenshotError:String(e)});}
}
