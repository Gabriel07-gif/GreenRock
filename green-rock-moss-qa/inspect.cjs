const {chromium,webkit}=require('C:/Users/User/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright');
const path=require('node:path');
(async()=>{
 const engine=process.env.BROWSER==='webkit'?'webkit':'chromium';
 const b=await (engine==='webkit'?webkit:chromium).launch({headless:true,executablePath:engine==='webkit'?'C:/Users/User/AppData/Local/ms-playwright/webkit-2359/Playwright.exe':'C:/Users/User/AppData/Local/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-win64/chrome-headless-shell.exe'});
 try {
 const p=await b.newPage({viewport:{width:1440,height:1000},reducedMotion:'no-preference'});
 p.on('pageerror',e=>console.log('ERROR',String(e)));
 await p.goto('http://127.0.0.1:4173/');
 await p.waitForFunction(()=>['ready','static'].includes(document.querySelector('#apresentacao').dataset.state));
 console.log(engine,await p.locator('#apresentacao').getAttribute('data-state'));
 await p.evaluate(()=>document.documentElement.style.scrollBehavior='auto');
 for(const [i,progress] of [0,.36,.64,.93].entries()){
 await p.evaluate(p=>{const e=document.querySelector('#apresentacao'),s=e.querySelector('.entry-stage');scrollTo(0,p*(e.offsetHeight-s.offsetHeight)+e.getBoundingClientRect().top+scrollY-92);},progress);
 await p.waitForTimeout(1300);
 console.log(i,await p.locator('.entry-media video').evaluate(v=>({time:v.currentTime,ready:v.readyState,seeking:v.seeking,decoded:v.getVideoPlaybackQuality?.().totalVideoFrames,chapter:document.querySelector('#apresentacao').dataset.chapter})));
 await p.screenshot({path:path.join(__dirname,`${engine}-scene-${i}.png`)});
 }
 await p.goto('http://127.0.0.1:4173/consultores/');await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:path.join(__dirname,`${engine}-consultores.png`),fullPage:true});
 }finally{await b.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
