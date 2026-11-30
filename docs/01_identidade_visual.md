# Identidade visual — v0.1

> **Status:** aprovada na decisão D4 (2026-11-30) como versão inicial. Qualquer mudança passa por proposta em `docs/decisoes/` e aprovação da direção do projeto.

## 1. Essência da marca

- **Nome:** Brasil em Mundo Aberto
- **Assinatura:** "Brasil... em outro nível!"
- **Ideia central:** cada estado brasileiro vira um mapa de jogo de mundo aberto que dá vontade de explorar. Orgulho regional, humor leve e espetáculo visual.
- **Tom de voz:** entusiasmado, próximo, brasileiro. Fala como um amigo que conhece o lugar, nunca como guia turístico formal. Pode brincar com a linguagem de jogo ("missão", "mapa desbloqueado", "nova região"), sem citar jogos ou franquias existentes.
- **O que a marca não é:** paródia de franquia de jogo, conteúdo de violência gratuita, caricatura de sotaque ou estereótipo regional.

## 2. Paleta v0.1

Extraída do painel de referência enviado pela direção (`biblioteca/moodboard/`).

### Brasil (base da marca)
| Nome | Hex | Uso |
| --- | --- | --- |
| Verde mata | `#059D58` | Cor principal, faixas de título |
| Ouro | `#DAB10E` | Destaques, contornos de título |
| Amarelo sol | `#FED147` | Texto de destaque sobre fundo escuro |
| Âmbar | `#DEA33A` | Gradientes do título |
| Azul céu | `#0275CB` | Céu, água, elementos de interface |

### Pôr do sol (quentes)
| Nome | Hex | Uso |
| --- | --- | --- |
| Laranja | `#DE7903` | Hora dourada, chamadas para ação |
| Terracota | `#B8744D` | Arquitetura colonial, telhados |
| Coral | `#DA4B35` | Alertas de "missão", selos |
| Vermelho | `#C13D3C` | Ênfase pontual |
| Púrpura | `#5A3681` | Transição do pôr do sol para a noite |

### Noite (frias e neutras)
| Nome | Hex | Uso |
| --- | --- | --- |
| Violeta | `#6743C7` | Céu noturno, neon |
| Roxo | `#6A39C3` | Gradientes noturnos |
| Índigo | `#3E2994` | Fundos de cartela |
| Grafite | `#34363A` | Barras de interface, legendas |
| Chumbo | `#4F5B65` | Texto secundário |

Regra de contraste: texto sempre com contraste mínimo de 4,5:1 sobre o fundo. Amarelo sol e branco sobre grafite/índigo são as combinações padrão.

## 3. Tipografia

Somente fontes gratuitas com licença que permite uso comercial (ex.: SIL Open Font License, Google Fonts).

| Papel | Fonte | Licença |
| --- | --- | --- |
| Título | Anton | SIL Open Font License (Google Fonts) |
| Rótulo de região ("RIO DE JANEIRO") | Oswald SemiBold | SIL Open Font License (Google Fonts) |
| Legenda e narração na tela | Inter | SIL Open Font License (Google Fonts) |
| Assinatura manuscrita | Permanent Marker | Apache 2.0 (Google Fonts) |

Fontes aprovadas na decisão D9 (2026-11-30). Alternativas reservas, só com nova aprovação: Bebas Neue (título) e Montserrat (legenda). Não imitar o logotipo ou a tipografia de nenhuma franquia de jogo.

## 4. Tratamento de imagem

- Hora dourada e azul como padrão; noite com neon roxo e violeta.
- Saturação alta, mas pele com tom natural.
- Contraste cinematográfico: pretos profundos sem esmagar detalhes.
- Céus dramáticos com nuvens volumosas.
- Ar de "jogo de última geração": nitidez alta, leve profundidade de campo, reflexos realistas.

## 5. Formato vertical 9:16

- Resolução de trabalho: 1080 x 1920, 30 fps.
- **Área segura:** deixar livres os 250 px de cima e os 400 px de baixo (interface das plataformas) e 60 px nas laterais. Texto importante só na faixa central.
- Rótulo de região no terço superior, alinhado à esquerda, com faixa de fundo.
- Legendas no terço inferior da área segura, no máximo 2 linhas e 32 caracteres por linha.

## 6. Elementos gráficos recorrentes

- **Rótulo de região:** faixa escura semitransparente com nome do lugar em caixa alta.
- **Selo "nova região desbloqueada":** cartela curta de abertura de cada episódio.
- **Minimapa estilizado:** contorno do estado com um ponto de localização. Desenho próprio, nunca copiado de interface de jogo existente.
- **Objetos típicos:** bola de futebol, berimbau, chapéu de palha, guarda-sol, carrinho de quitute; aparecem como itens colecionáveis.

## 7. Proibido

- Nomes, logotipos, fontes ou interfaces de franquias de jogo existentes (lista em `config/qualidade.json`).
- Marcas reais de carros, motos, roupas e bebidas visíveis.
- Rostos de pessoas reais identificáveis sem autorização.
- Estereótipos ofensivos de região, raça, classe ou gênero.
- Sexualização de personagens.
