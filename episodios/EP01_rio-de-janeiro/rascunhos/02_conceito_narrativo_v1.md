# EP01 Rio de Janeiro — Conceito narrativo e planejamento (RASCUNHO v1)

> **Substituído pela v2** (`02_conceito_narrativo_v2.md`), que incorpora as revisões de conformidade e de continuidade. Mantido só como histórico.

- **Status:** RASCUNHO para aprovação humana. Não é o roteiro oficial.
- **Data:** 2026-11-30
- **Base:** briefing regional (`01_briefing.md`, ainda em análise), bíblia cinematográfica v0.1, identidade visual v0.1, fichas aprovadas de `PER_rafa`, `PER_luana` e `PER_dudu`.
- **Por que este arquivo fica em `rascunhos/`:** pelo fluxo do estúdio, o roteiro oficial (`02_roteiro.md`) só é escrito depois do `briefing_aprovado` (Skill `roteiro-episodio`, passo 1). Como o briefing ainda está em análise, esta proposta fica separada. Depois das duas aprovações, ela é passada para `02_roteiro.md` e `03_storyboard.md`.
- **Status do episódio:** continua `rascunho`. Nenhuma aprovação foi registrada.

---

## 1. Análise crítica do briefing

### 1.1 Inconsistências encontradas
| # | Onde | Problema | Correção proposta |
| --- | --- | --- | --- |
| I1 | Paisagem e natureza; locação 2 | O briefing diz que o Pão de Açúcar é de "granito e quartzo" [F5]. A página de geopatrimônio da IUGS diz que ele é de **gnaisse facoidal** (augen gneiss), de cerca de 560 milhões de anos, derivado de um granito antigo [N1]. A própria página da IUGS chama o morro de "granite dome" em uma legenda, então a confusão é comum. | Trocar no briefing para "gnaisse facoidal (rocha metamórfica derivada de granito)" com a fonte [N1]. Proposta para a v2 do briefing, depois da sua análise. |
| I2 | Locações × missão | O briefing sugere luz de `amanhecer` e `manha` para Museu do Amanhã, Copacabana, Selarón e Floresta da Tijuca, mas a missão acontece no pôr do sol. Numa narrativa contínua, isso quebra a continuidade de luz (bíblia, seção 6). | A história inteira se passa numa única tarde: tudo em `hora_dourada`, terminando em `hora_azul`. |
| I3 | Ideia de missão | A missão não dizia onde a Luana pousa nem como o trio se reencontra. O pouso real do voo livre da Pedra Bonita é em São Conrado [F13][F14], que fica a oeste do Arpoador, do outro lado do Morro Dois Irmãos. | A rota da proposta usa essa geografia: Centro → Lapa → Copacabana → São Conrado (pela Av. Niemeyer) → volta ao Arpoador. |
| I4 | Estrutura | A bíblia prevê missão de 50 a 75 s e fechamento de 75 a 90 s. Com a duração-alvo de 75 s (`episodio.json`), o fechamento sumiria. | Comprimir: missão de 50 a 68 s e fechamento de 68 a 75 s. Os blocos e a ordem da bíblia continuam iguais. |
| I5 | Itens regionais | O briefing propunha canga para a Luana e chapéu de palha para o Rafa. Na narrativa nova eles não têm função. | Itens que servem à história: copo de mate do Dudu (desde a cena 16) e capacete e cadeirinha da Luana no voo (cenas 11 a 13). O figurino base de todos fica igual. |
| I6 | Locação 1 e fundo das cenas da Zona Sul | O Corcovado pode aparecer no fundo de planos de Copacabana e Ipanema, e o gerador tende a colocar o Cristo nele. | Prompt negativo "no statue on Corcovado" nas cenas 7, 17 e 22 (decisão pendente D-1). |

