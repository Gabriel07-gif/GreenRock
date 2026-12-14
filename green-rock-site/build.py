"""Build the Green Rock static site. Python 3, standard library only."""
from pathlib import Path
import json
import argparse
from html import escape as esc
from urllib.parse import quote, urlsplit
from consultant_directory import render_directory, FILTERS

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'
DATA = json.loads((ROOT / 'content.json').read_text(encoding='utf-8'))
SPECS = DATA['specialties']
ARTICLES = DATA['articles']
CONTACT = DATA['contact']
PHONE = CONTACT['phone']
EMAIL = CONTACT['email']
TEL = CONTACT['phoneInternational']
CONFIG = json.loads((ROOT / 'site-config.json').read_text(encoding='utf-8'))
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--origin', help='Endereço HTTPS definitivo do site; substitui site-config.json nesta execução.')
args = parser.parse_args()
ORIGIN = (args.origin or CONFIG['origin']).strip().rstrip('/')
origin_parts = urlsplit(ORIGIN)
if origin_parts.scheme != 'https' or not origin_parts.hostname or origin_parts.path or origin_parts.query or origin_parts.fragment or origin_parts.username or origin_parts.password:
 raise SystemExit('Use uma origem HTTPS sem caminho, parâmetros ou credenciais. Exemplo: https://www.seudominio.com.br')
GOOGLE_VERIFICATION = str(CONFIG.get('googleVerification', '')).strip()

ICONS = {
 'people':'M9 10a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM2 21v-3a6 6 0 0 1 12 0v3M16 5a3 3 0 0 1 0 6M17 14a5 5 0 0 1 5 5v2',
 'book':'M3 4h7a3 3 0 0 1 3 3v14a4 4 0 0 0-4-2H3V4ZM13 7a3 3 0 0 1 3-3h5v15h-4a4 4 0 0 0-4 2M6 8h3M6 12h3M16 8h2M16 12h2',
 'monitoring':'M3 3v18h18M7 16l4-6 4 3 5-8M7 16h.01M11 10h.01M15 13h.01M20 5h.01M5 5h4',
 'mapping':'m2 6 6-3 8 3 6-3v15l-6 3-8-3-6 3V6ZM8 3v15M16 6v15M11 10l2 2-2 2',
 'chemistry':'M14 5a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM8 17a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM22 17a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM10 8l-4 6M13 8l5 6M8 17h8',
 'scales':'M12 3v18M7 21h10M3 7h18M5 7l-4 8h8L5 7ZM19 7l-4 8h8l-4-8ZM1 15a4 4 0 0 0 8 0M15 15a4 4 0 0 0 8 0',
 'geology':'M2 19h20M2 14l5-8 5 7 4-10 6 11M2 22h20M4 16l3-2 4 2 5-2 4 2',
 'water':'M12 3C9 7 5 11 5 15a7 7 0 0 0 14 0c0-4-4-8-7-12ZM8 15a4 4 0 0 0 4 4',
 'layers':'m12 3 10 5-10 5L2 8l10-5ZM2 12l10 5 10-5M2 17l10 5 10-5',
 'leaf':'M20 3C7 2 2 8 5 16c7 8 17 1 15-13ZM3 21 15 9M9 15v-5M9 15h5',
 'mountain':'m2 20 8-15 5 8 3-5 5 12H2ZM7 10l3 2 2-3',
 'crystal':'m12 2 8 7-3 12H7L4 9l8-7ZM4 9h16M12 2 9 9l3 12 3-12-3-7',
 'stone':'m3 9 6-6 10 2 3 10-7 6-12-5V9ZM9 3l3 10 10 2M12 13l3 8M3 9l9 4',
 'sprout':'M12 21v-9M12 15C4 16 2 11 3 6c6-1 9 3 9 9ZM12 12c-1-7 3-10 9-9 1 6-3 10-9 9M5 21h14',
 'flask':'M8 3h8M10 3v7L4 19a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2l-6-9V3M7 15h10',
 'globe':'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0ZM2 12h20M12 2c6 6 6 14 0 20-6-6-6-14 0-20Z',
 'check':'M14 2H5v20h14V7l-5-5ZM14 2v5h5M8 14l3 3 5-6',
 'network':'M12 9V5M9 14l-5 3M15 14l5 3M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0ZM14 3a2 2 0 1 1-4 0 2 2 0 0 1 4 0ZM5 19a2 2 0 1 1-4 0 2 2 0 0 1 4 0ZM23 19a2 2 0 1 1-4 0 2 2 0 0 1 4 0Z',
 'phone':'M5 3h4l2 5-3 2c1 3 3 5 6 6l2-3 5 2v4a2 2 0 0 1-2 2C10 21 3 14 3 5a2 2 0 0 1 2-2Z',
 'mail':'M3 5h18v14H3V5Zm0 1 9 7 9-7',
 'search':'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Zm-2 5 6 6',
 'pin':'M19 9c0 6-7 12-7 12S5 15 5 9a7 7 0 0 1 14 0ZM15 9a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z',
 'menu':'M3 6h18M3 12h18M3 18h18',
 'plus':'M12 5v14M5 12h14'
}

