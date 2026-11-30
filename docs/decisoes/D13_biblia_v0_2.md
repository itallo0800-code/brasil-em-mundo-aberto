# D13 — Proposta de bíblia cinematográfica v0.2

- **Data:** 2026-11-30
- **Status:** aprovada por Jasiele Ferreira em 2026-11-30 (inclui o texto de D11, o adendo M11 e o sotaque das vozes)
- **Versão vigente:** `docs/02_biblia_cinematografica.md` v0.1 — **não foi alterada**.
- **Se aprovada:** a v0.1 é copiada para `docs/_arquivo/02_biblia_cinematografica_v0.1.md`, o arquivo principal passa a v0.2 com as mudanças abaixo, e os episódios novos registram `versao_biblia_cinematografica: "0.2"`.

## Por que mudar
As decisões D11 e D12 (EP01) e as revisões de conformidade e continuidade criaram regras que valem para a série inteira, não só para o Rio: tempos de bloco para episódios curtos, uso de lente em horizontes, linguagem de jogo na tela, segurança, monumentos com restrição e direção de áudio.

## Resumo das mudanças
| # | Seção | Hoje (v0.1) | Proposta (v0.2) | Origem |
| --- | --- | --- | --- | --- |
| M1 | 2. Estrutura | Tempos absolutos (gancho 0–3, chegada 3–12, exploração 12–50, missão 50–75, fechamento 75–90 s) | Gancho fixo de 3 s e demais blocos em faixas proporcionais; tempo distribuído pela importância narrativa; número de cenas não é rígido | D11, D12 item 6 |
| M2 | 3. Lentes | 85mm só para retratos e detalhes | Exceção: 85mm em plano aberto para comprimir horizonte e silhuetas, justificada na ficha | Revisão de continuidade do EP01 |
| M3 | 3. Câmera | — | Pelo menos um plano por episódio que mostre a dimensão vertical da paisagem | D12 item 3 |
| M4 | 5. Montagem | Teleporte no máximo 2 vezes | Mantido; esclarece que fusão com passagem de tempo e montagem paralela não contam como teleporte, e que saltos de luz exigem elipse explícita | Revisão de continuidade do EP01 |
| M5 | 6. Continuidade | Veículo mantém cor e modelo na cena | Veículo recorrente tem ficha fixa na biblioteca; um item regional por personagem por episódio | D12 item 4; revisão de continuidade |
| M6 | 6. Continuidade (nova subseção) | — | Segurança e responsabilidade: direção responsável, atividades de risco, ninguém correndo em pedra | Revisão de conformidade do EP01 |
| M7 | 6. Continuidade (nova subseção) | — | Monumentos com uso de imagem controlado ficam fora, inclusive em silhueta, até autorização escrita | D12 item 2 |
| M8 | 7. Prompt | — | Negativos de lugar por episódio (ex.: estátuas em morros) e itens de praia sempre lisos | Revisão de conformidade do EP01 |
| M9 | 8. Áudio | Trilha regional licenciada; narração opcional | Trilha instrumental original como padrão; diálogo mínimo; testes de voz antes de escolher vozes | D12 item 5 |
| M10 | 9. Linguagem de jogo na tela (nova) | — | Regras para cronômetro, selos, minimapa e sons, sem imitar telas de franquias | Revisão de conformidade do EP01 |

## Texto proposto

### M1 — Seção 2, nova redação da tabela
| Bloco | Faixa | Função |
| --- | --- | --- |
| Gancho | 0–3 s (fixo) | Imagem mais impactante do estado, que pode ser um flash-forward do clímax |
| Chegada | cerca de 12% da duração | Plano aéreo de revelação, selo "nova região desbloqueada", objetivo da missão |
| Exploração | cerca de 50% | Locações atravessadas pela história, ritmo crescente |
| Missão | cerca de 20 a 25% | Clímax com os personagens fixos |
| Fechamento | cerca de 10% (mínimo 7 s) | Plano de despedida, assinatura, chamada para o próximo episódio |

> O tempo de cada cena segue a importância narrativa. A quantidade de cenas é consequência, não meta. Exemplo para 75 s: 3 + 10 + 38 + 16 + 8.

### M2 — Seção 3, nota nas lentes
> Exceção: `85mm` pode ser usada em plano aberto para comprimir horizonte e silhuetas (por exemplo, pessoas em silhueta contra o sol baixo sobre o mar). Na vertical ela cobre só cerca de 14° na horizontal: conferir se os elementos de fundo desejados cabem no quadro. A ficha registra o motivo. Planos que rimam entre si usam a mesma lente.

