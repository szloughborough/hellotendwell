const task=await taskSpace('Tendwell follow-up accessibility verification');
const p=task.page('p1');await p.goto('http://127.0.0.1:8765/');console.log({space:task.spaceId});console.log(await p.snapshot());
