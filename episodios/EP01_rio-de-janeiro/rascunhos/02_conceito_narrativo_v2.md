# EP01 Rio de Janeiro — Conceito narrativo e planejamento (RASCUNHO v2)

- **Status:** RASCUNHO para aprovação humana. Não é o roteiro oficial.
- **Data:** 2026-11-30
- **Base:** briefing regional (`01_briefing.md`, ainda em análise), bíblia cinematográfica v0.1, identidade visual v0.1, fichas aprovadas de `PER_rafa`, `PER_luana` e `PER_dudu`.
- **Versões:** a v1 (`02_conceito_narrativo_v1.md`) fica guardada como histórico. A v2 incorpora as revisões de conformidade e de continuidade (resumo no fim do documento).
- **Por que este arquivo fica em `rascunhos/`:** pelo fluxo do estúdio, o roteiro oficial (`02_roteiro.md`) só é escrito depois do `briefing_aprovado` (Skill `roteiro-episodio`, passo 1). Como o briefing ainda está em análise, esta proposta fica separada. Depois das duas aprovações, ela é passada para `02_roteiro.md` e `03_storyboard.md`.
- **Status do episódio:** continua `rascunho`. Nenhuma aprovação foi registrada.

---

## 1. Análise crítica do briefing

### 1.1 Inconsistências encontradas
| # | Onde | Problema | Correção proposta |
| --- | --- | --- | --- |
| I1 | Paisagem e natureza; locação 2 | O briefing diz que o Pão de Açúcar é de "granito e quartzo" [F5]. A página de geopatrimônio da IUGS diz que ele é de **gnaisse facoidal** (augen gneiss), de cerca de 560 milhões de anos, derivado de um granito antigo [N1]. A própria página chama o morro de "granite dome" numa legenda, então a confusão é comum. | Trocar no briefing v2 para "gnaisse facoidal (rocha metamórfica derivada de granito)" com a fonte [N1]. |
| I2 | Locações × missão | O briefing sugere `amanhecer` e `manha` para Museu do Amanhã, Copacabana, Selarón e Floresta da Tijuca, mas a missão acontece no pôr do sol. Numa narrativa contínua isso quebra a continuidade de luz (bíblia, seção 6). | A história inteira se passa numa única tarde: `hora_dourada` contínua, com elipse explícita para a `hora_azul` no fechamento. |
| I3 | Ideia de missão | A missão não dizia como o trio se divide e se reencontra, nem a lógica do trajeto. | Rota com causa e efeito: Centro → Copacabana (o mate acabou) → São Conrado (último carrinho) → Arpoador. A Luana vai pelo alto desde o início, com montagem paralela. |
| I4 | Estrutura | A bíblia prevê missão de 50 a 75 s e fechamento de 75 a 90 s. Com a duração-alvo de 75 s (`episodio.json`), o fechamento sumiria. | Comprimir: missão de 50 a 68 s e fechamento de 68 a 75 s. Como mexe nos tempos da bíblia, registrei a proposta **D11** em `docs/decisoes/` (status: proposta). |
| I5 | Itens regionais | O briefing propunha canga para a Luana e chapéu de palha para o Rafa. Na narrativa nova eles não têm função. | Um item por personagem, como pede a bíblia: copo de mate (Dudu), binóculo (Luana), nenhum (Rafa). |
| I6 | Fundo das cenas | O Corcovado pode aparecer no fundo de vários planos, e o gerador tende a colocar o Cristo nele. | Prompt negativo "no statue on Corcovado" em **todas** as cenas geradas, como trecho fixo da biblioteca na etapa de fichas (decisão D-1). |
| I7 | Voo livre (locação 6) | Houve dois acidentes com voo duplo na região em menos de uma semana: um parapente que atingiu o calçadão em 29/10/2026, com duas pessoas feridas, e uma queda de asa-delta na área de pouso de São Conrado em 02/11/2026, com duas mortes; decolagens e pousos foram suspensos temporariamente [N4]. | Sem voo no EP01. A Pedra Bonita entra só como mirante, sem asas-delta no céu (decisão D-2). Registrar no briefing v2, em Cuidados. |

