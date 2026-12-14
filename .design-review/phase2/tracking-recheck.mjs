const task=await taskSpace(19),page=task.page('p1'),fs=await import('node:fs/promises');
const results=[];const check=(name,pass)=>{results.push({name,pass});console.log({name,pass});};
await page.goto('http://127.0.0.1:8765/products/dreame-x50-ultra/');await page.cdp('Network.enable');
await page.cdp('Network.setBlockedURLs',{urls:['*googletagmanager.com*','*clarity.ms*']});
check('no optional analytics before acceptance',await page.evaluate(()=>![...document.scripts].some(s=>/googletagmanager|clarity\.ms/.test(s.src))));
await page.click('button[onclick]');await page.waitForSelector('[data-choice="yes"]');
const consentShot=await page.cdp('Page.captureScreenshot',{format:'png'});await fs.writeFile('H:/codex/hellotendwell/screenshots/after/components/06-consent-390.png',Buffer.from(consentShot.data,'base64'));
await page.click('[data-choice="yes"]');check('accept initializes original analytics identifiers',await page.evaluate(()=>[...document.scripts].some(s=>s.src.includes('G-952F72ZS1J'))&&[...document.scripts].some(s=>s.src.includes('z4kitwgybe'))));
await page.click('.catalog-state summary');
await page.evaluate(()=>{document.addEventListener('click',e=>{if(e.target.closest('a[rel~="sponsored"]'))e.preventDefault();},{capture:true,once:true});});
await page.click('a[data-placement="product_summary"]');
check('affiliate event preserves product and placement',await page.evaluate(()=>window.dataLayer.map(v=>Array.from(v)).some(v=>v[0]==='event'&&v[1]==='affiliate_click'&&v[2].product_id==='B0DM5J52GC'&&v[2].placement==='product_summary')));
await page.click('button[onclick]');await page.click('[data-choice="no"]');await page.waitForFunction(()=>!document.querySelector('#analytics-choice')&&![...document.scripts].some(s=>/googletagmanager|clarity\.ms/.test(s.src)));
check('withdrawal disables optional analytics',await page.evaluate(()=>localStorage.getItem('tendwell-analytics-consent')==='no'&&![...document.scripts].some(s=>/googletagmanager|clarity\.ms/.test(s.src))));

await page.cdp('Network.setBlockedURLs',{urls:[]});
const path='H:/codex/hellotendwell/.design-review/phase2/interactions.json';const previous=JSON.parse(await fs.readFile(path,'utf8'));for(const r of results){const i=previous.findIndex(p=>p.name===r.name);if(i>=0)previous[i]=r;else previous.push(r);}await fs.writeFile(path,JSON.stringify(previous,null,2));
