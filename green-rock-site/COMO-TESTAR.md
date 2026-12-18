# Como testar o site Green Rock

## Abrir a versão publicada

Acesse https://green-rock-esg-hub-2027.projetochatplus.chatgpt.site com a conta proprietária do projeto no Sites. Esta publicação continua privada. O controle de acesso da hospedagem não é um cadastro Green Rock.

Se estiver vendo uma versão anterior, use Ctrl+F5 no Windows ou Command+Shift+R no Mac.

## Testar a apresentação no computador

1. Abra a página inicial com a janela maximizada, zoom de 100% e mouse ou trackpad. A apresentação exige uma área útil de pelo menos 1100 × 620 pixels, ponteiro preciso e preferência de movimento normal.
2. Aguarde a imagem e o vídeo. A primeira etapa apresenta a Green Rock com uma paisagem ilustrativa de rochas e vegetação.
3. Role devagar. A câmera se aproxima da paisagem e os textos passam por quatro etapas: Território, Investigação, Especialidades e Conexões. Role para cima para reverter; use os botões na base para ir diretamente a cada etapa.
4. Clique em **Pular apresentação**. O conteúdo institucional deve receber o foco e ficar visível abaixo do cabeçalho.
5. Teste os links de água, geoprocessamento, rochas e consultores. Eles devem abrir as páginas correspondentes.
6. Reduza a janela, abra em um celular ou ative a preferência de movimento reduzido do sistema. O conteúdo deve abrir diretamente, sem baixar a imagem e o vídeo da apresentação. No Windows, a preferência costuma estar em Configurações → Acessibilidade → Efeitos visuais → Efeitos de animação.

A apresentação também é omitida quando o navegador informa economia de dados, rede 3G/2G, memória de até 2 GB ou até dois núcleos. Nesses casos, o conteúdo institucional aparece diretamente.

Amplie o texto para 200% e confira também Soluções, Expert Hub e Consultores em telas estreitas e de computador. O menu e os cartões devem se reorganizar sem rolagem horizontal. Quando os textos da apresentação não couberem entre os controles, o site deve abrir diretamente o conteúdo e liberar a mídia; ao restaurar o tamanho, a apresentação volta a ficar disponível em computadores elegíveis.

Se o vídeo falhar ou não carregar em 15 segundos, a apresentação permanece estática e o acesso ao conteúdo continua disponível. O site não força animações contra a preferência de acessibilidade.

## Roteiro funcional completo

| Área | O que testar | Resultado esperado |
| --- | --- | --- |
| Navegação | Todos os itens do menu e o logotipo | Página correta; logotipo retorna ao início |
| Celular | Menu, fechar com Escape e tocar fora dele | Menu abre e fecha, sem cortar conteúdo |
| Teclado | Tab, Shift+Tab, Enter e Escape | Foco visível; primeiro atalho permite pular ao conteúdo |
| Consultores | Sete filtros e busca por “Fátima”, “geoestatística”, “petrógrafo” e “poço” | Resultados pertinentes e contagem atualizada; oito profissionais no filtro Todos |
| Retratos e currículos | Conferir os oito perfis e abrir cada link Lattes | Nome, foto e currículo da mesma pessoa; Luzia e Joel com links diferentes |
| Profissional escolhido | Clicar em “Consultar disponibilidade” em cada perfil | Formulário com nome e área selecionados; prévia inclui o profissional escolhido |
| Duas áreas de Fátima | Filtrar Química Industrial, depois Jurídico Ambiental e abrir seu contato | Área do formulário acompanha o filtro selecionado |
| Busca vazia | Pesquisar “zzzzzz”, depois limpar | Aviso de ausência de resultados; retorno aos oito profissionais |
| Compartilhamento | Copiar a URL após filtrar; abrir novamente | Busca e categoria preservadas; botão Voltar restaura a categoria anterior |
| Especialidades | Abrir cada uma das 11 páginas | Texto completo, contato institucional e área pré-selecionada ao solicitar atendimento |
| Contato e Hub | Tentar revisar sem preencher, com e-mail inválido ou descrição curta | Erros junto aos campos e foco no primeiro campo inválido |
| Mensagem | Preencher corretamente, revisar e editar um campo | Prévia correta; qualquer edição invalida a prévia anterior |
| Destinos | Conferir botões de e-mail e WhatsApp na prévia | Greenrockconsultoriambiental@gmail.com e +55 85 98525-6284 |
| Cópia | Copiar a mensagem e colar em um editor | Texto completo; se a permissão de cópia falhar, orientação para copiar manualmente |
| FAQ e artigos | Expandir dúvidas e abrir os quatro artigos | Conteúdo legível e links funcionando |
| Erro 404 | Acessar /pagina-inexistente/ | Página Green Rock com caminho para voltar ao site |
| Sem JavaScript | Desativar JavaScript e recarregar | Conteúdo e navegação continuam disponíveis; formulários são substituídos por canais diretos |
| Responsividade | 320, 390, 768, 1024, 1440 e 1920 pixels | Sem rolagem horizontal ou sobreposição de textos |