### 1.2 Informações frágeis
| # | Informação | Por que é frágil | O que fazer |
| --- | --- | --- | --- |
| F-a | "De novembro a fevereiro o sol se põe no mar visto do Arpoador" | A fonte é um blog de viagem [F3]. Toda a missão depende disso. | Fiz uma conferência geométrica própria: em 30/11 o sol se põe com azimute de cerca de 246° (oés-sudoeste). Do Arpoador, essa direção passa ao sul da Pedra da Gávea, sobre o mar. No inverno o azimute fica perto de 295°, atrás dos morros. O resultado bate com a fonte, mas é cálculo meu: confirmar com uma ferramenta de efemérides antes de afirmar na tela. **Na tela, não afirmar nada; só mostrar.** |
| F-b | Gírias cariocas | Fontes são blogs [F46][F47]. | Uso leve e natural (máximo de quatro no episódio). Pedir a um carioca para revisar as falas. |
| F-c | Art déco em Copacabana, altinha, feijoada e botequim | Sem fonte aberta. | Não aparecem nesta proposta. |
| F-d | Sombra dos prédios na areia de Copacabana à tarde | A orla fica voltada para o mar a leste, então à tarde os prédios devem fazer sombra na faixa de areia. É inferência minha. | Tratar como detalhe de realismo, confirmar com fotos de referência. |
| F-e | Av. Niemeyer como estrada costeira entre Leblon e São Conrado | Fato conhecido, mas não estava no briefing. A avenida já foi interditada por deslizamentos e decisões judiciais, inclusive em setembro de 2026 (manchetes, matérias não abertas) [N2][N3]. | Mostrar só como estrada à beira do penhasco, sem deslizamento. Acrescentar fonte no briefing v2. |
| F-f | Voo duplo de asa-delta | Há manchete do Diário do Rio, de 02/11/2026, sobre uma queda de asa-delta com duas mortes em São Conrado [N4] (matéria não aberta). | Ver decisão pendente D-2. |

### 1.3 Pontos que precisam de confirmação antes da produção
1. Resposta sobre o Cristo Redentor (pendente desde o briefing).
2. Licença comercial das referências (Unsplash, IMS e Wikimedia), antes de qualquer uso como entrada de gerador.
3. Ferramenta de geração (decisão D7 ainda aberta): define duração máxima de cada clipe, se aceita imagem de referência dos personagens e o custo.
4. Imagens de referência dos personagens: as fichas estão com `imagens_referencia` vazio. Sem elas, manter os três iguais em 23 cenas é o maior risco técnico.
5. Trilha: composição própria ou biblioteca com licença comercial (bíblia, seção 8).
6. Vozes: dublagem humana ou voz sintética (termos de uso comercial a confirmar).

---

## 2. Avaliação da missão "Pôr do Sol no Arpoador"

Comparei quatro caminhos com base em três critérios: **apresentar o Rio**, **segurar o espectador** e **viabilidade**.

| Opção | Ideia | Apresenta o Rio | Retenção | Viabilidade | Riscos |
| --- | --- | --- | --- | --- | --- |
| **A. Corrida contra o Sol** (versão nova da missão do briefing) | O trio tem até o pôr do sol para pegar o "combo" de mate com biscoito e chegar ao Arpoador a tempo do aplauso | Alta: cidade, montanha, mar, floresta e um costume real | Alta: prazo visível, obstáculo, recompensa | Média: muitas locações, mas tudo na mesma luz | Voo de asa-delta (D-2) |
| B. O Último Bonde | Pegar o último bonde de Santa Teresa à noite | Média: só Centro, Lapa e Santa Teresa | Média | Mais baixa: noite com neon é mais difícil de gerar com consistência | Pouca paisagem; acidente de 2011 com o bonde |
| C. Mapa do Alto | Desbloquear mirantes (Pão de Açúcar, Dois Irmãos, Pedra Bonita) | Alta em paisagem | Baixa: não tem conflito; vira vídeo turístico | Alta | É exatamente o "vídeo turístico" que queremos evitar |
| D. Final no Estádio | Chegar a tempo de um jogo no Maracanã | Baixa: um único lugar | Média | Média | Escudos de clubes, imagem do estádio, torcidas reais |

**Recomendação: manter a missão, reformulada como "Corrida contra o Sol".** Ela já tinha o melhor final do estado (o aplauso coletivo ao pôr do sol [F2]) e um costume real e positivo (o mate com biscoito do ambulante [F40]). O que faltava era **conflito e tempo**. A versão nova acrescenta:

