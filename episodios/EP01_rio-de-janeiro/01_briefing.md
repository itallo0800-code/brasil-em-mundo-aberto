# Briefing regional — Rio de Janeiro (RJ)

## Identificação
- Episódio: EP01
- Estado: Rio de Janeiro (RJ) — região Sudeste
- Título provisório: Rio de Janeiro em Mundo Aberto
- Responsável pela pesquisa: Claude Code (Skill `briefing-regional` + subagente `pesquisador-regional`), para aprovação de Jasiele Ferreira
- Data: 2026-11-30
- Versões usadas: identidade visual v0.1, bíblia cinematográfica v0.1
- Status deste documento: **aprovado** por Jasiele Ferreira em 2026-11-30. Correções pendentes para a v2 (rocha do Pão de Açúcar, Av. Niemeyer, acidentes de voo livre, obras de autor): pendência T10 do storyboard.

> **Como ler este briefing.** Fatos têm o número da fonte entre colchetes, por exemplo [F3], e a lista completa está em **Fontes**. Escolhas de luz, composição e roteiro são decisões criativas do estúdio, não fatos. O que não foi possível verificar está marcado como **a confirmar** e não deve ir para a tela como afirmação.

### Conceito do mapa
O Rio é o mapa "tutorial" perfeito da série: uma faixa estreita de cidade espremida entre montanha e mar, que a UNESCO reconheceu como Patrimônio Mundial justamente pela paisagem urbana ("Paisagens Cariocas entre a Montanha e o Mar", 2012) [F1]. Para o jogador, isso vira um mapa vertical: cada morro é um mirante, cada praia é uma zona aberta, e o Centro é o "bairro antigo" cheio de detalhes. A promessa do episódio: **"Rio de Janeiro: a região onde o mapa tem mais altura do que largura."** A fórmula visual que se repete em quase todo plano é a da própria UNESCO: prédios brancos baixos contra morro verde e água azul [F1].

## Cidades e locações
<!-- 4 a 7 locações que vão virar "pontos do mapa". Uma linha por locação. -->
Seis pontos principais (todos na capital, para caber em 75 s) e três reservas. A ordem segue a estrutura da bíblia: gancho, chegada, exploração e missão.

| # | Locação | Cidade | Por que é marcante | Horário ideal |
| --- | --- | --- | --- | --- |
| 1 | Pedra do Arpoador, com Morro Dois Irmãos e Pedra da Gávea ao fundo | Rio de Janeiro (Ipanema) | Pôr do sol "mais fotografado e aplaudido da cidade" [F2]; de novembro a fevereiro o sol se põe no mar [F3]. Silhuetas de pessoas na pedra e o recorte de Dois Irmãos (533 m) [F4]. **Gancho e fechamento.** | `hora_dourada` |
| 2 | Pão de Açúcar e Morro da Urca, com o bondinho | Rio de Janeiro (Urca) | Monólito de granito de 396 m na entrada da Baía de Guanabara [F5]; cabo em diagonal e cabine de vidro desde 1912 [F6]. Silhueta mais reconhecível do mapa. **Chegada.** | `hora_dourada` / `hora_azul` |
| 3 | Calçadão de Copacabana (Av. Atlântica) | Rio de Janeiro (Copacabana) | Ondas de pedra portuguesa preta e branca, desenho reorganizado por Burle Marx nos anos 1970, tombado pelo INEPAC [F7]. De drone, vira textura gráfica única no mundo. | `manha` (ou `meio_dia`, permitido em praia) |
| 4 | Arcos da Lapa com o bonde de Santa Teresa | Rio de Janeiro (Lapa / Santa Teresa) | Antigo aqueduto de 1750, 42 arcos duplos brancos [F8], usados como viaduto do bonde amarelo desde 1896 [F9]. Ponto da vida noturna. | `hora_azul` / `noite` |
| 5 | Porto Maravilha: Museu do Amanhã e VLT | Rio de Janeiro (Centro / Praça Mauá) | Arquitetura futurista com "asas" de aço e espelhos d'água [F10]; VLT sem fios aéreos [F11]. Contraste "futuro" para o Centro histórico. | `amanhecer` / `hora_azul` |
| 6 | Floresta da Tijuca e rampa de voo livre da Pedra Bonita | Rio de Janeiro (Alto da Boa Vista / São Conrado) | Uma das maiores florestas urbanas replantadas do mundo, cerca de 3.958 ha [F12]; asa-delta da Pedra Bonita até a praia de São Conrado [F13][F14]. Movimento aéreo, Mata Atlântica e mar no mesmo plano. | `manha` |

**Reservas** (trocam com algum ponto acima se o roteiro pedir):
- **Centro histórico** — Theatro Municipal (1909, cúpulas douradas) [F15], Paço Imperial na Praça XV (1743) [F16], Real Gabinete Português de Leitura (neomanuelino, 1887) [F17], Confeitaria Colombo (1894, interior art nouveau) [F18]. Luz: `hora_dourada` nas fachadas, `hora_azul` no Municipal aceso.
- **Escadaria Selarón** — 215 degraus de azulejos em verde, amarelo e azul, obra de Jorge Selarón [F19]. Luz: `manha`. Ver Cuidados (obra de artista).
- **Niterói: MAC de Niemeyer** (1996) [F20] com o Rio do outro lado da baía. Luz: `hora_dourada` (contraluz do Rio ao fundo; posição do sol **a confirmar** em locação). Fica como gancho para "expandir o mapa" em episódio futuro, assim como Paraty [F21] e Petrópolis [F22].
- **Cristo Redentor fica fora do EP01**, nem como silhueta, até haver resposta do Santuário (ver Cuidados). As cenas com o Corcovado no horizonte levam "no statue on Corcovado" no prompt negativo.

