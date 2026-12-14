const task=await taskSpace(18),page=await task.newPage();
await page.goto('http://127.0.0.1:8765/guides/');
console.log({page:page.label,preflight:await page.evaluate(()=>{const t=document.title;document.title=t+' [B preflight]';let s=document.createElement('script');s.textContent='window.__bMutable=true';document.head.append(s);const ok=window.__bMutable;document.title=t;s.remove();return ok;})});
console.log(await page.snapshot());