1. **Cronômetro na tela:** "PÔR DO SOL EM 45:00" aparece na chegada e vai caindo. É o motor de retenção: o espectador quer ver se eles chegam.
2. **Gancho de flash-forward:** o vídeo abre no clímax (o sol tocando o mar), volta "45 minutos antes" e entrega o final que prometeu. É a única transição de "teleporte" do episódio (a bíblia permite duas).
3. **Obstáculo no meio:** em Copacabana, o mate acabou. Isso divide o grupo e justifica a exploração.
4. **Cada personagem com sua função:** Rafa dirige e conhece o atalho; Luana encontra o último carrinho do alto; Dudu é a razão da missão (a fome) e o alívio cômico (protegendo o copo nas curvas).
5. **Volta contra o relógio:** depois de pegar o combo em São Conrado, eles precisam voltar ao Arpoador. Isso dá a sequência mais rápida do vídeo bem antes do final.
6. **Final em loop:** o último plano da pedra rima com o primeiro, o que favorece rever o vídeo.

**Por que não parece vídeo turístico:** as locações aparecem como trajeto de uma corrida, nunca como lista. Nenhum ponto é "apresentado"; todos são atravessados.

---

## 3. Narrativa proposta

**Título de trabalho:** "Corrida contra o Sol"
**Logline:** Dudu se recusa a ver o pôr do sol do Arpoador sem mate e biscoito. Com 45 minutos de jogo no relógio, o trio atravessa o Rio de carro, bonde e asa-delta atrás do último carrinho da praia.

**Arco em uma frase por bloco:**
- **Gancho (0–3 s):** o sol está tocando o mar e a multidão começa a aplaudir. Onde estão Rafa, Luana e Dudu? Rebobina.
- **Chegada (3–12 s):** região desbloqueada; o trio chega à Praça Mauá e o Dudu impõe a condição dele. Missão aceita.
- **Exploração (12–50 s):** Rafa e Dudu cortam o Centro, a Lapa e chegam a Copacabana; o mate acabou. Luana sobe pela Floresta da Tijuca, decola da Pedra Bonita e encontra o último carrinho em São Conrado. Rafa e Dudu correm pela estrada do penhasco até lá.
- **Missão (50–68 s):** com o combo na mão e três minutos no relógio, voltam pela orla até o Arpoador e chegam no segundo exato do aplauso.
- **Fechamento (68–75 s):** a orla acende na hora azul; assinatura "Brasil... em outro nível!" e chamada para São Paulo (próximo episódio do catálogo).

**Tom:** aventura leve com humor de amigos. Nada de perseguição policial, violência, ou direção perigosa em destaque: a "corrida" é contra o sol, não contra pessoas.

---

## 4. Roteiro em tabela (75 s, 23 cenas)

Vocabulário de enquadramento, lente e movimento conforme a bíblia, seção 3. Luz de todas as cenas: `hora_dourada`, exceto a cena 22 (`hora_azul`). Texto na tela e cronômetro são feitos na edição (DaVinci), nunca pelo gerador.