### Leitura de cada ponto para câmera (proposta)
| # | Enquadramento | Lente | Movimento | Ideia de plano |
| --- | --- | --- | --- | --- |
| 1 | `plano_geral` | 24mm | `drone_descida` | Começa no sol tocando o mar e desce até as silhuetas aplaudindo na pedra. |
| 2 | `plano_aereo` | 16mm | `drone_avanco` | Avança pela baía até a cabine fictícia cruzar o quadro; o cabo diagonal corta o 9:16. Selo "nova região desbloqueada". |
| 3 | `plano_aereo` | 16mm | `drone_subida` | Zenital sobre as ondas do calçadão, subindo até revelar a curva da praia e a fileira de prédios brancos. |
| 4 | `plano_conjunto` | 24mm | `travelling_lateral` | O bonde fictício amarelo atravessa os arcos iluminados; verticais dos arcos aproveitam a altura do quadro. |
| 5 | `plano_geral` | 16mm | `orbita` | Órbita lenta no museu refletido no espelho d'água, com o VLT passando no primeiro plano. |
| 6 | `ponto_de_vista` | 16mm | `acompanhamento_veiculo` | Ponto de vista da asa-delta saindo da rampa: mata embaixo, mar e Pedra da Gávea à frente. |

## Arquitetura
O Rio se reconhece por **camadas de época lado a lado**, e é isso que o mapa deve mostrar:

- **Colonial luso-brasileira (séc. XVIII):** Paço Imperial (1743), com portal de pedra lioz e vergas curvas [F16]; Arcos da Lapa em pedra e cal caiada de branco [F8]. Cores: branco de cal, cantaria cinza-clara, esquadrias escuras, telha cerâmica (paleta: Terracota `#B8744D`).
- **Eclética da Belle Époque (1904–1910):** a reforma Pereira Passos abriu a Av. Central (hoje Rio Branco) com fachadas escolhidas por concurso [F23]; o Theatro Municipal foi inspirado na Ópera Garnier [F15]. Elementos: cúpulas douradas, mansardas, estátuas no coroamento, mármore e bronze. O neomanuelino do Real Gabinete (calcário de Lisboa, inspirado nos Jerónimos) [F17] e o art nouveau da Confeitaria Colombo (espelhos com molduras de jacarandá, claraboia de vitral) [F18] são ótimos "interiores secretos". Nos prompts e na tela, viram "confeitaria art nouveau fictícia" e "biblioteca neomanuelina fictícia", sem nome e sem copiar o salão real.
- **Art déco:** o Cristo Redentor é descrito como a maior estátua art déco do mundo [F24]. O art déco dos prédios residenciais de Copacabana é tradição conhecida, mas ficou **a confirmar** com fonte. No roteiro, não citar art déco até haver fonte, nem usar o Cristo como exemplo.
- **Modernismo carioca (1930–1960):** Palácio Gustavo Capanema, antigo Ministério da Educação, da equipe de Lúcio Costa com consultoria de Le Corbusier: pilotis altos, brise-soleil, azulejos de Portinari e jardins de Burle Marx [F25]; MAM Rio, de Affonso Eduardo Reidy, com pórticos de concreto e jardins de Burle Marx no Parque do Flamengo [F26]. O Sambódromo é de Niemeyer (1984) [F27].
- **Contemporânea:** Museu do Amanhã, de Santiago Calatrava (2015), inspirado nas bromélias do Jardim Botânico [F10].
- **Assinaturas imediatas do Rio na tela:**
  1. pedra portuguesa preta, branca (e vermelha) em ondas [F7];
  2. prédios brancos e baixos da orla contra o morro verde [F1];
  3. azulejo azul e branco (Capanema) e azulejo colorido (Selarón) [F25][F19];
  4. cúpulas e estátuas ecléticas no Centro [F15];
  5. casario nos morros, sempre em plano distante e sem rótulo (ver Cuidados).

## Paisagem e natureza
- **Relevo:** dois maciços cobertos de Mata Atlântica cortam a cidade: Tijuca (Pico da Tijuca, 1.022 m) [F12] e Pedra Branca (Pico da Pedra Branca, cerca de 1.025 m, o ponto mais alto do município) [F28]. Os morros isolados são blocos de granito e gnaisse: o Pão de Açúcar (granito e quartzo) [F5] e a Pedra da Gávea (842 m, capa de granito sobre gnaisse) [F29]. Na tela: rocha nua cinza-rosada, paredões lisos com faixas escuras de escorrimento, topo coberto de mata.
- **Vegetação:** Mata Atlântica replantada a partir de 1862, por ordem de D. Pedro II, sob o Major Archer (cerca de 100 mil mudas em 13 anos) [F12]. Na Pedra Branca aparecem cedros, jacarandás, jequitibás e ipês [F28]. Palmeiras e amendoeiras na orla dão verticais ao quadro.
- **Água:** Baía de Guanabara, com fortes e a entrada marcada pelo Pão de Açúcar [F1][F5]; Lagoa Rodrigo de Freitas, cerca de 2,4 km² de espelho d'água, com ciclovia de 7,5 km [F30]; praias oceânicas (Copacabana, Ipanema, Arpoador, São Conrado), com ondas de surfe no Arpoador [F31]; cachoeiras na Tijuca, como a Cascatinha Taunay [F12].
- **Fauna com fonte:** na Floresta da Tijuca vivem saguis, quatis, macacos-prego e tucanos (tucano-toco e tucano-de-bico-preto) [F12]. Na Baía de Guanabara, o boto-cinza caiu de mais de 400 indivíduos nos anos 1980 para cerca de 30 [F32]. Uma aparição rápida de um boto pode virar um "momento raro" do mapa, sem afirmar números na tela.
- **Paleta natural:** verde mata `#059D58` (morros), azul céu `#0275CB` (baía e oceano), ouro `#DAB10E` e laranja `#DE7903` (pôr do sol no Arpoador).