### 1.2 Informações frágeis
| # | Informação | Por que é frágil | O que fazer |
| --- | --- | --- | --- |
| F-a | "De novembro a fevereiro o sol se põe no mar visto do Arpoador" | A fonte é um blog de viagem [F3]. O clímax depende disso. | Conferência geométrica própria: em 30/11 o sol se põe com azimute de cerca de 246° (oés-sudoeste). Do Arpoador, essa direção passa ao sul da Pedra da Gávea, sobre o mar. No inverno o azimute fica perto de 295°, atrás dos morros. Bate com a fonte, mas é cálculo meu: confirmar com ferramenta de efemérides. **Na tela, só mostrar; não afirmar.** |
| F-b | Gírias cariocas | Fontes são blogs [F46][F47]. | Três gírias no episódio, uma por personagem. Pedir a um carioca para revisar as falas. |
| F-c | Art déco em Copacabana, altinha, feijoada e botequim | Sem fonte aberta. | Não aparecem nesta proposta. |
| F-d | Sombra dos prédios na areia de Copacabana à tarde | A orla fica voltada para o mar, a leste e sudeste; com o sol baixo a oeste, os prédios devem sombrear a areia. É inferência minha. | Cenas 07 e 08: areia e calçadão na sombra, mar e céu dourados. Confirmar com fotos de referência. |
| F-e | Av. Niemeyer como estrada costeira entre Leblon e São Conrado | Fato conhecido, mas não estava no briefing. A avenida já foi interditada por deslizamentos e decisões judiciais, inclusive em setembro de 2026 (manchetes; matérias não abertas) [N2][N3]. | Mostrar só a estrada aberta, à beira do mar, sem deslizamento. Acrescentar fonte no briefing v2. |
| F-f | Acidentes de voo livre [N4] | Matéria curta, com fonte única. | Suficiente para a decisão de cautela. Não citar o assunto no vídeo. |

### 1.3 Pontos que precisam de confirmação antes da produção
1. Resposta sobre o Cristo Redentor (pendente desde o briefing).
2. Licença comercial das referências (Unsplash, IMS e Wikimedia) antes de qualquer uso como entrada de gerador. O acervo do IMS em geral não libera uso comercial.
3. Ferramenta de geração (D7 ainda aberta): define a duração máxima de clipe, se aceita imagem de referência dos personagens e o custo.
4. Imagens de referência dos personagens: as fichas estão com `imagens_referencia` vazio. Sem elas, manter os três iguais em 24 cenas geradas é o maior risco técnico.
5. Trilha: composição própria ou biblioteca com licença comercial (bíblia, seção 8).
6. Vozes: dublagem humana ou voz sintética com termos de uso comercial conferidos.

---

## 2. Avaliação da missão "Pôr do Sol no Arpoador"

Comparei quatro caminhos com base em três critérios: **apresentar o Rio**, **segurar o espectador** e **viabilidade**.

| Opção | Ideia | Apresenta o Rio | Retenção | Viabilidade | Riscos |
| --- | --- | --- | --- | --- | --- |
| **A. Corrida contra o Sol** (versão nova da missão do briefing) | O trio tem até o pôr do sol para conseguir o "combo" de mate com biscoito e chegar ao Arpoador a tempo do aplauso | Alta: cidade, montanha, mar, floresta e um costume real | Alta: prazo visível, obstáculo, virada, recompensa | Média: muitas locações, mas todas na mesma luz | Urgência não pode virar direção perigosa (ver regras na seção 5) |
| B. O Último Bonde | Pegar o último bonde de Santa Teresa à noite | Média: só Centro, Lapa e Santa Teresa | Média | Mais baixa: noite com neon é mais difícil de gerar com consistência | Pouca paisagem; acidente de 2011 com o bonde [F9] |
| C. Mapa do Alto | Desbloquear mirantes (Pão de Açúcar, Dois Irmãos, Pedra Bonita) | Alta em paisagem | Baixa: não tem conflito | Alta | É exatamente o "vídeo turístico" que queremos evitar |
| D. Final no Estádio | Chegar a tempo de um jogo no Maracanã | Baixa: um único lugar | Média | Média | Escudos de clubes, imagem do estádio, torcidas reais |

**Recomendação: manter a missão, reformulada como "Corrida contra o Sol".** Ela já tinha o melhor final do estado (o aplauso coletivo ao pôr do sol [F2]) e um costume real e positivo (o mate com biscoito do ambulante [F40]). Faltavam **conflito, tempo e uma função clara para cada personagem**. A versão nova acrescenta:

1. **Cronômetro na tela.** "PÔR DO SOL EM 45:00" aparece na chegada e vai caindo. É o motor de retenção: o espectador quer ver se eles chegam. A urgência vem da montagem, da trilha e do cronômetro, **nunca da velocidade do carro**.
2. **Gancho de flash-forward.** O vídeo abre no clímax, com três lugares vazios na pedra, volta "45 minutos antes" e entrega o final prometido. É a única transição de "teleporte" do episódio (a bíblia permite duas).
3. **Obstáculo e virada no meio.** Em Copacabana o mate acabou. **Quem resolve é o Dudu:** simpático como sempre, ele faz amizade com o ambulante, que liga para o parceiro de São Conrado. O ritual do combo é desejo dos três; a solução sai da esperteza e da simpatia do Dudu, como diz a ficha aprovada.
4. **Cada personagem com uma função na trama.** Rafa dirige e conhece o caminho; Luana confirma do alto, com o binóculo, onde está o último carrinho e que ele está fechando; Dudu descobre a pista e fecha a troca.
5. **Final em loop.** O último plano na pedra repete o enquadramento do primeiro, agora com o trio nos lugares vazios.