| Cena | Tempo (s) | Duração | Ambiente | Ação | Personagem | Enquadramento | Câmera (lente · movimento) | Áudio | Transição |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Gancho** | | | | | | | | | |
| 01 | 0–3 | 3 | Pedra do Arpoador, sol tocando o mar, Dois Irmãos e Pedra da Gávea ao fundo | Silhuetas de figurantes começam a aplaudir; três lugares vazios na pedra. Rótulo "RIO DE JANEIRO". Texto: "ONDE ELES ESTÃO?" | Figurantes | plano_geral | 85mm · fixo | Ondas, murmúrio, primeiras palmas; trilha corta seco | "Rebobinar" (teleporte 1 de 2): imagem volta rápido com som de fita |
| **Chegada** | | | | | | | | | |
| 02 | 3–8 | 5 | Baía de Guanabara e Pão de Açúcar | Voo baixo sobre a baía até a cabine de vidro fictícia cruzar o quadro. Selo "NOVA REGIÃO DESBLOQUEADA". Texto pequeno: "45 MIN ANTES" | — | plano_aereo | 16mm · drone_avanco | Entrada da trilha (samba original), som do selo (criado pelo estúdio) | Corte no tempo da trilha |
| 03 | 8–10,5 | 2,5 | Praça Mauá, Museu do Amanhã ao fundo | Rafa encostado no conversível fictício verde-mata; Luana olha o mapa no celular sem marca; Dudu põe a mão na barriga | Rafa, Luana, Dudu | plano_conjunto | 24mm · travelling_lateral | Dudu (voz, legenda): "Sem mate com biscoito eu não vejo pôr do sol." | Corte |
| 04 | 10,5–12 | 1,5 | Tela do celular da Luana (interface própria) | Minimapa com o contorno do estado e o ponto do Arpoador. Cartela "MISSÃO: COMBO + PÔR DO SOL" e cronômetro "45:00" | (mão da Luana) | detalhe | 85mm · fixo | Som de "missão aceita" (criado pelo estúdio) | Corte |
| **Exploração** | | | | | | | | | |
| 05 | 12–15 | 3 | Arcos da Lapa | O bonde amarelo fictício cruza os arcos; a Luana acena de dentro dele; o carro do Rafa passa por baixo | Luana, Rafa, Dudu | plano_conjunto | 24mm · inclinacao (sobe do carro ao bonde) | Luana: "Vou pelo alto!" Sino de bonde | Corte |
| 06 | 15–18 | 3 | Saída de túnel para a orla de Copacabana | Ponto de vista do carro saindo do escuro para a luz da praia | Rafa, Dudu (fora de quadro) | ponto_de_vista | 24mm · travelling_frente | Eco do túnel, trilha sobe | Corte de luz (estouro na saída do túnel) |
| 07 | 18–22 | 4 | Calçadão de Copacabana | Zenital das ondas de pedra portuguesa, subindo até revelar a curva da praia com a sombra dos prédios na areia. Rótulo "COPACABANA". Cronômetro "25:00" | Carro pequeno no quadro | plano_aereo | 16mm · drone_subida | Trilha | Corte |
| 08 | 22–25 | 3 | Areia de Copacabana, carrinho de ambulante genérico | Placa escrita à mão: "ACABOU". Dudu desaba | Dudu, ambulante (figurante) | plano_medio | 35mm · fixo | Dudu: "Acabou?! Caô!" Trilha para (pausa cômica) | Corte seco |
| 09 | 25–28 | 3 | Floresta da Tijuca | Voo sobre a mata com raios de sol rasantes entre as copas. Rótulo "FLORESTA DA TIJUCA" | (Luana em trilha, pequena) | plano_aereo | 16mm · drone_avanco | Trilha volta, pássaros | Corte |
| 10 | 28–30 | 2 | Galho na mata | Sagui olha para a câmera. Selo "APARIÇÃO RARA: SAGUI" | — | detalhe | 85mm · fixo | Som de colecionável (criado pelo estúdio) | Corte |
| 11 | 30–33 | 3 | Rampa da Pedra Bonita | Luana, com capacete e cadeirinha, corre com o instrutor (figurante genérico) e decola em voo duplo. Rótulo "PEDRA BONITA" | Luana, instrutor | plano_conjunto | 24mm · travelling_tras | Vento, trilha cresce | Corte no beat |
| 12 | 33–37 | 4 | Céu sobre São Conrado | Ponto de vista da asa-delta: mata embaixo, Pedra da Gávea ao lado, praia e mar à frente | Luana (fora de quadro) | ponto_de_vista | 16mm · acompanhamento_veiculo | Vento forte, trilha no ápice | Corte |
| 13 | 37–40 | 3 | Céu sobre a praia de São Conrado | Luana aponta para baixo: um carrinho de mate na areia. Marcador aparece no minimapa | Luana | primeiro_plano | 35mm · acompanhamento_veiculo | Luana: "Último carrinho! São Conrado!" | Corte |
| 14 | 40–44 | 4 | Estrada costeira no penhasco (Av. Niemeyer) | O conversível faz as curvas entre a rocha e o mar, rumo a São Conrado. Cronômetro "10:00" | Rafa, Dudu | plano_aereo | 24mm · acompanhamento_veiculo | Motor genérico, trilha acelera | Corte |
| 15 | 44–47 | 3 | Praia de São Conrado | A asa-delta pousa ao fundo; o carro para; Dudu corre até o carrinho | Luana, Rafa, Dudu, ambulante | plano_geral | 24mm · panoramica | Rafa: "Vai, Dudu!" | Corte |
| 16 | 47–50 | 3 | Carrinho de mate | Mãos do ambulante entregam copo de mate e biscoito a Dudu. Selo "ITEM DESBLOQUEADO: MATE + BISCOITO" | Dudu (mãos), ambulante (mãos) | detalhe | 85mm · fixo | Gelo no copo, som de colecionável | Corte |
| **Missão** | | | | | | | | | |
| 17 | 50–54 | 4 | Orla do Leblon e Ipanema, sentido Arpoador | Conversível com o trio corre pela orla; sol baixo atrás deles, Dois Irmãos ficando para trás. Cronômetro "03:00" em coral | Rafa, Luana, Dudu | plano_aereo | 24mm · acompanhamento_veiculo | Trilha no ritmo mais rápido do vídeo | Corte |
| 18 | 54–57 | 3 | Dentro do carro | Rafa faz a curva; Dudu protege o copo de mate com as duas mãos; Luana ri | Rafa, Dudu, Luana | primeiro_plano | 35mm · camera_na_mao_suave | Rafa: "Segura o mate, Dudu!" | Corte |
| 19 | 57–60 | 3 | Acesso à Pedra do Arpoador | Os três sobem a pedra entre figurantes, contra o sol | Rafa, Luana, Dudu, figurantes | plano_conjunto | 24mm · travelling_lateral | Respiração, murmúrio da multidão, cronômetro "00:10" com bipes | Corte |
| 20 | 60–63 | 3 | Horizonte do Arpoador | O sol encosta no mar. Cronômetro chega a "00:00" e some | — | plano_geral | 85mm · fixo | Silêncio de meio segundo | Corte seco |
| 21 | 63–68 | 5 | Pedra do Arpoador | O trio, em silhueta, ocupa os três lugares vazios da cena 01 e aplaude com a multidão; Dudu ergue o copo. Selo "MISSÃO CUMPRIDA" | Rafa, Luana, Dudu, figurantes | plano_conjunto | 35mm · orbita | Aplauso coletivo (biblioteca licenciada), trilha volta inteira | Corte |
| **Fechamento** | | | | | | | | | |
| 22 | 68–73 | 5 | Arpoador e orla de Ipanema | Câmera sobe da pedra e revela a orla acendendo, Dois Irmãos em silhueta. Assinatura "Brasil... em outro nível!" | Trio pequeno no quadro | plano_aereo | 16mm · drone_subida | Trilha resolve | Corte |
| 23 | 73–75 | 2 | Cartela | Minimapa com o contorno de São Paulo: "PRÓXIMA REGIÃO: SÃO PAULO" | — | — (cartela) | — (edição) | Acorde final | Corte para o primeiro quadro (loop) |