### M3 — Seção 3, nova regra
> Cada episódio tem pelo menos um plano aéreo que mostre a dimensão vertical da paisagem (encosta, paredão, prédio alto), com `drone_subida` ou `drone_descida`.

### M4 — Seção 5, acréscimo
> Fusão com passagem de tempo e montagem paralela não contam como teleporte. Salto de horário de luz (por exemplo, de `hora_dourada` para `hora_azul`) só com elipse explícita: fusão, texto "minutos depois" ou corte de bloco.

### M5 — Seção 6, acréscimos
> - Veículos recorrentes têm ficha em `biblioteca/veiculos/` com descrição fixa em português e inglês e prompt negativo. A descrição é copiada literalmente em todo prompt.
> - Cada personagem recebe no máximo um item regional por episódio, registrado na ficha de cena.

### M6 — Seção 6, nova subseção "Segurança e responsabilidade"
> - Veículos sempre no fluxo do trânsito, sem ultrapassagem perigosa, com cinto visível e motorista com as mãos no volante. A urgência vem da montagem, da trilha e do cronômetro, nunca da velocidade.
> - Personagens não praticam atividades de risco (voo livre, escalada, mergulho) sem equipamento visível e sem instrutor; antes de usar uma atividade, conferir notícias recentes de acidentes no local.
> - Ninguém corre em pedras, costões ou escadarias cheias de gente.

### M7 — Seção 6, nova subseção "Monumentos com uso controlado"
> Monumentos cujo uso comercial da imagem depende de autorização (lista no briefing de cada estado) ficam fora do episódio, inclusive em silhueta ou fundo, até haver autorização escrita. A ficha de cena inclui o negativo correspondente.

### M8 — Seção 7, acréscimo ao vocabulário de prompt
> - Cada episódio pode ter negativos de lugar, guardados na ficha (por exemplo, "no statue on Corcovado").
> - Carrinhos, copos, embalagens, guarda-sóis e uniformes são sempre lisos e sem texto. Nenhum nome de marca entra no prompt, nem como negativo.
> - Expressões e proporções naturais para todos os personagens ("natural, realistic expression and proportions").

### M9 — Seção 8, nova redação
> - **Trilha:** instrumental original, com identidade brasileira contemporânea e atmosfera cinematográfica, com ritmo regional do estado. Biblioteca com licença comercial só como alternativa aprovada.
> - **Diálogo:** mínimo. Falas curtas (até 2 linhas de legenda), no máximo uma gíria por fala, sem narração contínua.
> - **Vozes:** escolhidas depois de testes avaliados pela direção. Nenhuma voz imita ou clona pessoa real sem autorização escrita.
> - **Efeitos:** criados ou licenciados, nunca extraídos de jogos, e sem lembrar efeitos conhecidos de jogos.

### M10 — Nova seção 9 "Linguagem de jogo na tela"
> - Cronômetro, selos, rótulos e minimapa são feitos na edição, com as fontes aprovadas e na faixa padrão de rótulo da identidade.
> - Nada de texto gigante no centro da tela nem fanfarra de "missão concluída" no estilo de franquias.
> - O minimapa aparece em telas dentro da cena (celular, painel), não como radar fixo no canto.
> - Textos usam a linguagem própria da série (ex.: "COMBO GARANTIDO", "AVISTADO: SAGUI", "NOVA REGIÃO DESBLOQUEADA").

## O que não muda
Vocabulário oficial de enquadramento, movimento e luz; regras de ritmo (1,5 a 3 s na exploração, até 5 s em revelações); formato 9:16; ordem dos blocos; regras de personagens.

## Adendo (2026-11-30): documento completo para revisão
- O texto integral proposto da bíblia v0.2 está em `docs/02_biblia_cinematografica_v0.2_proposta.md`, com as mudanças marcadas como [NOVO] e [ALTERADO] e o texto da v0.1 citado ao lado. A v0.1 não foi alterada.
- **M11 (novo):** seção 10, composição no quadro 9:16 (zonas seguras de interface, posição dos rostos e dos rótulos).
- Sotaque das vozes (decisão da direção em 2026-11-30): base em português brasileiro neutro, com nuances cariocas naturais no EP01, sem caricatura; vozes distintas entre si. Entra na seção 8 se a v0.2 for aprovada.
- Status: continua **proposta**, aguardando aprovação da direção.