## Cultura
Tradições que a série pode usar, com o grau de risco de cada uma:

- **Samba:** as Matrizes do Samba no Rio de Janeiro (partido-alto, samba de terreiro e samba-enredo) são Patrimônio Cultural do Brasil, registradas pelo IPHAN em 2007 [F33]. O Sambódromo (Passarela Prof. Darcy Ribeiro) tem pista de cerca de 560 m e 72.500 lugares [F27]. *Uso:* trilha original no estilo samba ou partido-alto, nunca gravação de terceiros.
- **Choro:** Patrimônio Cultural do Brasil desde 2024 [F34]. Cavaquinho e violão são bons "itens colecionáveis".
- **Bossa nova:** nasceu no fim dos anos 1950 na Zona Sul (Copacabana, Beco das Garrafas) [F35]. *Uso:* clima de trilha calma na hora azul. Nada de citar ou imitar canções conhecidas (direitos autorais).
- **Funk carioca e passinho:** lei estadual de 2009 reconhece o funk como movimento cultural e proíbe a discriminação [F36]; o passinho é patrimônio imaterial do estado (2024) e da cidade (2018) [F37]. *Uso:* se aparecer, o passinho é dançado com habilidade e respeito (por figurantes, num baile de rua ao fundo), nunca como piada de algum personagem.
- **Futebol:** Maracanã, inaugurado em 1950, palco da final da Copa de 2014 e das cerimônias de 2016 [F38]. *Uso:* bola de futebol como item colecionável (já previsto na identidade); estádio só em plano distante e sem escudos de clubes.
- **Praia como "atividade de mapa":** futevôlei (Copacabana, 1965) e frescobol [F39]; a altinha (roda de embaixadinhas) é prática conhecida, mas **a confirmar** com fonte.
- **Mate, limonada e biscoito de polvilho:** a atividade do vendedor ambulante desses produtos nas praias é Patrimônio Cultural Carioca (Decreto 35.179/2012) [F40]. **É a missão ideal para o Dudu.** Embalagens e galões sempre genéricos.
- **Réveillon de Copacabana:** a festa começou com umbandistas nos anos 1950 (roupa branca, oferendas a Iemanjá, pular sete ondas); a queima de fogos veio em 1987 [F41]. *Uso:* possível tema de conteúdo derivado, com respeito à origem religiosa e sem mecânica de jogo (itens, pontos, power-up) ligada a oferendas ou rituais.
- **Dia de Iemanjá (2 de fevereiro):** cortejo de casas de umbanda e candomblé no Arpoador, com afoxé, jongo e samba [F42]. *Uso:* só com tratamento respeitoso (ver Cuidados). Não entra no EP01.
- **Comida e botequim:** feijoada, botequim, roda de samba de rua e blocos de carnaval fazem parte do imaginário, mas ficaram **a confirmar** com fonte. Podem aparecer como ambiente; não fazer afirmações históricas sobre eles na tela.

## Clima e luz
- **Clima:** tropical (Köppen Aw). Médias de 28,3 °C em fevereiro e 22,6 °C em julho; chuvas fortes de dezembro a março e período mais seco de junho a agosto (cerca de 42–45 mm por mês) [F43]. No Alto da Boa Vista, dentro da floresta, chove mais que o dobro do Centro (2.366 mm contra 1.069 mm por ano) [F43]: névoa na mata é realista.
- **Insolação:** janeiro é o mês mais ensolarado (cerca de 212 h), setembro e outubro os menos (cerca de 146–152 h) (INMET 1961–1990, via [F43]).
- **Horários de referência:** em 30/11 o sol nasce por volta de 4h58 e se põe por volta de 18h23 [F44]; o dia cresce até o solstício de dezembro [F45]. O pôr do sol de inverno (cerca de 17h15–17h30) ficou **a confirmar**.
- **Época sugerida para o "mundo" do EP01:** fim da primavera e verão (novembro a fevereiro), quando o sol se põe no mar visto do Arpoador [F3]. É a cara do Rio, e o mundo é fictício, então a chuva da estação não é problema: usamos céu com nuvens volumosas de verão (cúmulos altos), que já é o padrão da identidade.
- **Como a luz do Rio se diferencia:**
  - **Hora dourada sobre o mar:** o sol baixo bate de lado nos paredões de granito, que ficam rosados e alaranjados, enquanto a mata escurece (verde quase preto). Contraste rocha quente / mata fria.
  - **Maresia:** leve névoa salina que suaviza o fundo e separa os planos dos morros em camadas (ótimo para profundidade no 9:16).
  - **Hora azul:** a orla acende em fileira de pontos quentes sobre a água azul profunda; o Pão de Açúcar vira silhueta.
  - **Manhã na mata:** névoa entre as copas, raios volumétricos.
  - **Noite na Lapa:** luz quente de botequim e postes refletida no calçamento, com toque de neon violeta `#6743C7` da identidade.

## Linguagem
Gírias cariocas que podem aparecer em legenda ou fala curta [F46][F47]:

| Gíria | Significado | Exemplo de uso na série |
| --- | --- | --- |
| coé | "qual é?", cumprimento | Rafa: "Coé, Rio! Nova região desbloqueada." |
| maneiro | legal, bonito | Luana: "Que mirante maneiro!" |
| partiu | vamos | Rafa: "Partiu Arpoador!" |
| caraca | expressão de surpresa | Dudu, vendo o bondinho: "Caraca!" |
| irado | muito bom | "Esse pôr do sol tá irado." |
| sinistro | incrível (ou perigoso, conforme o tom) | Usar só no sentido de "incrível". |
| caô | mentira, conversa fiada | Dudu: "Biscoito acabou? Caô!" |
| mermão | "meu irmão" | Uso pontual, no máximo uma vez. |
| valeu | obrigado / tchau | Despedida no fechamento. |
| parada | coisa, situação | "Essa parada de aplaudir o sol é muito boa." |

**Regras de linguagem:**
- No máximo **uma gíria por fala** e no máximo quatro no episódio inteiro.
- Não exagerar o "s" chiado nem forçar sotaque em dublagem ou voz sintética. Fala natural, como de quem mora ali.
- Evitar a figura do "malandro" e gírias ligadas a crime ou violência.
- Legendas seguem a identidade: no máximo 2 linhas de 32 caracteres.

## Veículos
Todos representados como **modelos fictícios**, sem logotipo, pintura de patrocinador ou formato que identifique um modelo real (regra de `docs/08_direitos_e_conformidade.md`).

- **Teleférico do Pão de Açúcar** → "cabine de vidro fictícia" pendurada em cabo, com desenho próprio. O bondinho real existe desde 1912 [F6], e a concessionária trata cabos, cabines e marca como sua imagem comercial [F48]: não reproduzir a cabine real nem a sua pintura.
- **Bonde de Santa Teresa** → bonde aberto amarelo-alaranjado sobre os Arcos. O amarelo substituiu o verde original porque o bonde se confundia com a mata [F9]. Desenho genérico de bonde aberto de madeira.
- **Trem do Corcovado** → "trem de montanha" elétrico subindo pela mata (o real é de 1884) [F49]. Fora do EP01, já que leva ao Cristo.
- **VLT** → "bonde moderno" longo, **sem fios aéreos** (característica real do VLT Carioca) [F11], sem nome de fabricante.
- **Barcas Rio–Niterói** → barca de passageiros branca na baía. Desde 2025 a operação é do Governo do Estado [F50]; não usar nome nem pintura de operadora.
- **Asa-delta e parapente** → saindo da Pedra Bonita para São Conrado [F13][F14]. Velas em cores da paleta (amarelo sol `#FED147`, coral `#DA4B35`), sem marcas.
- **Bicicletas compartilhadas** → bicicletas genéricas, sem a cor nem a logo do patrocinador real do sistema [F51].
- **Carrinho de ambulante de praia** → carrinho com galões de mate e limonada genéricos [F40]; vira o "ponto de missão" do Dudu.
- **Veículo do Rafa:** um conversível fictício de linhas retrô em verde mata ou um buggy de praia fictício para a orla, mantendo cor e modelo durante toda a sequência (continuidade da bíblia, seção 6). Escolha final no roteiro. Geradores tendem a copiar clássicos reais: a ficha de cena terá prompt negativo contra modelos reais, grades e emblemas identificáveis, e o QC visual confere a silhueta.
- Ônibus, vans e trens urbanos: ficam como figuração genérica (fontes **a confirmar**; não são necessários para o EP01).

## Cuidados
**1. Monumentos e obras com restrição de imagem**
- **Cristo Redentor (risco alto).** O Santuário Cristo Redentor mantém um canal formal de "Uso de Imagem" para audiovisual e conteúdo de marca. Obras feitas com **modelagem 3D, animação ou IA** devem ser informadas e submetidas, e é preciso esperar autorização formal antes de produzir ou divulgar [F52]; produtos passam por licenciamento [F53]. A Arquidiocese já vetou o Cristo num filme [F54], embora haja decisão do TJRJ permitindo uso ilustrativo [F55]. **Recomendação:** a regra do Santuário não isenta silhuetas em obra 3D ou IA, então no EP01 o Cristo **fica totalmente fora** (prompt negativo "no statue on Corcovado" nas cenas com o morro no horizonte). Se a direção quiser o Cristo, mesmo em silhueta, a consulta ao Santuário vai antes do storyboard e a escolha é registrada em `docs/decisoes/`.
- **Bondinho do Pão de Açúcar (risco médio).** A concessionária considera morros, cabos, cabines, marca e logo como sua imagem comercial e pede contato para filmagem e uso de marca [F48]; há debate jurídico sobre essa tese [F56]. **Recomendação:** o morro aparece livremente na paisagem, mas a cabine é fictícia e sem logo; não usar o nome comercial do parque.
- **Escadaria Selarón (risco médio).** Obra de artista (Jorge Selarón, morto em 2013) [F19]. A Lei 9.610/98, art. 48, permite representar obras em logradouro público [F57], mas não reproduzir painéis ou azulejos específicos em close. Mostrar a escada como ambiente, com azulejos genéricos.
- **Mural "Etnias" de Eduardo Kobra (risco alto).** Artista vivo, rostos protegidos [F58]. Não reproduzir; no Porto Maravilha, usar paredes com grafite genérico criado pelo estúdio.
- **Calçadão de Copacabana.** Tombado pelo INEPAC, com desenho reorganizado por Burle Marx [F7]. Representação em paisagem amparada pelo art. 48 [F57]; direitos do Instituto Burle Marx **a confirmar** antes de usar o padrão como elemento gráfico de marca (ex.: estampa, logo, miniatura).
- **Maracanã, MAC Niterói, Museu do Amanhã, Theatro Municipal.** Arquitetura em logradouro público (art. 48) [F57]; políticas de imagem próprias **a confirmar** antes de monetizar episódios em que sejam o foco.

