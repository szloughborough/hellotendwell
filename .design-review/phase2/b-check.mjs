const task=await taskSpace(19); const page=await task.newPage(); console.log({page:page.label}); await page.goto('http://127.0.0.1:8765/'); console.log(await page.snapshot());
