# Hostinger: rota manual e problemas comuns

Usar só se o envio do zip (Passo 4, item 3 do SKILL.md) não funcionar.

   - **Se o envio do zip não funcionar:** escolher **Começar do zero** > **Próximo**, esperar o site ser criado e seguir os itens abaixo.
4. **Gerenciador de arquivos:** no painel desse novo site, abrir **Arquivos** > **Gerenciador de arquivos** (File Manager) e entrar em **public_html**. Normalmente já existe um `default.php` ou `DO_NOT_UPLOAD_HERE`: não apagar, o `index.html` passa na frente.
5. **Novo** > **Novo arquivo** > `index.html` > Enter. O arquivo abre no editor.
6. **Colocar o conteúdo:** o editor da Hostinger não aceita colar o arquivo pelo navegador. O jeito que funciona é **digitar** o HTML no editor, assim:
   - Gerar uma versão do HTML **em uma linha só** (tirar quebras de linha e espaços entre as tags). Com várias linhas, o editor coloca recuo e fecha tags sozinho e estraga o arquivo. Em uma linha ele não mexe.
   - Clicar no editor, **Cmd+A** e **Delete** para garantir que está vazio.
   - Digitar o HTML em **partes de até uns 9 mil caracteres** (ex.: até o `</head>`, depois blocos de seções). Antes de cada parte, apertar **Cmd+End** para ir ao fim. Partes muito grandes travam o navegador.
   - **Cmd+S** para salvar.
7. Repetir os passos 5 e 6 para `privacy.html`.
8. Clicar em **Implantar** (Deploy), no alto do Gerenciador de arquivos (mostra o número de alterações pendentes). **Sem implantar, a página não vai ao ar.** Deve aparecer "Implementadas X alterações, em produção".
9. Não mexer em mais nada da hospedagem.

## Problemas comuns

- **A página oficial muda conforme o país de quem acessa:** o link de afiliado já leva para a página do país escolhido no gerador. Se aparecer outra moeda, confira no checkout pelo endereço (ex.: `/checkout/ca/`) e avise no resumo que a moeda é uma suposição.
- **O editor da Hostinger não aceita colar:** é bloqueio do navegador. Não peça ao semeador para liberar: digite o HTML em uma linha, em partes (Passo 4, item 6), e confira que o arquivo terminou com `</html>`.
- **O domínio principal foi feito no Construtor de Sites com IA:** ele não tem Gerenciador de Arquivos. Por isso a página vai sempre num subdomínio PHP/HTML (Passo 4).
- **Salvou e a página não mudou:** faltou clicar em **Implantar**.
- **Página aparece sem estilo ou quebrada:** faltou parte do HTML. Abrir o arquivo de novo e conferir o fim.
- **O Google reprova o anúncio pela página:** ler o motivo. Os mais comuns são promessa exagerada, conteúdo insuficiente ou falta de política de privacidade. Corrigir a página, salvar e pedir nova análise no anúncio.
