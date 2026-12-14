# Revisão visual e funcional — 14/12/2026

Versão com identidade editorial Green Rock: verde profundo, ações em verde-lima, fotografia ampla, ícones de especialidades, perfis com retratos reais e animação cinematográfica preservada.

## Ambiente e cobertura

Windows, Python 3.13.2, Node.js 24.14.0 e Playwright com Chromium headless shell 1243 e WebKit 2359. Testes realizados no servidor local `http://127.0.0.1:4173`, com axe para acessibilidade automatizada. Não foram usados aparelhos físicos.

| Verificação | Resultado |
| --- | --- |
| 24 páginas de conteúdo e 404, títulos, imagens e 50 destinos internos | Aprovado nos dois motores |
| Layout de 320 a 1920 px, toque e orientação horizontal | Aprovado |
| 25 páginas × 5 larguras com texto a 200%, por motor | 250 combinações aprovadas, sem rolagem horizontal |
| Oito consultores, sete filtros, busca com acentos, URL, histórico e contato nominal | Aprovado |
| Dois formulários: validação, prévia, cópia e destinos de e-mail/WhatsApp | Aprovado, sem mensagens reais enviadas |
| Teclado, menu móvel, ausência de JavaScript e página 404 | Aprovado |
| Quatro capítulos da animação, avanço/retorno, pular e preservação do foco | Aprovado |
| Movimento reduzido, tela menor, economia de dados e falha de mídia | Aprovado |
| Console, recursos e acessibilidade automatizada das páginas estáticas | Sem erros ou violações detectados nos cenários executados |
| URLs canônicas, Open Graph, sitemap, robots e configuração de domínio | Aprovado em fixture de domínio alternativo |

Os oito relatórios JSON finais têm estado `passed`. Capturas e relatórios locais ficam em `../green-rock-audit-qa/design-tests/`; as capturas de composição ficam em `../green-rock-audit-qa/design/`, fora de `dist/`.

## Correções incluídas

- Contraste da descrição na abertura verde e consistência de cabeçalhos, botões e ícones.
- Quebra de títulos e links de especialidades em telas estreitas com texto ampliado, incluindo WebKit.
- Quebra legível do e-mail institucional e organização móvel de perfis e contato.
- Navegação desktop que se reorganiza quando o texto cresce.
- Apresentação que libera a mídia e abre o conteúdo quando falta espaço para leitura, retomando quando as condições voltam a permitir.
- Destinos de filtros das especialidades de pesquisa e metadados Open Graph alinhados às URLs canônicas.

## Desempenho observado

Na medição local Chromium com rede de 1,6 Mbps, latência de 150 ms e CPU 4× mais lenta, os recursos medidos da página inicial somaram **419.157 bytes**, com LCP de **2.064 ms** e CLS aproximado de **0,00006**. A soma usa `encodedBodySize` dos recursos e não inclui o documento HTML, cabeçalhos HTTP nem recursos carregados depois de outras interações. É uma medição de laboratório, não uma promessa de velocidade para qualquer conexão.

A apresentação não é baixada em celular e nas condições de economia ou acessibilidade previstas. Fotografias responsivas, retratos WebP, fontes locais e ausência de framework em produção mantêm o carregamento enxuto.

## Conferência antes de apresentar à cliente

1. Execute `python preview.py` na pasta do site e abra `http://127.0.0.1:4173`.
2. Abra início, consultores e contato antes da reunião. No computador elegível, percorra os quatro capítulos e use **Pular apresentação**.
3. Demonstre uma busca por profissional, o filtro de área e o contato com o nome selecionado.
4. Preencha um exemplo fictício e use **Revisar minha mensagem**. O envio é concluído no aplicativo de e-mail ou WhatsApp, escolhido pelo visitante.
5. Confira também o endereço publicado em outro navegador. A versão Sites continua restrita ao proprietário; para a reunião, compartilhe a tela autenticada ou use a demonstração local.

Veja `COMO-TESTAR.md` para repetir os testes. A revisão não garante ausência de todo defeito possível. Permanecem fora do teste a entrega real de mensagens, aparelhos físicos e a implantação futura na Vercel com domínio próprio.