### 4.1 Distribuição de tempo
| Bloco | Tempo | Duração | Cenas | Duração média de plano |
| --- | --- | --- | --- | --- |
| Gancho | 0–3 s | 3 s | 01 | 3 s |
| Chegada | 3–12 s | 9 s | 02–04 | 3 s |
| Exploração | 12–50 s | 38 s | 05–16 | 3,2 s |
| Missão | 50–68 s | 18 s | 17–21 | 3,6 s |
| Fechamento | 68–75 s | 7 s | 22–23 | 3,5 s |
| **Total** | | **75 s** | **23 cenas** | |

Todos os planos ficam entre 1,5 e 5 s, dentro da bíblia (seção 5). As revelações de 5 s são as cenas 02, 21 e 22.

### 4.2 Falas (6 no total, 4 gírias)
| Cena | Quem | Fala | Gíria |
| --- | --- | --- | --- |
| 03 | Dudu | "Sem mate com biscoito eu não vejo pôr do sol." | — |
| 05 | Luana | "Vou pelo alto!" | — |
| 08 | Dudu | "Acabou?! Caô!" | caô |
| 13 | Luana | "Último carrinho! São Conrado!" | — |
| 15 | Rafa | "Vai, Dudu!" | — |
| 18 | Rafa | "Segura o mate, Dudu!" | — |

Proposta de textos de interface com gírias, se quiser mais sabor carioca: "COÉ, RIO!" no selo de chegada, "PARTIU ARPOADOR" na cena 17 e "VALEU, RIO!" na cartela. Todas as falas cabem em uma linha de até 32 caracteres.

---

## 5. Continuidade

