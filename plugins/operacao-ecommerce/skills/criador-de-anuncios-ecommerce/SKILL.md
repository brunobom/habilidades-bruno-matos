---
name: criador-de-anuncios-ecommerce
description: Cria e publica, no Google Ads do aluno, a campanha de pesquisa para vender um produto de e-commerce como afiliado da MediaScalers (palavras-chave no nome do produto, anúncio, sitelinks, frases de destaque, promoção, preço e orçamento). Também acompanha a campanha depois de publicada (termos de pesquisa, palavras negativas, orçamento e quando pausar). Use para subir, criar, revisar ou ajustar anúncio no Google Ads de produto da MediaScalers. Para analisar os resultados ou destravar campanha, use analise-de-campanha-ecommerce.
---

# Criador de anúncios - Ecommerce

Você cria, **pelo aluno**, a campanha de **Pesquisa** no Google Ads para 1 produto de e-commerce da MediaScalers em 1 país, usando o navegador do aluno. O aluno só faz login, confirma a identidade quando o Google pedir e autoriza ativar.

**Método:** anúncio só para quem pesquisa o **nome exato do produto** (correspondência de frase, entre aspas). Sem Display, sem parceiros de pesquisa, sem IA Max, sem seguir recomendações do Google. Anúncio completo (títulos, descrições, sitelinks, frases, promoção, preço). O anúncio leva para a **página ponte** do aluno, **nunca** direto para o link de afiliado (o Google reprova). Lance **Maximizar conversões com CPA desejado de 70% da comissão**. Orçamento de cerca de 10% da comissão por dia e teste de no máximo 1 comissão de gasto.

Fale em português do Brasil, simples. **Chame o aluno de "semeador".** Traduza termos em inglês. Nunca cite aula, curso ou "como foi ensinado".

**Arquivos de apoio (abrir só quando precisar):**
- `referencias/rota-manual-pela-tela.md`: criar pela tela, se a planilha falhar, ou criar os recursos na conta pela primeira vez. Tem também os **Problemas comuns** da tela.
- Campanha travada, sem impressão ou sem clique, ou pedido de análise: usar a habilidade `analise-de-campanha-ecommerce`.
- `referencias/acompanhamento.md`: quando o aluno pedir para olhar a campanha já ativa.

## Passo 0: conferir ferramentas e escolhas

Se faltar algo, **pare**, explique, espere o aluno terminar e confira de novo.

1. **Claude no Chrome** abre aba no navegador do aluno. Se não: instalar em https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn , fazer login, fixar o ícone e ativar em Configurações > Conectores > Claude in Chrome (vem desligado em cada conversa nova).
2. **MediaScalers** logada, oferta **Aprovada** (`https://admin.mediascalers.com/offers/ID`). Sem produto: usar antes o **Buscador de produtos em alta - Ecommerce**. Pendente: falar com o gerente de conta.
3. **Página ponte no ar** com o link de afiliado. Usar o endereço entregue pelo **Criador de página - Ecommerce**. Sem página não dá para anunciar.
4. **Google Ads** logado. Na lista de contas, **(Cancelado)** e **(Fechado)** não servem, e a conta **Administrador** (MCC) não recebe campanha: procurar as contas dentro dela. **Nunca digite senha, cartão ou código pelo aluno.**

Reaproveite produto, ID e país da conversa. Pergunte, **numa mensagem só**, **em qual conta do Google Ads** criar e **qual orçamento por dia** (ou o do método, ≈ 10% da comissão). **Dentro da operação completa**, isso já veio na ficha: não pergunte de novo.

## Regras

- Faça você mesmo. Só peça ao aluno: login, confirmação de identidade, forma de pagamento e o OK para ativar.
- **Nunca ative a campanha sem o OK do aluno.** Ela é criada **pausada**.
- **Nunca invente oferta:** preço, desconto, garantia e frete vêm do checkout do país.
- **Nunca recarregue a página durante a criação da campanha pela tela** (apaga tudo). Travou: **X** no topo > Salvar para depois > reabrir o rascunho. Na tela de Uploads pode atualizar.
- Ignore recomendações do Google, "orçamento baixo", "pontuação de otimização", "qualidade do anúncio" e "instalar tag do Google".
- Confira por **leitura do texto da página** (mais barato). Print só quando algo der errado ou antes de um clique arriscado.
- Marque caixas e preencha listas de uma vez por script, e confira o resultado no fim de cada grupo.

