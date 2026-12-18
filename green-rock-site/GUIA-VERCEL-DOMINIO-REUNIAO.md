# Green Rock: Vercel, domínio e reunião online

Roteiro atualizado em 18/12/2026 para o repositório `Gabriel07-gif/GreenRock`. O código do site está em `green-rock-site/`; os arquivos públicos prontos estão em `green-rock-site/dist/`. O contato de e-mail é **Greenrockconsultoriambiental@gmail.com**.

## 1. Publicar na Vercel

1. Entre na [Vercel](https://vercel.com/) usando a conta que administrará o site. Para o site comercial da Green Rock, escolha um plano que permita uso comercial, como Pro; o Hobby é limitado a uso pessoal ou não comercial. Confira o preço no painel antes de contratar. [Termos da Vercel](https://vercel.com/legal/terms).
2. Escolha **Add New → Project**, conecte o GitHub e autorize acesso ao repositório **Gabriel07-gif/GreenRock**. Se ele não aparecer, ajuste a permissão da integração GitHub para esse repositório.
3. Clique em **Import** e use estas configurações:

   | Campo | Valor |
   | --- | --- |
   | Repositório | `Gabriel07-gif/GreenRock` |
   | Branch de produção | `main` |
   | Root Directory | `green-rock-site` |
   | Framework Preset | `Other` |
   | Build Command | vazio |
   | Install Command | vazio |
   | Output Directory | `dist` |
   | Variáveis de ambiente | nenhuma necessária nesta versão |

4. O arquivo `green-rock-site/vercel.json` já fornece as opções de build, instalação e saída. Se o painel mostrar substituições manuais antigas, alinhe-as à tabela. Clique em **Deploy** e aguarde **Ready**.
5. Abra o endereço de produção fornecido pela Vercel. Teste início, `/consultores/`, `/contato/` e uma URL inexistente. A rota inexistente deve mostrar a página 404. Teste também em uma janela anônima; se houver proteção de implantação, ajuste o acesso do projeto antes de distribuir o link.

O site publica HTML, CSS, JavaScript e mídia já gerados; não depende de Node ou Python em produção. Alterações enviadas à branch de produção acionam novas implantações quando a integração Git está ativa. [Configuração de build](https://vercel.com/docs/builds/configure-a-build), [integração Git](https://vercel.com/docs/git).

## 2. Comprar o domínio no Registro.br

1. Abra o [Registro.br](https://registro.br/) e pesquise o nome aprovado pela cliente. Não considere um nome disponível sem consultar o painel.
2. Se estiver disponível, clique em **Registrar**, crie ou acesse a conta e preencha os dados solicitados do titular. Recomenda-se que a empresa/cliente seja titular do próprio domínio e mantenha acesso à conta.
3. Confira a grafia, o período contratado e o valor exibido. Conclua o registro e o pagamento no próprio Registro.br; acompanhe a confirmação no painel.
4. Para um domínio novo, use o serviço DNS do Registro.br. A compra do domínio e a hospedagem na Vercel são serviços separados.

[Registro de novos domínios](https://registro.br/ajuda/registro-de-novos-dominios/), [tutoriais administrativos](https://registro.br/ajuda/tutoriais-administrativos/).

## 3. Conectar o domínio à Vercel

Os nomes `seudominio.com.br` e `www.seudominio.com.br` abaixo são exemplos. Substitua-os pelo domínio comprado.

1. No projeto da Vercel, abra **Settings → Domains**. Adicione `seudominio.com.br` e `www.seudominio.com.br`. Escolha qual será o endereço principal; configure o outro para redirecionar para ele.
2. A Vercel mostrará os registros DNS necessários. Copie os valores do **seu projeto**; não use um IP ou CNAME encontrado em um tutorial antigo.
3. No Registro.br, abra o domínio e a seção **DNS**. Se o DNS estiver no Registro.br, acesse **Configurar endereçamento → Modo avançado**, ou **Configurar zona DNS** se o modo avançado já estiver ativo. Aguarde eventual transição indicada pelo painel.
4. Crie ou ajuste os registros do site conforme os valores apresentados pela Vercel:

   | Tipo | Nome no Registro.br | Destino |
   | --- | --- | --- |
   | `A` | vazio, para a raiz do domínio | IP informado pela Vercel |
   | `CNAME` | `www` | destino CNAME informado pela Vercel |
   | `TXT`, se solicitado | nome exato informado | valor de verificação informado |

5. Evite registros duplicados ou conflitantes para a raiz e o `www`. Preserve os demais registros, especialmente MX e TXT usados por e-mail e verificações. Se o domínio já utiliza outro provedor DNS, faça os apontamentos nesse provedor; alterar servidores DNS sem migrar a zona pode interromper outros serviços.
6. Salve e volte à Vercel para verificar o status. Aguarde a propagação e a configuração válida; não há um prazo único garantido. O HTTPS é emitido automaticamente após a validação do domínio.
7. Confira o site com e sem `www`, o redirecionamento para o endereço principal e a conexão HTTPS. Teste no Wi-Fi e na rede móvel.

[DNS da Vercel](https://vercel.com/docs/domains/working-with-domains/add-a-domain), [DNS do Registro.br](https://registro.br/tecnologia/caracteristicas-tecnicas/), [certificados HTTPS](https://vercel.com/docs/domains/working-with-ssl).

## 4. Atualizar as URLs do próprio site

A configuração local recebida nesta revisão usa `https://green-rock.gabrielricarte000.workers.dev/`. Antes de divulgar a versão da Vercel, atualize `origin` em **green-rock-site/site-config.json** para o endereço de produção da Vercel ou para o domínio definitivo. Exemplo:

```json
{
  "origin": "https://www.seudominio.com.br",
  "googleVerification": ""
}
```

Mantenha qualquer código de verificação real já existente. `origin` deve conter apenas o protocolo HTTPS e o domínio, sem caminhos de páginas. Dentro da pasta `green-rock-site`, execute:

```powershell
python build.py
```

Isso atualiza as URLs canônicas, o sitemap, robots.txt, Open Graph e os dados estruturados. Abra o repositório **GreenRock** no seu cliente Git, confira as mudanças em `green-rock-site/site-config.json` e `green-rock-site/dist/`, faça commit e push para `main`. Aguarde o novo deploy na Vercel. No PowerShell, partindo da raiz do repositório GreenRock, os comandos equivalentes são:

```powershell
git add -- green-rock-site/site-config.json green-rock-site/dist
git commit -m "Atualiza dominio de producao da Green Rock"
git push origin main
```

Para gerar um ZIP estático atualizado, execute `python package_deploy.py` dentro de `green-rock-site`. Esse ZIP é útil para hospedagens com upload manual; a integração Git da Vercel usa os arquivos do repositório.

Depois da publicação pública, siga `DEPLOY-E-GOOGLE.md` para verificar a propriedade no Search Console e enviar `sitemap.xml`. A inclusão no Google depende do rastreamento e não é imediata nem garantida.

## 5. Mostrar o site em reunião online

1. Antes da reunião, abra o site no computador e percorra a animação, consultores, busca e contato. Feche notificações e abas pessoais. Use o carregador e a conexão mais estável disponível.
2. No Google Meet, entre na reunião normalmente e escolha **Apresentar agora → Uma guia**. Selecione a guia do site, não a própria guia da reunião. Esse modo permite continuar navegando dentro do site enquanto apresenta. Em Zoom ou Teams, compartilhe a janela do navegador pelo controle equivalente. [Ajuda do Google Meet](https://support.google.com/meet/answer/9308856?hl=pt-BR).
3. Siga um roteiro de aproximadamente cinco minutos: animação e proposta da empresa; áreas de atuação; consultores e currículos; busca por Érika na área de água; contato com o profissional selecionado; visão do celular.
4. Demonstre o formulário com dados fictícios e clique em **Revisar minha mensagem**. Explique que o visitante conclui o envio no aplicativo de e-mail ou WhatsApp. O destinatário de e-mail deve ser `Greenrockconsultoriambiental@gmail.com`.
5. Para mostrar a adaptação móvel, diminua a largura da janela ou use a visualização de dispositivo do navegador. Um teste no aparelho real complementa essa simulação.
6. Mantenha uma alternativa local: dentro de `green-rock-site`, execute `python preview.py` e abra `http://127.0.0.1:4173`. O site e sua mídia local podem ser apresentados por compartilhamento de tela mesmo sem carregar a hospedagem. Esse endereço funciona apenas no seu computador e não deve ser enviado como link de acesso à cliente.
7. Se usar o endereço privado do Sites, compartilhe sua tela autenticada. Para a cliente navegar sozinha, use o endereço de produção da Vercel com o acesso conferido em janela anônima. Não compartilhe senhas.

## Se algo não funcionar

- **Página inicial 404 na Vercel:** confira Root Directory `green-rock-site`, Output Directory `dist` e a presença de `dist/index.html` no commit implantado.
- **Alteração não aparece:** confirme o repositório, branch e commit no deploy; confira se `python build.py` foi executado antes do commit.
- **Domínio inválido:** compare os registros com o painel do projeto, confira qual provedor administra o DNS e aguarde a propagação indicada.
- **E-mail não abre:** configure um aplicativo padrão de e-mail ou use **Copiar mensagem** na prévia. O site não envia mensagens automaticamente.
- **Animação não aparece no celular:** é o comportamento previsto para poupar recursos. No computador, movimento reduzido ou falta de espaço também abre diretamente o conteúdo.

Nenhum domínio foi comprado nem uma nova implantação na Vercel foi criada durante a preparação deste roteiro.
