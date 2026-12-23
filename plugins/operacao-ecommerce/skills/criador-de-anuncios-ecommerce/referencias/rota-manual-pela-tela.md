# Rota manual: criar a campanha pela tela

No caminho normal (Passo 4 do SKILL.md), a planilha cria a estrutura e daqui se usam só os **itens 7 a 11**, para o anúncio e os recursos (sitelinks, frases, promoção, preço). Usar a rota inteira só se a planilha falhar.

**Cuidados na tela:**
- A tela pode estar em português ou inglês: procure o campo pelo sentido.
- A tela muda enquanto você preenche (cria campos novos, abre e fecha blocos). Nunca preencha contando posição: focar o campo por script e digitar, e no fim de cada grupo ler de novo todos os valores.
- Confira o contador de caracteres (não pode ficar vermelho).
- Antes de um clique arriscado (lista que se mexe, menu do alfinete), tire um print.

Deixe aberta numa aba a página ponte (para copiar o endereço) e trabalhe em outra com o Google Ads.

1. **Nova campanha** (botão "+ Nova campanha" ou "+" na lateral > Campanha). Se aparecer "Fale mais sobre sua empresa", clicar em **Pular**.
2. **Objetivo:** **Vendas** (Sales). Logo abaixo aparecem as **metas de conversão**: deixar só **Compras** (Purchase) e **Continuar**. Em conta nova, sem nenhuma conversão configurada, a meta Compras aparece do mesmo jeito, com aviso de que falta configurar o acompanhamento (ou "1 ação"): é normal, basta marcar Compras e seguir. **Não instalar a tag do Google** nem criar ação de conversão: as vendas são acompanhadas na MediaScalers. (Em algumas contas essa tela de metas vem depois, com o botão "Concordar e continuar": mesma escolha.)
3. **Tipo:** **Pesquisa** (Search).
   - Se aparecer "Quer retomar um rascunho de campanha?", marcar **Criar uma nova campanha** (nunca retomar rascunho antigo).
   - **Nome da campanha:** `[Produto] - [País] - CPA US$[comissão]` (ex.: `Katori - CA - CPA US$75`).
   - Em "Selecione como você quer alcançar sua meta" (Visitas ao site, Ligações, Visitas à loja): **não marcar nada**. **Continuar**.
4. **Lances:** **Maximizar conversões** (Maximize conversions), marcar **"Definir um custo por ação desejado"** e digitar o CPA desejado (70% da comissão, na moeda da conta). "Aquisição do cliente" e "Retenção de clientes": não mexer. **Avançar**.
5. **Configurações da campanha:**
   - **Redes:** **desmarcar** "Rede de parceiros de pesquisa do Google" e "Rede de Display do Google". Depois de desmarcar, o Google mostra botões **"Aplicar"** sugerindo religar: **não clicar**. Conferir de novo que as duas caixas ficaram vazias.
   - **Locais:** "Inserir outro local" > digitar o país em inglês ou português > na linha "[País] **país**", clicar em **Incluir** (não cidade nem estado). **Tire um print antes de clicar:** a lista se mexe enquanto carrega e o clique pode cair num estado (no teste entrou "Austrália Ocidental" no lugar do país). Fechar a lista e conferir que aparece "Locais (1) [País] país". Se entrou outro local, apagar no X e incluir de novo.
   - **Opções de local:** abrir e marcar **Presença** ("pessoas que estão nos locais incluídos ou que frequentam a área"), não "Presença ou interesse".
   - **Anúncios políticos na UE:** se aparecer, marcar **"Não, esta campanha não tem anúncios políticos na UE"**. Com país fora da Europa (ex.: Austrália) a pergunta some depois de escolher o local: é normal.
   - **Idiomas:** se o campo aparecer, colocar o idioma do país e remover o português. Se não aparecer (o Google tirou esse campo de muitas contas), seguir sem ele.
   - "Segmentos de público-alvo" e "Mais configurações": não mexer. **Avançar**.