**2. Estereótipos a evitar** (recomendação editorial do estúdio)
- Tiroteio, perseguição policial ou violência como "atividade" do mapa. A marca não é paródia de jogo violento.
- Favela só como cenário de crime ou "turismo de pobreza". Se o casario aparecer, é parte da paisagem, sem rótulo e sem drama.
- Malandro caricato, sotaque exagerado, "jeitinho" como piada.
- Sexualização de corpos na praia: nada de enquadramento fragmentado de corpo; figurantes de praia vestidos e em planos abertos.
- Carnaval e samba como único traço cultural do estado.
- Exotização da natureza (macacos "fofos" pedindo comida, por exemplo; alimentar fauna silvestre é contraindicado).

**3. Temas sensíveis**
- **Religiões de matriz africana** (Iemanjá, umbanda, candomblé): tratar com respeito, nunca como "magia de jogo", "power-up" ou piada, e sem personagens fixos imitando rituais [F41][F42].
- **Desastres e tragédias** (enchentes, deslizamentos, o acidente do bonde em 2011 [F9]): não usar como entretenimento.
- **Pessoas reais:** nenhum figurante pode lembrar artistas, atletas ou personalidades cariocas (bossa nova, futebol); nada de estátuas de pessoas reais em destaque.

**4. Marcas que podem aparecer sem querer**
- Logos em barracas, guarda-sóis e quiosques de praia (bebidas, cervejarias, bancos).
- Patrocínio das bicicletas compartilhadas [F51] e propaganda em ônibus.
- Fachadas de hotéis da orla de Copacabana com nome visível.
- Embalagens de biscoito de polvilho e de mate.
- Escudos de clubes de futebol em camisas e bandeiras.
- Nome e pintura de operadoras (bondinho, barcas, VLT, metrô).
→ Tudo genérico. O prompt negativo da biblioteca já bloqueia `brand names` e `logo`; o QC bloqueia os termos da lista oficial.

## Ideia de missão
**"Missão: Pôr do Sol no Arpoador"** (proposta; detalhes vão para o roteiro)

- **Situação:** é o fim da tarde e o grupo tem até o pôr do sol para chegar ao Arpoador, onde a cidade inteira aplaude o sol que se põe no mar [F2][F3]. Dudu se recusa a ver o pôr do sol "sem o combo oficial": mate gelado e biscoito de polvilho do ambulante da praia, que é patrimônio cultural carioca [F40].
- **Papéis (personagens aprovados na decisão D10):**
  - **Rafa** (piloto e guia) dirige pela orla e conhece o atalho; é ele quem diz "Partiu Arpoador!".
  - **Luana** (exploradora) descobre do alto (mirante ou asa-delta) onde está o último carrinho de mate da praia.
  - **Dudu** (alívio cômico, sempre com fome) compra o combo no carrinho do ambulante e chega no último segundo, com o copo de mate na mão, a tempo do aplauso. O humor dele fica na fome e no "combo oficial".
- **Objetivo de jogo na tela:** cartela "MISSÃO: chegar ao Arpoador antes do sol se pôr" + item colecionável "Mate gelado + biscoito" desbloqueado.
- **Clímax e fechamento:** os três na pedra, em silhueta, aplaudindo junto com figurantes genéricos; plano aberto de despedida com Dois Irmãos e Pedra da Gávea; assinatura "Brasil... em outro nível!" e chamada para o próximo estado.
- **Itens regionais de figurino** (a registrar nas fichas de cena): Dudu ganha um copo de mate; Luana, uma canga de praia amarrada na mochila; Rafa, um chapéu de palha de praia. O figurino base não muda.
- **Por que funciona:** usa um costume real, positivo e verificável; dá humor ao Dudu sem caricatura; termina no plano mais bonito do estado; não depende do Cristo nem de marcas.

## Oportunidades criativas
1. **Mapa vertical:** a cidade "empilhada" entre morro e mar casa com o 9:16. Revelações em `drone_subida` partindo do nível do mar até o topo dos morros são a assinatura visual do episódio.
2. **Aplauso como recompensa de jogo:** o aplauso coletivo do pôr do sol vira o "som de missão cumprida", um momento de comunidade que nenhum outro estado tem.
3. **Contraste de épocas em poucos segundos:** colonial (Arcos), Belle Époque (Municipal), modernismo (Capanema) e futuro (Museu do Amanhã) em sequência rápida, como "distritos" do mapa.
4. **Texturas gráficas próprias:** azulejos e brise-soleil genéricos desenhados pelo estúdio servem de transição entre blocos. As ondas do calçadão aparecem só dentro da paisagem, nunca como elemento gráfico, até confirmar os direitos do desenho de Burle Marx.
5. **Itens colecionáveis cariocas:** mate gelado, biscoito de polvilho, prancha de frescobol, cavaquinho do choro, bola de futevôlei.
6. **Vida selvagem urbana:** sagui na mata e boto-cinza na baía como "aparições raras" com sinal de mapa.
7. **Gancho de série:** a barca cruzando para Niterói no último plano sugere "o mapa continua": bom para episódios derivados (Niterói, Paraty, Petrópolis, Ilha Grande).
8. **Linguagem de jogo própria:** selo "nova região desbloqueada: Rio de Janeiro", rótulos de região ("ARPOADOR", "URCA", "LAPA") em Oswald SemiBold, minimapa com o contorno do estado.

