---
name: ficha-de-cena
description: Gera as fichas técnicas JSON (cenas/CENA_nnn.json) de cada cena do storyboard aprovado e valida contra o schema. Use depois do storyboard aprovado.
---

# Fichas de cena

1. Confira que o status é `storyboard_aprovado`.
2. Para cada linha do storyboard, copie `templates/ficha_cena.json` para `episodios/<EP>/cenas/CENA_nnn.json` (mesmo id da linha).
3. Preencha todos os campos. Valores de `bloco`, `camera.enquadramento`, `camera.movimento`, `camera.lente_mm`, `luz.horario` e `luz.clima` precisam estar na lista do `schemas/ficha_cena.schema.json`.
4. Personagens: use apenas ids de `biblioteca/personagens/`; item regional vai em `item_regional`.
5. Deixe `prompts.imagem` e `prompts.video` vazios para que o comando `prompts` os monte a partir da ficha; preencha só quando precisar de um prompt especial.
6. `python -m estudio validar --episodio <EP>` até zerar os erros.
7. `python -m estudio avancar <EP> fichas_validas` (esta etapa não exige aprovação, só validação sem erros).
