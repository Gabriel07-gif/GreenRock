const {chromium,webkit}=require(process.env.PLAYWRIGHT_PATH||'playwright');
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const OUT=process.env.QA_OUTPUT||path.resolve(__dirname,'../green-rock-revisao-qa');
const BASE=process.env.TEST_URL||'http://127.0.0.1:4173';
const AXE=process.env.AXE_PATH||require.resolve('axe-core/axe.min.js');
const engine=process.env.BROWSER==='webkit'?'webkit':'chromium';
const report={engine,checks:[],errors:[],accessibility:[],mediaTimes:[]};
const ok=s=>{report.checks.push(s);console.log('PASS: '+s);};
async function scrollScene(p,progress){
 await p.evaluate(progress=>{const e=document.querySelector('#apresentacao'),s=e.querySelector('.entry-stage');scrollTo({top:progress*(e.offsetHeight-s.offsetHeight)+e.getBoundingClientRect().top+scrollY-92,behavior:'instant'});},progress);
 await p.waitForTimeout(750);
 await p.waitForFunction(()=>{const v=document.querySelector('.entry-media video');return v.readyState>=2&&!v.seeking;},{},{timeout:15000});
}
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});
 const executable=engine==='webkit'?process.env.WEBKIT_PATH:process.env.CHROMIUM_PATH;
 const b=await (engine==='webkit'?webkit:chromium).launch({headless:true,...(executable?{executablePath:executable}:{})});
 try{
  const c=await b.newContext({viewport:{width:1440,height:1000},reducedMotion:'no-preference'}),p=await c.newPage();
  p.on('pageerror',e=>report.errors.push(String(e)));
  const bad=[];p.on('response',r=>{if(r.status()>=400)bad.push(r.url());});
  await p.goto(BASE+'/');await p.locator('#apresentacao[data-state=ready]').waitFor({timeout:25000});
  await p.evaluate(()=>document.fonts.ready);
  for(const [index,progress] of [[0,0],[1,.36],[2,.64],[3,.93]]){
   await scrollScene(p,progress);
   assert.equal(await p.locator(`[data-entry-panel="${index}"]`).getAttribute('aria-hidden'),'false');
   assert.equal(await p.locator('[data-entry-panel][inert]').count(),3);
   const time=await p.locator('video').evaluate(v=>v.currentTime);report.mediaTimes.push(time);
   if(index>0)assert.ok(time>report.mediaTimes[index-1]+.7,'Video must actually advance');
   await p.screenshot({path:path.join(OUT,`${engine}-entrada-${index+1}.png`)});
   await p.addScriptTag({path:AXE});
   const violations=await p.evaluate(async()=> (await axe.run('#apresentacao',{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','best-practice']}})).violations.map(v=>({id:v.id,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))})));
   if(violations.length)report.accessibility.push({index,violations});
  }
  await scrollScene(p,.36);assert.ok(await p.locator('video').evaluate(v=>v.currentTime<2.1));
  ok('Quatro etapas, avanço e retorno reais do vídeo, painéis inativos fora do teclado');
  await p.locator('[data-entry-to="2"]').click();await p.waitForTimeout(1600);assert.equal(await p.locator('#apresentacao').getAttribute('data-chapter'),'2');
  await p.locator('.entry-topics a').first().focus();await scrollScene(p,.93);assert.equal(await p.evaluate(()=>document.activeElement.className),'entry-skip');
  await p.locator('.entry-skip').click();await p.waitForTimeout(1500);
  assert.equal(await p.evaluate(()=>document.activeElement.id),'site-institucional');
  assert.ok((await p.locator('#site-institucional').boundingBox()).y>=90);
  ok('Capítulos clicáveis, foco preservado ao trocar a etapa e opção de pular');
  for(const [width,height] of [[1100,620],[1366,768],[1440,1000],[1920,1080]]){
   await p.setViewportSize({width,height});
   for(const progress of [0,.36,.64,.93]){
    await scrollScene(p,progress);
    const boxes=await p.evaluate(()=>{
      const rect=s=>document.querySelector(s).getBoundingClientRect().toJSON();
      return {stage:rect('.entry-stage'),panel:rect('[data-entry-panel][aria-hidden="false"]'),top:rect('.entry-toolbar'),bottom:rect('.entry-bottom')};
    });
    assert.ok(boxes.panel.y>=boxes.top.bottom+8,`Panel overlaps toolbar at ${width}x${height}, progress ${progress}`);
    assert.ok(boxes.panel.bottom<=boxes.bottom.y-8,`Panel overlaps chapters at ${width}x${height}, progress ${progress}`);
    assert.ok(boxes.stage.bottom<=height+1);
   }
  }
  ok('Sem sobreposição nas quatro etapas em 1100×620, 1366×768, 1440×1000 e 1920×1080');
  await p.setViewportSize({width:390,height:844});await p.waitForFunction(()=>!document.querySelector('.entry-media video'));assert.equal(await p.locator('#apresentacao').isVisible(),false);
  await p.setViewportSize({width:1440,height:1000});await p.locator('#apresentacao[data-state=ready] video').waitFor();
  await p.emulateMedia({reducedMotion:'reduce'});await p.waitForFunction(()=>!document.querySelector('.entry-media video'));assert.equal(await p.locator('#apresentacao').isVisible(),false);
  ok('Mídia liberada ao reduzir a janela ou ativar movimento reduzido');
  for(const [label,options] of [['mobile',{viewport:{width:390,height:844},hasTouch:true}],['motion',{viewport:{width:1440,height:1000},reducedMotion:'reduce'}],['touch',{viewport:{width:1440,height:1000},hasTouch:true}]]){
   const ctx=await b.newContext(options),q=await ctx.newPage(),resources=[];q.on('request',r=>{if(r.url().includes('/cinematic/'))resources.push(r.url());});
   await q.goto(BASE+'/');await q.waitForTimeout(300);assert.equal(await q.locator('#apresentacao').isVisible(),false);assert.deepEqual(resources,[],`${label} must not download cinematic assets`);await ctx.close();
  }
  ok('Celular, touch e movimento reduzido não baixam imagem, vídeo ou controlador');
  const fallback=await b.newContext({viewport:{width:1440,height:1000},reducedMotion:'no-preference'}),f=await fallback.newPage();
  // Windows WebKit media requests bypass Playwright routing. Use a real missing URL.
  await f.addInitScript(()=>{const descriptor=Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype,'src');Object.defineProperty(HTMLMediaElement.prototype,'src',{...descriptor,set(value){descriptor.set.call(this,value.endsWith('island-scrub.mp4')?'/assets/cinematic/unavailable.mp4':value);}});});
  await f.goto(BASE+'/');await f.locator('#apresentacao[data-state=static]').waitFor();
  assert.ok(await f.locator('.entry-panel-one').isVisible());await f.locator('.entry-skip').click();assert.equal(await f.evaluate(()=>document.activeElement.id),'site-institucional');
  ok('Falha de mídia mantém apresentação estática e acesso ao conteúdo');
  assert.deepEqual(bad,[]);assert.deepEqual(report.errors,[]);assert.deepEqual(report.accessibility,[]);
  report.status='passed';
 }catch(e){report.status='failed';report.failure=String(e);throw e;}
 finally{fs.writeFileSync(path.join(OUT,`entrance-${engine}-results.json`),JSON.stringify({...report,testedAt:new Date().toISOString()},null,2));await b.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