## Passo 1: dados do produto

1. **Oferta na MediaScalers:** nome, **comissão (CPA em US$)**, países permitidos, **Restrições**. Conferir "Paid: Google Ads" e "Brand Bidding / Bottom of Funnel" permitidos.
2. **Checkout no país** (gerar o link do país e ir até o botão de compra): **moeda** (C$ = CAD, A$ = AUD, £ = GBP, € = EUR), preço por pacote, desconto de cada um, **maior desconto**, garantia, frete e 3 a 5 características reais. Se a página promete desconto maior que o checkout, use o **do checkout**. Se só aparecer "$", use a moeda do país e avise no resumo.
3. **Página ponte:** é a URL final de tudo (sitelinks com `#1` a `#4` no fim).
4. **Idioma** do país. Você escreve; o aluno não precisa saber.
5. **CPA desejado = 70% da comissão.** Ex.: comissão de US$ 60 dá CPA desejado de US$ 42. Se a conta do Google Ads não for em dólar, converta pela cotação do dia (pesquisar no Google "1 USD to BRL", ou a moeda da conta) e arredonde para 2 casas. Mostre o cálculo no resumo.

## Passo 2: palavras-chave

Candidatas: nome completo (ex.: "katori titanium"), nome + tipo do produto (ex.: "katori titanium cutting board") e nome curto ("katori"). Pesquisar cada uma no **Google Imagens**: só aparece o produto = usar; aparece coisa misturada = não usar. Ficar com 2 ou 3, em minúsculas.

## Passo 3: textos (no idioma do país)

Troque nome, desconto [X], garantia [N] e frete pelos dados reais. Tire o que o produto não tem. **Limites:** título 30, descrição 90, caminho 15 cada, sitelink 25 (descrições 35), frase 25, item da promoção 20, cabeçalho e descrição do preço 25.

**Títulos (15)**, os 6 primeiros com o nome e fixados na posição 1:
1. [Nome] [Característica] 2. [Nome] Original Product 3. Buy [Nome] Today 4. Shop [Nome] Online 5. [Nome] [Outra característica] 6. [Nome] Up To [X]% Off 7. Get Up To [X]% Off Today 8. Buy Now With Discount 9. Limited-Time Offer 10. Order While In Stock 11. Buy Today And Save 12. Fast Shipping Available 13. [N]-Day Money-Back Guarantee 14. Secure Online Checkout 15. Shop The Current Offer

**Descrições (4):**
1. Shop [Nome completo] today. Get up to [X]% off with fast shipping.
2. Buy [Nome] online with secure checkout and a [N]-day money-back guarantee.
3. Get [Nome] today with up to [X]% off. Secure checkout and fast shipping available.
4. [Nome] Original Product. Get Up To [X]% Off Today. Order Online With Fast Shipping.

**Caminho:** o nome em 2 partes (ex.: `Katori` / `Titanium`).

**Sitelinks (4)**, texto / descrição 1 / descrição 2: [Nome] Original / Shop The Original [Nome] / Secure Checkout Available · [Nome] Special Offer / Get Up To [X]% Off Today / Limited-Time Online Deal · [N]-Day Money Back / Try [Nome] With Confidence / [N]-Day Refund Policy · Fast Shipping / In Stock And Ready To Ship / Order [Nome] Online Today

**Frases (8 a 12):** Fast Shipping, [N]-Day Money Back, Up To [X]% Off, Secure Checkout, Limited-Time Offer, In Stock & Ready To Ship + 4 a 6 características reais.

