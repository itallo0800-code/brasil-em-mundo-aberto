# EP01: opções mais baratas na Lovable (v1, 2026-12-01)

Jasiele Ferreira recusou o orçamento completo (D17, seção 7: US$ 61 com 3 tentativas, US$ 41 com 2). Estas são as alternativas. **Nada aqui está autorizado**: cada uma precisa da aprovação expressa dela.

## Base de cálculo
- EP01: 24 cenas, cerca de 70 s no total (`cenas/CENA_001` a `CENA_024`).
- Preços do catálogo da Lovable de 2026-12-01 (D17, seção 7): imagem Gemini 3.1 Flash Image 1K = 0,28 crédito; vídeo Gemini Omni 1.1 Flash 720p ≈ 0,40 crédito por segundo (entradas à parte). 1 crédito ≈ US$ 0,25 (plano Pro).
- Clipe de vídeo contado com 5 s, porque os geradores costumam ter duração mínima; o corte usa só a parte boa.
- **Custo da conversa com o agente da Lovable:** medido hoje, uma mensagem com uma imagem custou cerca de 0,7 crédito (a Lovable registrou 0,70; o saldo caiu 0,67), sendo 0,27 da imagem e o resto do trabalho do agente. Por isso as cenas vão em lotes (cerca de 8 por mensagem) e a tabela soma cerca de 0,5 crédito por lote.
- Saldo do workspace em 2026-12-01 às 13h35 UTC: **9,22 créditos**.

## Opções (uma tentativa por cena, refação só onde o QC reprovar)
| Opção | O que é gerado | Créditos | ≈ US$ | Cabe no saldo atual? |
| --- | --- | --- | --- | --- |
| A. Só imagens | 24 quadros 1K; o movimento (zoom, pan, parallax) é feito no DaVinci | 24 × 0,28 = 6,7 + 1,5 de agente ≈ **8** | ≈ 2 | sim, com folga de cerca de 1 crédito (3 a 4 refações) |
| B. Híbrido | 24 quadros + 6 cenas-chave em vídeo 720p (003, 005, 013, 015, 019, 024) | 6,7 + 12 + 2 ≈ **21** | ≈ 5 | não, faltam cerca de 12 créditos |
| C. Todas em vídeo, 720p | 24 quadros + 24 clipes de 5 s | 6,7 + 48 + 3 ≈ **58** | ≈ 15 | não |
| D. Teaser de 30 s | 10 cenas, 10 quadros + 4 vídeos | 2,8 + 8 + 1 ≈ **12** | ≈ 3 | não, faltam cerca de 3 créditos |

Reserva sugerida para refações: 20% a mais em qualquer opção.

## Recomendação
**A (só imagens)**: cabe no saldo de hoje, sem compra, e permite publicar o EP01. A linguagem "mundo aberto" fica nos quadros, no HUD original (sem copiar interface, minimapa ou fontes de jogos existentes) e no movimento de câmera feito na edição. Se o resultado agradar, os vídeos das cenas-chave da opção B podem ser acrescentados depois, sem refazer as imagens, porque elas viram o quadro inicial de cada clipe.

## O que não muda
Trilha instrumental original, vozes já escolhidas (D14), Cristo fora do quadro (D12), QC de cada imagem antes da próxima etapa.