## Desafios de representação
1. **Cristo Redentor:** é o símbolo mais esperado e o de maior risco de uso de imagem. Decisão sugerida: fora do EP01, inclusive em silhueta. Se a direção quiser o Cristo, abrir consulta ao Santuário antes do storyboard (prazo de primeira resposta informado: até cinco dias úteis [F52]). O episódio funciona sem ele: o Pão de Açúcar e o Arpoador carregam a identidade.
2. **Excesso de cartão-postal:** o Rio corre o risco de virar vídeo de turismo. A missão com os personagens e a linguagem de jogo devem conduzir; locações entram como fases, não como lista.
3. **Favela e desigualdade:** ignorar o casario dos morros apaga parte real da paisagem; mostrá-lo com drama ou violência reforça estigma. Caminho: casario como textura de paisagem em planos abertos, sem rótulo, e cultura de periferia (passinho) mostrada como patrimônio [F37].
4. **Geração por IA confundindo marcos:** geradores tendem a misturar Pão de Açúcar com Corcovado, ou inventar uma estátua no topo do Pão de Açúcar. As fichas de cena precisam descrever a geografia com clareza (por exemplo: "two rounded granite peaks, cable car line between them, no statue on top").
5. **Marcas em praia e orla:** geradores costumam inserir logos em guarda-sóis e quiosques. Reforçar o prompt negativo nas cenas de praia.
6. **Cores e calçadão:** o padrão de ondas precisa estar **paralelo** ao mar em Copacabana [F7]; IA costuma errar a direção ou o padrão.
7. **Luz do Arpoador:** o sol se põe no mar apenas de novembro a fevereiro [F3]; em cenas de "inverno" ele cai atrás dos morros. Manter coerência com a época escolhida (verão).
8. **Sotaque e gírias:** risco de caricatura na voz; seguir as regras da seção Linguagem.

## Referências visuais recomendadas
Nenhuma imagem foi baixada. Os links abaixo servem para pesquisa e para a direção de arte; antes de baixar qualquer uma, registrar em `referencias/fontes.md`. **Nenhuma deve entrar como entrada de gerador** sem confirmar os termos da ferramenta e a licença na página, e fotos de obras de artista (Selarón, Kobra, Cristo) não viram entrada de gerador mesmo com a foto licenciada.