Os testes automatizados conferem o endereço e o texto preparados, sem enviar mensagens. Para validar o recebimento, envie você uma mensagem identificada como teste pelo e-mail e pelo WhatsApp e confirme a chegada com a Green Rock. Preencher o formulário sozinho não realiza envio.

## Executar a cópia local

Na pasta `green-rock-site`, com Python 3 instalado:

```powershell
python build.py
python preview.py
```

Abra http://127.0.0.1:4173 e mantenha o terminal aberto. Use Ctrl+C para encerrar. Não abra o HTML diretamente por duplo clique: caminhos e módulos JavaScript precisam de um servidor HTTP. O servidor local atende apenas este computador e já reproduz a página 404.

## Repetir os testes automatizados

O site não precisa de Node.js em produção. Node.js e Playwright são usados apenas para testes. Com Node.js instalado, abra outro terminal na pasta do projeto:

```powershell
npm install --no-save playwright axe-core
npx playwright install chromium webkit
node qa-browser.cjs
node qa-mobile.cjs
$env:BROWSER='webkit'
node qa-browser.cjs
node qa-mobile.cjs
node qa-entrance.cjs
Remove-Item Env:BROWSER
node qa-entrance.cjs
```

O servidor `python preview.py` deve estar rodando. A saída deve terminar sem erro. Os seis relatórios (`chromium-results.json`, `webkit-results.json`, `mobile-chromium-results.json`, `mobile-webkit-results.json`, `entrance-chromium-results.json` e `entrance-webkit-results.json`) devem conter `"status": "passed"`. Use `QA_OUTPUT` para reunir todos os resultados em uma única pasta fora do site publicado. Sem essa variável, os testes gerais e da apresentação usam `../green-rock-revisao-qa`; os testes móveis usam `../green-rock-mobile-qa`.

Para ambientes com navegador já instalado, os scripts aceitam `PLAYWRIGHT_PATH`, `CHROMIUM_PATH`, `WEBKIT_PATH`, `AXE_PATH`, `QA_OUTPUT` e `TEST_URL`. Não é necessário defini-los na instalação comum acima.

Para repetir especificamente a revisão móvel e guardar seus resultados na pasta atual:

```powershell
$env:QA_OUTPUT='../green-rock-mobile-qa'
node qa-mobile.cjs
$env:BROWSER='webkit'
node qa-mobile.cjs
Remove-Item Env:BROWSER
```

Confira também manualmente uma tela em retrato e paisagem: abra o menu, toque em Consultores, filtre Água, busque Érika e abra seu contato. Nome e área devem chegar selecionados. Amplie o texto do navegador e confira a legibilidade. Os testes simulados não substituem testar o telefone real que será usado.

## Cobertura e limites

A revisão de 13/12/2026 abrange as 24 páginas de conteúdo e a página 404 em Chromium e WebKit, em sete larguras, incluindo os oito perfis, filtros por área e encaminhamento nominal. São verificados links internos e âncoras, imagens, filtros, formulários, teclado, ausência de envio automático e de armazenamento de campos em localStorage/sessionStorage. O axe verifica os critérios automatizados de acessibilidade contemplados pelo roteiro.

O roteiro da animação verifica as quatro etapas, avanço e retorno do vídeo, capítulos, opção de pular, quatro tamanhos de computador, redução de movimento, touch, celular e falhas no carregamento da mídia. A inspeção visual incluiu computador e celular. A cópia foi testada com permissões simuladas, nos caminhos de sucesso e recusa.

WebKit automatizado não equivale a testar todos os aparelhos Apple. A fluidez nos computadores reais, o comportamento de cada aplicativo de e-mail/WhatsApp, o recebimento de mensagens e uma avaliação manual com leitores de tela ainda devem ser confirmados nos dispositivos da operação. Os testes reduzem falhas conhecidas; não garantem ausência de todo erro possível.
