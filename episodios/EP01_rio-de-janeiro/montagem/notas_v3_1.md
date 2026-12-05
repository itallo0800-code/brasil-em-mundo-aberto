# EP01 v3.1: notas de montagem

Data: 2026-12-05. Decisão A da auditoria do v3 (Jasiele: "A e B: edição e ficha"): correções **só de edição**, sem gerar nada e sem custo.

- **Saída:** `/mnt/project-files/ep01_rio/video_v3_1/EP01_rio_v3_1.mp4` (1080×1920, 30 fps, 75 s). O v3 continua onde estava.
- **Script:** `montar_video_v3_1.py`. Usa os mesmos clipes do Canva (h3max) da v3, o quadro CENA_004 da v1, as falas da D14 e `trilha_provisoria_v1.py`.

## O que mudou em relação à v3

| Cena | Mudança |
| --- | --- |
| 01 | "CADÊ ELES?" maior, com faixa. Efeito de rebobinar (volta rápida dos quadros, separação de cor, linhas e ícone ◀◀) nos últimos 0,45 s |
| 04 | 3,5 s. Tela de missão desenhada na edição: objetivo "MATE + BISCOITO ANTES DO PÔR DO SOL", mapa simples original com rota, marcadores COMBO e MIRANTE, 45:00 legível. A mão de manga longa sai de cena |
| 07 | de 3,5 s para 2,5 s |
| 08 | ícone de copo e biscoito riscado ao lado do "ACABOU" |
| 10 | de 2,5 s para 3 s |
| 11 | cortada (sagui, espécie não confirmada) |
| 12 | de 2,5 s para 3,5 s |
| 21 | cronômetro fixo em 00:30 |
| 24 | recorte de 12% ancorado no alto à direita, para tirar as figuras borradas |
| 25 | cartela com o contorno do estado de São Paulo (GeoJSON Click That 'Hood, licença MIT; origem e pendência em `referencias/fontes.md`) |
| Legendas | etiqueta com o nome de quem fala, na cor do personagem (ficha `biblioteca/continuidade_ep01_v1.md`) |
| Carro | aproximação do coral `#DA4B35` nas cenas 03, 05, 06, 07, 15, 16, 19 e 20 |

**Sobre a cor do carro:** o matiz do carro nos clipes já está perto do coral (6° a 10°). O que difere é o brilho, mais escuro por causa da luz da cena. A correção clareia e satura de leve só a carroceria; o efeito é discreto. A gradação final fica para o DaVinci.

## Linha do tempo (início de cada cena, em segundos)

01 0 · 02 3 · 03 7,5 · 04 10,5 · 05 14 · 06 17 · 07 19 · 08 21,5 · 09 24,5 · 10 27,5 · 12 30,5 · 13 34 · 14 37,5 · 15 40 · 16 43 · 17 46 · 18 49 · 19 51 · 20 54 · 21 56,5 · 22 59,5 · 23 62 · 24 67 · 25 72 · fim 75.

Vozes: 7,8 · 14,4 · 24,6 · 26,4 · 37,7 · 43,3 · 51,5 · 54,2 s. Música com ducking pelas vozes, loudnorm em -14 LUFS.

## O que a edição não resolve (precisa regenerar, decisões D/E)

Volante à direita ou motorista errado (15, 19, 20), três lugares vazios ausentes na 01 e trio em pé na 23, Luana na beira do paredão na 13, carro na areia na 16, falta de cinto na 20.

## Como rodar

```
python montar_video_v3_1.py <pasta_trabalho> <pasta_fontes> <saida.mp4>
```
Fontes: Anton, Oswald e Permanent Marker (Google Fonts, OFL) em `<pasta_fontes>`; Inter instalada no sistema. `<pasta_trabalho>/br.geojson` com os estados do Brasil. `SO_CENA=4` renderiza só uma cena para teste.
