const {chromium,webkit}=require(process.env.PLAYWRIGHT_PATH||'playwright');
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const engine=process.env.BROWSER==='webkit'?'webkit':'chromium';
const OUT=process.env.QA_OUTPUT||path.resolve(__dirname,'../green-rock-mobile-qa');
const BASE=process.env.TEST_URL||'http://127.0.0.1:4173';
const report={engine,checks:[],errors:[],networkFailures:[]};
const ok=s=>{report.checks.push(s);console.log('PASS: '+s);};
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});
 const executable=engine==='webkit'?process.env.WEBKIT_PATH:process.env.CHROMIUM_PATH;
 const browser=await (engine==='webkit'?webkit:chromium).launch({headless:true,...(executable?{executablePath:executable}:{})});
 try{
  const c=await browser.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}),p=await c.newPage();
  p.on('pageerror',e=>report.errors.push(String(e)));p.on('response',r=>{if(r.status()>=400)report.networkFailures.push(r.url());});
  const media=[];p.on('request',r=>{if(r.url().includes('/cinematic/'))media.push(r.url());});
  for(const [width,height] of [[320,568],[360,640],[390,844],[430,932],[768,1024],[1024,768],[844,390]]){
   await p.setViewportSize({width,height});await p.goto(BASE+'/');await p.evaluate(()=>document.fonts.ready);
   assert.equal(await p.locator('#apresentacao').isVisible(),false);
   assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
   if(width<=1000){
    const button=p.locator('.menu-toggle');await button.tap();assert.equal(await button.getAttribute('aria-expanded'),'true');
    const nav=await p.locator('#main-nav').boundingBox();assert.ok(nav.y>=0&&nav.y+nav.height<=height,`Menu outside viewport at ${width}x${height}: ${JSON.stringify(nav)}`);
    await p.screenshot({path:path.join(OUT,`${engine}-menu-${width}.png`)});
    await p.locator('#main-nav a[href="/consultores/"]').tap();await p.waitForURL('**/consultores/');assert.equal(await button.getAttribute('aria-expanded'),'false');
   } else await p.goto(BASE+'/consultores/');
   await p.locator('[data-filter="agua"]').tap();assert.equal(await p.locator('.filter-card:visible').count(),2);
   await p.getByRole('searchbox').fill('Erika');assert.equal(await p.locator('.filter-card:visible').count(),1);
   await p.locator('[data-consultant=erika] [data-consultant-contact]').tap();await p.waitForURL('**/contato/**');
   assert.equal(await p.locator('[name=consultant]').inputValue(),'erika');assert.equal(await p.locator('[name=area]').inputValue(),'agua');
   assert.ok(await p.evaluate(()=>[...document.querySelectorAll('.contact-form input:not([type=checkbox]),.contact-form select,.contact-form textarea')].every(e=>parseFloat(getComputedStyle(e).fontSize)>=16)));
   assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  }
  ok('Toque: menu, filtros, busca e contato nominal em sete tamanhos, incluindo paisagem');
  await p.setViewportSize({width:390,height:844});
  for(const route of ['/','/consultores/','/contato/']){
   await p.goto(BASE+route);await p.evaluate(()=>document.fonts.ready);
   const small=await p.locator('.button:visible,.menu-toggle:visible,.filter-chip:visible').evaluateAll(nodes=>nodes.filter(n=>n.getBoundingClientRect().height<44).map(n=>n.textContent.trim()));assert.deepEqual(small,[]);
   await p.evaluate(()=>document.documentElement.style.fontSize='200%');assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`200% text overflow: ${route}`);
  }
  assert.deepEqual(media,[]);ok('Controles principais com pelo menos 44 px, texto a 200% e nenhuma mídia da apresentação no celular');
  await c.close();
  for(const constraint of ['saveData','3g','memory','cpu']){
   const limited=await browser.newContext({viewport:{width:1440,height:1000},reducedMotion:'no-preference'}),q=await limited.newPage(),requests=[];
   await q.addInitScript(constraint=>{
    const connection=Object.assign(new EventTarget(),{saveData:constraint==='saveData',effectiveType:constraint==='3g'?'3g':'4g'});
    Object.defineProperty(navigator,'connection',{configurable:true,value:connection});
    Object.defineProperty(navigator,'deviceMemory',{configurable:true,value:constraint==='memory'?2:8});
    Object.defineProperty(navigator,'hardwareConcurrency',{configurable:true,value:constraint==='cpu'?2:8});
   },constraint);
   q.on('request',r=>{if(r.url().includes('/cinematic/'))requests.push(r.url());});await q.goto(BASE+'/');await q.waitForTimeout(250);
   assert.equal(await q.locator('#apresentacao').isVisible(),false);assert.deepEqual(requests,[]);assert.ok(await q.locator('h1').isVisible());await limited.close();
  }
  ok('Economia de dados, conexão 3G, 2 GB de memória e 2 núcleos abrem direto no conteúdo');
  if(engine==='chromium'){
   const slow=await browser.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}),s=await slow.newPage();
   const cdp=await slow.newCDPSession(s);await cdp.send('Network.enable');await cdp.send('Network.emulateNetworkConditions',{offline:false,latency:150,downloadThroughput:200000,uploadThroughput:90000});await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
   await s.addInitScript(()=>{window.totalShift=0;window.lcp=0;new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(!e.hadRecentInput)window.totalShift+=e.value})).observe({type:'layout-shift',buffered:true});new PerformanceObserver(l=>{window.lcp=l.getEntries().at(-1).startTime}).observe({type:'largest-contentful-paint',buffered:true});});
   await s.goto(BASE+'/');await s.waitForLoadState('networkidle');await s.evaluate(()=>document.fonts.ready);
   report.throttled=await s.evaluate(()=>({resourceBytes:performance.getEntriesByType('resource').reduce((n,r)=>n+r.encodedBodySize,0),lcpMs:window.lcp,cls:window.totalShift,heroSource:document.querySelector('.hero-image img').currentSrc}));
   assert.ok(report.throttled.resourceBytes<500000);assert.ok(report.throttled.cls<.1);await s.locator('.menu-toggle').tap();assert.equal(await s.locator('.menu-toggle').getAttribute('aria-expanded'),'true');await slow.close();
   ok('Celular com rede de 1,6 Mbps, latência de 150 ms e CPU 4× mais lenta: menu funcional e recursos abaixo de 500 kB');
  }
  assert.deepEqual(report.errors,[]);assert.deepEqual(report.networkFailures,[]);report.status='passed';
 }catch(e){report.status='failed';report.failure=String(e);throw e;}
 finally{fs.writeFileSync(path.join(OUT,`mobile-${engine}-results.json`),JSON.stringify(report,null,2));await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
