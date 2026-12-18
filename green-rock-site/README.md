# Green Rock — site institucional e Expert Hub

Site em português, com identidade verde profundo, verde mineral e acentos em verde-lima, fontes Montserrat e Open Sans hospedadas no próprio site e fotografias reais da Bahia. Desenvolvido com base nos quatro arquivos enviados pelo usuário e atualizado com os profissionais e currículos Lattes indicados em 13/12/2026.

## Conteúdo entregue

- 24 páginas de conteúdo, além da página 404.
- Início, sobre, soluções, consultores, Expert Hub, conhecimento, contato, privacidade e créditos.
- 11 páginas de especialidades: água, SIG, ambiental, mineração, minerais críticos, rochas ornamentais, agrominerais, pesquisa, ESG, conformidade técnica e consultoria multidisciplinar.
- Diretório com oito profissionais, fotos originais do Lattes, currículos individuais, sete filtros e busca por nome, área e tema que ignora acentos.
- Quatro artigos introdutórios baseados nos materiais institucionais.
- Formulários separados para demandas de clientes e manifestação de interesse de profissionais.
- Apresentação cinematográfica exclusiva para computador: aproximação guiada pela rolagem, quatro etapas, navegação por capítulos e opção de pular.

## Contato e funcionamento dos formulários

O usuário autorizou usar **(85) 98525-6284 como contato institucional por especialidade**. Nenhum consultor individual foi inventado. O e-mail de atendimento, atualizado por solicitação do usuário em 18/12/2026, é **Greenrockconsultoriambiental@gmail.com**.

Os formulários validam os campos e mostram uma mensagem para revisão. O visitante escolhe abrir e-mail, abrir WhatsApp ou copiar o texto. O envio é concluído no aplicativo escolhido, nunca simulado pelo site. Nenhum dado pessoal é persistido no navegador ou enviado ao servidor pelo formulário. A operação real da caixa de e-mail, da linha telefônica e do WhatsApp precisa ser confirmada pela Green Rock; os testes não enviam mensagens reais.

O botão de cada perfil leva ao contato com o profissional e a área pré-selecionados. O nome escolhido é incluído no texto revisado. Fátima Andréa participa dos filtros de Química Industrial e Jurídico Ambiental; a área do contato acompanha esse filtro. O telefone exibido é sempre institucional, nunca apresentado como número pessoal do consultor.

## Login

Não é necessário login próprio para este site institucional, o catálogo de especialidades e o primeiro contato. Um portal com currículos privados, contratos, propostas e projetos deve ser uma etapa posterior com autenticação real, autorização por papel, banco de dados, política de retenção, recuperação de acesso e registros de auditoria. Uma tela de senha sem essa estrutura não foi criada.

A hospedagem inicial no Sites é privada, para o proprietário. O eventual acesso exigido pelo Sites é uma proteção da hospedagem, separado de uma conta Green Rock. A publicação aberta ao público e a configuração de domínio próprio dependem de uma alteração explícita de audiência/configuração.

## Tecnologias e manutenção

- HTML semântico: páginas completas, navegáveis sem depender de um aplicativo JavaScript.
- CSS: identidade visual e layouts responsivos.
- JavaScript: menu móvel, busca, filtros, validação, preparação de mensagens e controle da apresentação.
- Vídeo HTML5 H.264: sequência sem áudio, com quadros independentes para busca por rolagem. Imagem, vídeo e controlador são locais e carregados apenas em computador elegível.
- Python 3: gerador estático de páginas, sem bibliotecas externas.
- SVG: símbolo e ícones vetoriais.
- JSON: conteúdo estruturado e créditos das fotografias.

Mais linguagens não melhorariam este escopo. Não há servidor de aplicação, banco de dados, painel administrativo ou dependências de framework em produção.

Para alterar textos, edite `content.json`, `build.py` e os arquivos `templates/home.html` e `templates/entry.html`. Para alterar estilo e comportamento, edite `dist/assets/style.css`, `refinements.css`, `contrast.css`, `mobile.css`, `identity.css` e `app.js`. A apresentação usa `entry.css`, `entry.js` e `cinematic/entrance.js`.

Os perfis estão no campo `consultants` de `content.json`. A página é renderizada por `consultant_directory.py` com `templates/consultants.html` e `dist/assets/consultants.css`. Retratos ficam em `dist/assets/consultores/`. Cada registro mantém o ID Lattes, a fonte da foto e a data da consulta. Novos registros exigem nome, área, foto e currículo associados à mesma pessoa.

A apresentação é ativada com área útil mínima de 1100 × 620 px, hover, ponteiro preciso e preferência de movimento normal. Celulares, dispositivos touch e movimento reduzido abrem diretamente no conteúdo, sem carregar imagem ou vídeo da apresentação. Falhas de mídia mantêm a imagem estática e a opção de pular. O controlador só atualiza durante a interação, suspende o processamento fora da área visível e ao ocultar a aba, e libera a mídia quando deixa de ser elegível. A referência visual é o arquivo `moss-island.html` fornecido pelo usuário; origem e direitos estão documentados em `/creditos/`.

```powershell
python build.py
python preview.py
```

Abra http://127.0.0.1:4173. Os caminhos são relativos à raiz do servidor; abrir o HTML diretamente por `file://` não é o modo de uso suportado.

