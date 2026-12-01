# D17 — Ferramenta de geração de imagem e vídeo (proposta)

- **Data:** 2026-12-01
- **Status:** em 2026-12-01 Jasiele Ferreira escolheu "Teste grátis na Runway" (cartão de decisão): só 1 imagem e 1 clipe da CENA_003, no plano Free, feitos por ela (guia em `episodios/EP01_rio-de-janeiro/rascunhos/teste_runway_cena003_v1.md`). O episódio inteiro e qualquer pagamento seguem sem autorização. Texto original da proposta abaixo.
- **Status anterior:** proposta, aguardando escolha de Jasiele Ferreira. **Nada foi gerado, nenhuma conta foi criada e nada foi gasto.**
- **Contexto:** o EP01 está em `pronto_para_geracao` (pacote de 48 prompts aprovado). Jasiele escreveu "está autorizado começar o pacote". Como o pacote já existe, este documento prepara a escolha da ferramenta. Essa frase não vale como autorização para gerar nem para pagar: a Missão 001 termina em `pronto_para_geracao`, e gerar (mesmo de graça) exige uma nova missão aprovada por ela.
- **Pesquisa:** páginas oficiais lidas em 2026-12-01 (seção 6). Preços mudam; conferir de novo antes de pagar. Onde a página não mostrou o dado, está escrito **não verificado**.

## 1. Tamanho do trabalho do EP01
- 24 cenas somando **72 s** de vídeo final.
- Fluxo recomendado: primeiro a imagem de cada cena (para travar personagens, carro e luz), depois a imagem vira vídeo.
- Imagens: 24 cenas + 3 referências do carro + cerca de 6 referências de personagens ≈ **33 imagens**; com 3 tentativas cada ≈ **100 imagens**.
- Vídeo: as cenas têm de 2 a 4 s, e os geradores costumam fazer clipes de duração fixa maior (duração mínima de cada ferramenta: não verificada); o excesso é cortado na edição. 24 clipes × 5 s × 3 tentativas ≈ **360 s gerados**.
- As contas abaixo usam esses números. São estimativas: se as tentativas forem menos, o custo cai.

## 2. Opções

### 2.1 Runway (site, sem programação)
- **Planos (preço anual por mês; o mensal é 20% mais caro):** Free US$ 0 com 125 créditos únicos; Standard US$ 12/mês com 625 créditos; Pro US$ 28/mês com 2.250 créditos; Max US$ 76/mês com 9.500 créditos. Créditos do Standard e do Pro não acumulam; créditos avulsos (mínimo 1.000) não expiram.
- **Custo por uso:** Gen-4 Turbo 5 créditos/s; Gen-4.5 12 créditos/s; imagem Gen-4 1080p 8 créditos; Gen-4 Image Turbo 2 créditos.
- **EP01 estimado:** 100 imagens × 8 = 800 créditos + 360 s × 5 = 1.800 créditos ≈ **2.600 créditos** → **Pro por um mês, pelo preço mensal (cerca de US$ 34), mais 1.000 créditos avulsos (preço não verificado)**. Com menos tentativas, cabe só no Pro. O preço de US$ 28 é o do plano anual (12 meses).
- **Uso comercial:** permitido em todos os planos, inclusive o grátis; o conteúdo é do usuário; sem obrigação de crédito (central de ajuda e Termos de Uso, seção 4.4).
- **Atenção:** pelos Termos (atualizados em 23/10/2026), a Runway pode usar o que enviamos e geramos para **treinar seus modelos**, com licença perpétua e irrevogável. Na prática, os desenhos dos personagens e do carro fictício que enviarmos podem alimentar o modelo deles, e o estúdio perde a exclusividade sobre esse material como dado de treino. Assinatura com **renovação automática**: cancelar depois do mês.
- **Marca d'água no plano grátis:** não verificado. O Standard diz "No watermarks".
- **Vantagem:** o gasto tem teto (o valor do plano); não precisa chave de API nem integração.

