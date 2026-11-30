---
name: controle-qualidade
description: Roda o controle de qualidade do estúdio, interpreta o relatório e corrige o que for possível. Use antes de concluir qualquer tarefa ou quando a pessoa pedir para validar.
---

# Controle de qualidade

1. Rode `python -m estudio validar` (projeto inteiro) ou `--episodio <EP>`.
2. Leia o resultado: **erros** bloqueiam avanço de etapa; **avisos** são pendências.
3. Corrija os erros que forem de forma (nomes, JSON, seções, referências cruzadas). Não "corrija" apagando conteúdo da pessoa: se a solução exigir remover algo, pergunte.
4. Termos protegidos ou possíveis credenciais: pare, mostre à pessoa onde estão e proponha a correção. Credencial vai só para o `.env`.
5. Rode de novo até zerar os erros e informe quantos avisos restam.
6. Detalhes de cada checagem em `docs/07_controle_de_qualidade.md`.
