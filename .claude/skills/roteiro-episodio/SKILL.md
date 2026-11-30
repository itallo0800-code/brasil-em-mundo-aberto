---
name: roteiro-episodio
description: Escreve o roteiro (02_roteiro.md) de um episódio do Brasil em Mundo Aberto seguindo a estrutura da bíblia cinematográfica. Use depois que o briefing estiver aprovado.
---

# Roteiro do episódio

1. Confira em `episodio.json` que o status é `briefing_aprovado`. Se não for, pare e avise.
2. Leia o briefing aprovado, a seção 2 da bíblia (estrutura gancho → chegada → exploração → missão → fechamento) e o tom de voz da identidade visual.
3. Delegue a escrita ao subagente `roteirista`, informando a duração-alvo (`duracao_alvo_s` do episódio) e os personagens da biblioteca que vão aparecer.
4. Preencha `02_roteiro.md`: o gancho cabe em 3 s, os tempos dos blocos somam a duração total, texto na tela com até 32 caracteres por linha.
5. Registre os ids de personagem em `episodio.json` → `personagens`.
6. Revisão do `revisor-conformidade`, depois `python -m estudio validar --episodio <EP>`.
7. Apresente e peça aprovação. Só depois do OK: `python -m estudio avancar <EP> roteiro_aprovado --aprovado-por "<nome>"`.