### 2.2 Google (Veo e Imagen pela Gemini API / AI Studio)
- **Vídeo (por segundo, com áudio):** Veo 3.1 Lite US$ 0,08 (1080p); Veo 3.1 Fast US$ 0,12 (1080p); Veo 3.1 US$ 0,40. Sem nível gratuito para Veo.
- **Imagem:** Imagen 4 Fast US$ 0,02; Standard US$ 0,04; Ultra US$ 0,06 por imagem. Gemini 3.1 Flash Image ≈ US$ 0,067 por imagem 1K.
- **EP01 estimado:** imagens 100 × US$ 0,04 = US$ 4 + vídeo 360 s × US$ 0,08 a 0,12 = US$ 29 a 43 → **cerca de US$ 33 a 47** (Veo 3.1 Lite ou Fast). Com o Veo 3.1 completo, cerca de US$ 150.
- **Uso comercial:** o Google não reivindica o conteúdo gerado e não proíbe uso comercial (Gemini API Additional Terms, já citados na D14). No nível pago, o conteúdo **não** é usado para melhorar os produtos.
- **Como pagar:** conta de faturamento com pré-pagamento (mínimo US$ 5) e forma de pagamento. Dá para definir um **teto mensal de gasto** no AI Studio (recurso marcado como experimental). O crédito de boas-vindas de US$ 300 do Google Cloud não vale para a Gemini API.
- **Vantagem:** é o mesmo ecossistema das vozes (Gemini TTS); paga só o que usa. **Desvantagem:** exige configurar faturamento e, para automatizar, uma chave no `.env` e um adaptador novo (D7).

### 2.3 Lovable
- Oferece geração de imagem (GPT Image 2.5, Gemini 3.1 Flash Lite Image) e de vídeo (Gemini Omni 1.1 Flash; Veo 3.1 só no Enterprise) **dentro de apps construídos no Lovable**, cobrando créditos. Planos: Pro US$ 25/mês e Business US$ 50/mês, 100 créditos cada; há 4 créditos mensais de IA grátis (temporário).
- **Custo por imagem ou por segundo de vídeo:** não verificado (a página de preços não mostra).
- **Avaliação:** serve para apps, não para produção de cenas; o Veo 3.1 fica restrito ao Enterprise. Não recomendo como ferramenta principal.

### 2.4 Kling
- Os preços e termos oficiais **não puderam ser lidos** (o site bloqueia leitura automática). Fica fora da comparação até ser conferido manualmente.

## 3. Resumo
| Ferramenta | EP01 estimado | Teto de gasto | Uso comercial | Treina com nosso conteúdo |
| --- | --- | --- | --- | --- |
| Runway Pro (1 mês) | ≈ US$ 34 + créditos avulsos | Sim (plano fixo) | Sim, todos os planos | Sim (Termos 4.4) |
| Google Veo 3.1 Lite/Fast + Imagen 4 | ≈ US$ 33–47 | Teto mensal configurável (experimental) | Sim | Não, no nível pago |
| Lovable | Não verificado | Créditos do plano | Não verificado para vídeo | Não verificado |
| Kling | Não verificado | Não verificado | Não verificado | Não verificado |

Valores sem IOF, câmbio ou impostos.

## 3.1 Cuidados que valem para qualquer ferramenta
- **O que pode ser enviado:** só as fichas e imagens próprias do estúdio, ou referências com licença registrada em `referencias/fontes.md` (doc 08). O painel do moodboard e qualquer imagem de terceiros nunca vão para o gerador.
- **O que sai do gerador:** cada imagem e vídeo passa pelo controle de qualidade (logotipos, grades de carros reais, marcas em roupas, rostos parecidos com pessoas reais, Cristo e voo livre). Registrar ferramenta, modelo, data e prompt de cada geração.
- **Direito autoral:** conteúdo feito só por IA pode não ter proteção de direito autoral; "o conteúdo é do usuário" não garante exclusividade.
- **Rótulo de IA:** YouTube, TikTok e Instagram pedem marcar conteúdo realista gerado por IA. O Google afirma colocar marca d'água invisível (SynthID) em conteúdo gerado; para o Veo, não verificado.

## 4. Recomendação
1. **Teste gratuito primeiro, sem cartão:** no plano Free da Runway (125 créditos), gerar só a imagem da CENA_003 (trio + carro) e um clipe curto dela, para ver se personagens e carro saem fiéis às fichas. Custo zero. Isso já é geração de imagem e vídeo, então só faço com seu OK.
2. Se o teste for bom, **Runway Pro por um mês (cerca de US$ 34)** para o EP01 inteiro, com teto conhecido. Se a fidelidade for fraca ou se o uso dos nossos vídeos para treino incomodar, **Google Veo 3.1 Fast + Imagen 4** com teto de gasto.
3. Qualquer pagamento ou criação de conta fica com você (cadastro, cartão). Nunca envie senha, cartão ou chave pelo chat.

## 5. O que preciso de você
- Escolher o caminho (teste grátis na Runway, Google, ou outra ferramenta que você prefira).
- Autorizar expressamente uma nova missão de geração e a primeira geração (mesmo a gratuita). Sem isso, nada é gerado.

