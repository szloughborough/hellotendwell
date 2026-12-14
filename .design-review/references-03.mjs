const task=await taskSpace(18),page=task.page('p3'),fs=await import('node:fs/promises');
await page.goto('https://www.ifixit.com/Guide',{waitUntil:'domcontentloaded',timeout:20000});
await fs.writeFile('H:/codex/hellotendwell/.design-review/references/ifixit-guide.txt',await page.snapshot({scope:'full_page'}));
await page.screenshot({path:'H:/codex/hellotendwell/.design-review/references/ifixit-guide.png'});
console.log({title:await page.title(),url:await page.url()});
