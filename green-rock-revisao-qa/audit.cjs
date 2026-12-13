const { chromium }=require('C:/Users/User/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright');
const fs=require('node:fs');
const path=require('node:path');
(async()=>{
 const out=__dirname;const root=path.resolve(out,'../green-rock-site');
 const browser=await chromium.launch({headless:true,executablePath:'C:/Users/User/AppData/Local/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-win64/chrome-headless-shell.exe'});
 const context=await browser.newContext({viewport:{width:1440,height:1000},reducedMotion:'reduce'});
 const p=await context.newPage();const base='http://127.0.0.1:4173';const results={overflow:[],accessibility:[],errors:[]};
 p.on('pageerror',e=>results.errors.push(String(e)));
 const routes=['/','/consultores/','/solucoes/','/solucoes/geoprocessamento/','/solucoes/minerais-criticos/','/sobre/','/expert-hub/','/conhecimento/','/conhecimento/inteligencia-territorial/','/contato/','/privacidade/','/creditos/','/404/'];
 for(const width of [320,360,768,1024,1440]){
  await p.setViewportSize({width,height:900});
  for(const route of routes){
   await p.goto(base+route);await p.evaluate(()=>document.fonts.ready);
   const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
   if(sw>width+1)results.overflow.push({width,route,scrollWidth:sw});
  }
 }
 await p.setViewportSize({width:1440,height:1000});
 for(const route of ['/','/consultores/','/solucoes/','/expert-hub/','/conhecimento/','/contato/','/404/']){
  await p.goto(base+route);await p.evaluate(()=>document.fonts.ready);await p.addScriptTag({path:path.join(out,'axe.min.js')});
  const a=await p.evaluate(()=>axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','best-practice']}}));
  results.accessibility.push({route,violations:a.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))}))});
 }
 await p.goto(base+'/');await p.screenshot({path:path.join(out,'before-home-desktop.png')});
 await p.setViewportSize({width:320,height:740});await p.goto(base+'/solucoes/geoprocessamento/');await p.screenshot({path:path.join(out,'before-mobile.png')});
 const noJs=await browser.newContext({javaScriptEnabled:false});const np=await noJs.newPage();await np.goto(base+'/contato/');
 results.noJs={formVisible:await np.locator('.contact-form').isVisible(),formMethod:await np.locator('.contact-form').getAttribute('method'),formAction:await np.locator('.contact-form').getAttribute('action')};
 fs.writeFileSync(path.join(out,'before-audit.json'),JSON.stringify(results,null,2));console.log(JSON.stringify(results,null,2));await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
