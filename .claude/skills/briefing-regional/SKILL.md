---
name: briefing-regional
description: Preenche o briefing regional (01_briefing.md) de um episódio do Brasil em Mundo Aberto a partir do modelo, com pesquisa e fontes. Use quando a pessoa pedir para pesquisar ou escrever o briefing de um estado.
---

# Briefing regional

1. Confirme o episódio no catálogo (`config/episodios.json`). Se a pasta não existir, rode `python -m estudio novo-episodio <UF>`.
2. Leia `docs/01_identidade_visual.md`, `docs/02_biblia_cinematografica.md` e `docs/08_direitos_e_conformidade.md`.
3. Delegue a pesquisa ao subagente `pesquisador-regional`, pedindo 4 a 7 locações marcantes, arquitetura, paisagem, cultura, clima/luz, linguagem e veículos típicos, sempre com fonte.
4. Preencha `episodios/<EP>/01_briefing.md` substituindo cada `[PREENCHER: ...]`. Não remova títulos `##`.
5. Toda imagem de referência baixada vai para `referencias/` e ganha uma linha em `referencias/fontes.md` (arquivo, origem, licença, data). Sem licença clara, anote só o link, sem baixar.
6. Na seção **Cuidados**, liste estereótipos a evitar e monumentos com restrição de uso de imagem.
7. Peça ao subagente `revisor-conformidade` uma revisão.
8. Rode `python -m estudio validar --episodio <EP>` e corrija os erros.
9. Apresente o briefing à pessoa e peça aprovação. Só depois do OK: `python -m estudio avancar <EP> briefing_aprovado --aprovado-por "<nome>"`.