6. **IA Max:** desligar a chave **"Otimize sua campanha com a AI Max"** e confirmar em **Desativar** na janela que abre. Isso desliga junto "Personalização do texto" e "Expansão de URL final": rolar a página e conferir que as três chaves ficaram desligadas. **Avançar**.
7. **Palavras-chave e anúncios:**
   - Não preencher a URL nem os produtos de "Receber sugestões de palavra-chave". Ir direto em **Inserir palavras-chave** e colar uma palavra por linha, **com aspas**. Se o Google der erro com as aspas, colocar sem aspas e, depois de publicar, trocar para correspondência de frase em Palavras-chave.
   - Ignorar "Atualizar as palavras-chave para correspondência ampla" e "Configurações de grupos de anúncios para AI Max".
   - **URL final:** endereço da página ponte.
   - **Caminho de exibição:** as 2 partes do nome.
   - **Títulos:** os 15 do Passo 3, um por campo (o Google abre um campo novo a cada título). No fim, conferir que são 15 e que nenhuma descrição caiu num campo de título. A tela pula de lugar enquanto você digita (abre a caixa de sugestão de palavras-chave e fecha a seção URL final): depois de digitar a URL final, conferir que ela ficou salva (a prévia mostra o endereço da página, não "www.example.com") e, se o 1º título sumiu, digitar de novo.
   - **Fixar:** nos 6 títulos com o nome do produto, clicar no campo, depois no **alfinete** ao lado > **Mostrar apenas na posição 1**. O menu abre em alturas diferentes a cada vez: tirar print antes de escolher. Conferir que os 6 mostram o alfinete com "1".
   - Ver as palavras-chave listadas acima dos títulos: cada uma deve ter o sinal verde. Se alguma não tiver, colocar o nome completo dela em um título (se couber nos 30 caracteres).
   - **Descrições:** as 4.
   - Pular logotipo, imagens e nome da empresa.
8. **Sitelinks:** clicar no "+" do **Sitelink 1** > preencher texto, descrição 1, descrição 2 e URL final com `#1` no fim (ex.: `https://katori.dominiodosemeador.com/#1`) > abrir **Sitelink 2** e repetir com `#2`, depois 3 (`#3`) e 4 (`#4`). Os sitelinks 5 e 6 ficam vazios. **Criar**.
9. **Frases de destaque:** "+ Frases de destaque". Se a conta já tiver frases antigas (de outros produtos), elas aparecem numa lista com caixas: **não marcar nenhuma**. Clicar em **Nova frase de destaque** > preencher as frases (use "Adicionar texto da frase de destaque" para abrir mais campos) > **Salvar** > conferir que só as frases novas estão selecionadas > **Aplicar**.
10. **Promoção** (abrir "Mais tipos de recursos" > Promoções > "+ Promoções"): se houver promoções antigas, não marcar. **Nova promoção** > Ocasião: **Nenhuma** > Idioma do país (se existir a versão do país, usar: ex.: "Inglês (Austrália)") > Tipo: **Desconto percentual máximo** (aparece como "Up to X% off", o certo quando o desconto varia por pacote; use "Desconto percentual" só se o desconto for sempre o mesmo) > [X]% > Item: nome do produto (até 20) > URL final: página ponte > **Salvar** > **Aplicar**.
11. **Preço** (Mais tipos de recursos > Preços > "+ Preços"): Idioma do país > Tipo: **Product tiers** (ou outro, tanto faz) > **Unidade monetária do país** (ex.: CAD; vem USD por padrão) > preencher os 4 itens (cabeçalho, preço, descrição, URL final; "Sem unidade" e URL para celular em branco). Para abrir o próximo item, clicar no lápis de "Recurso de preço". O Google deixa um **5º item vazio**: apagar na lixeira, senão dá erro. **Salvar** > **Aplicar**. Se a conta já tiver preços, promoções ou frases de produtos antigos, eles aparecem na lista: conferir que só o recurso novo ficou marcado.
    - Os cabeçalhos seguem os pacotes do checkout. Se o checkout começa em 2 unidades, use "2x [Nome]", "3x [Nome]" etc., com o preço por unidade e o desconto de cada pacote.
