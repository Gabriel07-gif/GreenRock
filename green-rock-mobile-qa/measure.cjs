const {chromium}=require('C:/Users/User/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright');
const fs=require('node:fs');
(async()=>{const b=await chromium.launch({headless:true,executablePath:'C:/Users/User/AppData/Local/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-win64/chrome-headless-shell.exe'});try{
 const result={};
 for(const route of ['/','/consultores/']){
 const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}),p=await c.newPage();
 await p.addInitScript(()=>{window.shifts=0;new PerformanceObserver(list=>list.getEntries().forEach(e=>{if(!e.hadRecentInput)window.shifts+=e.value})).observe({type:'layout-shift',buffered:true});});
 await p.goto('http://127.0.0.1:4173'+route);await p.waitForLoadState('networkidle');await p.waitForTimeout(700);
 result[route]=await p.evaluate(()=>({resources:performance.getEntriesByType('resource').map(r=>({path:new URL(r.name).pathname,bytes:r.encodedBodySize})),bytes:performance.getEntriesByType('resource').reduce((n,r)=>n+r.encodedBodySize,0),cls:window.shifts,images:[...document.images].map(i=>({src:i.currentSrc,width:i.naturalWidth,loaded:i.complete&&i.naturalWidth>0}))}));
 await p.screenshot({path:__dirname+'/'+(process.argv[2]||'before')+'-'+(route==='/'?'home':'consultores')+'.png',fullPage:false});await c.close();
 }
 fs.writeFileSync(__dirname+'/'+(process.argv[2]||'before')+'.json',JSON.stringify(result,null,2));console.log(Object.fromEntries(Object.entries(result).map(([k,v])=>[k,{bytes:v.bytes,cls:v.cls}])));
}finally{await b.close();}})().catch(e=>{console.error(e);process.exitCode=1;});
