from pathlib import Path
import json

root = Path(__file__).resolve().parent.parent / 'green-rock-site'
p = root / 'build.py'
s = p.read_text(encoding='utf-8')
start = s.index('<h2>Composição tridimensional</h2>')
end = s.index('</div></section>', start)
s = s[:start] + '<h2>Apresentação cinematográfica</h2><p>A paisagem de rochas e vegetação é uma composição ilustrativa adaptada do arquivo moss-island.html fornecido à Green Rock como referência visual. Não representa uma área de estudo, instalação ou equipamento da empresa.</p><p>A imagem e o vídeo de origem estão identificados no <a href="/assets/cinematic/sources.json">registro de fontes da apresentação</a>. A autoria e os direitos desses materiais permanecem com seus respectivos titulares.</p><p>A navegação, os textos e a composição da interface foram adaptados para a Green Rock. Fontes Montserrat e Open Sans, distribuídas sob a SIL Open Font License, são hospedadas localmente.</p>' + s[end:]
s = s.replace('As paisagens e a cena 3D são ilustrativas.', 'As paisagens e a apresentação são ilustrativas.')
for old,new in [('curr?culos','currículos'),('p?blicos','públicos'),('s?o','são'),('altera??o','alteração'),('?reas','áreas'),('diret?rio','diretório'),('indica??o','indicação'),('forma??o','formação'),('experi?ncia','experiência'),('informa??es','informações'),('est?o','estão'),('dispon?veis','disponíveis')]:
    s = s.replace(old,new)
p.write_text(s,encoding='utf-8')
sources=json.loads((root.parent/'green-rock-moss-qa/reference-assets.json').read_text(encoding='utf-8'))
(root/'dist/assets/cinematic/sources.json').write_text(json.dumps({'reference':'moss-island.html, fornecido pelo usuário em 13/12/2026','purpose':'Paisagem ilustrativa; não representa um local, instalação ou resultado da Green Rock.','assets':sources,'processing':'Vídeo sem áudio, 1440 px, H.264 com quadros independentes para rolagem. Imagem original preservada.','rights':'Autoria e direitos permanecem com os respectivos titulares. O arquivo de referência não informa uma licença aberta.'},ensure_ascii=False,indent=2),encoding='utf-8')

p=root/'README.md'; s=p.read_text(encoding='utf-8')
s=s.replace('verde profundo, verde mineral e dourado','verde profundo, verde mineral e acentos em verde-lima')
s=s.replace('Apresentação 3D exclusiva para computador, com rotação e aproximação guiadas pela rolagem, três etapas de conteúdo e opção de pular.','Apresentação cinematográfica exclusiva para computador: aproximação guiada pela rolagem, quatro etapas, navegação por capítulos e opção de pular.')
s=s.replace('Three.js / WebGL 2: composição 3D com modelos CC0, carregada apenas em computador elegível. Bibliotecas, modelos e texturas são locais.','Vídeo HTML5 H.264: sequência sem áudio, com quadros independentes para busca por rolagem. Imagem, vídeo e controlador são locais e carregados apenas em computador elegível.')
s=s.replace('`refinements.css` e `app.js`','`refinements.css`, `contrast.css` e `app.js`')
s=s.replace('`scene/entrance-scene.js`','`cinematic/entrance.js`')
s=s.replace('sem carregar os recursos 3D. Falhas de WebGL ou dos modelos mantêm uma apresentação estática com opção de pular. A renderização para fora da área visível e ao ocultar a aba; a cena é liberada quando deixa de ser elegível.','sem carregar imagem ou vídeo da apresentação. Falhas de mídia mantêm a imagem estática e a opção de pular. O controlador só atualiza durante a interação, suspende o processamento fora da área visível e ao ocultar a aba, e libera a mídia quando deixa de ser elegível. A referência visual é o arquivo `moss-island.html` fornecido pelo usuário; origem e direitos estão documentados em `/creditos/`.')
s=s.replace('apresentação 3D e seus modos alternativos','apresentação cinematográfica e seus modos alternativos')
s=s.replace('`green-rock-revisao-qa`, fora da publicação','`green-rock-moss-qa`, fora da publicação')
p.write_text(s,encoding='utf-8')

p=root/'COMO-TESTAR.md'; s=p.read_text(encoding='utf-8')
s=s.replace('ponteiro preciso e suporte a WebGL 2.','ponteiro preciso e preferência de movimento normal.')
s=s.replace('Aguarde o carregamento inicial dos modelos. A primeira etapa apresenta a Green Rock com rochas e vegetação em 3D.','Aguarde a imagem e o vídeo. A primeira etapa apresenta a Green Rock com uma paisagem ilustrativa de rochas e vegetação.')
s=s.replace('A rocha gira e se aproxima; os textos mudam de “O território é o nosso ponto de partida” para “Da amostra ao mapa” e “Conhecer antes de decidir”. Role para cima para reverter a sequência.','A câmera se aproxima da paisagem e os textos passam por quatro etapas: Território, Investigação, Especialidades e Conexões. Role para cima para reverter; use os botões na base para ir diretamente a cada etapa.')
s=s.replace('sem baixar o pacote 3D','sem baixar a imagem e o vídeo da apresentação')
s=s.replace('Se a placa gráfica ou o navegador não oferecer WebGL 2, a apresentação permanece estática e o acesso ao conteúdo continua disponível.','Se o vídeo falhar ou não carregar em 15 segundos, a apresentação permanece estática e o acesso ao conteúdo continua disponível.')
s=s.replace('caminhos e módulos 3D precisam de um servidor HTTP','caminhos e módulos JavaScript precisam de um servidor HTTP')
s=s.replace("Remove-Item Env:BROWSER\nnode qa-entrance.cjs", "node qa-entrance.cjs\nRemove-Item Env:BROWSER\nnode qa-entrance.cjs")
s=s.replace('`entrance-results.json`','`entrance-chromium-results.json` e `entrance-webkit-results.json`')
s=s.replace('Na revisão de 12/12/2026, as 24 páginas de conteúdo e a página 404 passaram pelos testes em Chromium e WebKit, em sete larguras. A revisão de consultores de 13/12/2026 repete os testes das páginas e acrescenta a conferência dos oito perfis, filtros por área e encaminhamento nominal.','A revisão de 13/12/2026 abrange as 24 páginas de conteúdo e a página 404 em Chromium e WebKit, em sete larguras, incluindo os oito perfis, filtros por área e encaminhamento nominal.')
s=s.replace('A animação foi testada em Chromium com WebGL, nas três etapas, em quatro tamanhos de computador, além de redução de movimento, touch, celular, indisponibilidade de WebGL e falha no carregamento do modelo.','O roteiro da animação verifica as quatro etapas, avanço e retorno do vídeo, capítulos, opção de pular, quatro tamanhos de computador, redução de movimento, touch, celular e falhas no carregamento da mídia.')
s=s.replace('A fluidez em placas gráficas reais','A fluidez nos computadores reais')
p.write_text(s,encoding='utf-8')