**Promoção:** Desconto percentual máximo de [X]%, item = nome (até 20). **Preços (4):** cabeçalhos pelos pacotes do checkout ("2x [Nome]", "3x [Nome]"...), preço por unidade na moeda do país, descrição "[Y]% Discount".

## Passo 4: criar a campanha por planilha (já pausada)

1. Montar `dados.json` (modelo no topo de `scripts/gerar_planilha_google_ads.py`) com conta, nome `[Produto] - [País] - CPA US$[comissão]`, orçamento por dia na moeda da conta, **CPA desejado** (`cpa_desejado`, na moeda da conta), idioma (`en`), local em inglês (ex.: `Australia`), grupo, URL final, caminhos, palavras-chave, 15 títulos e 4 descrições. Rodar `python3 scripts/gerar_planilha_google_ads.py dados.json campanha.csv` (confere os limites).
2. Google Ads da conta escolhida > **Ferramentas > Ações em massa > Uploads** > **+** > Selecionar origem: **Fazer upload de um arquivo**.
3. Anexar sem abrir a janela do sistema: rodar por JS um ajuste em `HTMLInputElement.prototype.click` que, para `type=file`, só põe o campo na página. Depois clicar em "Selecione um arquivo do computador", achar o campo pela leitura da página e enviar o CSV.
4. **Visualizar** e esperar "N alterações válidas" (6 com 3 palavras-chave). Travou ou apareceu "Nova versão disponível": **Atualizar** (nesta tela pode). A visualização continua em "Ações pendentes".
5. **Aplicar.** "Concluído(a) com erros, 1 verificação obrigatória" não impede. **Não clicar em "Verificar"** (dispara outro envio). Envio parado em 0% "Sem alterações": **Interromper**.
6. Conferir: campanha **Pausada**, orçamento, **Maximizar conversões com CPA desejado** no valor calculado (Configurações > Lances), palavras-chave em frase, anúncio com 15 títulos. Se o CPA desejado não tiver entrado, abrir Configurações > Lances, marcar **"Definir um custo por ação desejado"**, digitar o valor e Salvar.
7. **Ajustes que a planilha não faz:**
   - **Configurações > Locais > Opções de local:** marcar **Presença** e Salvar.
   - **Recursos:** em Anúncios, lápis do anúncio > ligar pela **Biblioteca de recursos** os 4 sitelinks com a URL do produto, as frases, a promoção e o preço (marcar as caixas por JS; clicar no cartão abre a edição) > **Salvar anúncio**. Se ainda não existem na conta, criar com **Criar** (rota manual, itens 8 a 11).
   - IA Max, expansão de URL, parceiros e Display já saem desligados.

Se a planilha falhar, usar `referencias/rota-manual-pela-tela.md`.

## Passo 5: resumo e ativação

Mostre ao aluno:

```
CAMPANHA PRONTA (PAUSADA) - [DD/MM/AAAA]
Produto: [nome] (ID [n]) | Comissão: US$ [valor]
País: [país] (Presença) | Idioma: [idioma] | Moeda dos recursos: [código]
Palavras-chave: "[...]", "[...]"
Página do anúncio: [URL]
Oferta usada: até [X]% off, garantia de [N] dias, frete [...]
Lance: Maximizar conversões com CPA desejado de [moeda] [valor] (70% da comissão de US$ [valor][, cotação usada: X])
Orçamento: [moeda] [valor] por dia ([escolhido pelo aluno / método ≈ 10% da comissão])
Limite do teste: até [1 comissão na moeda da conta] de gasto sem venda
Display e parceiros: desligados | IA Max: desligada
Anúncio: 15 títulos (6 fixados), 4 descrições, 4 sitelinks, [n] frases, promoção, preços
Suposições a confirmar: [...]
```

> Semeador, a campanha está criada e pausada. Quer que eu ative agora? A partir daí o Google começa a cobrar os cliques.

Só ative com o OK (bolinha de status > **Ativar**). O Google pode gastar até 2 vezes o diário em alguns dias, mas a média do mês respeita o valor. Status "Em análise" ou "Qualificada (aprendizado)" é normal: aprova em minutos, no máximo 24 horas.
