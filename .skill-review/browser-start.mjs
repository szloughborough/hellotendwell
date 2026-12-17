const task=await createTaskSpace('Tendwell affiliate v2 local review'),p=task.page('p1');await p.goto('http://127.0.0.1:8765/products/');console.log(await p.snapshot());