**Por que não parece vídeo turístico:** as locações aparecem como trajeto de uma corrida, nunca como lista. Nenhum ponto é "apresentado"; todos são atravessados.

---

## 3. Narrativa proposta

**Título de trabalho:** "Corrida contra o Sol"
**Logline:** O trio quer ver o pôr do sol do Arpoador do jeito carioca, com mate e biscoito. Com 45 minutos de jogo no relógio, eles atravessam o Rio atrás do último carrinho da praia.

**Arco por bloco:**
- **Gancho (0–3 s):** o sol toca o mar e a multidão começa a aplaudir. Três lugares estão vazios na pedra. Rebobina.
- **Chegada (3–12 s):** região desbloqueada. Na Praça Mauá, o Dudu impõe a condição dele e o trio divide a missão: Rafa e Dudu buscam o combo; a Luana sobe para achar o caminho do alto.
- **Exploração (12–50 s):** Rafa e Dudu cortam a Lapa e chegam a Copacabana, onde o mate acabou. Dudu faz amizade com o ambulante e consegue a pista: o parceiro dele em São Conrado ainda tem. Enquanto isso, a Luana atravessa a Floresta da Tijuca, chega ao mirante da Pedra Bonita, recebe a mensagem do Dudu e confirma com o binóculo: o carrinho está lá, mas está fechando. Rafa segue pela estrada à beira-mar até São Conrado, recolhe a Luana e o Dudu fecha a troca.
- **Missão (50–68 s):** com o combo na mão, eles voltam pela orla, sobem a pedra do Arpoador e chegam no momento exato do aplauso.
- **Fechamento (68–75 s):** minutos depois, a orla acende na hora azul. Assinatura "Brasil... em outro nível!" e chamada para São Paulo, o próximo episódio do catálogo.

**Tom:** aventura leve com humor entre amigos. Ninguém faz piada às custas de outro; o humor é dividido pelos três. Nada de perseguição, violência ou direção perigosa.

---

## 4. Roteiro em tabela (75 s, 25 cenas)

Vocabulário de enquadramento, lente e movimento conforme a bíblia, seção 3. Luz: `hora_dourada` nas cenas 01 a 23 e `hora_azul` na 24. Textos, selos, cronômetro e minimapa são feitos na edição (DaVinci), nunca pelo gerador, com as fontes aprovadas e na faixa padrão de rótulo; nada de texto gigante no centro da tela.