| Elemento | Regra | Cenas |
| --- | --- | --- |
| Luz | Uma única tarde: `hora_dourada` contínua com o sol cada vez mais baixo, depois `hora_azul`. O sol sempre a oeste. | 01–22 |
| Direção do sol | Na volta (cena 17), o carro vai para leste: o sol fica atrás do carro. No Arpoador (19–21), o trio olha para oeste, contra o sol: silhuetas. | 17–21 |
| Cronômetro | 45:00 (04) → 25:00 (07) → 10:00 (14) → 03:00 (17) → 00:10 (19) → 00:00 (20). Tempo de jogo, sempre decrescente. | 04–20 |
| Rafa | Figurino base (regata preta, corrente prateada, aviador, bermuda cáqui). Sempre ao volante. | 03, 05, 14–19, 21 |
| Luana | Figurino base. Capacete e cadeirinha só nas cenas 11 a 13; tira ao pousar (15). | 03–05, 09, 11–13, 15, 17–19, 21 |
| Dudu | Figurino base. Copo de mate a partir da cena 16 até o fim. | 03, 05–08, 14–19, 21 |
| Veículo | Conversível fictício verde-mata, capota aberta, mesmo modelo e cor em todas as cenas. | 03, 05–07, 14, 15, 17, 18 |
| Lugares na pedra | Três lugares vazios na cena 01, ocupados pelo trio na cena 21 (mesmo ângulo aproximado). | 01, 21 |
| Geografia | Centro (02–05) → túnel (06) → Copacabana (07–08) → Tijuca e Pedra Bonita (09–13, Luana) → Av. Niemeyer (14) → São Conrado (15–16) → Leblon, Ipanema (17–18) → Arpoador (19–22). Rota contínua e real. | todas |
| Teleporte | Só uma vez (cena 01 → 02). A ida da Luana para a floresta é montagem paralela, não teleporte. | 01 |

---

## 6. Viabilidade com as ferramentas disponíveis

**O que temos hoje:** adaptador `manual` (exporta prompts sem custo), DaVinci Resolve gratuito para montagem, texto e cor (decisão D8), fontes aprovadas (D9), três personagens aprovados (D10). **Nenhum gerador de vídeo foi escolhido** (D7) e nenhum crédito foi usado.

| Ponto | Avaliação | Mitigação |
| --- | --- | --- |
| Duração dos clipes | Todas as cenas têm 5 s ou menos, o que cabe na duração típica de clipe dos geradores atuais. | Confirmar o limite na documentação oficial da ferramenta escolhida. |
| Consistência dos personagens | Maior risco. Rostos legíveis aparecem nas cenas 03, 08, 13 e 18. | Primeiro aprovar imagens de referência de cada personagem (etapa futura que precisa de autorização). Nas cenas 19 a 21 o trio aparece em silhueta, o que reduz o risco no clímax. |
| Três personagens no mesmo quadro | Cenas 03, 17, 18 e 21 são as mais difíceis. | Planos mais abertos, ou personagens gerados em camadas e compostos no DaVinci. |
| Falas e sincronia labial | Gerar boca sincronizada é instável. | Falas curtas, em plano aberto, de costas ou fora de quadro, com legenda. Nenhuma cena depende de sincronia labial. |
| Texto, cronômetro, selos e minimapa | Geradores erram texto. | Tudo feito na edição com as fontes aprovadas (Anton, Oswald, Inter). No Resolve gratuito, títulos e animações simples ficam na página Edit/Fusion; confirmar na sua instalação. |
| Geografia (Pão de Açúcar, Dois Irmãos, Corcovado) | Geradores misturam morros e inventam estátuas. | Descrição geográfica explícita em cada ficha e prompt negativo ("no statue on Corcovado", "no statue on top of Sugarloaf"). |
| Veículo fictício | Geradores tendem a copiar modelos clássicos reais. | Prompt negativo contra modelos e emblemas reais e checagem visual de silhueta no QC. |
| Marcas na praia | Guarda-sóis e quiosques costumam sair com logotipos. | Prompt negativo reforçado nas cenas 07, 08, 15, 16, 19 e 21. |
| Multidão em silhueta | Funciona bem em contraluz. | Figurantes genéricos, vestidos, planos abertos. |
| Volume de trabalho | 23 cenas, provavelmente várias tentativas por cena. | Custo só pode ser estimado depois da escolha da ferramenta (D7). Nada será gerado sem estimativa aprovada. |

---

## 7. Fatos confirmados, decisões criativas e pendências

