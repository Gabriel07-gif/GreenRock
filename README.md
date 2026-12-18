# Green Rock

Site institucional, diretório de consultores e Expert Hub. O código completo está em [`green-rock-site/`](green-rock-site/): HTML, CSS, JavaScript, gerador Python, conteúdo, fontes, imagens, vídeo e arquivos de publicação.

## Executar

Com Python 3 instalado, abra um terminal na pasta `green-rock-site`:

```powershell
python build.py
python preview.py
```

Abra http://127.0.0.1:4173. Não abra o HTML por duplo clique; os caminhos e módulos usam um servidor HTTP. Encerre o servidor com Ctrl+C.

## Publicar na Vercel

Importe este repositório e selecione **Root Directory: `green-rock-site`**. O `vercel.json` nessa pasta configura **Other**, sem comandos de instalação/build na hospedagem, com **Output Directory: `dist`**. A pasta `dist` está incluída no repositório.

Antes da publicação definitiva, altere `origin` em `green-rock-site/site-config.json` para o domínio HTTPS escolhido, execute `python build.py` dentro da pasta do site e inclua os arquivos gerados no próximo commit. Isso atualiza as URLs canônicas, os metadados e o sitemap. Ao editar conteúdo ou templates, sempre regenere `dist` antes do commit.

O `vercel.json` também replica os cabeçalhos básicos usados na hospedagem estática. Configure o domínio no painel da Vercel e use os registros DNS indicados para o projeto no Registro.br. A configuração deste repositório não compra domínio, não altera DNS e não cria uma implantação na Vercel por conta própria.

## Conteúdo e validação

- [Documentação do site](green-rock-site/README.md)
- [Como testar](green-rock-site/COMO-TESTAR.md)
- [Publicação e Google](green-rock-site/DEPLOY-E-GOOGLE.md)
- [Passo a passo: Vercel, Registro.br e reunião online](green-rock-site/GUIA-VERCEL-DOMINIO-REUNIAO.md)
- [Conteúdo e profissionais](green-rock-site/content.json)

A apresentação com quatro capítulos foi preservada e se adapta às preferências de movimento, ao dispositivo e ao espaço de leitura. Os formulários preparam mensagens para revisão; o envio é concluído pelo visitante no WhatsApp ou e-mail. Os telefones dos perfis são institucionais.

Os arquivos-fonte são versionados como arquivos normais, sem depender de submódulos. Pastas de testes locais e logs não fazem parte do site publicado.
