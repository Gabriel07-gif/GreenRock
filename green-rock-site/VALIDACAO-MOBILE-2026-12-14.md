# Revisão para celular e desempenho — 14/12/2026

## O que mudou

- Menu para toque com altura limitada à área disponível, rolagem interna e fechamento por Escape ou toque fora do menu.
- Controles principais de pelo menos 44 px, formulários com texto de 16 px ou maior e adaptação a telas estreitas e paisagem.
- Correção de transbordamento dos seletores no WebKit ao ampliar o texto a 200%.
- Fotografias responsivas em quatro larguras, carregamento tardio das imagens secundárias e retratos WebP sem perda. Os oito retratos preservam todos os pixels RGBA dos PNGs originais, verificados na conversão.
- Apresentação omitida em celular, touch, movimento reduzido e quando as APIs disponíveis indicam economia de dados, 3G/2G, até 2 GB de memória ou até dois núcleos.
- Configuração central de endereço e verificação do Google, dados estruturados básicos da organização, sitemap com 24 páginas e página de erro marcada com `noindex`.
- Script que gera um ZIP apenas com os arquivos públicos, acompanhado do guia [DEPLOY-E-GOOGLE.md](DEPLOY-E-GOOGLE.md).

## Medição comparável de recursos iniciais

Navegador Chromium, 390 × 844 px, densidade 2, toque, cache vazio, servidor local. Medida: soma de `encodedBodySize` dos recursos carregados até o repouso da rede, sem rolar a página. Exclui o documento HTML principal e não representa a soma de todos os arquivos do site.

| Página | Antes | Depois | Redução |
| --- | ---: | ---: | ---: |
| Inicial | 1.444.408 bytes | 385.513 bytes | 73,3% |
| Consultores | 585.893 bytes | 293.272 bytes | 49,9% |

O carregamento pode variar conforme resolução, densidade, imagens que o navegador antecipa e cache. O vídeo de aproximadamente 4,15 MB permanece disponível para computadores elegíveis e não é baixado pelo celular.

## Cobertura

Os testes gerais conferem as 25 páginas, 51 links internos, imagens, sete larguras, buscas, filtros, formulários, prévias, cópia, teclado, página 404 e navegação sem JavaScript. O axe verifica critérios automatizáveis de acessibilidade. Os cenários móveis acrescentam toque, retrato e paisagem, texto ampliado, contato nominal e restrições simuladas de recursos.

Em Chromium, há um cenário adicional com rede de 1,6 Mbps, latência de 150 ms e CPU 4× mais lenta. Ele verifica menu funcional, recursos iniciais abaixo de 500 kB e estabilidade visual. As métricas locais são de laboratório e não substituem dados dos visitantes ou avaliação da URL pública no PageSpeed Insights.

Os relatórios JSON, logs e capturas desta revisão ficam em `../green-rock-mobile-qa/`. O roteiro para reproduzi-los está em [COMO-TESTAR.md](COMO-TESTAR.md).

## Limites

O site não foi testado em todos os modelos de aparelho ou navegadores antigos. O recebimento de e-mail/WhatsApp depende dos canais reais e deve ser confirmado separadamente. A indexação depende de tornar o endereço público, verificar a propriedade e solicitar o rastreamento; nenhuma inclusão ou posição no Google é garantida.