## Validação

Consulte **[COMO-TESTAR.md](COMO-TESTAR.md)** para o roteiro manual, instalação das dependências de teste e comandos completos.

`qa-browser.cjs` testa as 25 páginas, links e âncoras, imagens, acessibilidade automatizada, filtros, busca, URL e histórico, formulários, prévias, cópia, teclado, 404 e sete larguras. `qa-entrance.cjs` testa a apresentação cinematográfica e seus modos alternativos. Playwright e axe-core são dependências de desenvolvimento, sem presença no site publicado.

```powershell
$env:PLAYWRIGHT_PATH='caminho/para/node_modules/playwright'
$env:CHROMIUM_PATH='caminho/para/chrome-headless-shell.exe'
node qa-browser.cjs
```

Capturas e resultados ficam no diretório definido por `QA_OUTPUT`, fora da publicação. A revisão de 18/12/2026 usou `../green-rock-audit-qa/restore-2026-12-18/`. Os documentos originais e suas extrações não estão no diretório público `dist/`.

## Limites editoriais preservados

As frentes são propostas de competência; não foram apresentadas como departamentos consolidados. O Hub aparece como rede em formação. Não há depoimentos, nomes de clientes, métricas de sucesso, parceiros, laboratório próprio ou certificações inventadas. Metas de 2027 não foram transformadas em resultados. Não foi divulgado usuário de Instagram cuja disponibilidade não foi confirmada. As fotografias são ilustrativas e têm créditos em `/creditos/`.

O símbolo em SVG é uma adaptação vetorial da direção visual dos documentos, sem alegação de ser arquivo oficial aprovado da marca. O aviso de privacidade descreve as funcionalidades implementadas e não substitui a definição das práticas institucionais de tratamento e retenção de dados.

## Arquivos principais

- `build.py`: geração das páginas e estrutura compartilhada.
- `content.json`: especialidades, artigos e contatos.
- `dist/`: versão pronta para hospedagem estática.
- `.openai/hosting.json`: identidade e configuração de hospedagem Sites.
- `ANALISE-DOCUMENTOS.md`: síntese dos quatro documentos e decisões.
- `qa-browser.cjs`: verificação de fluxos no navegador.
- `qa-entrance.cjs`: verificação da animação e das condições de ativação.
- `preview.py`: servidor local com página 404 personalizada.
- `COMO-TESTAR.md`: roteiro de teste manual e automatizado.
- `templates/`: estrutura editável da página inicial e da apresentação.

Para hospedar em outro domínio, ajuste `origin` em `site-config.json` e execute `python package_deploy.py`. O pacote `Green_Rock_Deploy.zip` contém somente `dist/`, com `index.html` na raiz. Veja [DEPLOY-E-GOOGLE.md](DEPLOY-E-GOOGLE.md) para publicação, domínio, verificação do Search Console e envio do sitemap.

## Celular e carregamento

O menu móvel abre sobre a página, respeita a altura disponível e permite rolagem interna. Controles principais têm pelo menos 44 px de altura, campos usam fonte de 16 px ou maior, e os layouts foram preparados para telas estreitas, tablets e orientação horizontal.

As fotografias de paisagem têm versões de 480, 800, 1200 e 1600 px selecionadas por `srcset`/`sizes`. Os oito retratos usam WebP sem perda: os pixels e as dimensões foram comparados com os PNGs originais. Os originais estão em `source-assets/images/`, fora da publicação. Para regenerar imagens após uma alteração, instale Pillow e execute `python optimize_assets.py`; a geração normal de páginas não depende de Pillow.

Além de celular, touch e movimento reduzido, a apresentação é omitida quando as APIs do navegador indicam economia de dados, conexão 3G/2G, até 2 GB de memória ou até dois núcleos. Navegadores sem essas APIs seguem as condições de tela, ponteiro e movimento. O site permanece navegável sem JavaScript.

`qa-mobile.cjs` acrescenta cenários de toque, rotação, texto a 200%, seleção de profissional e restrições de recursos. Em Chromium, inclui rede de 1,6 Mbps, latência de 150 ms e CPU 4× mais lenta simuladas. Use `QA_OUTPUT` para definir onde salvar os relatórios.

## Identidade visual e Vercel

Veja o [passo a passo de Vercel, Registro.br e reunião online](GUIA-VERCEL-DOMINIO-REUNIAO.md). Em 18/12/2026, o diretório voltou ao cabeçalho e aos cartões aprovados nas imagens do usuário, mantendo busca, filtros, acessibilidade e adaptação móvel.

A revisão visual usa composição editorial, verde profundo, ações em verde-lima, fotografias amplas e diretório com os cartões de consultores aprovados pelo usuário. `identity.css` é carregado após os demais estilos, preservando os cartões definidos em `consultants.css`. Os retratos reais e a animação original são preservados.

O arquivo `vercel.json` publica `dist/` sem instalar dependências ou executar um build remoto. Execute `python build.py` antes de commitar alterações de conteúdo. Ao importar o repositório GreenRock na Vercel, selecione `green-rock-site` como Root Directory. Atualize `site-config.json` com o domínio de produção e regenere as páginas antes de publicar nesse domínio.
