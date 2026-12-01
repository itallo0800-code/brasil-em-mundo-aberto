# Registro de gerações do EP01

Uma linha por arquivo gerado (doc 08). Os arquivos ficam fora do Git, em `geracoes/` e em `/mnt/project-files/ep01_rio/geracoes_teste/`.

| Data | Arquivo | Ferramenta | Modelo | Prompt | Uso | QC |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-01 | teste_runway_cena003_img_1.png | Runway (Free) | não informado | `rascunhos/teste_runway_cena003_v1.md` | teste | `qc/teste_runway_cena003_qc_v1.md` (carro reprovado) |
| 2026-12-01 | teste_lovable_cena003_img_1.png | Lovable | não confirmado pela Lovable | prompt próprio de Jasiele | teste | `qc/teste_lovable_cena003_qc_v1.md` (Cristo: bloqueante) |
| 2026-12-01 | teste_lovable_cena003_vid_1.mp4 | Lovable | Gemini Omni 1.1 Flash | prompt próprio de Jasiele | teste | `qc/teste_lovable_cena003_qc_v1.md` (Cristo: bloqueante) |
| 2026-12-01 | teste_lovable_cena003_img_2.png | Lovable | não confirmado pela Lovable | `rascunhos/teste_lovable_cena003_v2.md` | teste, quadro de referência | `qc/teste_lovable_cena003_qc_v2.md` |
| 2026-12-01 | teste_lovable_cena003_vid_2.mp4 | Lovable | Gemini Omni 1.1 Flash (presumido: mesmo fluxo do vid_1; confirmar) | `rascunhos/teste_lovable_cena003_v2.md` | teste | `qc/teste_lovable_cena003_qc_v2.md` |
| 2026-11-30 | vozes `rascunhos/vozes_escolhidas/*.mp3` | Lovable | Gemini 3.1 Flash TTS Preview | D14 | vozes do elenco | D14 |
| 2026-12-01 | ref_carro_34frontal_1.png, ref_carro_lateral_1.png, ref_carro_interior_1.png, ref_dudu_frente_1.png | Lovable (Media CLI) | google/gemini-3.1-flash-image 1K | `biblioteca/referencias_geracao_v1.md` | referências da biblioteca | `fontes.md` de cada pasta de referências (interior reprovado). 7 gerações (4 + 3 correções), 1,96 créditos nominais; variação do saldo 3,20 créditos, acima do teto de 3 |
| 2026-12-01 | ref_carro_interior_2.png | Lovable (Media CLI, via conector) | google/gemini-3.1-flash-image 1K | `biblioteca/referencias_geracao_v1.md`, prompt 3 | referência da biblioteca | `fontes.md` do carro (QC pendente). 1 geração, 0,27 crédito nominal; cerca de 0,7 crédito com a conversa (saldo 9,89 → 9,22) |
