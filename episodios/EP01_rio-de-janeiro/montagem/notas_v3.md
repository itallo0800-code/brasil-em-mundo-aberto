# EP01: montagem v3 com movimento real, 2026-12-03

**Status:** para revisão de Jasiele Ferreira. Nada foi publicado e o estado do episódio não mudou.

## Arquivos
- Vídeo: `/mnt/project-files/ep01_rio/video_v3/EP01_rio_v3.mp4` (75 s, 1080×1920, 30 fps).
- Clipes brutos do Canva: `/mnt/project-files/ep01_rio/video_v3/clipes_canva/`.
- Scripts: `encaixar_clipe_v3.py` (corta o clipe na duração da cena, amplia para 1080×1920 e aplica a mesma interface e legendas da v2, importando `montar_video_v1.py`), `plano_clipes_v3.txt` (cena, clipe, início e duração usados) e `baixar_e_conferir_clipe_v3.py` (baixa o clipe, acha os cortes e monta a faixa de quadros para o QC).

## Como foi feito
- Jasiele aprovou o teste da CENA_003 no modelo alternativo do Canva e depois as outras cenas (cartões de decisão de 2026-12-03).
- Cada clipe parte do quadro aprovado. Para economizar o limite, várias cenas foram geradas juntas num clipe de 10 a 15 s com um corte por cena.
- Todos os clipes pedem: carros andando, interação contínua entre os amigos (olhares, risadas, toque de mão, abraço), ninguém falando, nada escrito, nenhuma marca, nenhuma estátua, sem asa-delta, óculos do Rafa sempre no rosto.
- A trilha, as vozes, as legendas e a interface são as mesmas da v2; as durações das cenas não mudaram.

## Cenas que continuam paradas
- **CENA_004:** a tela do celular recebe o mapa desenhado na edição; com movimento, o mapa sairia do lugar. Ficou com o movimento de câmera da v2.

## Mudanças na edição
- **CENA_008:** o cartão "ACABOU" virou um adesivo fixo ao lado do ambulante, porque o cartão de verdade se mexe na mão dele.

## QC dos clipes
- Reprovados e refeitos: CENA_015 duas vezes (o modelo trocou o carro e o Dudu; a causa era o código do quadro de referência trocado com o da CENA_018) e a CENA_018 uma vez (mesmo erro).
- **Pendência antes de publicar:** o celular do ambulante (CENA_009) e o da Luana (CENA_014) têm câmera tripla na traseira, parecida com um modelo real, sem logotipo. Escurecer ou desfocar a traseira na edição, ou refazer com o celular de frente.
- A resolução dos clipes é 768×1344, ampliada para 1080×1920.
- A CENA_024 começava com a marca d'água de IA do gerador. A marca não foi apagada: o trecho usado começa em 1,3 s, depois que ela sai do quadro, e foi desacelerado 1,32 vez para manter os 5 s.
- Conferência por clipe (Cristo, logotipo, texto): nenhum Cristo e nenhuma estátua; nenhum logotipo nas meias e tênis (as CENA_003, 016, 021 e 023 partiram dos quadros já editados); nenhum texto além da placa "Copacabana / Praia" e de placas de trânsito sem leitura. Na CENA_013 aparece um pico com uma antena no alto, sem estátua.
- Copo e saquinho: copo transparente liso e saquinho plástico transparente, sem cores ou padrão de marca.
- Ambulantes: um homem de pele clara e uma mulher de pele morena, os dois simpáticos e prestativos; o "ACABOU" não vira piada com eles.

## O que falta
1. Narração e gancho dos 3 primeiros segundos: proposta em `/mnt/project-files/ep01_rio/narracao_proposta_v1.md`, aguardando a aprovação de Jasiele e a geração da voz.
2. Os pontos pendentes das notas v1 e v2 continuam: fala da cena 003, trilha provisória, carro vermelho e não coral, cartela sem o mapa de São Paulo, termos de uso comercial (Canva, inclusive o vídeo por IA, e TTS).
