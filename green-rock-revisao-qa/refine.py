from pathlib import Path
import json

root = Path(__file__).resolve().parent.parent / 'green-rock-site'
p = root / 'build.py'
s = p.read_text(encoding='utf-8')

def replace_function(name, next_name, code):
 global s
 start = s.index('def '+name+'(')
 end = s.index('def '+next_name+'(', start)
 s = s[:start] + code.strip() + '\n\n' + s[end:]

replace_function('home','solution_card', '''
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
  'contact_cta': cta()
 }
 for key, value in values.items():
  template = template.replace('{{' + key + '}}', value)
 return template
''')

replace_function('network','home', '''
def network():
 return """<div class="hub-ledger"><p class="eyebrow light">COMO AS COMPETÊNCIAS SE REÚNEM</p><dl><div><dt>Consultores</dt><dd>Experiência técnica para o escopo de cada projeto.</dd></div><div><dt>Pesquisadores</dt><dd>Métodos e investigação para perguntas específicas.</dd></div><div><dt>Instituições</dt><dd>Possibilidades de cooperação científica e laboratorial.</dd></div></dl><p class="hub-ledger-note">Participação sujeita a avaliação e disponibilidade.</p></div>"""
''')

replace_function('contact_form','hub', '''
def contact_form(hub=False):
 prefix = 'hub' if hub else 'contact'
 options = ''.join(f'<option value="{item["id"]}">{item["name"]}</option>' for item in SPECS)
 def field(name, label, required=False, kind='text', autocomplete='', minimum=0, maximum=160):
  identifier = f'{prefix}-{name}'
  attributes = f' type="{kind}" autocomplete="{autocomplete or "off"}" maxlength="{maximum}"'
  if required: attributes += ' required'
  if minimum: attributes += f' minlength="{minimum}"'
  return f'<div class="form-field"><label for="{identifier}">{label}{" <span>*</span>" if required else ""}</label><input id="{identifier}" name="{name}"{attributes} aria-describedby="{identifier}-error"><span class="field-error" id="{identifier}-error" hidden></span></div>'
 return f"""
 <noscript><p class="note">Para preencher o formulário, ative o JavaScript. Você também pode escrever para <a href="mailto:{EMAIL}">{EMAIL}</a> ou ligar para <a href="tel:+{TEL}">{PHONE}</a>.</p></noscript>
 <form class="contact-form" id="{prefix}-form" data-kind="{prefix}" data-email="{EMAIL}" data-phone="{TEL}" hidden>
   <div class="form-error-summary" role="alert" hidden></div>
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
''')