| Cena | Tempo (s) | Duração | Ambiente | Ação | Personagem | Enquadramento | Câmera (lente · movimento) | Áudio | Transição |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Gancho** | | | | | | | | | |
| 01 | 0–3 | 3 | Pedra do Arpoador; sol tocando o mar; Dois Irmãos e Pedra da Gávea ao fundo | Silhuetas de figurantes começam a aplaudir; três lugares vazios em primeiro plano. Rótulo "RIO DE JANEIRO". Texto: "CADÊ ELES?" | Figurantes | plano_conjunto | 85mm · fixo | Ondas, murmúrio, primeiras palmas; trilha corta seco | "Rebobinar" (teleporte 1 de 2): imagem volta rápido |
| **Chegada** | | | | | | | | | |
| 02 | 3–8 | 5 | Baía de Guanabara e Pão de Açúcar | Voo baixo sobre a baía até uma cabine de vidro fictícia cruzar o quadro. Selo "NOVA REGIÃO DESBLOQUEADA". Texto pequeno: "45 MIN ANTES" | — | plano_aereo | 16mm · drone_avanco | Entrada da trilha (samba original); som do selo criado pelo estúdio | Corte no tempo da trilha |
| 03 | 8–10,5 | 2,5 | Praça Mauá, Museu do Amanhã ao fundo | Rafa ao lado do conversível fictício coral; Luana com o celular sem marca; Dudu sorri e aponta para a praia no mapa | Rafa, Luana, Dudu | plano_conjunto | 24mm · travelling_lateral | Dudu: "Pôr do sol sem mate com biscoito? Não dá." | Corte |
| 04 | 10,5–12 | 1,5 | Tela do celular da Luana (interface própria) | Minimapa com o contorno do estado e dois marcadores: "COMBO" (Rafa e Dudu) e "MIRANTE" (Luana). Cronômetro "45:00" | (mão da Luana) | detalhe | 85mm · fixo | Som de "missão aceita" criado pelo estúdio | Corte |
| **Exploração** | | | | | | | | | |
| 05 | 12–15 | 3 | Arcos da Lapa | O bonde amarelo fictício cruza os arcos com a Luana a bordo; o carro passa por baixo | Luana, Rafa, Dudu | plano_conjunto | 24mm · inclinacao (sobe do carro ao bonde) | Luana: "Eu acho o caminho lá de cima!" Sino de bonde | Corte |
| 06 | 15–17 | 2 | Saída de túnel; avenida com a orla de Copacabana ao fundo | Ponto de vista do carro deixando o túnel, em velocidade de trânsito | Rafa, Dudu (fora de quadro) | ponto_de_vista | 24mm · travelling_frente | Eco do túnel, trilha sobe | Corte de luz (estouro na saída do túnel) |
| 07 | 17–20,5 | 3,5 | Calçadão de Copacabana | Zenital das ondas de pedra portuguesa, subindo até revelar a curva da praia; areia na sombra dos prédios, mar e céu dourados. Rótulo "COPACABANA". Cronômetro "30:00" | Carro pequeno no quadro | plano_aereo | 16mm · drone_subida | Trilha | Corte |
| 08 | 20,5–23,5 | 3 | Areia de Copacabana (na sombra); carrinho 1 | Placa escrita à mão "ACABOU". Dudu, decepcionado mas simpático, puxa conversa com o ambulante | Dudu, ambulante 1 | plano_medio | 35mm · fixo | Trilha baixa; burburinho de praia | Corte |
| 09 | 23,5–25,5 | 2 | Carrinho 1 | O ambulante liga para o parceiro e sorri; Dudu manda mensagem para a Luana | Dudu, ambulante 1 | primeiro_plano | 50mm · fixo | Ambulante: "Meu parceiro em São Conrado ainda tem!" Dudu: "Valeu, parceiro!" | Corte com som de mensagem |
| 10 | 25,5–28,5 | 3 | Floresta da Tijuca | Voo sobre a mata com raios de sol rasantes entre as copas; a Luana pequena numa trilha. Rótulo "ENQUANTO ISSO: FLORESTA DA TIJUCA" | Luana (pequena) | plano_aereo | 16mm · drone_avanco | Trilha volta, pássaros | Corte |
| 11 | 28,5–30,5 | 2 | Galho na mata | Sagui olha para a câmera. Rótulo "AVISTADO: SAGUI" | — | detalhe | 85mm · fixo | Pássaros; nota curta da trilha | Corte |
| 12 | 30,5–33 | 2,5 | Mirante da rampa da Pedra Bonita | Luana chega à beira do mirante; o celular vibra com a mensagem do Dudu. Rótulo "PEDRA BONITA" | Luana | plano_conjunto | 24mm · travelling_tras | Vento, vibração do celular | Corte |
| 13 | 33–36 | 3 | Vista do mirante | Ponto de vista da Luana: mata embaixo, Pedra da Gávea ao lado, praia de São Conrado e mar à frente; céu sem asas-delta | Luana (fora de quadro) | ponto_de_vista | 16mm · panoramica | Vento, trilha no ápice | Corte |
| 14 | 36–38 | 2 | Mirante | Luana baixa o binóculo, aponta e marca o carrinho no mapa | Luana | primeiro_plano | 50mm · fixo | Luana: "Caraca, tá lá! Mas tá fechando!" | Corte com marcador no minimapa |
| 15 | 38–41 | 3 | Estrada costeira entre o penhasco e o mar (Av. Niemeyer), sentido oeste | O conversível segue no fluxo do trânsito, contra o sol; o marcador de São Conrado aparece no minimapa. Cronômetro "15:00" | Rafa, Dudu | plano_aereo | 24mm · acompanhamento_veiculo | Motor genérico, trilha acelera | Corte |
| 16 | 41–44 | 3 | Avenida da orla de São Conrado | O carro estaciona na avenida; a Luana chega descendo a estrada da Pedra Bonita (elipse) e acena; Dudu vai até o carrinho 2 na areia | Rafa, Luana, Dudu, ambulante 2 | plano_geral | 24mm · panoramica | Rafa: "Partiu, Dudu!" | Corte |
| 17 | 44–47 | 3 | Carrinho 2 na areia de São Conrado | O ambulante 2 reconhece o Dudu como "o amigo do parceiro"; aperto de mão e sorriso dos dois. Rótulo "COMBO GARANTIDO" | Dudu, ambulante 2 | plano_medio | 35mm · fixo | Risadas, gelo no galão | Corte |
| 18 | 47–50 | 3 | Carrinho 2 | Copo plástico liso de mate gelado e saquinho de papel liso de biscoito passam para as mãos do Dudu | Dudu (mãos), ambulante 2 (mãos) | detalhe | 85mm · fixo | Gelo no copo | Corte |
| **Missão** | | | | | | | | | |
| 19 | 50–54 | 4 | Orla do Leblon e Ipanema, sentido leste (Arpoador) | O conversível segue no trânsito com o sol baixo atrás; Dois Irmãos fica para trás. Cronômetro "07:00" | Rafa, Luana, Dudu | plano_aereo | 24mm · acompanhamento_veiculo | Trilha no ritmo mais intenso do vídeo | Corte |
| 20 | 54–57 | 3 | Dentro do carro | Os três de cinto; Rafa com as duas mãos no volante e os olhos na estrada; Dudu equilibra o copo; Luana segura o saquinho de biscoito; os três riem | Rafa, Luana, Dudu | primeiro_plano | 35mm · camera_na_mao_suave | Luana: "Ninguém derruba esse mate!" | Corte |
| 21 | 57–60 | 3 | Acesso à Pedra do Arpoador | Os três caminham depressa, sem correr, desviando dos figurantes, contra o sol. Cronômetro "00:30" | Rafa, Luana, Dudu, figurantes | plano_conjunto | 24mm · travelling_lateral | Murmúrio da multidão; bipes do cronômetro | Corte |
| 22 | 60–63 | 3 | Horizonte do Arpoador | O sol encosta no mar. Cronômetro chega a "00:00" e some | — | plano_geral | 85mm · fixo | Meio segundo de silêncio | Corte seco |
| 23 | 63–68 | 5 | Pedra do Arpoador | **Mesmo enquadramento da cena 01:** agora o trio ocupa os três lugares, em silhueta, e aplaude com a multidão; Dudu ergue o copo, Luana ergue o biscoito. Rótulo "COMBO ENTREGUE · PÔR DO SOL ✓" | Rafa, Luana, Dudu, figurantes | plano_conjunto | 85mm · fixo | Aplauso coletivo (biblioteca licenciada); trilha volta inteira | Fusão com passagem de tempo |
| **Fechamento** | | | | | | | | | |
| 24 | 68–73 | 5 | Arpoador e orla de Ipanema, minutos depois | Câmera sobe da pedra e revela a orla acendendo, Dois Irmãos em silhueta. Texto pequeno "MINUTOS DEPOIS"; assinatura "Brasil... em outro nível!" | Trio pequeno no quadro | plano_aereo | 16mm · drone_subida | Trilha resolve | Corte |
| 25 | 73–75 | 2 | Cartela (só edição, sem ficha de geração) | Minimapa com o contorno de São Paulo: "PRÓXIMA REGIÃO: SÃO PAULO" | — | — | — | Acorde final | Corte para o primeiro quadro (loop) |

