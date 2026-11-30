# Vozes do EP01: referências, ferramentas, custos e direitos (v1, RASCUNHO)

- **Status:** rascunho para decisão. **Nenhum áudio foi gerado, nenhuma conta foi criada e nada foi gasto.**
- **Decisões da direção que valem aqui (2026-11-30):** sotaque base português brasileiro neutro para os três, com nuances cariocas naturais, sem caricatura; vozes diferentes entre si por entonação, ritmo, energia e interpretação; nesta fase, apenas testes com vozes sintéticas para avaliação; nenhuma gravação humana, contratação ou compra autorizada.
- **Pesquisa feita em 2026-11-30** nas páginas oficiais listadas na seção 7. Preços mudam: conferir de novo antes de qualquer decisão. Onde a página não mostrou o dado, está escrito **"não verificado"**. Nada foi completado de memória.

---

## 1. O tamanho do trabalho (para dimensionar custo)
O EP01 tem 7 falas curtas, somando cerca de **200 caracteres** (6 dos personagens e 1 do ambulante, que também precisa de voz própria, adulta e diferente das três). Um teste completo, com 3 tomadas de cada fala em 2 candidatas por voz, fica perto de **2.600 caracteres**, somando as falas neutras e de alcance do roteiro de teste (`testes_de_voz_v2.md`). Isso é uma fração pequena das cotas gratuitas dos serviços de nuvem (seção 3). O custo de dinheiro de um teste tende a zero, mas todos os serviços exigem **criar conta**, e alguns pedem cartão no cadastro (não verificado para cada um). Criar conta é uma ação que só faço com seu OK.

## 2. Perfil sonoro de cada personagem (o que a voz precisa ter)
| | Rafa | Luana | Dudu |
| --- | --- | --- | --- |
| Papel | Piloto e guia, calmo no volante | Exploradora, vê o caminho do alto | Negociador atento, resolve a logística da missão |
| Timbre | Médio-grave, caloroso | Médio, claro | Médio-agudo, leve |
| Ritmo | Pausado, frases inteiras | Rápido nas descobertas, sobe no fim da frase | Ágil, frases picadas, sorriso na voz |
| Energia | Média, estável | Alta, explosiva nas viradas ("Caraca, tá lá!") | Média-alta, segura e bem-humorada |
| Nuance carioca | Leve no "s" chiado | Leve, mais na melodia que no som | Leve, na melodia da frase, sem gíria como marca |
| Evitar | Voz de locutor de rádio, "voz de trailer" | Gritinho, voz infantilizada | Malandro caricato, gíria forçada |

Regra de contraste: se fecharmos os olhos e ouvirmos as 7 falas em sequência, precisamos saber quem fala só pela voz.

## 3. Ferramentas e fornecedores (dados das páginas oficiais)

### 3.1 Amazon Polly (AWS)
- **Preço por 1 milhão de caracteres:** Standard US$ 4; Neural US$ 16; Generative US$ 30; Long-Form US$ 100 (página atualizada em 2026-11-20).
- **Gratuito:** Standard 5 milhões de caracteres/mês (prazo não consta na página); Neural 1 milhão/mês nos primeiros 12 meses; Generative 100 mil/mês nos primeiros 12 meses.
- **Vozes pt-BR confirmadas na documentação:** Camila (feminina; Neural, Generative e Standard), Vitória (feminina; Neural e Standard), Thiago (masculina; Neural), Ricardo (masculina; Standard), Carolina (feminina; Generative), Leo (masculina; Generative).
- **Uso comercial e direitos do áudio:** não verificado. Os Termos de Serviço da AWS foram lidos e não trazem seção do Polly no trecho lido; só regras gerais (a AWS não usa seu conteúdo para competir com você; você responde pelo cumprimento das leis).
- **Ouvir de graça:** o console do Polly permite ouvir, mas exige conta AWS.

