const NAME='Tendwell full editorial QA';
const entry=(await listTaskSpaces()).find(s=>s.name===NAME);
const task=!entry?await createTaskSpace(NAME):entry.ownership==='user'?await claimTaskSpace(NAME):await useTaskSpace(NAME);
const page=task.page('p1');
await page.goto('http://127.0.0.1:20845/products/midea-2-7-cu-ft-washer-dryer-combo/');
console.log(await page.snapshot());