## 6. Fontes (lidas em 2026-12-01)
- Gemini API, preços: https://ai.google.dev/gemini-api/docs/pricing
- Gemini API, faturamento: https://ai.google.dev/gemini-api/docs/billing
- Runway, planos: https://runway.com/pricing ; API: https://dev.runwayml.com/pricing
- Runway, uso comercial: https://help.runwayml.com/hc/en-us/articles/21668707517587 e https://help.runwayml.com/hc/en-us/articles/18927776141715-Usage-rights
- Runway, Termos de Uso (23/10/2026): https://runway.com/terms-of-use
- Lovable, preços: https://lovable.dev/pricing ; IA: https://docs.lovable.dev/features/ai
- Kling, planos: https://app.klingai.com/global/membership/membership-plan (não lida, bloqueio de leitura automática)

## 7. Lovable: modelos, preços e uso comercial (atualização de 2026-12-01)
Fonte: resposta do assistente da Lovable colada por Jasiele Ferreira em 2026-12-01, com preços do catálogo de geração da Lovable consultados nessa data. **Não é a página pública de preços**; conferir de novo antes de pagar.

**Modelos já usados por ela na Lovable:**
- Clipe da cena 003: Google **Gemini Omni 1.1 Flash**.
- Vozes de Rafa, Luana, Dudu e ambulante (D14): Google **Gemini 3.1 Flash TTS Preview**.
- Narração de um curta: OpenAI gpt-4o-mini-tts. Música: Google Lyria 3 (preview).
- Imagens da cena 003: o modelo **não pôde ser confirmado** pelos registros da Lovable.

**Preços (créditos Lovable):**
- Imagem: Gemini 3.1 Flash Image 0,28 (1K) / 0,41 (2K); GPT Image 2.5 Sunburst até 0,22; Gemini 3 Pro Image 0,63 (1K–2K).
- Vídeo, por segundo gerado: Gemini Omni 1.1 Flash ≈ 0,40 (720p) / 0,60 (1080p), entradas à parte; Veo 3.1 Fast 0,40 (720p) / 0,50 (1080p); Veo 3.1 ≈ 1,60.
- Valor do crédito: segundo a Lovable, os créditos dos planos mensais Pro e Business equivalem ao preço de lista do fornecedor. Pelo plano Pro (US$ 25 por 100 créditos), **1 crédito ≈ US$ 0,25**; no plano anual sai mais barato. Isso confere com o Veo 3.1 Fast: 0,50 crédito ≈ US$ 0,12 por segundo, o preço do Google.
- Os preços cobrem só a geração; planejamento, edição e novas tentativas feitas pelo agente da Lovable consomem créditos à parte.

**Estimativa do EP01 na Lovable** (mesma base da seção 1: cerca de 100 imagens e 360 s de vídeo, com 3 tentativas por cena):
| Combinação | Imagens | Vídeo | Total | ≈ US$ (1 crédito = US$ 0,25) |
| --- | --- | --- | --- | --- |
| Gemini 3.1 Flash Image 1K + Gemini Omni 1.1 Flash 1080p (o que foi testado) | 28 | 216 | **244 créditos** | ≈ US$ 61 |
| Gemini 3.1 Flash Image 1K + Veo 3.1 Fast 1080p | 28 | 180 | 208 créditos | ≈ US$ 52 |
| Mesma do teste, com 2 tentativas por cena | 19 | 144 | 163 créditos | ≈ US$ 41 |
Acrescentar uma margem de cerca de 20% para o trabalho do agente e as entradas de imagem do Omni. Valores sem IOF e câmbio. O plano Pro traz 100 créditos por mês; o restante viria de recargas.

**Uso comercial:** pelos Termos da Lovable, entre ela e o cliente, o resultado gerado é do cliente, sujeito a direitos de terceiros; o guia de propriedade da Lovable permite uso comercial. Os termos do Google para a Gemini API dizem que o Google não reivindica o conteúdo. "Preview" não significa automaticamente não comercial, mas recursos preview podem mudar ou ser descontinuados sem as garantias normais. Guardar com cada geração o nome do modelo e os termos vigentes.

**Comparação:** a Lovable sai um pouco mais cara que a Runway Pro (≈ US$ 34 + créditos) e que o Google direto (≈ US$ 33–47), mas foi a única ferramenta testada que acertou personagens e carro, e concentra imagem, vídeo e vozes num só lugar, já conhecido por Jasiele.