### 3.2 Google Cloud Text-to-Speech
- **Preço por 1 milhão de caracteres:** Standard US$ 4 e WaveNet US$ 4 (4 milhões grátis por mês); Neural2 US$ 16 (1 milhão grátis); Chirp 3: HD US$ 30 (1 milhão grátis); Studio US$ 160 (1 milhão grátis). Voz personalizada instantânea US$ 60, sem cota grátis.
- **Tipos de voz:** Chirp 3: HD (descrita como "30 estilos distintos em muitos idiomas"), Neural2, WaveNet, Standard e Studio.
- **Vozes pt-BR por nome:** não verificado (a lista de vozes não pôde ser lida até o trecho de pt-BR).
- **Uso comercial e direitos do áudio:** não verificado.

### 3.3 Microsoft Azure Speech
- **Preço:** não verificado (a página de preços não mostrou valores para a região consultada). A camada gratuita aparece como 0,5 milhão de caracteres neurais por mês, mas esse dado veio de um resumo, não do texto literal.
- **Vozes pt-BR:** não verificado por nome. A documentação mostra pelo menos uma voz multilíngue com pt-BR como idioma secundário.
- **Uso comercial e direitos do áudio:** não verificado (a nota de transparência da Microsoft não abriu).

### 3.4 ElevenLabs
- **Planos mensais (preço de lista, USD):** Free US$ 0 (10 mil créditos, cerca de 10 min); Starter US$ 6 (cerca de 30 min, inclui "Commercial License"); Creator US$ 22 (cerca de 121 min); Pro US$ 99; Scale US$ 299; Business US$ 990. A página exibia promoção de Black Friday até 1º de dezembro; ignoramos a promoção.
- **API por mil caracteres:** de US$ 0,04 a US$ 0,08, conforme o modelo.
- **Uso comercial (Termos de Uso, atualizados em 2026-10-09):** usuário gratuito só pode usar para fins **não comerciais**; usuário pago pode usar comercialmente, sempre seguindo a Política de Uso Proibido.
- **Direitos do áudio:** o usuário "retém todos os direitos" sobre o áudio gerado, mas concede à ElevenLabs uma licença perpétua, irrevogável e mundial para usar o conteúdo enviado para prestar e melhorar o serviço. O áudio **pode não ser único** entre usuários. Você é responsável por revisar o áudio antes de usar. Créditos pré-pagos expiram em 12 meses e não são reembolsáveis.
- **Vozes:** só se pode usar voz própria ou voz que se está autorizado a usar. As condições das vozes da biblioteca de terceiros ("Voice Library") **não foram verificadas**.
- **Ponto de atenção:** como o plano gratuito é não comercial, um teste no Free serve para avaliar, mas o áudio do teste **não pode ir para o vídeo publicado**.

### 3.5 Resumo comparativo
| Fornecedor | Custo do teste (≈2,6 mil caracteres) | Custo do EP01 final (≈1 mil caracteres) | Uso comercial | Vozes pt-BR confirmadas |
| --- | --- | --- | --- | --- |
| Amazon Polly | Dentro da cota grátis | Centavos de dólar | Não verificado | 6 (3 femininas, 3 masculinas) |
| Google Cloud TTS | Dentro da cota grátis | Centavos de dólar | Não verificado | Não verificado |
| Azure Speech | Provavelmente na cota grátis (dado não literal) | Não verificado | Não verificado | Não verificado |
| ElevenLabs | Free: grátis, só não comercial | Plano pago, a partir de US$ 6/mês | Sim, só nos planos pagos | Não verificado |

Os valores de "centavos de dólar" são uma conta: 1 mil caracteres a US$ 30 por milhão dá US$ 0,03. A conta não inclui impostos, câmbio ou IOF.

## 4. Seleção de referências de voz (sem custo)
Só vozes de biblioteca de serviços de síntese, sem imitar ou clonar pessoa real, ator, dublador ou celebridade.

