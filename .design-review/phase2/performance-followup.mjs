const fs=await import('node:fs/promises');
const task=await taskSpace('Tendwell performance followup');const p=task.page('p1');console.log({space:task.spaceId});
await p.cdp('Network.enable');await p.cdp('Network.setCacheDisabled',{cacheDisabled:true});
await p.cdp('Network.emulateNetworkConditions',{offline:false,latency:150,downloadThroughput:200000,uploadThroughput:93750});
await p.cdp('Emulation.setCPUThrottlingRate',{rate:4});await p.cdp('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
await p.cdp('Page.addScriptToEvaluateOnNewDocument',{source:`window.__perf={lcp:0,cls:0,longTasks:[]};for(const type of ['largest-contentful-paint','layout-shift','longtask'])try{new PerformanceObserver(list=>{for(const e of list.getEntries()){if(type==='largest-contentful-paint')window.__perf.lcp=e.startTime;if(type==='layout-shift'&&!e.hadRecentInput)window.__perf.cls+=e.value;if(type==='longtask')window.__perf.longTasks.push(e.duration)}}).observe({type,buffered:true})}catch{}`});
const results=[];
for(const route of ['/','/guides/','/blog/best-robot-vacuum-for-pet-hair/','/products/dreame-x50-ultra/','/compare/']){
await p.goto('http://127.0.0.1:8765'+route);await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>performance.now()>5000);
results.push(await p.evaluate(()=>({route:location.pathname,ua:navigator.userAgent,metrics:window.__perf,nav:performance.getEntriesByType('navigation').map(n=>({response:n.responseStart,dcl:n.domContentLoadedEventEnd,load:n.loadEventEnd,bytes:n.transferSize})),paint:performance.getEntriesByType('paint').map(x=>({name:x.name,time:x.startTime})),resources:performance.getEntriesByType('resource').map(r=>({url:r.name,status:r.responseStatus,bytes:r.transferSize,duration:r.duration})),brokenImages:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src)})));
}
await fs.writeFile('H:/codex/hellotendwell/.design-review/phase2/performance-followup.json',JSON.stringify({conditions:{cacheDisabled:true,latencyMs:150,downloadBytesSec:200000,uploadBytesSec:93750,cpuSlowdown:4,viewport:[390,844],observation:'at least 5sec + fonts ready; single run each; localhost'},results,events:await p.events()},null,2));
console.log(results.map(r=>({route:r.route,metrics:r.metrics,paint:r.paint,bytes:r.resources.reduce((n,x)=>n+x.bytes,0),broken:r.brokenImages})));console.log({space:task.spaceId});