def icon(name, cls=''):
 return f'<svg class="icon {cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="{ICONS.get(name, ICONS["leaf"])}"/></svg>'

def button(text, href, kind='primary'):
 return f'<a class="button button-{kind}" href="{esc(href)}">{text}</a>'

def photo(name, alt, cls='', eager=False, sizes='(max-width: 700px) calc(100vw - 40px), (max-width: 1200px) 45vw, 640px'):
 dimensions = {'chapada': (1800, 2400), 'agua': (1800, 1351), 'rochas': (1800, 1113)}
 width, height = dimensions[name]
 srcset = f'/assets/images/{name}-480.webp 480w, /assets/{name}.webp 800w, /assets/images/{name}-1200.webp 1200w, /assets/images/{name}-1600.webp 1600w'
 return f'<img class="{cls}" src="/assets/{name}.webp" srcset="{srcset}" sizes="{sizes}" alt="{esc(alt)}" loading="{"eager" if eager else "lazy"}" decoding="async" {"fetchpriority=high" if eager else ""} width="{width}" height="{height}">'

def brand():
 return '<a class="brand" href="/" aria-label="Green Rock — página inicial"><img src="/assets/logo.svg" width="48" height="48" alt=""><span>GREEN ROCK<small>GEOLOGIA E MEIO AMBIENTE</small></span></a>'

def header(active):
 links=[('inicio','Início','/'),('sobre','Sobre','/sobre/'),('solucoes','Soluções','/solucoes/'),('consultores','Consultores','/consultores/'),('expert-hub','Expert Hub','/expert-hub/'),('conhecimento','Conhecimento','/conhecimento/')]
 return f'''<a href="#conteudo" class="skip-link">Pular para o conteúdo</a>
 <header class="site-header"><div class="container header-inner">{brand()}
 <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav" aria-label="Abrir menu">{icon('menu')}</button>
 <nav id="main-nav" class="main-nav" aria-label="Navegação principal">{''.join(f'<a href="{href}" '+('aria-current="page" ' if key==active else '')+f'>{label}</a>' for key,label,href in links)}{button('Fale com a Green Rock','/contato/')}</nav>
 </div></header>'''

def cta(title='Conte sobre o seu projeto.', text='Informe a área, a localização e o objetivo. A conversa começa por esses três pontos.'):
 return f'<section class="cta"><div class="container cta-inner"><div><p class="eyebrow light">CONTATO INSTITUCIONAL</p><h2>{title}</h2><p>{text}</p></div>{button("Conversar com a equipe","/contato/","gold")}</div></section>'

def footer():
 return f'''<footer class="site-footer"><div class="container footer-grid"><div>{brand()}<p>Inteligência ambiental, geológica e mineral.<br>Água, geociências e pesquisa aplicada.</p><span class="small">Nordeste · Desde 2024</span></div><div><h2>Explore</h2><a href="/sobre/">A Green Rock</a><a href="/solucoes/">Nossas frentes</a><a href="/consultores/">Consultores</a><a href="/expert-hub/">Expert Hub</a></div><div><h2>Conecte-se</h2><a href="/conhecimento/">Conhecimento</a><a href="/contato/">Solicitar avaliação</a><a href="/expert-hub/#participar">Quero colaborar</a><a href="/privacidade/">Privacidade</a></div><div><h2>Contato institucional</h2><a class="footer-phone" href="tel:+{TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a><p class="small">Atendimento e direcionamento<br>por especialidade.</p></div></div><div class="container footer-bottom"><span>© 2026 Green Rock. Todos os direitos reservados.</span><span>Paisagens ilustrativas · <a href="/creditos/">Créditos das imagens</a></span></div></footer>'''

