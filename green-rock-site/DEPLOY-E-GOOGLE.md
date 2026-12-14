# Publicação e presença no Google

O site é estático: HTML, CSS, JavaScript e arquivos de mídia. A pasta `dist/` é a versão pronta para hospedagem. Python só gera as páginas; não precisa rodar no servidor público.

A versão do Sites está publicada em https://green-rock-esg-hub-2027.projetochatplus.chatgpt.site, com acesso restrito ao proprietário. Nenhum domínio próprio está associado. As melhorias desta revisão preservam esse acesso. Para o Google ler o conteúdo, o endereço definitivo precisa estar público, acessível sem login e sem bloqueio ao Googlebot. [Requisitos técnicos do Google](https://developers.google.com/search/docs/essentials/technical).

## Escolher onde publicar

Você pode manter o projeto no Sites e tornar seu acesso público nas configurações de compartilhamento. Se usar um domínio próprio, associe-o ao projeto e configure no provedor do domínio os registros DNS apresentados pela hospedagem. Não copie endereços DNS de outro projeto.

Outra opção de deploy manual é o Cloudflare Pages, que aceita uma pasta de arquivos prontos ou um ZIP. O pacote preparado por este projeto tem `index.html` diretamente na raiz e inclui as subpastas e a página 404. [Documentação de upload direto](https://developers.cloudflare.com/pages/get-started/direct-upload/).

## Preparar o endereço definitivo

1. Escolha a hospedagem e o endereço público que será usado. Pode começar com o endereço oferecido pela hospedagem; domínio próprio não é obrigatório.
2. Abra `site-config.json` na pasta `green-rock-site` e altere apenas `origin` para a URL HTTPS definitiva. Exemplo fictício:

   ```json
   {
     "origin": "https://www.seudominio.com.br",
     "googleVerification": ""
   }
   ```

3. Na pasta do projeto, execute:

   ```powershell
   python package_deploy.py
   ```

Esse comando gera as páginas e cria `Green_Rock_Deploy.zip` na pasta acima do projeto. Ele atualiza canonical, sitemap, robots.txt e os dados estruturados com o endereço configurado. O ZIP de deploy contém somente os arquivos públicos; `Green_Rock_Site_2027.zip` é o pacote completo para manutenção.

Se a hospedagem só fornecer a URL depois do primeiro upload, faça o primeiro deploy, copie a URL fornecida para `site-config.json`, gere o pacote novamente e atualize o mesmo projeto. Repita essa atualização quando adotar um domínio próprio. Usar uma URL antiga em canonical e sitemap pode indicar ao buscador o endereço errado.

## Deploy manual no Cloudflare Pages

1. Entre na sua conta Cloudflare e abra **Workers & Pages**.
2. Crie um projeto **Pages** com upload direto de arquivos. A documentação identifica esse fluxo como **Create application → Get started → Drag and drop your files**.
3. Envie `Green_Rock_Deploy.zip` e conclua **Deploy site**. Para atualizações, use **Create a new deployment** no mesmo projeto.
4. Confira a URL pública em uma janela anônima. Abra `/consultores/`, `/contato/`, `/sitemap.xml` e uma rota inexistente para verificar a página 404.

O upload manual de Pages não se converte depois em integração Git no mesmo projeto. Se preferir publicação automática a cada alteração, escolha a integração Git desde o início, publique a pasta `dist/` já gerada e use preset de site estático, sem framework. A Cloudflare também oferece Workers Static Assets para novos projetos; este roteiro descreve especificamente o fluxo de Pages ainda documentado. [Métodos e limitações de upload](https://developers.cloudflare.com/pages/get-started/direct-upload/).

Para domínio próprio em Pages, adicione-o primeiro em **Custom domains** do projeto e siga o assistente. Um subdomínio como `www` pode usar CNAME no provedor DNS atual; o domínio raiz exige a configuração de zona/nameservers indicada pela Cloudflare. Espere a ativação do HTTPS antes de divulgar. [Configuração de domínio](https://developers.cloudflare.com/pages/configuration/custom-domains/).

## Solicitar a indexação no Google

1. Abra o [Google Search Console](https://search.google.com/search-console/about).
2. Adicione seu site. Para domínio próprio, a propriedade **Domínio** usa verificação no DNS. Para um endereço de hospedagem ou apenas uma URL específica, use **Prefixo do URL**, incluindo `https://` e o endereço completo.
3. Confirme a propriedade seguindo o método fornecido pelo Google. Este projeto suporta a tag HTML: copie somente o valor do atributo `content` da tag `google-site-verification` para `googleVerification` em `site-config.json`, gere o ZIP novamente e faça novo deploy. O código deve permanecer nas próximas versões. Não é necessário instalar Analytics para essa verificação. [Métodos de verificação](https://support.google.com/webmasters/answer/9008080).
4. Em **Sitemaps**, envie `sitemap.xml`. O arquivo já contém as 24 páginas de conteúdo; a página de erro não está na lista. [Envio de sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).
5. Em **Inspeção de URL**, informe a página inicial, faça o teste da URL publicada e solicite indexação. Acompanhe o relatório de páginas para identificar bloqueios ou problemas.

A solicitação não garante inclusão ou posição nos resultados. O rastreamento pode levar dias ou semanas; repetir o pedido não acelera o processo. [Orientações sobre nova indexação](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl).

## Conferência depois do deploy

- Abrir sem login, inclusive em aba anônima e no celular.
- Confirmar HTTPS, endereço correto em canonical, `/robots.txt` e `/sitemap.xml`.
- Repetir o roteiro de [COMO-TESTAR.md](COMO-TESTAR.md), incluindo menu, oito consultores, filtros, telefones e formulários.
- Enviar uma mensagem identificada como teste no aplicativo de e-mail/WhatsApp e confirmar o recebimento; o formulário apenas prepara a mensagem.
- Avaliar a URL pública no [PageSpeed Insights](https://pagespeed.web.dev/) e consultar os relatórios do Search Console. Os testes locais não incluem os efeitos da hospedagem, distância, rede real ou aparelhos de todos os visitantes.

As configurações de domínio, compartilhamento público e Search Console não foram executadas nesta revisão: o pedido foi para explicar como fazê-las. A versão de revisão permanece no Sites com o acesso existente.
