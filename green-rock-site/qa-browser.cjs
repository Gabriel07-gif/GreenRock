// Browser dependencies are development-only. Run against preview.py.
const {chromium,webkit}=require(process.env.PLAYWRIGHT_PATH||'playwright');
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const ROOT=__dirname, OUT=process.env.QA_OUTPUT||path.resolve(ROOT,'../green-rock-revisao-qa');
const BASE=process.env.TEST_URL||'http://127.0.0.1:4173';
const AXE=process.env.AXE_PATH||require.resolve('axe-core/axe.min.js');
const engine=process.env.BROWSER==='webkit'?'webkit':'chromium';
const result={engine,widths:[320,360,390,768,1024,1440,1920],pages:0,accessibility:[],errors:[],failed:[],checks:[]};
const ok=message=>{result.checks.push(message);console.log('PASS: '+message);};
async function images(page){await page.evaluate(async()=>{document.querySelectorAll('img').forEach(im=>im.loading='eager');await Promise.all([...document.images].map(im=>im.decode().catch(error=>{throw Error(`${location.pathname}: ${im.currentSrc||im.src}: ${error.message}`);})));await document.fonts.ready;await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)));});}
async function fillForm(page){
 const f=page.locator('.contact-form');
 await f.locator('[name=name]').fill('Pessoa de teste');
 await f.locator('[name=email]').fill('teste@example.com');
 await f.locator('[name=location]').fill('Fortaleza / CE');
 await f.locator('[name=area]').selectOption('agua');
 await f.locator('[name=message]').fill('Avaliação de água. <script>alert(1)</script>');
 await f.locator('[name=privacy]').check();
 await f.getByRole('button',{name:'Revisar minha mensagem'}).click();
 return f;
}
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});
 const executable=engine==='webkit'?process.env.WEBKIT_PATH:process.env.CHROMIUM_PATH;
 const browser=await (engine==='webkit'?webkit:chromium).launch({headless:true,...(executable?{executablePath:executable}:{}),...(engine==='chromium'?{args:['--enable-unsafe-swiftshader']}: {})});
 try{
 const context=await browser.newContext({viewport:{width:1440,height:1000},reducedMotion:'reduce',locale:'pt-BR'});
 const p=await context.newPage();
 p.on('pageerror',e=>result.errors.push(String(e)));
 p.on('response',r=>{if(r.status()>=400&&!r.url().includes('/pagina-inexistente/'))result.failed.push(`${r.status()} ${r.url()}`);});
 const routes=[];
 const walk=dir=>fs.readdirSync(dir,{withFileTypes:true}).forEach(e=>{const f=path.join(dir,e.name);if(e.isDirectory())walk(f);else if(e.name==='index.html'){const rel=path.relative(path.join(ROOT,'dist'),dir).replaceAll('\\','/');routes.push(rel?`/${rel}/`:'/');}});
 walk(path.join(ROOT,'dist'));result.pages=routes.length;
 const links=new Set();
 for(const route of routes){
  assert.equal((await p.goto(BASE+route)).status(),200,route);
  assert.equal(await p.locator('h1').count(),1,`${route} one H1`);
  assert.equal(await p.locator('html').getAttribute('lang'),'pt-BR');
  assert.ok((await p.title()).includes('Green Rock'));
  await images(p);
  const mailLinks=await p.locator('a[href^="mailto:"]').evaluateAll(els=>els.map(e=>e.getAttribute('href').split('?')[0]));
  assert.ok(mailLinks.length>0,`${route} has an email contact`);
  assert.ok(mailLinks.every(h=>h==='mailto:Greenrockconsultoriambiental@gmail.com'),`${route} uses the current email`);
  assert.ok(!(await p.content()).includes('contato@greenrockambiental.com.br'),`${route} has no outdated email`);
  (await p.locator('a[href^="/"]').evaluateAll(els=>els.map(e=>e.getAttribute('href')))).forEach(h=>links.add(h));
  await p.addScriptTag({path:AXE});
  const violations=await p.evaluate(async()=> (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','best-practice']}})).violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))})));
  if(violations.length)result.accessibility.push({route,violations});
 }
 for(const href of links){
  const url=new URL(href,BASE),response=await context.request.get(url.href);
  assert.equal(response.status(),200,href);
  if(url.hash){const text=await response.text();assert.ok(text.includes(`id="${decodeURIComponent(url.hash.slice(1))}"`),`Missing anchor ${href}`);}
 }
 ok(`${routes.length} páginas: conteúdo, imagens, idioma, títulos, ${links.size} links internos e âncoras`);
 for(const width of result.widths){
  await p.setViewportSize({width,height:900});
  for(const route of routes){await p.goto(BASE+route);await p.evaluate(()=>document.fonts.ready);assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`${route} overflow ${width}`);}
 }
 ok('Layout sem transbordamento nas sete larguras de 320 a 1920 px');
 await p.setViewportSize({width:1440,height:1000});
 await p.goto(BASE+'/consultores/');
 assert.equal(await p.locator('.filter-card:visible').count(),8);
 await p.locator('[data-filter=rochas]').click();assert.equal(await p.locator('.filter-card:visible').count(),2);
 await p.locator('[data-filter=territorio]').click();assert.equal(await p.locator('.filter-card:visible').count(),2);
 await p.goBack();assert.equal(await p.locator('.filter-card:visible').count(),2);
 await p.locator('[data-filter=todos]').click();
 await p.getByRole('searchbox').fill('petrógrafo');assert.equal(await p.locator('.filter-card:visible').count(),1);
 await p.getByRole('searchbox').fill('poço');assert.ok(await p.locator('.filter-card:visible').count()>0);
 const query=p.url();await p.goto(query);assert.equal(await p.getByRole('searchbox').inputValue(),'poço');
 await p.locator('.clear-search').click();assert.equal(await p.locator('.filter-card:visible').count(),8);
 await p.getByRole('searchbox').fill('zzzzzz');assert.ok(await p.locator('#no-results').isVisible());
 await p.locator('#reset-filters').click();assert.equal(await p.locator('.filter-card:visible').count(),8);
 await p.goto(BASE+'/consultores/?area=invalida&q=');assert.equal(await p.locator('.filter-card:visible').count(),8);
 await p.locator('[data-filter=juridico]').click();assert.equal(await p.locator('.filter-card:visible').count(),2);
 await p.locator('[data-consultant=fatima] [data-consultant-contact]').click();
 assert.equal(await p.locator('[name=consultant]').inputValue(),'fatima');assert.equal(await p.locator('[name=area]').inputValue(),'juridico');
 await p.locator('[name=consultant]').selectOption('tomaz');assert.equal(await p.locator('[name=area]').inputValue(),'geoprocessamento');
 ok('Diretório: categorias, acentos, busca ampliada, URL, voltar, limpar e ausência de resultados');
 const posts=[];p.on('request',r=>{if(r.method()==='POST')posts.push(r.url());});
 for(const route of ['/contato/?area=rochas&consultor=joel','/expert-hub/#participar']){
  await p.goto(BASE+route);
  const form=p.locator('.contact-form'),submit=form.getByRole('button',{name:'Revisar minha mensagem'}),preview=form.locator('.message-preview');
  if(route.startsWith('/contato'))assert.equal(await form.locator('[name=area]').inputValue(),'rochas');
  await submit.click();assert.ok(await form.locator('.form-error-summary').isVisible());
  assert.equal(await p.evaluate(()=>document.activeElement.name),'name');assert.equal(await preview.isVisible(),false);
  await form.locator('[name=name]').fill('  ');await form.locator('[name=email]').fill('invalido');await submit.click();
  assert.equal(await form.locator('[name=name]').getAttribute('aria-invalid'),'true');assert.equal(await form.locator('[name=email]').getAttribute('aria-invalid'),'true');
  await fillForm(p);assert.ok(await preview.isVisible());assert.equal(await preview.locator('script').count(),0);
  if(route.startsWith('/contato'))assert.match(await preview.locator('.message-body').textContent(),/Profissional de interesse: Joel Pedrosa Sousa/);
  assert.match(await preview.locator('.message-body').textContent(),/<script>alert\(1\)<\/script>/);
  const wa=new URL(await preview.locator('.message-whatsapp').getAttribute('href'));
  assert.equal(wa.hostname,'wa.me');assert.equal(wa.pathname,'/5585985256284');assert.match(wa.searchParams.get('text'),/Água e hidroquímica/);
  assert.ok((await preview.locator('.message-email').getAttribute('href')).startsWith('mailto:Greenrockconsultoriambiental@gmail.com?'));
  await form.locator('[name=message]').fill('Mensagem atualizada com informações do projeto.');assert.equal(await preview.isVisible(),false);
  assert.equal(await preview.locator('.message-whatsapp').getAttribute('href'),'https://wa.me/5585985256284');
  await submit.click();assert.match(await preview.textContent(),/Mensagem atualizada/);
  await p.evaluate(()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async text=>{window.testCopied=text;}}}));
  await preview.locator('.copy-message').click();assert.match(await p.evaluate(()=>window.testCopied),/Mensagem atualizada/);
  await p.evaluate(()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async()=>{throw Error('Blocked')}}}));
  await preview.locator('.copy-message').click();assert.match(await preview.locator('.copy-status').textContent(),/texto foi selecionado/);
  assert.deepEqual(await p.evaluate(()=>[localStorage.length,sessionStorage.length]),[0,0]);
 }
 assert.deepEqual(posts,[]);ok('Dois formulários: validação acessível, prévia segura, destinos corretos, edição, cópia e fallback; sem envio automático');
 await p.setViewportSize({width:390,height:844});await p.goto(BASE+'/');
 if(engine==='chromium'){await p.keyboard.press('Tab');assert.equal(await p.evaluate(()=>document.activeElement.getAttribute('href')),'#conteudo');}
 else await p.locator('a[href="#conteudo"]').focus();
 await p.keyboard.press('Enter');assert.equal(await p.evaluate(()=>document.activeElement.id),'conteudo');
 const menu=p.locator('.menu-toggle');await menu.click();assert.ok(await p.locator('#main-nav').isVisible());
 await p.keyboard.press('Escape');assert.equal(await p.locator('#main-nav').isVisible(),false);
 await menu.click();const menuBounds=await p.locator('#main-nav').boundingBox();await p.mouse.click(10,menuBounds.y+menuBounds.height+10);assert.equal(await p.locator('#main-nav').isVisible(),false);
 await images(p);await p.screenshot({path:path.join(OUT,`${engine}-home-mobile.png`),fullPage:true});
 await p.goto(BASE+'/consultores/');await p.screenshot({path:path.join(OUT,`${engine}-consultores-mobile.png`),fullPage:true});
 const noJs=await browser.newContext({javaScriptEnabled:false,viewport:{width:390,height:844}}),np=await noJs.newPage();
 await np.goto(BASE+'/consultores/');assert.ok(await np.locator('#main-nav').isVisible());assert.equal(await np.locator('.filter-card').count(),8);
 await np.goto(BASE+'/contato/');assert.equal(await np.locator('.contact-form').isVisible(),false);assert.ok(await np.locator('noscript a[href^="mailto:"]').first().isVisible());
 const missing=await p.goto(BASE+'/pagina-inexistente/');assert.equal(missing.status(),404);assert.equal(await p.locator('h1').textContent(),'Vamos encontrar o caminho certo.');
 ok('Teclado, menu móvel, conteúdo sem JavaScript e página 404 real');
 await p.setViewportSize({width:1440,height:1000});await p.goto(BASE+'/');await images(p);await p.screenshot({path:path.join(OUT,`${engine}-home-desktop.png`),fullPage:true});
 assert.deepEqual(result.accessibility,[],'Automated accessibility violations');assert.deepEqual(result.errors,[]);assert.deepEqual(result.failed,[]);
 ok('Sem erros JavaScript, recursos quebrados ou violações detectadas pelo axe nas páginas estáticas');
 result.status='passed';
 }catch(e){result.status='failed';result.failure=String(e);throw e;}
 finally{fs.writeFileSync(path.join(OUT,`${engine}-results.json`),JSON.stringify({...result,testedAt:new Date().toISOString()},null,2));await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
