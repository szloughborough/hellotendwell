const fs=await import('node:fs/promises');const task=await taskSpace(2);const p=task.page('p1');const out=[];
await fs.mkdir('H:/codex/hellotendwell/screenshots/after/verification',{recursive:true});
for(const path of ['/','/guides/','/products/','/blog/best-robot-vacuum-for-pet-hair/','/products/dreame-x50-ultra/','/compare/']){
 await p.goto('http://127.0.0.1:8765'+path);
 for(const width of [1440,390,320]){
  await p.cdp('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});
  const measurement=await p.evaluate(()=>{
   const rgb=c=>{let v=c.match(/[\d.]+/g)?.map(Number);return v?.length>=3?v:null};
   const blend=(a,b)=>{const t=a[3]??1;return a.slice(0,3).map((n,i)=>n*t+b[i]*(1-t)).concat(1)};
   const lum=c=>c.slice(0,3).map(n=>{n/=255;return n<=.04045?n/12.92:((n+.055)/1.055)**2.4}).reduce((n,v,i)=>n+v*[.2126,.7152,.0722][i],0);
   const ratio=(a,b)=>(Math.max(lum(a),lum(b))+.05)/(Math.min(lum(a),lum(b))+.05);
   let samples=[],failures=[],complex=[];
   for(const e of document.querySelectorAll('body *')){
    if(!e.getClientRects().length||!e.textContent.trim()||![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))continue;
    const s=getComputedStyle(e);if(s.visibility==='hidden'||s.opacity==='0')continue;
    let bg=[255,255,255,1],chain=[];for(let n=e;n;n=n.parentElement)chain.unshift(n);
    let uncertain=false;for(const n of chain){const st=getComputedStyle(n);if(st.backgroundImage!=='none'||Number(st.opacity)!==1)uncertain=true;bg=blend(rgb(st.backgroundColor)||[0,0,0,0],bg)}
    const fg=blend(rgb(s.color),bg),r=ratio(fg,bg),large=parseFloat(s.fontSize)>=24||(parseFloat(s.fontSize)>=18.66&&parseInt(s.fontWeight)>=700);
    const row={tag:e.tagName,cls:e.className,text:e.textContent.trim().slice(0,70),color:s.color,bg:bg.slice(0,3),size:s.fontSize,weight:s.fontWeight,ratio:+r.toFixed(2),required:large?3:4.5};
    if(uncertain)complex.push(row);else{samples.push(row);if(r+0.01<row.required)failures.push(row)}
   }
   return {url:location.pathname,width:innerWidth,client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,contrastSamples:samples.length,contrastFailures:failures,complex,minimum:Math.min(...samples.map(x=>x.ratio)),tables:[...document.querySelectorAll('table')].map(t=>({caption:!!t.caption,role:t.getAttribute('role'),headers:[...t.querySelectorAll('th')].map(x=>({text:x.textContent,scope:x.getAttribute('scope'),id:x.id})),cells:t.querySelectorAll('td').length})),labels:[...document.querySelectorAll('input,select')].filter(x=>!x.labels?.length&&!x.getAttribute('aria-label')).map(x=>x.outerHTML)};
  });out.push(measurement);
 }
}
await fs.writeFile('H:/codex/hellotendwell/.design-review/phase2/verification-measure.json',JSON.stringify(out,null,2));console.log(out.map(x=>({url:x.url,w:x.width,overflow:x.scroll>x.client,samples:x.contrastSamples,fail:x.contrastFailures,labels:x.labels})));