replacements = {
 "def article_card(a):": "def article_card(a, level=3):",
 '<h3><a href="/conhecimento/{a[\'id\']}/">{a[\'title\']}</a></h3>': '<h{level}><a href="/conhecimento/{a[\'id\']}/">{a[\'title\']}</a></h{level}>',
 "''.join(article_card(a) for a in ARTICLES)": "''.join(article_card(a, level=2) for a in ARTICLES)",
 '<div class="topbar">': '<div class="topbar" role="region" aria-label="Informações institucionais">',
 'Ciência aplicada. Compromisso com o território.': 'Consultoria ambiental, geológica e mineral · Nordeste',
 "def cta(title='Vamos entender o seu desafio?', text='Conte o que você precisa. O primeiro passo é construir um bom escopo.'):": "def cta(title='Conte sobre o seu projeto.', text='Informe a área, a localização e o objetivo. A conversa começa por esses três pontos.'):",
 'DA PERGUNTA AO PROJETO': 'CONTATO INSTITUCIONAL',
 'Conhecimento conectado ao seu território.': 'Água, geociências e pesquisa aplicada.',
 '<h3>Explore</h3>': '<h2>Explore</h2>',
 '<h3>Conecte-se</h3>': '<h2>Conecte-se</h2>',
 '<h3>Contato institucional</h3>': '<h2>Contato institucional</h2>',
 '<main id="conteudo">': '<main id="conteudo" tabindex="-1">',
 '<link rel="stylesheet" href="/assets/style.css">': '<link rel="stylesheet" href="/assets/style.css"><link rel="stylesheet" href="/assets/refinements.css">',
 "'Competências diferentes.<br>Uma visão integrada.'": "'Áreas de atuação'",
 "'O conhecimento certo<br>para a sua demanda.'": "'Encontre sua<br>especialidade.'",
 "'Pessoas que conectam<br>ciência e possibilidades.'": "'Rede de pesquisadores<br>e consultores.'",
 "'Ciência, tecnologia<br>e um olhar para o território.'": "'Geociências com<br>foco no Nordeste.'",
 "'Perguntar. Investigar.<br>Compartilhar.'": "'Caderno técnico'",
 "'Toda boa solução começa<br>entendendo a demanda.'": "'Fale com a Green Rock.'",
 "'Seus dados,<br>com clareza.'": "'Privacidade e contato'",
 "'O território<br>pelas lentes de quem o vê.'": "'Fotografias e autoria'",
 'Seu conhecimento<br>pode encontrar<br>novas conexões.': 'Apresente sua<br>área de trabalho.',
 'Conhecimento técnico<br>para decisões conscientes.': 'Água e geoprocessamento<br>como prioridades.',
 'Um primeiro contato<br>faz a diferença.': 'Fale sobre esta área.',
 '<aside class="contact-info">': '<div class="contact-info">',
 '</p></aside><div class="form-panel">': '</p></div><div class="form-panel">',
 '<aside class="contact-panel">': '<div class="contact-panel">',
 '</div></aside></div></section>': '</div></div></div></section>',
 "s['name']+' '+s['brand']+' '+s['profiles']": "' '.join([s['name'], s['brand'], s['profiles'], s['description'], *s['topics']])",
 '<input type="search" id="specialty-search"': '<input type="search" id="specialty-search" maxlength="120"',
 '</label><span class="result-count"': '</label><button type="button" class="clear-search" aria-label="Limpar texto da busca" hidden>Limpar</button><span class="result-count"',
 "cta('Uma pergunta pode iniciar um projeto.','Conte o contexto da sua demanda e converse sobre os próximos passos.')": "cta('Precisa investigar um caso?','Envie o contexto da sua demanda para uma avaliação inicial de escopo.')",
 'A rede está em formação. Os contatos abaixo são institucionais; os perfis e telefones individuais serão disponibilizados após validação.': 'O atendimento é centralizado pela Green Rock. Escolha a área e descreva sua demanda; os perfis individuais serão publicados após validação.',
 '© 2027 Green Rock.': '© 2026 Green Rock.'
}
for old,new in replacements.items():
 if old not in s: raise RuntimeError('Replacement not found: '+old)
 s=s.replace(old,new)

s=s.replace('def photo(name, alt, cls=\'\', eager=False):\n return', "def photo(name, alt, cls='', eager=False):\n dimensions = {'chapada': (1800, 2400), 'agua': (1800, 1351), 'rochas': (1800, 1113)}\n width, height = dimensions[name]\n return")
s=s.replace('width="1800" height="1200">\'', 'width="{width}" height="{height}">\'')
p.write_text(s,encoding='utf-8')

data_path=root/'content.json';data=json.loads(data_path.read_text(encoding='utf-8'))
summaries={
 'agua':'Monitoramento de águas, poços e efluentes.',
 'geoprocessamento':'Mapas, sensoriamento remoto e análise espacial.',
 'ambiental':'Estudos, monitoramento e gestão de resíduos.',
 'mineracao':'Pesquisa geológica e caracterização mineral.',
 'minerais-criticos':'Caracterização de minerais estratégicos.',
 'rochas':'Investigação de manchas, fissuras e alterações.',
 'agrominerais':'Caracterização mineral e pesquisa de solos.',
 'pesquisa':'Desenho de estudos e interpretação geoquímica.',
 'esg':'Diagnóstico, indicadores e planos de ação.',
 'conformidade':'Condicionantes, documentação e responsabilidades.',
 'expert-hub':'Articulação de competências por projeto.'
}
titles={
 'qualidade-da-agua':'O que definir antes de monitorar a qualidade da água',
 'inteligencia-territorial':'Como os mapas apoiam um diagnóstico ambiental',
 'patologias-em-rochas':'Manchas e fissuras em rochas: o que observar',
 'esg-na-pratica':'Como organizar uma agenda ESG com indicadores'
}
for item in data['specialties']:item['summary']=summaries[item['id']]
for item in data['articles']:
 item['title']=titles[item['id']]
 item['minutes']='2 min'
data_path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
credits=root/'dist/assets/image-credits.json'; c=json.loads(credits.read_text(encoding='utf-8'))
for item in c:item['use']='Paisagem ilustrativa; não representa projeto executado pela Green Rock.'
credits.write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Updated editorial templates, form markup, accessibility and source content.')