### 4.1 Distribuição de tempo
| Bloco | Tempo | Duração | Cenas | Duração média de plano |
| --- | --- | --- | --- | --- |
| Gancho | 0–3 s | 3 s | 01 | 3 s |
| Chegada | 3–12 s | 9 s | 02–04 | 3 s |
| Exploração | 12–50 s | 38 s | 05–18 (14 planos) | 2,7 s |
| Missão | 50–68 s | 18 s | 19–23 | 3,6 s |
| Fechamento | 68–75 s | 7 s | 24–25 | 3,5 s |
| **Total** | | **75 s** | **25 cenas** (24 geradas + 1 cartela) | |

A exploração fica com média de 2,7 s, dentro da faixa de 1,5 a 3 s da bíblia (seção 5). Os planos de 5 s são revelações (02, 23 e 24). A cena 07, de 3,5 s, também é revelação.

### 4.2 Falas (7 no total, 3 gírias, uma por personagem)
| Cena | Quem | Fala | Gíria |
| --- | --- | --- | --- |
| 03 | Dudu | "Pôr do sol sem mate com biscoito? Não dá." | — |
| 05 | Luana | "Eu acho o caminho lá de cima!" | — |
| 09 | Ambulante 1 | "Meu parceiro em São Conrado ainda tem!" | — |
| 09 | Dudu | "Valeu, parceiro!" | valeu |
| 14 | Luana | "Caraca, tá lá! Mas tá fechando!" | caraca |
| 16 | Rafa | "Partiu, Dudu!" | partiu |
| 20 | Luana | "Ninguém derruba esse mate!" | — |

Opcional na interface: "COÉ, RIO!" junto do selo de chegada. Todas as falas cabem em até 2 linhas de 32 caracteres.

---

## 5. Continuidade

