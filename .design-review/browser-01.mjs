const task = await taskSpace('Tendwell Phase 1 design review');
const page = task.page('p1');
await page.goto('http://127.0.0.1:8765/');
console.log({spaceId:task.spaceId});
console.log(await page.snapshot());
help('page.cdp');