12. Conferir a prévia. **Qualidade do anúncio média ou baixa não é problema.** Clicar em **Concluído** e depois **Avançar**.
13. **Orçamento:**
    - Ao entrar nesta etapa, o Google pode abrir **"Confirme sua identidade"** (chave de acesso). Isso é do aluno: pedir que ele confirme e avise. Nunca confirmar por ele. Depois, conferir que as alterações foram salvas.
    - **Atenção:** o Google já deixa marcado um orçamento "Recomendado" muito alto (no teste veio R$ 392,21 por dia, quase 10 vezes o do método). **Nunca deixar o recomendado.**
    - Marcar **Orçamento diário médio** > **Definir orçamento personalizado**. O campo já vem preenchido com o valor recomendado: apagar tudo e digitar **o orçamento que o aluno escolheu**. Se ele escolheu o do método: cerca de **10% da comissão**, convertida para a moeda da conta (pesquise a cotação do dia). Ex.: comissão US$ 75 × R$ 5,76 ≈ R$ 432 → orçamento de **R$ 40 por dia**. Conferir o valor no campo.
    - Avisar o aluno que o Google pode gastar até 2 vezes o diário em alguns dias, mas a média do mês respeita o valor.
    - "Modo de promoção": não mexer.
    - **Priorização de canais:** marcar **Personalizar para esta campanha** > na **Rede de Display do Google**, trocar para **Prioridade baixa** > no campo "Orçamento diário máximo" colocar **0%**. Deve aparecer o aviso de que a Display não vai mostrar anúncios: é isso que queremos (segunda trava contra gastar na Display). Pesquisa Google fica em Alta prioridade.
    - Se o Google pedir **Confirme sua identidade**, o aluno confirma. **Avançar**.
14. **Revisão:** se aparecer algo em vermelho, voltar à etapa e corrigir. Avisos amarelos e recomendações: ignorar. Conferir no resumo: Redes = só "Rede de pesquisa do Google", Locais = o país, Lances = Maximizar conversões com CPA desejado no valor certo, Palavras-chave = a quantidade certa, Orçamento = o valor escolhido pelo aluno. O resumo pode dizer "Personalização de texto e expansão de URL final ativadas" mesmo com a IA Max desligada: nesse caso, abrir a etapa **IA Max** na lateral e conferir que as chaves estão desligadas (se estiverem, está certo e o resumo só está desatualizado).

15. **Publicar já pausando:** mostrar o resumo do Passo 5 do SKILL.md e perguntar: "Posso publicar? Ela vai ficar pausada (sem gastar) até você mandar ativar." Com o OK: **Publicar campanha**. Se aparecer "Configurar com uma tag do Google", **não instalar nada**: fechar no **X**.
16. **Pausar na hora:** Campanhas > bolinha de status da campanha nova > **Pausar**. Conferir "Pausada".
17. Perguntar se ativa (Passo 5 do SKILL.md).

## Problemas comuns

- **Botão "Publicar campanha" sumiu** (acontece depois da confirmação de identidade): **não recarregue**. Clique no **X** do topo > **Salvar para depois** (Save draft). Vá em **Campanhas > Campanhas**, abra a campanha em **Rascunho**, clique em **Revisar** e o botão volta.
- **Revisão mostra "Anúncios: Nenhum"** mesmo com o anúncio preenchido: o anúncio ficou aberto em edição. Volte em Palavras-chave e anúncios e clique em **Concluído** com o mouse (clique por script não grava). Se ainda mostrar Nenhum, feche no **X** > **Salvar para depois**, reabra o rascunho e confira: deve aparecer "1 anúncio".
- **Texto digitado caiu no campo errado** (ex.: descrição dentro de um título): selecionar o campo, apagar tudo e digitar o texto certo. Depois conferir a lista completa de novo.
- **Frase de destaque sumiu:** às vezes um texto não grava. Conferir a quantidade no fim e refazer a que faltar.
- **Erro no recurso de preço:** sobrou um item vazio. Apagar na lixeira.
- **Link repetido nos sitelinks:** faltou trocar o `#1`, `#2` etc.
- **Texto vermelho:** passou do limite de caracteres. Encurte.
- **Anúncio reprovado por política:** ler o motivo, corrigir o texto (ou trocar a URL se for problema da página) e reenviar. Nunca usar o link de afiliado direto.