def write_page(path, title, description, body, active='', extra=''):
 folder = DIST / path
 folder.mkdir(parents=True,exist_ok=True)
 canonical = ORIGIN + ('/'+path+'/' if path else '/')
 extra += f'<meta property="og:url" content="{esc(canonical, quote=True)}">'
 if path == 'consultores':
  extra += '<link rel="stylesheet" href="/assets/consultants.css">'
 if not path:
  extra += '<link rel="stylesheet" href="/assets/entry.css"><script src="/assets/entry.js" type="module"></script>'
 extra += '<link rel="stylesheet" href="/assets/contrast.css">'
 extra += '<link rel="stylesheet" href="/assets/mobile.css">'
 extra += '<link rel="stylesheet" href="/assets/identity.css">'
 if GOOGLE_VERIFICATION:
  extra += f'<meta name="google-site-verification" content="{esc(GOOGLE_VERIFICATION, quote=True)}">'
 if path == '404':
  extra += '<meta name="robots" content="noindex,follow">'
 if not path:
  schema = {'@context':'https://schema.org','@graph':[{'@type':'Organization','@id':ORIGIN+'/#organizacao','name':'Green Rock','url':ORIGIN+'/','logo':ORIGIN+'/assets/logo.svg','telephone':'+'+TEL,'email':EMAIL},{'@type':'WebSite','@id':ORIGIN+'/#site','url':ORIGIN+'/','name':'Green Rock','inLanguage':'pt-BR','publisher':{'@id':ORIGIN+'/#organizacao'}}]}
  extra += '<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False).replace('<','\\u003c')+'</script>'
 html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)} | Green Rock</title><meta name="description" content="{esc(description)}"><meta name="theme-color" content="#123c32"><meta property="og:type" content="website"><meta property="og:title" content="{esc(title)} | Green Rock"><meta property="og:description" content="{esc(description)}"><meta property="og:image" content="{ORIGIN}/assets/chapada.webp"><meta property="og:locale" content="pt_BR"><link rel="canonical" href="{canonical}"><link rel="icon" href="/assets/logo.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/fonts.css"><link rel="stylesheet" href="/assets/style.css"><link rel="stylesheet" href="/assets/refinements.css"><script src="/assets/app.js" defer></script>{extra}</head><body>{header(active)}<main id="conteudo" tabindex="-1">{body}</main>{footer()}<noscript><p class="noscript">Ative o JavaScript para filtrar especialidades e preparar mensagens. Você também pode falar diretamente com a Green Rock pelo telefone <a href="tel:+{TEL}">{PHONE}</a> ou por <a href="mailto:{EMAIL}">e-mail</a>.</p></noscript></body></html>'''
 (folder/'index.html').write_text(html.replace('<br>', '<br> '),encoding='utf-8')

def intro(kicker, title, text, crumb=None):
 return f'<section class="page-intro"><div class="container"><div class="breadcrumb"><a href="/">Início</a><span>/</span>{esc(crumb or kicker)}</div><div class="intro-layout"><h1>{title}</h1><p class="lead">{text}</p></div></div></section>'

def article_card(a, level=3):
 return f'''<article class="article-card"><a class="image-link" href="/conhecimento/{a['id']}/" tabindex="-1" aria-hidden="true">{photo(a['image'],'Paisagem ilustrativa da Chapada Diamantina')}</a><div class="article-meta"><span>{a['category']}</span><span>Leitura · {a['minutes']}</span></div><h{level}><a href="/conhecimento/{a['id']}/">{a['title']}</a></h{level}><p>{a['summary']}</p><a class="text-link" href="/conhecimento/{a['id']}/">Ler conteúdo<span class="sr-only">: {a['title']}</span></a></article>'''

def network():
 return """<div class="hub-ledger"><p class="eyebrow light">COMO AS COMPETÊNCIAS SE REÚNEM</p><dl><div><dt>Consultores</dt><dd>Experiência técnica para o escopo de cada projeto.</dd></div><div><dt>Pesquisadores</dt><dd>Métodos e investigação para perguntas específicas.</dd></div><div><dt>Instituições</dt><dd>Possibilidades de cooperação científica e laboratorial.</dd></div></dl><p class="hub-ledger-note">Participação sujeita a avaliação e disponibilidade.</p></div>"""

def home():
 template = (ROOT / 'templates' / 'home.html').read_text(encoding='utf-8')
 rows = ''.join(f'<a class="expertise-row" href="/solucoes/{item["id"]}/"><span class="expertise-name">{icon(item["icon"])} {item["name"]}</span><span>{item["summary"]}</span><span class="row-action">Ver área</span></a>' for item in [SPECS[5], SPECS[2], SPECS[8], SPECS[3]])
 values = {
  'hero_photo': photo('chapada', 'Formação rochosa ao pôr do sol na Chapada Diamantina, Bahia', eager=True),
  'water_photo': photo('agua', 'Água azul entre camadas rochosas na Bahia'),
  'territory_photo': photo('rochas', 'Vales e formações rochosas em Igatu, na Chapada Diamantina'),
  'specialty_rows': rows,
  'hub_overview': network(),
  'articles': ''.join(article_card(a) for a in ARTICLES[:3]),
  'contact_cta': cta(),
  **{f'{key}_icon': icon(key) for key in ('water', 'layers', 'stone', 'people')}
 }
 for key, value in values.items():
  template = template.replace('{{' + key + '}}', value)
 return (ROOT / 'templates' / 'entry.html').read_text(encoding='utf-8') + template

def solution_card(s):
 return f'<article class="solution-card">{icon(s["icon"])}<span class="small brand-label">{s["brand"]}</span><h2><a href="/solucoes/{s["id"]}/">{s["name"]}</a></h2><p>{s["description"]}</p><a class="text-link" href="/solucoes/{s["id"]}/">Conhecer a frente<span class="sr-only"> {s["name"]}</span></a></article>'

def solutions():
 return intro('SOLUÇÕES','Áreas de atuação','Explore as 11 frentes de competência da Green Rock. O escopo, os profissionais e a disponibilidade são definidos para cada demanda.','Soluções')+f'<section class="section section-top-small"><div class="container"><div class="note"><strong>Um portfólio em desenvolvimento.</strong> As frentes representam nossa proposta de atuação. Na avaliação inicial, confirmamos a capacidade técnica e as condições para o seu projeto.</div><div class="solutions-grid">'+''.join(solution_card(s) for s in SPECS)+'</div></div></section>'+cta()

def specialty(s):
 related = s['group'] in {key for key, _, _ in FILTERS}
 directory_url = '/consultores/' + ('?area=' + s['group'] if related else '')
 directory_label = 'Ver especialidades relacionadas' if related else 'Conhecer os consultores'
 return f'''{intro(s['brand'].upper(),s['name'],s['summary'],'Soluções / '+s['name'])}<section class="section section-top-small"><div class="container detail-grid"><div><p class="lead">{s['description']}</p><h2>Possibilidades de escopo</h2><ul class="check-list">{''.join(f'<li>{icon("check")}{t}</li>' for t in s['topics'])}</ul><h2>Para quem</h2><p>{s['audience']}</p><h2>Competências envolvidas</h2><p>{s['profiles']}</p><div class="note"><strong>Antes de começar</strong><br>{s['prepare']}</div><p class="small muted">Escopo, disponibilidade de profissionais e infraestrutura são avaliados antes da proposta. Esta frente não representa um departamento independente.</p></div><div class="contact-panel">{photo(s['image'],'Paisagem ilustrativa da Chapada Diamantina')}<div class="panel-body"><p class="eyebrow">CONVERSE SOBRE SEU PROJETO</p><h2>Fale sobre esta área.</h2><p>Atendimento institucional Green Rock. Sua demanda será direcionada à especialidade.</p><a class="phone-link" href="tel:+{TEL}">{icon('phone')}{PHONE}</a>{button('Preparar minha demanda','/contato/?area='+s['id'])}<a class="text-link" href="{directory_url}">{directory_label}</a></div></div></div></section>'''

def consultants():
 return render_directory(ROOT, DATA['consultants'], icon, PHONE, TEL)

def contact_form(hub=False):
 prefix = 'hub' if hub else 'contact'
 options = ''.join(f'<option value="{item["id"]}">{item["name"]}</option>' for item in SPECS)
 options += '<option value="quimica">Química industrial</option><option value="juridico">Assessoria jurídica ambiental</option>'
 consultant_field = ''
 if not hub:
  consultant_options = ''.join(f'<option value="{person["id"]}" data-area="{person["contactArea"]}">{esc(person["name"])}</option>' for person in DATA['consultants'])
  consultant_field = f'<div class="form-field"><label for="contact-consultant">Profissional de interesse <span class="muted">(opcional)</span></label><select id="contact-consultant" name="consultant" aria-describedby="contact-consultant-help contact-consultant-error"><option value="">Prefiro o direcionamento da equipe</option>{consultant_options}</select><p class="small muted" id="contact-consultant-help">A Green Rock verifica o escopo e a disponibilidade do profissional.</p><span class="field-error" id="contact-consultant-error" hidden></span></div>'
 def field(name, label, required=False, kind='text', autocomplete='', minimum=0, maximum=160):
  identifier = f'{prefix}-{name}'
  attributes = f' type="{kind}" autocomplete="{autocomplete or "off"}" maxlength="{maximum}"'
  if required: attributes += ' required'
  if minimum: attributes += f' minlength="{minimum}"'
  return f'<div class="form-field"><label for="{identifier}">{label}{" <span>*</span>" if required else ""}</label><input id="{identifier}" name="{name}"{attributes} aria-describedby="{identifier}-error"><span class="field-error" id="{identifier}-error" hidden></span></div>'
 return f"""
 <noscript><p class="note">Para preencher o formulário, ative o JavaScript. Você também pode escrever para <a href="mailto:{EMAIL}">{EMAIL}</a> ou ligar para <a href="tel:+{TEL}">{PHONE}</a>.</p></noscript>
 <form class="contact-form" id="{prefix}-form" data-kind="{prefix}" data-email="{EMAIL}" data-phone="{TEL}" hidden>
   <div class="form-error-summary" role="alert" hidden></div>{consultant_field}
   <div class="form-row">{field('name', 'Nome completo', True, autocomplete='name', minimum=2, maximum=100)}{field('email', 'E-mail profissional', True, kind='email', autocomplete='email', maximum=150)}</div>
   <div class="form-row">{field('organization', 'Formação / vínculo' if hub else 'Empresa / instituição', autocomplete='organization')}{field('location', 'Cidade / UF', True, autocomplete='address-level2', minimum=2, maximum=100)}</div>
   <div class="form-field"><label for="{prefix}-area">{'Especialidade principal' if hub else 'Área de interesse'} <span>*</span></label><select id="{prefix}-area" name="area" aria-describedby="{prefix}-area-error" required><option value="">Selecione uma especialidade</option>{options}<option value="outra">Preciso de orientação / outra demanda</option></select><span class="field-error" id="{prefix}-area-error" hidden></span></div>
   <div class="form-field"><label for="{prefix}-message">{'Sua experiência e disponibilidade' if hub else 'Conte sobre o projeto'} <span>*</span></label><textarea id="{prefix}-message" name="message" rows="5" minlength="15" maxlength="2000" aria-describedby="{prefix}-message-help {prefix}-message-error" placeholder="{'Formação, competências e regiões de interesse. Não inclua documentos ou dados sensíveis.' if hub else 'Objetivo, localização, estágio do projeto e prazo aproximado.'}" required></textarea><div class="field-help" id="{prefix}-message-help"><span>Mínimo de 15 caracteres.</span><span class="character-count">0 / 2.000</span></div><span class="field-error" id="{prefix}-message-error" hidden></span></div>
   <div class="form-field"><label class="checkbox-label" for="{prefix}-privacy"><input type="checkbox" id="{prefix}-privacy" name="privacy" aria-describedby="{prefix}-privacy-error" required><span>Li o <a href="/privacidade/" target="_blank" rel="noopener" aria-label="Aviso de privacidade, abre em nova aba">aviso de privacidade</a> e quero preparar uma mensagem com esses dados para a Green Rock. *</span></label><span class="field-error" id="{prefix}-privacy-error" hidden></span></div>
   <button class="button button-primary" type="submit">Revisar minha mensagem</button>
   <p class="form-help">Você revisa a mensagem aqui e conclui o envio no e-mail ou WhatsApp. Nada é enviado ao preencher este formulário.</p>
   <section class="message-preview" id="{prefix}-preview" tabindex="-1" aria-labelledby="{prefix}-preview-title" hidden>
     <p class="eyebrow">PRONTA PARA REVISÃO</p><h3 id="{prefix}-preview-title">Confira antes de enviar.</h3>
     <pre class="message-body"></pre>
     <div class="actions"><a class="button button-primary message-email" href="mailto:{EMAIL}">Abrir no e-mail</a><a class="button button-outline message-whatsapp" href="https://wa.me/{TEL}" target="_blank" rel="noopener noreferrer">Abrir no WhatsApp</a><button class="text-link copy-message" type="button">Copiar mensagem</button></div>
     <p class="small muted">A mensagem ainda não foi enviada. Se você não usa um aplicativo de e-mail, copie o texto e envie pelo seu webmail.</p><p class="copy-status small" role="status" aria-live="polite"></p>
   </section>
 </form>"""

def hub():
 steps=[('Manifestação de interesse','Você compartilha sua especialidade, experiência e disponibilidade.'),('Qualificação','Formação, experiência e registros aplicáveis são avaliados.'),('Demanda compatível','As competências são consideradas conforme o escopo de cada projeto.'),('Proposta e contratação','Responsabilidades, entregas e condições são definidas para o trabalho.'),('Execução e acompanhamento','O projeto segue com coordenação, validação e avaliação das entregas.')]
 return intro('GREEN ROCK EXPERT HUB','Rede de pesquisadores<br>e consultores.','Uma rede em formação para aproximar empresas, pesquisadores, consultores, universidades e laboratórios.','Expert Hub')+f'''<section class="section section-top-small"><div class="container"><div class="hub-intro-grid"><div><p class="eyebrow">COOPERAÇÃO TÉCNICO-CIENTÍFICA</p><h2>O desafio define a equipe.</h2><p>Cada projeto combina conhecimentos de um jeito. A proposta do Expert Hub é articular essas competências, com escopo e responsabilidades definidos.</p><p>Geólogos, químicos, engenheiros, biólogos, agrônomos, profissionais de SIG, especialistas em ESG e pesquisadores podem manifestar interesse.</p><div class="note">A participação na rede depende de qualificação e disponibilidade. Manifestar interesse não garante contratação ou projetos.</div></div><div class="hub-visual-panel">{network()}</div></div><div class="audience-grid"><article><h3>Empresas e instituições</h3><p>Apresente um desafio de consultoria ou pesquisa para uma avaliação inicial.</p><a class="text-link" href="/contato/">Enviar uma demanda</a></article><article><h3>Pesquisadores e consultores</h3><p>Compartilhe sua área de conhecimento e o interesse em colaborar.</p><a class="text-link" href="#participar">Manifestar interesse</a></article><article><h3>Universidades e laboratórios</h3><p>Converse sobre métodos, infraestrutura e possibilidades de pesquisa conjunta.</p><a class="text-link" href="/contato/?area=pesquisa">Propor uma parceria</a></article></div></div></section><section class="section soft-section"><div class="container"><p class="eyebrow">COMO A REDE SE ORGANIZA</p><h2>Da primeira conversa<br>à entrega técnica.</h2><div class="journey">{''.join(f'<article><span class="journey-dot"></span><h3>{t}</h3><p>{d}</p></article>' for t,d in steps)}</div></div></section><section id="participar" class="section"><div class="container form-layout"><div><p class="eyebrow">FAÇA PARTE DA CONSTRUÇÃO</p><h2>Apresente sua<br>área de trabalho.</h2><p>Prepare uma apresentação breve para o contato institucional. O perfil não é publicado automaticamente no site.</p><p class="muted">Nesta etapa, não é necessário enviar currículo, documentos pessoais ou registros. A continuidade da avaliação será combinada pela equipe.</p></div><div class="form-panel"><h2>Manifestação de interesse</h2><p class="muted">Campos com * são obrigatórios.</p>{contact_form(True)}</div></div></section>'''

def about():
 regions=[('Ceará','Água, rochas ornamentais, grafita e geoprocessamento.'),('Rio Grande do Norte e Paraíba','Pesquisa mineral, pegmatitos e minerais críticos.'),('Pernambuco e Bahia','Água, agricultura irrigada, minerais e remineralizadores.'),('Piauí e Maranhão','Solos, agroquímica e inteligência territorial.'),('Alagoas e Sergipe','Águas, efluentes, gestão ambiental e litoral.')]
 return intro('A GREEN ROCK','Geociências com<br>foco no Nordeste.','Desde 2024, a Green Rock propõe conectar geologia, meio ambiente e pesquisa aplicada, com atenção especial ao Nordeste.','Sobre')+f'''<section class="section section-top-small"><div class="container territory-grid"><figure class="territory-photo">{photo('chapada','Montanhas e vegetação na Chapada Diamantina')}<figcaption>Chapada Diamantina, Bahia · Paisagem ilustrativa</figcaption></figure><div><p class="eyebrow">NOSSA DIREÇÃO</p><h2>Água e geoprocessamento<br>como prioridades.</h2><p>A Green Rock tem como direção integrar competências ambientais, geológicas e minerais. Água e geoprocessamento são as prioridades dessa proposta.</p><p>O desenvolvimento das demais frentes combina pesquisa, articulação de especialistas e avaliação de capacidade para cada demanda.</p><p class="muted">Os 11 núcleos são linhas de competência e comunicação. A composição técnica, a infraestrutura e as condições de atendimento são definidas por projeto.</p></div></div></section><section class="section soft-section"><div class="container"><p class="eyebrow">PRINCÍPIOS DE TRABALHO</p><h2>Clareza em cada etapa.</h2><div class="principles-grid"><article>{icon('flask')}<h3>Rigor técnico</h3><p>Perguntas bem definidas, métodos compatíveis e interpretação contextualizada.</p></article><article>{icon('layers')}<h3>Visão integrada</h3><p>Água, solos, rochas e dados territoriais observados em suas conexões.</p></article><article>{icon('network')}<h3>Cooperação</h3><p>Competências articuladas conforme o desafio e as responsabilidades do projeto.</p></article><article>{icon('check')}<h3>Transparência</h3><p>Escopo, limites, entregas e condições claros desde a proposta.</p></article></div></div></section><section class="section"><div class="container split"><div><p class="eyebrow">PRIORIDADES REGIONAIS</p><h2>Nordeste:<br>diversidade que<br>orienta a pesquisa.</h2><p class="muted">Eixos de interesse para pesquisa e prospecção. Não representam unidades instaladas ou projetos já executados.</p></div><div class="region-list">{''.join(f'<article><h3>{name}</h3><p>{text}</p></article>' for name,text in regions)}</div></div></section>{cta()}'''

def knowledge():
 return intro('CONHECIMENTO','Caderno técnico','Leituras introdutórias sobre água, geociências e sustentabilidade para começar uma conversa técnica.','Conhecimento')+f'<section class="section section-top-small"><div class="container"><div class="article-grid knowledge-grid">'+''.join(article_card(a, level=2) for a in ARTICLES)+'</div><p class="small muted editorial-note">Conteúdo introdutório baseado no portfólio e nos materiais institucionais da Green Rock. A avaliação de cada projeto exige análise específica.</p></div></section>'+cta('Precisa investigar um caso?','Envie o contexto da sua demanda para uma avaliação inicial de escopo.')

def article(a):
 return f'''<article class="reading-page"><div class="container reading-container"><div class="breadcrumb"><a href="/conhecimento/">Conhecimento</a><span>/</span>{a['category']}</div><p class="eyebrow">{a['category'].upper()} · LEITURA DE {a['minutes'].upper()}</p><h1>{a['title']}</h1><p class="lead">{a['summary']}</p><figure>{photo(a['image'],'Paisagem ilustrativa da Chapada Diamantina',eager=True)}<figcaption>Paisagem ilustrativa · Bahia, Brasil</figcaption></figure><div class="reading-body">{''.join(f'<section><h2>{title}</h2><p>{body}</p></section>' for title,body in a['sections'])}<div class="note"><strong>Sobre este conteúdo</strong><br>Texto introdutório elaborado a partir dos materiais institucionais Green Rock 2027. Não substitui a análise técnica de um caso específico.</div><a class="text-link" href="/conhecimento/">Ver todos os conteúdos</a></div></div></article>{cta()}'''

def contact():
 return intro('VAMOS CONVERSAR','Fale com a Green Rock.','Conte o contexto do seu projeto ou entre em contato diretamente com a Green Rock.','Contato')+f'''<section class="section section-top-small"><div class="container form-layout"><div class="contact-info"><h2>Contato institucional.</h2><a class="contact-method" href="tel:+{TEL}">{icon('phone')}<span><small>Telefone</small><strong>{PHONE}</strong></span></a><a class="contact-method" href="mailto:{EMAIL}">{icon('mail')}<span><small>E-mail</small><strong>{esc(EMAIL).replace("@", "@<wbr>")}</strong></span></a><a class="button button-outline" href="https://wa.me/{TEL}?text={quote('Olá, gostaria de conversar com a Green Rock sobre uma demanda técnica.')}" target="_blank" rel="noopener noreferrer">Conversar pelo WhatsApp</a><div class="contact-next"><h3>O que vem depois?</h3><p>A conversa começa com a triagem da demanda. Escopo, disponibilidade e condições de atendimento são avaliados antes de uma proposta.</p></div><p class="small muted">Quer colaborar como pesquisador ou consultor? Use a <a href="/expert-hub/#participar">manifestação de interesse do Expert Hub</a>.</p></div><div class="form-panel"><h2>Apresente seu projeto</h2><p class="muted">Campos com * são obrigatórios.</p>{contact_form()}</div></div></section><section class="section soft-section"><div class="container faq-container"><p class="eyebrow">DÚVIDAS FREQUENTES</p><h2>Antes de começar.</h2><div class="faq"><details><summary>Preciso criar uma conta para entrar em contato?</summary><p>Não. As informações e os canais de contato estão disponíveis sem cadastro no site da Green Rock.</p></details><details><summary>Posso falar com um consultor específico?</summary><p>Nesta etapa, o contato é institucional. Informe a especialidade e sua demanda para que a equipe avalie o direcionamento adequado. Os perfis e os currículos estão na página de consultores. Você pode indicar um profissional ao preparar sua mensagem; a equipe verifica escopo e disponibilidade.</p></details><details><summary>Preencher o formulário já envia minha solicitação?</summary><p>Não. O formulário prepara uma mensagem para você revisar. Escolha e-mail ou WhatsApp e conclua o envio no aplicativo escolhido.</p></details><details><summary>Como é definido o valor de um projeto?</summary><p>O orçamento depende do escopo, das horas técnicas, das atividades de campo, dos ensaios e das demais necessidades identificadas na avaliação inicial.</p></details><details><summary>O cadastro no Expert Hub garante projetos?</summary><p>Não. A manifestação de interesse inicia uma conversa. A participação depende de avaliação, competências, disponibilidade e demandas compatíveis.</p></details></div></div></section>'''

def privacy():
 return intro('PRIVACIDADE','Privacidade e contato','Como funcionam os formulários e os canais de contato desta versão do site.','Privacidade')+f'''<section class="section section-top-small"><div class="container reading-body privacy-copy"><h2>Durante a navegação</h2><p>Esta versão do site não possui cadastro de usuário, publicidade, rastreadores analíticos próprios ou armazenamento de formulários em banco de dados. A infraestrutura de hospedagem pode processar registros técnicos de acesso e controles de segurança.</p><h2>Ao preparar uma mensagem</h2><p>Os campos de nome, e-mail, organização ou formação, cidade, especialidade e descrição são usados no seu navegador para montar a mensagem. O preenchimento e a revisão não transmitem esses campos para a Green Rock nem os gravam no armazenamento local do navegador.</p><h2>Ao escolher um canal</h2><p>Ao abrir e-mail ou WhatsApp, o texto preparado é transferido ao aplicativo ou serviço escolhido. O envio final é feito por você. Esses serviços seguem suas próprias políticas e podem processar os dados a partir dessa abertura. Se preferir, copie a mensagem ou utilize apenas o telefone institucional.</p><h2>Após o envio</h2><p>As informações recebidas pelo contato institucional destinam-se à conversa sobre sua demanda ou interesse profissional. Evite incluir documentos, dados sensíveis ou informações confidenciais nesta primeira mensagem. Condições específicas de uso e guarda de documentos devem ser combinadas com a equipe antes do compartilhamento.</p><h2>Perfis profissionais</h2><p>A manifestação de interesse no Expert Hub não publica seu nome, telefone, currículo ou outros dados no site. A eventual divulgação de um perfil deverá ser tratada separadamente com o profissional.</p><h2>Contato sobre dados pessoais</h2><p>Para solicitar informações, correção ou exclusão de informações enviadas à Green Rock, escreva para <a href="mailto:{EMAIL}">{EMAIL}</a>. Os detalhes de tratamento e retenção da operação institucional devem ser confirmados nesse canal.</p><p class="small muted">Aviso referente às funcionalidades desta versão do site. Atualizado em 13 de dezembro de 2026.</p></div></section>'''

def credits():
 items=json.loads((DIST/'assets/image-credits.json').read_text(encoding='utf-8'))
 body = intro('CRÉDITOS','Imagens e autoria','As paisagens e a apresentação são ilustrativas. Os retratos da página de consultores identificam os profissionais apresentados.','Créditos')+'<section class="section section-top-small"><div class="container credits-grid">'+''.join(f'<article>{photo(i["file"].split(".")[0],"Paisagem da Bahia")}<h2>{esc(i["author"])}</h2><p>Fotografia disponibilizada pela Unsplash.</p><a class="text-link" href="{esc(i["source"])}" target="_blank" rel="noopener noreferrer">Ver fotografia original</a></article>' for i in items)+'''</div></section><section class="section soft-section"><div class="container reading-body"><h2>Apresentação cinematográfica</h2><p>A paisagem de rochas e vegetação é uma composição ilustrativa adaptada do arquivo moss-island.html fornecido à Green Rock como referência visual. Não representa uma área de estudo, instalação ou equipamento da empresa.</p><p>A imagem e o vídeo de origem estão identificados no <a href="/assets/cinematic/sources.json">registro de fontes da apresentação</a>. A autoria e os direitos desses materiais permanecem com seus respectivos titulares.</p><p>A navegação, os textos e a composição da interface foram adaptados para a Green Rock. Fontes Montserrat e Open Sans, distribuídas sob a SIL Open Font License, são hospedadas localmente.</p></div></section>'''

 profiles = ''.join(f'<li><a href="{person["lattes"]}" target="_blank" rel="noopener noreferrer">{esc(person["name"])}</a></li>' for person in DATA['consultants'])
 return body + f'<section class="section" id="retratos"><div class="container reading-body"><h2>Retratos dos consultores</h2><p>Fotografias de perfil e nomes consultados nos currículos públicos da Plataforma Lattes em 13 de dezembro de 2026. Os retratos são apresentados sem alteração da identidade dos profissionais. A autoria e os direitos das fotografias permanecem com seus respectivos titulares.</p><ul class="profile-credits">{profiles}</ul><p>As áreas apresentadas no diretório seguem a indicação da Green Rock. Os textos sobre formação e experiência resumem os currículos vinculados, quando essas informações estão disponíveis.</p></div></section>'

PAGES=[('', 'Inteligência ambiental, geológica e mineral', 'Geologia, meio ambiente, água, geoprocessamento e pesquisa aplicada. Conheça as frentes da Green Rock e encontre a especialidade para seu projeto.',home(),'inicio'),('sobre','Sobre a Green Rock','Conheça a proposta da Green Rock: ciência, tecnologia e sustentabilidade com foco no Nordeste.',about(),'sobre'),('solucoes','Soluções e frentes de atuação','Explore as 11 frentes de competência Green Rock, de água e hidroquímica a rochas, ESG e pesquisa aplicada.',solutions(),'solucoes'),('consultores','Consultores e especialidades','Encontre consultoria em água, rochas, geoprocessamento, meio ambiente e ESG. Perfis, áreas de atuação e currículos Lattes. Contato institucional pela Green Rock.',consultants(),'consultores'),('expert-hub','Expert Hub','Uma rede em formação de pesquisadores, consultores e instituições. Conheça a proposta e manifeste interesse.',hub(),'expert-hub'),('conhecimento','Conhecimento','Conteúdos introdutórios sobre água, geociências, rochas e sustentabilidade.',knowledge(),'conhecimento'),('contato','Fale com a Green Rock','Apresente seu projeto, prepare uma mensagem ou fale com o atendimento institucional da Green Rock.',contact(),'contato'),('privacidade','Privacidade','Como os formulários e os canais de contato desta versão do site tratam suas informações.',privacy(),''),('creditos','Créditos das imagens','Autores e origens das fotografias ilustrativas usadas no site Green Rock.',credits(),'')]
for path,title,description,body,active in PAGES:
 write_page(path,title,description,body,active)
for s in SPECS:
 write_page('solucoes/'+s['id'],s['name'],s['description'],specialty(s),'solucoes')
for a in ARTICLES:
 write_page('conhecimento/'+a['id'],a['title'],a['summary'],article(a),'conhecimento')
write_page('404','Página não encontrada','Encontre seu caminho no site Green Rock.',intro('PÁGINA NÃO ENCONTRADA','Vamos encontrar<br>o caminho certo.','A página que você procura não está neste endereço.','Página não encontrada')+'<section class="section section-top-small"><div class="container actions">'+button('Voltar ao início','/')+button('Explorar soluções','/solucoes/','outline')+'</div></section>')
(DIST/'404.html').write_text((DIST/'404/index.html').read_text(encoding='utf-8'),encoding='utf-8')
(DIST/'assets/site-data.json').write_text(json.dumps({'contact':CONTACT,'specialties':[{'id':s['id'],'name':s['name']} for s in SPECS]},ensure_ascii=False),encoding='utf-8')
paths=[p[0] for p in PAGES]+['solucoes/'+s['id'] for s in SPECS]+['conhecimento/'+a['id'] for a in ARTICLES]
(DIST/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{ORIGIN}/{p+"/" if p else ""}</loc></url>' for p in paths)+'</urlset>',encoding='utf-8')
(DIST/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+ORIGIN+'/sitemap.xml\n',encoding='utf-8')
(DIST/'_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n/assets/*\n  Cache-Control: public, max-age=0, must-revalidate\n',encoding='utf-8')
print(f'Built {len(paths)} content pages plus 404, sitemap and assets in {DIST}')