| Elemento | Regra | Cenas |
| --- | --- | --- |
| Luz | Uma única tarde: `hora_dourada` com o sol cada vez mais baixo, sempre a oeste. A `hora_azul` só entra depois da fusão com passagem de tempo (23 → 24). | 01–24 |
| Direção do sol | Cena 15: carro indo para oeste, contraluz. Cena 19: indo para leste, sol atrás do carro. Cenas 21 a 23: o trio olha para oeste, contra o sol, em silhueta. Cenas 07 e 08: areia na sombra dos prédios. | 07, 08, 15, 19–23 |
| Cronômetro (tempo de jogo, só diminui) | 45:00 (04) → 30:00 (07) → 15:00 (15) → 07:00 (19) → 00:30 (21) → 00:00 (22). | 04–22 |
| Direção responsável | Carro sempre no fluxo do trânsito, sem ultrapassagem, sem pedestre perto da pista; cinto visível nos três; Rafa com as duas mãos no volante; o carro para na avenida, nunca na areia. A urgência fica na montagem. | 03, 05–07, 15, 16, 19, 20 |
| Rafa | Figurino base (regata preta, corrente prateada fina, óculos de aviador, bermuda cargo cáqui). Sem item regional. | 03, 05, 06–07 (dentro do carro), 15, 16, 19–21, 23, 24 |
| Luana | Figurino base (camiseta verde-mata, corta-vento amarelo na cintura, short jeans, tênis branco, óculos redondos). Item regional: binóculo, da cena 12 em diante, pendurado no pescoço. Na 20 e 23 segura o saquinho de biscoito. | 03, 04 (mão), 05, 10, 12–14, 16, 19–21, 23, 24 |
| Dudu | Figurino base (boné verde-escuro, camiseta grafite, bermuda azul, chinelo). Item regional: copo de mate a partir da 18, sempre na mão direita. O biscoito passa para a Luana na 19. | 03, 05–09, 15–21, 23, 24 |
| Expressões | Naturais e realistas para os três, especialmente o Dudu. Nada de expressão ou proporção exagerada. | todas com personagens |
| Veículo do Rafa | Descrição fixa: conversível fictício 2+2 (banco traseiro, cinto visível também atrás), capota aberta, carroceria lisa e arredondada sem emblema, pintura coral `#DA4B35`, bancos creme, rodas lisas prateadas. O coral contrasta com o verde da Luana e o grafite do Dudu. | 03, 05–07, 15, 16, 19, 20 |
| Bonde | Bonde aberto fictício amarelo-alaranjado, sem nome de operadora. | 05 |
| Carrinho 1 (Copacabana) | Carrinho branco com guarda-sol listrado verde e branco, galões lisos de metal, placa manuscrita "ACABOU". Sem marca. | 08, 09 |
| Carrinho 2 (São Conrado) | Mesmo tipo de carrinho, guarda-sol amarelo liso, galões lisos de metal, copos plásticos lisos, saquinhos de papel lisos. Sem marca e sem texto. | 16–18 |
| Ambulantes | Figurantes genéricos com rosto, simpáticos, nunca só "mãos que servem". Aparência definida com diversidade explícita (idade, gênero e tom de pele diferentes entre os dois), uniforme limpo, tratados como donos do próprio negócio. Ponto obrigatório no QC visual. | 08, 09, 16–18 |
| Lugares na pedra | Três lugares vazios na cena 01, ocupados pelo trio na 23, com o mesmo enquadramento (85mm, fixo, mesmo eixo). | 01, 23 |
| Geografia | Centro (02–05) → túnel (06) → Copacabana (07–09) → Av. Niemeyer (15) → São Conrado (16–18) → Leblon e Ipanema (19, 20) → Arpoador (21–24). A linha da Luana (10–14) é **montagem paralela com elipse**: Lapa → Floresta da Tijuca → Pedra Bonita, e a descida para São Conrado acontece fora de quadro antes da 16. | todas |
| Teleporte | Só uma vez (01 → 02). A fusão 23 → 24 é passagem de tempo, não teleporte. | 01 |

**Exceção de lente registrada:** as cenas 01, 22 e 23 usam 85mm em plano aberto, fora do uso padrão da bíblia (retratos e detalhes), para comprimir o horizonte e deixar o sol grande atrás das silhuetas. As três usam a mesma lente para a rima visual.

---

## 6. Viabilidade com as ferramentas disponíveis

**O que temos hoje:** adaptador `manual` (exporta prompts sem custo), DaVinci Resolve gratuito para montagem, texto e cor (D8), fontes aprovadas (D9), três personagens aprovados (D10). **Nenhum gerador de vídeo foi escolhido** (D7) e nenhum crédito foi usado.

