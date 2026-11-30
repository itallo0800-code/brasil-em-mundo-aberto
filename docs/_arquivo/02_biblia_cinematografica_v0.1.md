# Bíblia cinematográfica — v0.1

> **Status:** versão inicial. Mudanças só com aprovação, registradas em `docs/decisoes/`.

Esta bíblia é a referência para roteiro, storyboard, fichas de cena e prompts. Toda ficha de cena usa o vocabulário definido aqui.

## 1. Promessa de cada episódio

Em 60 a 90 segundos, o espectador "entra" num estado brasileiro como se fosse um mapa novo de jogo: chega, explora pontos marcantes, vive uma pequena missão com o elenco fixo e sai querendo ver o próximo estado.

## 2. Estrutura-padrão do episódio

| Bloco | Tempo | Função |
| --- | --- | --- |
| Gancho | 0–3 s | Imagem mais impactante do estado + rótulo de região |
| Chegada | 3–12 s | Plano aéreo de revelação, selo "nova região desbloqueada" |
| Exploração | 12–50 s | 4 a 7 locações marcantes, ritmo crescente |
| Missão | 50–75 s | Personagens fixos vivem uma situação local (comida, festa, esporte, transporte) |
| Fechamento | 75–90 s | Plano aberto de despedida, assinatura, chamada para o próximo episódio |

## 3. Câmera

### Enquadramentos (vocabulário oficial)
`plano_aereo`, `plano_geral`, `plano_conjunto`, `plano_medio`, `plano_americano`, `primeiro_plano`, `close`, `detalhe`, `ponto_de_vista`.

### Lentes (equivalente full frame)
`16mm` paisagens e arquitetura; `24mm` ruas e ação; `35mm` padrão com personagens; `50mm` conversa; `85mm` retratos e detalhes.

### Movimentos permitidos (vocabulário oficial)
`fixo`, `panoramica`, `inclinacao`, `travelling_frente`, `travelling_tras`, `travelling_lateral`, `orbita`, `drone_subida`, `drone_descida`, `drone_avanco`, `grua`, `camera_na_mao_suave`, `acompanhamento_veiculo`.

Regras:
- Movimentos lentos e contínuos, como câmera física real. Nada de zoom digital brusco.
- Um movimento principal por plano.
- Planos aéreos sempre com horizonte nivelado, exceto quando a cena pedir inclinação.
- Composição pensada para 9:16: assunto principal no terço central, verticais fortes (prédios, palmeiras, torres de igreja) aproveitam a altura do quadro.

## 4. Luz

| Horário | Vocabulário | Característica |
| --- | --- | --- |
| Amanhecer | `amanhecer` | Rosa e laranja suave, névoa leve |
| Manhã | `manha` | Luz limpa, sombras médias |
| Meio-dia | `meio_dia` | Evitar, exceto praia; sombras duras |
| Hora dourada | `hora_dourada` | Padrão da série; laranja e âmbar, sombras longas |
| Hora azul | `hora_azul` | Céu azul profundo, luzes da cidade acesas |
| Noite | `noite` | Neon roxo/violeta, reflexos no asfalto molhado |

Sempre luz realista e motivada (sol, poste, letreiro, janela). Iluminação global e reflexos coerentes.

## 5. Ritmo e montagem

- Duração média de plano: 1,5 a 3 s na exploração; até 5 s nos planos de revelação.
- Cortes no tempo da trilha. Transições de "teleporte" ou "carregamento de mapa" no máximo duas vezes por episódio.
- O primeiro segundo nunca é preto nem logotipo.

## 6. Continuidade

- Personagens só aparecem com figurino e traços definidos em `biblioteca/personagens/<id>/ficha.json`.
- Em cada episódio, o figurino pode receber um item regional (ex.: chapéu de couro no Ceará), registrado na ficha de cena.
- Direção do sol coerente dentro da mesma sequência.
- Veículos são fictícios e mantêm cor e modelo ao longo da cena.

## 7. Vocabulário-padrão de prompt

Cada prompt é montado nesta ordem (o comando `prompts` faz isso a partir da ficha):

1. **Estilo base** (`biblioteca/prompts_base/estilo.txt`)
2. **Locação** e arquitetura reconhecível
3. **Personagens** com descrição fixa da ficha
4. **Ação**
5. **Câmera:** enquadramento, lente, movimento
6. **Luz:** horário e clima
7. **Formato:** vertical 9:16
8. **Prompt negativo** (`biblioteca/prompts_base/negativo.txt`)

## 8. Áudio

- Trilha com ritmo regional (samba, axé, frevo, forró, carimbó, sertanejo...) somente de bibliotecas com licença para uso comercial ou composição própria.
- Narração curta, opcional, no tom da identidade visual.
- Sons de ambiente de jogo (notificação de missão, moeda) criados ou licenciados, nunca extraídos de jogos existentes.