**Candidatas já confirmadas (Amazon Polly, pt-BR):**
| Personagem | 1ª opção | 2ª opção | Por quê |
| --- | --- | --- | --- |
| Rafa | Thiago (Neural) | voz masculina de outro fornecedor | Voz masculina do Polly para testar a calma do Rafa |
| Luana | Camila (Generative) | Carolina (Generative) | O motor Generative dá mais expressão para "Caraca, tá lá!" |
| Dudu | Leo (Generative) | voz masculina de outro fornecedor, com motor equivalente | O motor Generative dá a expressão que as falas dele pedem; o Dudu não fica com a voz de motor antigo |
| Ambulante | Ricardo (Standard) | voz de outro fornecedor | Voz adulta, mais madura que as do trio |

**O problema dessa seleção:** o Polly tem só três vozes masculinas pt-BR, e o Ricardo usa o motor mais antigo. Somando o ambulante, precisamos de três vozes masculinas bem diferentes. Para os três soarem bem diferentes, provavelmente vamos precisar de um segundo fornecedor (Google ou Azure) para uma das vozes masculinas. As listas de nomes pt-BR do Google e do Azure não puderam ser lidas hoje; levantar essas listas é o próximo passo de pesquisa, também sem custo.

**Como ajustar sem trocar de voz:** velocidade (de 90% a 110%), altura e pausas por SSML nos serviços de nuvem. Exemplo: Rafa a 95% com pausa curta antes de "Partiu"; Dudu a 108%.

## 5. Vozes humanas × sintéticas
| Critério | Sintética | Humana (atriz ou ator de voz) |
| --- | --- | --- |
| Custo do EP01 | Centavos a poucos dólares | Cachê por sessão; valores não pesquisados (não autorizado) |
| Prazo | Minutos | Dias (agenda, estúdio, aprovação) |
| Interpretação | Boa em frases neutras; fraca em humor, ironia e explosão emocional | Melhor em humor e emoção, que são o centro do Dudu e da Luana |
| Sotaque com nuance natural | Limitado ao que cada voz já tem | Ajustável na direção da sessão |
| Consistência nos 27 episódios | Alta, desde que o fornecedor mantenha a voz | Depende da disponibilidade da mesma pessoa |
| Riscos de direitos | Termos de cada fornecedor; vozes de terceiros exigem checagem | Contrato de cessão de voz e imagem; regras da categoria profissional (não pesquisadas) |
| Risco de a voz sumir | O fornecedor pode retirar ou mudar a voz | Baixo, se houver contrato |
| Percepção do público | Pode soar artificial em falas emotivas | Mais calor e credibilidade |

**Recomendação:** testar sintéticas agora (é o que está autorizado). Se Luana e Dudu não convencerem nas falas emotivas, voltar com você para decidir entre trocar de fornecedor ou considerar gravação humana mais adiante.

## 6. O que preciso de você
1. Autorizar a criação de **uma** conta gratuita para ouvir as vozes (recomendo Amazon Polly ou Google Cloud, porque o teste cabe na cota grátis). Ou preferir que eu siga só com pesquisa, sem conta.
2. Confirmar que o teste no plano gratuito da ElevenLabs, que não permite uso comercial, está fora de questão ou serve só para comparação.

## 7. Fontes (lidas em 2026-11-30)
- ElevenLabs, preços: https://www.elevenlabs.io/pricing e https://elevenlabs.io/pricing/api
- ElevenLabs, Termos de Uso (atualizados em 2026-10-09): https://elevenlabs.io/terms-of-use
- ElevenLabs, Política de Uso Proibido: https://elevenlabs.io/use-policy (só os títulos das seções foram lidos)
- Amazon Polly, preços (atualizada em 2026-11-20): https://aws.amazon.com/polly/pricing/
- Amazon Polly, vozes disponíveis: https://docs.aws.amazon.com/polly/latest/dg/available-voices.html
- AWS, Termos de Serviço (atualizados em 2026-11-23): https://aws.amazon.com/service-terms/
- Google Cloud TTS, preços: https://cloud.google.com/text-to-speech/pricing
- Google Cloud TTS, tipos de voz: https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types
- Azure Speech, preços: https://azure.microsoft.com/en-us/pricing/details/speech/ (valores não exibidos)
- Azure Speech, idiomas e REST: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts e https://learn.microsoft.com/en-us/azure/ai-services/speech-service/rest-text-to-speech
