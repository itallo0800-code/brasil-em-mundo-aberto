---
name: storyboard
description: Converte o roteiro aprovado em storyboard (03_storyboard.md), uma linha por cena, com o vocabulário oficial de câmera e luz. Use depois que o roteiro estiver aprovado.
---

# Storyboard

1. Confira que o status é `roteiro_aprovado`.
2. Quebre cada bloco do roteiro em cenas de 1,5 a 5 s (bíblia, seção 5). Numere `CENA_001`, `CENA_002`... sem pular números.
3. Para cada cena preencha: duração, enquadramento, movimento, luz (somente valores do vocabulário oficial da bíblia), locação, personagens, descrição visual e referência.
4. Peça ao subagente `diretor-de-fotografia` para revisar câmera e luz, e ao `continuidade` para conferir personagens, figurinos e direção do sol.
5. Confira que a soma das durações bate com o roteiro.
6. `python -m estudio validar --episodio <EP>`, apresente e peça aprovação. Depois do OK: `python -m estudio avancar <EP> storyboard_aprovado --aprovado-por "<nome>"`.