| Ponto | Avaliação | Mitigação |
| --- | --- | --- |
| Duração dos clipes | Todas as cenas têm 5 s ou menos, o que cabe na duração típica de clipe dos geradores atuais. | Confirmar o limite na documentação oficial da ferramenta escolhida. |
| Consistência dos personagens | Maior risco. Rostos legíveis nas cenas 03, 08, 09, 14, 17 e 20. | Aprovar antes imagens de referência de cada personagem (etapa futura, com autorização). No clímax (21–23) o trio aparece em silhueta. |
| Três personagens no mesmo quadro | Cenas 03, 19, 20 e 23 são as mais difíceis. | Planos mais abertos, ou personagens gerados em camadas e compostos no DaVinci. |
| Falas e sincronia labial | Boca sincronizada é instável nos geradores. | Falas curtas, em plano aberto, de lado ou fora de quadro, com legenda. Nenhuma cena depende de sincronia labial. |
| Texto, cronômetro, selos e minimapa | Geradores erram texto. | Tudo na edição, com Anton, Oswald e Inter. No Resolve gratuito, títulos e animações simples ficam nas páginas Edit e Fusion; confirmar na sua instalação. |
| Linguagem de interface | Não pode lembrar telas de franquias de jogos. | Textos na faixa padrão de rótulo da identidade, sem texto gigante no centro; sons criados pelo estúdio, sem lembrar efeitos conhecidos de jogos; minimapa só na tela do celular, nunca como radar fixo no canto. |
| Geografia (Pão de Açúcar, Dois Irmãos, Corcovado) | Geradores misturam morros e inventam estátuas. | Descrição geográfica explícita em cada ficha; negativos "no statue on Corcovado" (global, em todas as cenas) e "no statue on top of Sugarloaf"; na cena 02, negativo contra cópia da cabine real e logotipos. Na cena 21, "no running on rocks". |
| Veículo fictício | Geradores tendem a copiar modelos reais. | Descrição fixa da seção 5 em todos os prompts, negativo contra modelos, grades e emblemas reais, checagem visual de silhueta no QC. |
| Marcas na praia | Carrinhos, copos, saquinhos e guarda-sóis costumam sair com logotipos. | Pedir itens lisos e sem texto; negativo "no brand packaging, no logos on cart, barrels, cups or bags" nas cenas 07–09 e 16–18. Nenhum nome de marca entra no prompt, nem como negativo. |
| Expressões do Dudu | Geradores tendem a exagerar traços em pedidos "cômicos". | Prompt "natural, realistic expression and proportions"; negativo "no exaggerated facial features, no cartoonish expression"; ponto obrigatório no QC visual. |
| Volume de trabalho | 24 cenas geradas, provavelmente várias tentativas por cena. | Custo só pode ser estimado depois da escolha da ferramenta (D7). Nada será gerado sem estimativa aprovada. |

---

## 7. Fatos confirmados, decisões criativas e pendências

### 7.1 Fatos confirmados (com fonte)
- Aplauso ao pôr do sol no Arpoador, sobretudo no verão [F2][F3].
- Pôr do sol de 30/11 por volta de 18h23 [F44].
- Venda de mate, limonada e biscoito de polvilho por ambulantes na praia é patrimônio cultural carioca [F40].
- A rampa da Pedra Bonita fica em São Conrado, dentro do Parque Nacional da Tijuca [F13].
- Bondinho do Pão de Açúcar desde 1912 [F6]; bonde amarelo de Santa Teresa sobre os Arcos da Lapa [F8][F9].
- Calçadão de Copacabana com ondas paralelas ao mar [F7].
- Floresta da Tijuca replantada, com saguis entre a fauna [F12].
- Museu do Amanhã na Praça Mauá [F10].
- Pão de Açúcar de gnaisse facoidal [N1] (corrige o briefing).
- Acidentes com voo duplo em São Conrado em 29/10 e 02/11/2026, com suspensão temporária dos voos [N4].

### 7.2 Decisões criativas (minhas, para sua aprovação)
- Missão "Corrida contra o Sol": cronômetro, flash-forward, virada resolvida pelo Dudu, final em loop.
- Duração de 75 s em 25 cenas (24 geradas e 1 cartela).
- Uma única tarde de luz contínua e elipse para a hora azul.
- Rota Centro → Copacabana → São Conrado → Arpoador, com a linha paralela da Luana.
- Itens regionais: copo de mate (Dudu) e binóculo (Luana).
- Sete falas curtas, três gírias, uma por personagem.
- Pão de Açúcar só na chegada; Selarón, Centro histórico e Lagoa ficam de fora para caber no tempo.
- Textos de interface próprios da série: "COMBO GARANTIDO", "AVISTADO: SAGUI", "COMBO ENTREGUE · PÔR DO SOL ✓".
- Próximo episódio anunciado: São Paulo (EP02 do catálogo).

