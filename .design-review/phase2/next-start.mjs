const spaces=await listTaskSpaces();
const task=await taskSpace('Tendwell remaining release checks');const p=task.page('p1');
await p.goto('http://127.0.0.1:8765/');
console.log({space:task.spaceId,page:p.label,preflight:await p.evaluate(()=>{document.title+=' [Human]';let s=document.createElement('script');s.textContent='window.__overlayPreflight=true';document.head.append(s);return window.__overlayPreflight===true;})});
console.log(await p.snapshot());
