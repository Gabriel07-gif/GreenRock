# Revisão visual e funcional — 13/12/2026

A apresentação foi adaptada da referência `moss-island.html` fornecida pelo usuário. O vídeo de 5 segundos foi otimizado para aproximadamente 4,15 MB, sem áudio, com quadros independentes para avanço e retorno por rolagem. Há quatro etapas, navegação por capítulos, opção de pular e alternativa estática em caso de falha. Os recursos da apresentação só são solicitados em computador com ponteiro preciso e movimento habilitado.

A paleta combina verde profundo com acentos em verde-lima. Ícones, cartões de consultores, botões, estados de seleção e rodapé receberam contraste reforçado. As fontes locais usam arquivos por peso para manter a espessura consistente no Chromium e no WebKit. Nomes, fotos, currículos e contato institucional dos oito consultores foram preservados.

## Verificações concluídas

| Verificação | Resultado |
| --- | --- |
| 24 páginas de conteúdo e página 404 | Aprovadas em Chromium e WebKit |
| Layout em 320, 360, 390, 768, 1024, 1440 e 1920 px | Sem transbordamento horizontal detectado |
| 51 links internos e âncoras | Destinos válidos |
| Imagens, títulos e idioma | Verificados |
| Busca, filtros, URL e histórico dos consultores | Aprovados |
| Formulários, validação, prévia, cópia e encaminhamento | Aprovados; nenhum envio real executado |
| Teclado, menu móvel e conteúdo sem JavaScript | Aprovados |
| Acessibilidade automatizada com axe | Nenhuma violação detectada nos cenários executados |
| Quatro etapas da apresentação e retorno do vídeo | Aprovados em Chromium e WebKit |
| Apresentação em 1100×620, 1366×768, 1440×1000 e 1920×1080 | Sem sobreposição entre texto e controles |
| Celular, touch e movimento reduzido | Apresentação desativada, sem carregar sua mídia |
| Falha de mídia | Imagem estática e acesso ao conteúdo preservados |

Os relatórios JSON e as capturas estão em `../green-rock-moss-qa/`. O roteiro para reproduzir os testes está em [COMO-TESTAR.md](COMO-TESTAR.md).

Os testes não certificam todos os dispositivos nem substituem uma avaliação manual com leitores de tela. O recebimento de mensagens precisa ser confirmado nos canais institucionais reais. A aparência foi revisada visualmente; não existe garantia técnica de que alguém atribuirá ou deixará de atribuir a autoria a uma ferramenta específica.