### 7.3 Pendências e decisões que são suas
| Id | Pendência | Minha recomendação |
| --- | --- | --- |
| D-1 | Cristo Redentor no EP01 (pendente desde o briefing) | Fora do EP01, inclusive em silhueta, com prompt negativo. A narrativa não depende dele. |
| D-2 | Voo livre no EP01 | Sem voo e sem asas-delta no céu, pelos dois acidentes recentes [N4]. A Pedra Bonita entra só como mirante. O voo pode voltar num episódio futuro, se fizer sentido. |
| D-3 | Carro do Rafa | Conversível fictício coral `#DA4B35`, descrição fixa da seção 5. |
| D-4 | Trilha | Composição original em estilo samba; biblioteca com licença comercial como alternativa. |
| D-5 | Vozes | Decidir junto com a ferramenta: voz humana ou sintética com termos comerciais conferidos. |
| D11 | Compressão dos blocos para episódios de 75 s | Aprovar a proposta `docs/decisoes/D11_blocos_episodios_curtos.md`. |
| P-1 | Confirmar o azimute do pôr do sol com ferramenta de efemérides | — |
| P-2 | Briefing v2: rocha do Pão de Açúcar, Av. Niemeyer, acidentes de voo livre, obras de autor identificável em Cuidados | Depois da sua análise. |
| P-3 | Imagens de referência dos personagens e escolha do gerador (D7) | Antes das fichas de cena. |

---

## 8. O que mudou da v1 para a v2 (revisões internas)

**Revisão de conformidade (veredito da v1: não aprovado sem correções)**
- O Dudu agora resolve a virada da trama com simpatia e esperteza; o humor não depende mais de fome e trapalhada, e nenhuma cena ri dele.
- As gírias foram divididas entre os três.
- A urgência saiu da velocidade do carro: regras de direção responsável, cinto visível, carro parado na avenida.
- O voo livre saiu do episódio (acidentes de 29/10 e 02/11/2026 conferidos na fonte).
- Prompt negativo do Corcovado em todas as cenas geradas.
- Logline como desejo coletivo; ambulantes com diversidade explícita; ninguém corre na pedra; carro 2+2 com cinto atrás (verificação final da conformidade).
- Textos de interface trocados por linguagem própria da série; sons e minimapa sem lembrar franquias.
- Embalagens lisas, sem marca, nas cenas do mate e do biscoito.
- Ambulantes com rosto e um momento de troca com o Dudu.

**Revisão de continuidade**
- Média de plano da exploração corrigida de 3,2 s para 2,7 s (14 planos).
- Lógica da separação: a Luana vai pelo alto desde a chegada (cena 04 mostra os dois marcadores), e a mensagem do Dudu chega até ela (09 → 12).
- Causa e efeito do trajeto: o marcador de São Conrado aparece no minimapa do carro (15) depois da confirmação da Luana (14).
- Cronômetro redistribuído para tempos possíveis no trânsito.
- Luana com um único item regional (binóculo); Dudu com o copo sempre na mesma mão.
- Listas de presença por personagem corrigidas.
- Descrição fixa do carro e cor que contrasta com o elenco; carrinhos 1 e 2 descritos e diferentes.
- Cena 23 com o mesmo enquadramento fixo da 01; fusão com passagem de tempo antes da hora azul.
- Exceção de 85mm justificada e igual nas cenas 01, 22 e 23.
- Cena 06 descrita como saída de túnel com a orla ao fundo; cenas 07 e 08 com a areia na sombra.
- Cena 25 marcada como cartela só de edição.
- Mudança dos tempos dos blocos registrada como proposta D11.

---

## Fontes novas desta etapa
As fontes [F1]–[F60] estão no briefing (`01_briefing.md`).

- [N1] IUGS Geoheritage — The Sugar Loaf monolith of Rio de Janeiro: https://iugs-geoheritage.org/geoheritage_sites/the-sugar-loaf-monolith-of-rio-de-janeiro/
- [N2] Agência Brasil — Avenida Niemeyer é interditada no Rio (2019): https://agenciabrasil.ebc.com.br/geral/noticia/2019-05/avenida-niemeyer-e-interditada-no-rio
- [N3] Tribuna do Sertão — Avenida Niemeyer é liberada após deslizamento de terra (15/09/2026): https://tribunadosertao.com.br/rj-em-foco/2026/09/15/979132-avenida-niemeyer-e-liberada-apos-deslizamento-de-terra
- [N4] Diário do Rio — Queda de asa-delta em São Conrado deixa dois mortos (02/11/2026; cita também o acidente de 29/10): https://diariodorio.com/rio-de-janeiro/2026/11/02/queda-de-asa-delta-em-sao-conrado-deixa-dois-mortos.html

[N1] e [N4] foram abertas e lidas. [N2] e [N3] foram vistas só como resultados de busca (título e endereço).