| # | Referência | O que mostra | Licença declarada |
| --- | --- | --- | --- |
| R1 | [Pão de Açúcar visto do Morro da Urca — Diego Costa](https://unsplash.com/photos/sugarloaf-mountain-overlooking-guanabara-bay-rio-de-janeiro-P40XjykprjM) | Silhueta do Pão de Açúcar sobre a baía | Licença Unsplash [F59] |
| R2 | [Vista aérea a partir do Corcovado — UC Berkeley Geography](https://unsplash.com/photos/aerial-view-of-rio-de-janeiro-with-sugarloaf-mountain-4Ju1JNREksM) | Geografia da cidade entre morro e mar | Licença Unsplash [F59] |
| R3 | [Arpoador ao entardecer — Shot by Cerqueira](https://unsplash.com/photos/seashore-near-city-under-cloudy-skies-y5X7z8UKA9Y) | Luz de hora dourada no Arpoador | Licença Unsplash [F59] |
| R4 | [Arpoador e Ipanema, vista aérea — Rodrigo Castro](https://unsplash.com/photos/an-aerial-view-of-a-beach-with-a-city-in-the-background-eUqY2hkcaYA) | Composição aérea da orla para o 9:16 | Licença Unsplash [F59] |
| R5 | [Escadaria Selarón, detalhe — Thales Botelho de Sousa](https://unsplash.com/photos/red-blue-and-yellow-concrete-wall-9e0dAX1bUsA) | Cores e textura (contém obra de artista: só pesquisa) | Licença Unsplash [F59] |
| R6 | [Escadaria Selarón com pessoas — Elizeu Dias](https://unsplash.com/photos/eHSQQOe_tYM) | Escala humana (pessoas identificáveis: só pesquisa) | Licença Unsplash [F59] |
| R7 | [MAC Niterói — Gláuber Sampaio](https://unsplash.com/photos/white-and-blue-concrete-building-269nUltaPCY) | Forma do museu e baía | Licença Unsplash [F59] |
| R8 | [Vista da Praça XV, c. 1870 — Marc Ferrez / IMS](https://acervos.ims.com.br/index.php/Detail/objects/414078?lang=en_US) | Centro colonial no séc. XIX | Domínio público, "liberado para uso de natureza cultural"; uso comercial a confirmar com o IMS |
| R9 | [Paço Imperial e Morro do Castelo, c. 1870 — Marc Ferrez / IMS](https://acervos.ims.com.br/index.php/Detail/objects/750215?lang=en_US) | Paço Imperial e morro hoje demolido | Idem R8 |
| R10 | [Docas da Alfândega e Candelária, c. 1895 — Marc Ferrez / IMS](https://acervos.ims.com.br/index.php/Detail/objects/196814?lang=en_US) | Porto antigo (contraste com o Porto Maravilha) | Idem R8 |
| R11 | [Calçadão de Copacabana — Wikimedia Commons](https://commons.wikimedia.org/wiki/File:CalcadaoCopacabana.jpg) | Padrão de ondas | **A confirmar** (página não abriu na pesquisa) |
| R12 | [Rio de Janeiro à noite — Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Rio_de_Janeiro_night.jpg) | Orla na hora azul / noite | **A confirmar** (página não abriu na pesquisa) |

Moodboard interno: `biblioteca/moodboard/painel_mestre_referencias.png` (uso interno, nunca publicar; decisão D3); nunca entra em `imagens_referencia` de personagem nem como entrada de gerador.

Ao baixar qualquer imagem do Unsplash, guardar em `referencias/fontes.md` o link da foto específica e a data em que a licença foi conferida.

## Fontes
<!-- Toda informação e referência visual com origem. Licença das imagens em referencias/fontes.md. -->
Links consultados em 2026-11-30. Wikipédia é usada como fonte secundária; fatos que forem para a tela como texto devem ser conferidos na fonte primária citada nela.

- [F1] UNESCO — Rio de Janeiro: Carioca Landscapes between the Mountain and the Sea: https://whc.unesco.org/en/list/1100/
- [F2] Agência Brasil — Praia do Arpoador é um dos pontos mais disputados do verão carioca (2015): https://agenciabrasil.ebc.com.br/geral/noticia/2015-12/praia-do-arpoador-e-um-dos-pontos-mais-disputados-do-verao-carioca
- [F3] Rove.me — Pôr do sol no Rio de Janeiro: https://rove.me/pt/to/rio-de-janeiro/watching-the-sunset
- [F4] Wikipédia — Morro Dois Irmãos: https://pt.wikipedia.org/wiki/Morro_Dois_Irmãos_(Rio_de_Janeiro)
- [F5] Wikipedia — Sugarloaf Mountain: https://en.wikipedia.org/wiki/Sugarloaf_Mountain
- [F6] Wikipedia — Sugarloaf Cable Car: https://en.wikipedia.org/wiki/Sugarloaf_Cable_Car
- [F7] Wikipédia — Calçadão de Copacabana: https://pt.wikipedia.org/wiki/Calçadão_de_Copacabana
- [F8] Wikipédia — Arcos da Lapa: https://pt.wikipedia.org/wiki/Arcos_da_Lapa
- [F9] Wikipédia — Bonde de Santa Teresa: https://pt.wikipedia.org/wiki/Bonde_de_Santa_Teresa
- [F10] Wikipédia — Museu do Amanhã: https://pt.wikipedia.org/wiki/Museu_do_Amanhã
- [F11] Wikipédia — VLT Carioca: https://pt.wikipedia.org/wiki/VLT_Carioca
- [F12] Wikipédia — Floresta da Tijuca: https://pt.wikipedia.org/wiki/Floresta_da_Tijuca
- [F13] Wikipédia — Pedra Bonita (Rio de Janeiro): https://pt.wikipedia.org/wiki/Pedra_Bonita_(Rio_de_Janeiro)
- [F14] Mala de Aventuras — Como é voar de parapente no Rio de Janeiro: https://www.maladeaventuras.com/como-e-voar-de-parapente-no-rio-de-janeiro/
- [F15] Wikipédia — Theatro Municipal do Rio de Janeiro: https://pt.wikipedia.org/wiki/Theatro_Municipal_do_Rio_de_Janeiro
- [F16] Wikipédia — Paço Imperial: https://pt.wikipedia.org/wiki/Paço_Imperial
- [F17] Wikipedia — Royal Portuguese Cabinet of Reading: https://en.wikipedia.org/wiki/Royal_Portuguese_Cabinet_of_Reading
- [F18] Wikipedia — Confeitaria Colombo: https://en.wikipedia.org/wiki/Confeitaria_Colombo
- [F19] Wikipédia — Escadaria Selarón: https://pt.wikipedia.org/wiki/Escadaria_Selarón
- [F20] Wikipédia — Museu de Arte Contemporânea de Niterói: https://pt.wikipedia.org/wiki/Museu_de_Arte_Contemporânea_de_Niterói
- [F21] UNESCO — Paraty and Ilha Grande – Culture and Biodiversity: https://whc.unesco.org/en/list/1308/
- [F22] Wikipédia — Museu Imperial: https://pt.wikipedia.org/wiki/Museu_Imperial
- [F23] Wikipédia — Avenida Rio Branco (Rio de Janeiro): https://pt.wikipedia.org/wiki/Avenida_Rio_Branco_(Rio_de_Janeiro)
- [F24] Wikipédia — Cristo Redentor: https://pt.wikipedia.org/wiki/Cristo_Redentor
- [F25] Wikipedia — Gustavo Capanema Palace: https://en.wikipedia.org/wiki/Gustavo_Capanema_Palace
- [F26] Wikipedia — Museum of Modern Art, Rio de Janeiro: https://en.wikipedia.org/wiki/Museum_of_Modern_Art,_Rio_de_Janeiro
- [F27] Wikipédia — Sambódromo da Marquês de Sapucaí: https://pt.wikipedia.org/wiki/Sambódromo_da_Marquês_de_Sapucaí
- [F28] Wikipédia — Parque Estadual da Pedra Branca: https://pt.wikipedia.org/wiki/Parque_Estadual_da_Pedra_Branca
- [F29] Wikipédia — Pedra da Gávea: https://pt.wikipedia.org/wiki/Pedra_da_Gávea
- [F30] Wikipédia — Lagoa Rodrigo de Freitas: https://pt.wikipedia.org/wiki/Lagoa_Rodrigo_de_Freitas
- [F31] Wikipédia — Arpoador: https://pt.wikipedia.org/wiki/Arpoador
- [F32] Agência Brasil / Radioagência Nacional — População de botos-cinza no Rio de Janeiro está ameaçada (2022): https://agenciabrasil.ebc.com.br/radioagencia-nacional/meio-ambiente/audio/2022-05/populacao-de-botos-cinza-no-rio-de-janeiro-esta-ameacada
- [F33] Brasil 61 — Matrizes do Samba no Rio de Janeiro: https://brasil61.com/n/matrizes-do-samba-no-rio-de-janeiro-reunem-memoria-ancestralidade-e-criacao-coletiva-cult260394
- [F34] Agência Gov — Choro é reconhecido como patrimônio cultural brasileiro (2024): https://agenciagov.ebc.com.br/noticias/202402/choro-e-reconhecido-como-patrimonio-cultural-brasileiro
- [F35] Wikipédia — Bossa nova: https://pt.wikipedia.org/wiki/Bossa_nova
- [F36] Vermelho — Lei define funk como movimento cultural no Rio (2009): https://vermelho.org.br/2009/09/23/lei-define-funk-como-movimento-cultural-no-rio/
- [F37] Agência Brasil — Passinho é reconhecido como patrimônio cultural imaterial do Rio (2024): https://agenciabrasil.ebc.com.br/geral/noticia/2024-03/passinho-e-reconhecido-como-patrimonio-cultural-imaterial-do-rio
- [F38] Wikipedia — Maracanã Stadium: https://en.wikipedia.org/wiki/Maracanã_Stadium
- [F39] Diário do Rio — Futevôlei e frescobol, as histórias dos dois esportes inventados no Rio: https://diariodorio.com/futevolei-e-frescobol-as-historias-dos-dois-esportes-inventados-no-rio-de-janeiro/
- [F40] Migalhas — Atividade de vendedor ambulante é agora patrimônio cultural carioca (Decreto 35.179/2012): https://www.migalhas.com.br/quentes/151097/atividade-de-vendedor-ambulante-e-agora-patrimonio-cultural-carioca
- [F41] Brasil de Fato — Réveillon no Rio: a história da festa que começou com a umbanda (2023): https://www.brasildefato.com.br/2023/12/29/reveillon-no-rio-saiba-a-historia-da-festa-que-comecou-com-a-umbanda/
- [F42] Agência Brasil — Homenagem a Iemanjá reúne milhares de pessoas no Arpoador (2024): https://agenciabrasil.ebc.com.br/geral/noticia/2024-02/homenagem-iemanja-reune-milhares-de-pessoas-no-arpoador
- [F43] Wikipedia — Rio de Janeiro (clima, normais INMET): https://en.wikipedia.org/wiki/Rio_de_Janeiro
- [F44] Dados Mundiais — Nascer e pôr do sol no Brasil: https://www.dadosmundiais.com/america/brasil/por-do-sol.php
- [F45] timeanddate — Sun & Moon, Rio de Janeiro: https://timeanddate.com/astronomy/brazil/rio-de-janeiro
- [F46] BlaBlaCar Blog — Gírias cariocas: https://blog.blablacar.com.br/dicas/girias-cariocas
- [F47] Diário do Rio — 19 gírias carioquíssimas: https://diariodorio.com/19-girias-carioquissimas/
- [F48] Parque Bondinho Pão de Açúcar — Para sua empresa (filmagem e uso de imagem): https://bondinho.com.br/en/para-sua-empresa
- [F49] Trem do Corcovado — História: https://www.tremdocorcovado.rio/en/about/historia
- [F50] Super Rádio Tupi — Operação das barcas pelo Governo do Estado (2025): https://www.tupi.fm/?p=2296146
- [F51] Wikipedia — Bike Rio: https://en.wikipedia.org/wiki/Bike_Rio
- [F52] Santuário Cristo Redentor — Uso de Imagem: https://www.santuariocristoredentor.com.br/uso-de-imagem
- [F53] Santuário Cristo Redentor — Produtos licenciados: https://www.santuariocristoredentor.com.br/produtos-licenciados
- [F54] AdoroCinema — Arquidiocese veta Cristo Redentor em filme: https://www.adorocinema.com/noticias/filmes/noticia-108177/
- [F55] Migalhas — Operadora de planos de saúde pode usar imagem do Cristo Redentor em propagandas (TJRJ): https://www.migalhas.com.br/quentes/278582/operadora-de-planos-de-saude-pode-usar-imagem-do-cristo-redentor-em-propagandas
- [F56] Conjur — Afinal, quem tem direito sobre a imagem do Pão de Açúcar? (2023): https://www.conjur.com.br/2023-dez-23/afinal-quem-tem-direito-sobre-a-imagem-do-pao-de-acucar//?print=1
- [F57] Migalhas — Obras de arte plástica protegidas em logradouros públicos (Lei 9.610/98, art. 48): https://www.migalhas.com.br/depeso/137095/obras-de-arte-plastica-protegidas-em-logradouros-publicos
- [F58] Wikipédia — Mural Etnias: https://pt.wikipedia.org/wiki/Mural_Etnias
- [F59] Unsplash — Licença: https://unsplash.com/license
- [F60] Pexels — Licença (alternativa): https://www.pexels.com/license/

**Nomes nas fichas e na tela:** nomes de serviços e estabelecimentos (bondinho, trem do Corcovado, VLT Carioca, barcas, Confeitaria Colombo) ficam só no briefing como pesquisa; nas fichas de cena e na tela usar termos genéricos.

**Pendências "a confirmar"** (não afirmar na tela até verificar): art déco residencial de Copacabana; data de tombamento da Escadaria Selarón (2005 ou 2015); cor da rampa do MAC; orientação do Museu do Amanhã para a baía; pôr do sol de inverno; altinha; feijoada, botequim e blocos com fonte; direitos do Instituto Burle Marx sobre o desenho do calçadão; licenças das imagens do Wikimedia Commons (R11 e R12: não baixar até verificar); políticas de imagem do Maracanã, MAC, Museu do Amanhã e Theatro Municipal.
