const NAME='Tendwell full editorial QA';const old=(await listTaskSpaces()).find(s=>s.name===NAME);
const task=!old?await createTaskSpace(NAME):old.ownership==='user'?await claimTaskSpace(NAME):await useTaskSpace(NAME);
const page=task.page('p1');
await page.cdp('Emulation.setDeviceMetricsOverride',{width:1440,height:1000,deviceScaleFactor:1,mobile:false});
await page.goto('file:///H:/codex/hellotendwell/research/media-cleared/dreame-x50-eu/proleap-system-original.jpg');
await page.waitForFunction(()=>document.images.length===1&&document.images[0].complete&&document.images[0].naturalWidth===6000);
console.log(await page.evaluate(()=>({width:document.images[0].naturalWidth,height:document.images[0].naturalHeight})));
await page.screenshot({path:'H:/codex/hellotendwell/.skill-review/licensed-proleap-inspection.png'});
