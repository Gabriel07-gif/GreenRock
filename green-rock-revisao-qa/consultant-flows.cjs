const {chromium,webkit}=require('C:/Users/User/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright');
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const profiles=JSON.parse(fs.readFileSync(path.resolve(__dirname,'../green-rock-site/content.json'),'utf8')).consultants;
const base='http://127.0.0.1:4173';
const engine=process.env.BROWSER==='webkit'?'webkit':'chromium';
(async()=>{
 const b=await (engine==='webkit'?webkit:chromium).launch({headless:true,executablePath:engine==='webkit'?'C:/Users/User/AppData/Local/ms-playwright/webkit-2359/Playwright.exe':'C:/Users/User/AppData/Local/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-win64/chrome-headless-shell.exe'});
 const c=await b.newContext({viewport:{width:1440,height:1000},reducedMotion:'reduce'}),p=await c.newPage();
 const errors=[],failed=[],external=[];p.on('pageerror',e=>errors.push(String(e)));p.on('console',m=>{if(m.type()==='error')errors.push(m.text());});p.on('response',r=>{if(r.status()>=400)failed.push(r.url());});p.on('request',r=>{if(!r.url().startsWith(base))external.push(r.url());});
 try{
 await p.goto(base+'/consultores/');assert.match(await p.title(),/Consultores/);assert.match(await p.locator('h1').textContent(),/Conheça/);
 for(const person of profiles){
  const card=p.locator(`[data-consultant=${person.id}]`);assert.equal((await card.locator('h3').textContent()),person.name);
  assert.equal(await card.locator('.lattes-link').getAttribute('href'),person.lattes);assert.equal(await card.locator('img').getAttribute('src'),person.photo);
  await card.locator('img').evaluate(im=>{im.loading='eager';return im.decode();});assert.ok(await card.locator('img').isVisible());
  assert.equal(await card.locator('.person-phone a').getAttribute('href'),'tel:+5585985256284');
 }
 assert.equal(new Set(profiles.map(p=>p.lattes)).size,8);
 assert.equal(profiles.find(x=>x.id==='luzia').lattesId,'4632882422057074');
 for(const [filter,count] of Object.entries({todos:8,agua:2,territorio:2,quimica:1,juridico:2,rochas:2,ambiental:1})){
  await p.locator(`[data-filter=${filter}]`).click();assert.equal(await p.locator('.filter-card:visible').count(),count,filter);
 }
 await p.locator('[data-filter=juridico]').click();await p.getByRole('searchbox').fill('fatima');
 assert.equal(await p.locator('.filter-card:visible').count(),1);assert.match(await p.locator('.filter-card:visible h3').textContent(),/Fátima/);
 await p.locator('[data-consultant=fatima] [data-consultant-contact]').click();
 assert.equal(await p.locator('[name=consultant]').inputValue(),'fatima');assert.equal(await p.locator('[name=area]').inputValue(),'juridico');
 for(const person of profiles){
  await p.goto(base+'/consultores/');await p.locator(`[data-consultant=${person.id}] [data-consultant-contact]`).click();
  const f=p.locator('.contact-form');assert.equal(await f.locator('[name=consultant]').inputValue(),person.id);assert.equal(await f.locator('[name=area]').inputValue(),person.contactArea);
  await f.locator('[name=name]').fill('Pessoa de teste');await f.locator('[name=email]').fill('teste@example.com');await f.locator('[name=location]').fill('Fortaleza / CE');await f.locator('[name=message]').fill('Teste de encaminhamento da demanda ao profissional indicado.');await f.locator('[name=privacy]').check();await f.getByRole('button',{name:'Revisar minha mensagem'}).click();
  assert.ok(await f.locator('.message-preview').isVisible());assert.ok((await f.locator('.message-body').textContent()).includes('Profissional de interesse: '+person.name));
  const wa=new URL(await f.locator('.message-whatsapp').getAttribute('href'));assert.ok(wa.searchParams.get('text').includes(person.name));assert.equal(wa.pathname,'/5585985256284');
  const mail=decodeURIComponent(await f.locator('.message-email').getAttribute('href'));assert.ok(mail.includes(person.name));
  await f.locator('[name=consultant]').selectOption('');assert.equal(await f.locator('.message-preview').isVisible(),false);
 }
 await p.goto(base+'/contato/?consultor=pessoa-inexistente&area=juridico');assert.equal(await p.locator('[name=consultant]').inputValue(),'');assert.equal(await p.locator('[name=area]').inputValue(),'juridico');
 await p.goto(base+'/contato/');await p.getByRole('button',{name:'Revisar minha mensagem'}).click();
 assert.equal(await p.locator('[name=area]').getAttribute('aria-invalid'),'true');
 await p.locator('[name=consultant]').selectOption('tomaz');assert.equal(await p.locator('[name=area]').inputValue(),'geoprocessamento');assert.equal(await p.locator('[name=area]').getAttribute('aria-invalid'),null);
 await p.locator('[name=consultant]').selectOption('luana');assert.equal(await p.locator('[name=area]').inputValue(),'juridico');
 await p.goto(base+'/expert-hub/');assert.equal(await p.locator('[name=consultant]').count(),0);
 for(const width of [320,390,768,1440]){
  await p.setViewportSize({width,height:900});await p.goto(base+'/consultores/');await p.locator('[data-filter=juridico]').click();
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  await p.addScriptTag({path:path.join(__dirname,'axe.min.js')});const violations=await p.evaluate(async()=>(await axe.run()).violations.map(x=>x.id));assert.deepEqual(violations,[]);
 }
 await p.setViewportSize({width:1440,height:1000});await p.goto(base+'/consultores/?area=juridico');await p.locator('[data-consultant=fatima]').scrollIntoViewIfNeeded();await p.screenshot({path:path.join(__dirname,`${engine}-juridico-filtrado.png`)});
 assert.deepEqual(errors,[]);assert.deepEqual(failed,[]);assert.deepEqual(external,[]);
 const report={status:'passed',engine,profiles:8,filters:7,portraitAndLattesMatches:8,contactFlows:8,consoleErrors:errors,failedResources:failed,externalRequests:external,testedAt:new Date().toISOString()};fs.writeFileSync(path.join(__dirname,`${engine}-consultants-results.json`),JSON.stringify(report,null,2));console.log(JSON.stringify(report));
 }finally{await b.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
