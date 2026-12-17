const task=await useTaskSpace('Tendwell full editorial QA');const page=task.page('p1');
await page.cdp('Emulation.setDeviceMetricsOverride',{width:390,height:1000,deviceScaleFactor:1,mobile:false});
await page.goto('http://127.0.0.1:20845/products/');
await page.focus('#faq details:first-of-type summary');await page.keyboard.press('Enter');
await page.evaluate(()=>{document.documentElement.style.scrollBehavior='auto';document.querySelector('#faq').scrollIntoView({behavior:'instant',block:'start'});});
await page.waitForFunction(()=>document.querySelector('#faq').getBoundingClientRect().top>=-1&&document.querySelector('#faq').getBoundingClientRect().top<100);
await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
await page.screenshot({path:'H:/codex/hellotendwell/screenshots/after/final-faq-open-390.png'});
console.log(await page.evaluate(()=>({faqOpen:document.querySelector('#faq details').open,top:document.querySelector('#faq').getBoundingClientRect().top})));