### 7.1 Fatos confirmados (com fonte)
- Aplauso ao pôr do sol no Arpoador, sobretudo no verão [F2][F3].
- Pôr do sol de 30/11 por volta de 18h23 [F44].
- Venda de mate, limonada e biscoito de polvilho por ambulantes na praia é patrimônio cultural carioca [F40].
- Voo livre decola da Pedra Bonita e pousa na praia de São Conrado [F13][F14].
- Bondinho do Pão de Açúcar desde 1912 [F6]; bonde de Santa Teresa amarelo sobre os Arcos da Lapa [F8][F9].
- Calçadão de Copacabana com ondas paralelas ao mar [F7].
- Floresta da Tijuca replantada, com saguis entre a fauna [F12].
- Museu do Amanhã na Praça Mauá [F10].
- Pão de Açúcar de gnaisse facoidal [N1] (corrige o briefing).

### 7.2 Decisões criativas (minhas, para sua aprovação)
- Missão "Corrida contra o Sol", com cronômetro, flash-forward e final em loop.
- Duração de 75 s em 23 cenas.
- Uma única tarde de luz contínua.
- Rota Centro → Copacabana → São Conrado → Arpoador.
- Luana separada do grupo para a sequência da floresta e do voo.
- Conversível fictício verde-mata para o Rafa.
- Itens regionais: copo de mate (Dudu), capacete e cadeirinha (Luana).
- Seis falas curtas e quatro gírias no máximo.
- Pão de Açúcar só na chegada; Selarón, Centro histórico e Lagoa ficam de fora para caber no tempo.
- Próximo episódio anunciado: São Paulo (EP02 do catálogo).

### 7.3 Pendências e decisões que são suas
| Id | Pendência | Minha recomendação |
| --- | --- | --- |
| D-1 | Cristo Redentor no EP01 (pendente desde o briefing) | Fora do EP01, inclusive em silhueta, com prompt negativo. A narrativa não depende dele. |
| D-2 | Voo de asa-delta da Luana, dado o acidente com duas mortes em São Conrado em 02/11/2026 [N4] | Manter o voo, porque é o momento mais "mundo aberto" do episódio, com voo duplo, instrutor e capacete visíveis, e reavaliar perto da publicação. Alternativa: a Luana encontra o carrinho do mirante da rampa da Pedra Bonita, com asas-delta de figurantes no céu, sem voar. |
| D-3 | Modelo do carro do Rafa | Conversível fictício de linhas retrô, verde-mata `#059D58`, capota aberta. |
| D-4 | Trilha | Composição original em estilo samba (biblioteca com licença comercial como alternativa). |
| D-5 | Vozes | A decidir com a ferramenta: voz humana ou sintética com termos comerciais conferidos. |
| P-1 | Confirmar o azimute do pôr do sol com ferramenta de efemérides | — |
| P-2 | Atualizar o briefing para v2 (rocha do Pão de Açúcar, Av. Niemeyer, voo livre) | Depois da sua análise. |
| P-3 | Imagens de referência dos personagens e escolha do gerador (D7) | Antes das fichas de cena. |

---

## Fontes novas desta etapa
As fontes [F1]–[F60] estão no briefing (`01_briefing.md`).

- [N1] IUGS Geoheritage — The Sugar Loaf monolith of Rio de Janeiro: https://iugs-geoheritage.org/geoheritage_sites/the-sugar-loaf-monolith-of-rio-de-janeiro/
- [N2] Agência Brasil — Avenida Niemeyer é interditada no Rio (2019): https://agenciabrasil.ebc.com.br/geral/noticia/2019-05/avenida-niemeyer-e-interditada-no-rio
- [N3] Tribuna do Sertão — Avenida Niemeyer é liberada após deslizamento de terra (15/09/2026): https://tribunadosertao.com.br/rj-em-foco/2026/09/15/979132-avenida-niemeyer-e-liberada-apos-deslizamento-de-terra
- [N4] Diário do Rio — Queda de asa-delta em São Conrado deixa dois mortos (02/11/2026): https://diariodorio.com/rio-de-janeiro/2026/11/02/queda-de-asa-delta-em-sao-conrado-deixa-dois-mortos.html

[N2], [N3] e [N4] foram vistas como resultados de busca (título e endereço); o texto das matérias não foi aberto.
