# Modelo de episódio

Esqueleto usado por `python -m estudio novo-episodio <UF>`. Não edite episódios aqui: o comando copia esta pasta para `episodios/EPnn_slug/`, preenche `episodio.json` e cria `01_briefing.md`, `02_roteiro.md` e `03_storyboard.md` a partir de `templates/`.

| Pasta | Conteúdo | No Git? |
| --- | --- | --- |
| `cenas/` | Fichas `CENA_nnn.json` | sim |
| `referencias/` | Pesquisa visual + `fontes.md` com origem e licença | sim |
| `prompts/` | Pacotes de prompt gerados | sim |
| `geracoes/` | Saídas dos geradores | não |
| `pos/` | Linha do tempo e exportações do DaVinci | não |
| `qc/` | Relatório do controle de qualidade | sim |
