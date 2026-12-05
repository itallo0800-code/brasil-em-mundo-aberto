# Ficha de continuidade definitiva do EP01 (Rio de Janeiro), v1

- **Status:** registrada em 2026-12-05 pela decisão B da auditoria do vídeo v3 (Jasiele Ferreira: "A e B: edição e ficha").
- **Origem:** relatório de auditoria do EP01 v3 (Claude Doc https://claude.ai/artifact/N7eN8LoLXojKYTVz6GnoEe).
- **Relação com as fichas aprovadas:** esta ficha **complementa** as fichas de `biblioteca/personagens/PER_*/ficha.json` e `biblioteca/veiculos/vei_conversivel_coral_v2.md`, que continuam valendo e não foram alteradas. Onde esta ficha for mais específica (por cena), ela vale para o EP01.
- **Quando usar:** em toda regeneração ou montagem do EP01 (v3.x e v4) e na conferência do subagente `continuidade`.

## 1. Mapa de lugares no carro

O carro tem **volante à esquerda** (padrão brasileiro). Rafa é sempre quem dirige. Ninguém mais toca o volante.

| Cena | Situação | Banco do motorista (esquerda) | Passageiro da frente (direita) | Banco de trás |
| --- | --- | --- | --- | --- |
| 003 | Carro parado na Praça Mauá | vazio (Rafa encostado do lado de fora) | vazio | vazio |
| 005 | Em movimento sob os Arcos | Rafa | Dudu | vazio (Luana está no bonde) |
| 006 | Ponto de vista do motorista | Rafa (fora de quadro) | Dudu | vazio |
| 007 | Visto de cima | Rafa | Dudu | vazio |
| 015 | Em movimento na orla | Rafa | Dudu | vazio |
| 016 | Estacionado **no asfalto** da avenida, nunca na areia | Rafa | Luana entra | vazio (Dudu desce para o carrinho) |
| 019 | Vindo em direção à câmera | Rafa | Luana | Dudu |
| 020 | Interior, câmera no painel | Rafa, as duas mãos no volante | Luana | Dudu |

Regras fixas: todos de cinto sempre que o carro anda; capota aberta; nunca três pessoas no banco da frente; o carro só para em asfalto.

**Gancho (cenas 001 e 023):** a cena 001 mostra a Pedra do Arpoador com **três lugares vazios** na faixa central do quadro, entre os figurantes; a cena 023 repete o mesmo enquadramento e paga o gancho com o trio **sentado nesses três lugares**, Dudu erguendo o copo e Luana o saquinho. Na v3 isso não aparece na imagem (correção prevista para a regeneração).

## 2. Objetos-mestre

| Objeto | Descrição fixa | Onde aparece |
| --- | --- | --- |
| Mate | copo plástico transparente, alto, com mate gelado cor de âmbar e canudo; sem marca, sem texto. Com o Dudu na 021 e na 023 | 008 (falta), 017, 020, 021–024 |
| Biscoito | "saquinho liso de biscoito": saquinho plástico transparente com biscoitos de polvilho em argola, brancos; sem marca, sem texto. Luana recebe fora de quadro entre a 018 e a 019; com ela na 021 e na 023 | 008 (falta), 017, 020, 021–024 |
| Binóculo da Luana | binóculo pequeno preto fosco, sem marca | a partir da 012 |
| Garrafa térmica e carrinho do ambulante | carrinho branco e verde, garrafas metálicas sem marca | 008–009, 017 |

Prompt em inglês para os dois objetos centrais (copiar literalmente):
`a tall clear plastic cup of iced amber mate tea with a straw, no logo, no text` e `a small clear plastic bag of white ring-shaped polvilho biscuits, no logo, no text`.

## 3. Regras de figurino por cena

- **Óculos da Luana:** óculos escuros redondos **no rosto** da 005 até a 010; **na cabeça** a partir da 012 (quando ela usa o binóculo); continuam na cabeça até o fim.
- **Bigode do Dudu:** bigode fino visível em todas as cenas (ficha aprovada v3). Barba cheia ou rosto liso é erro.
- **Calçado do Dudu:** tênis de lona cinza liso (ficha aprovada).
- **Calçado do Rafa:** tênis vermelho liso, sem marca, em todas as cenas (decisão da Jasiele em 2026-12-05, D18; ficha do Rafa v2).
- **Óculos do Rafa:** óculos de aviador; podem estar no rosto ou presos na regata, mas o mesmo estado dentro de uma mesma cena.

## 4. Acréscimo ao prompt do carro (EP01)

Acrescentar ao fim da descrição completa da seção 7 da ficha do carro, sem alterar o texto aprovado:

`left-hand drive, steering wheel on the left side, driver seated on the left`

E, nas ferramentas com negativo: `right-hand drive, steering wheel on the right`.

## 5. Cor de cada personagem nas legendas

Usada na v3.1 na etiqueta com o nome de quem fala.

| Personagem | Cor | Hex |
| --- | --- | --- |
| Rafa | laranja | `#DE7903` |
| Luana | verde (identidade) | `#059D58` |
| Dudu | azul | `#0275CB` |
| Ambulante | chumbo | `#4F5B65` |

Laranja, azul e chumbo são cores de apoio da legenda, não entram na paleta principal da identidade visual. Se a Jasiele preferir outras, troca-se aqui e no script `montar_video_v3_1.py`.

## 6. Referências que faltam (precisam de aprovação antes de gerar)

1. **Interior do carro visto do painel**, volante à esquerda, bancos creme e cintos visíveis (a `interior_1` foi reprovada por ter volante à direita; a `interior_2` nunca foi baixada).
2. **Rafa de frente e de corpo inteiro**, com o tênis vermelho.
3. **Luana de frente**, com os óculos no rosto, e uma variação com os óculos na cabeça e o binóculo.
4. **Objetos-mestre** (copo de mate e saquinho de biscoito) numa imagem neutra.

Só a `ref_dudu_frente_1.png` está aprovada entre as referências de personagem. Gerar essas imagens é a decisão C da auditoria, ainda não aprovada.

## Histórico
- v1 (2026-12-05): primeira versão, a partir da auditoria do vídeo v3. No mesmo dia: calçado do Rafa definido (D18).
