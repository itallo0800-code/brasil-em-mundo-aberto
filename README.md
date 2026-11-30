# Brasil em Mundo Aberto — estrutura do estúdio

Infraestrutura de produção da série **Brasil em Mundo Aberto**: 27 episódios verticais (9:16), um por unidade da federação, que mostram o Brasil como universos fictícios de jogo em mundo aberto.

Este repositório guarda tudo o que é texto e dado: identidade visual, bíblia cinematográfica, modelos, fichas de cena em JSON, automações em Python e as instruções do Claude Code. Imagens e vídeos gerados ficam fora do Git.

## Começo rápido

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m estudio validar --tudo # esperado: 0 erros
pytest                           # esperado: todos passando
python -m estudio status         # painel dos 27 episódios
```

Instalação completa em [docs/05_instalacao.md](docs/05_instalacao.md) e o dia a dia em [docs/06_guia_de_uso.md](docs/06_guia_de_uso.md).

## Documentos principais

| Documento | Para quê |
| --- | --- |
| [CLAUDE.md](CLAUDE.md) | Regras e fluxo que o Claude Code segue |
| [Identidade visual](docs/01_identidade_visual.md) | Marca, paleta, tipografia, texto na tela |
| [Bíblia cinematográfica](docs/02_biblia_cinematografica.md) | Câmera, luz, ritmo, continuidade, vocabulário de prompt |
| [Personagens](docs/03_personagens.md) | Elenco fictício e regras de consistência |
| [Plano de integração](docs/04_plano_de_integracao.md) | Geradores externos e DaVinci Resolve |
| [Controle de qualidade](docs/07_controle_de_qualidade.md) | O que o validador verifica |
| [Direitos e conformidade](docs/08_direitos_e_conformidade.md) | Marcas, imagens, pessoas reais |
| [Decisões](docs/decisoes/) | Registro das decisões aprovadas |

## Comandos

| Comando | O que faz |
| --- | --- |
| `python -m estudio status` | Lista os 27 episódios e a etapa de cada um |
| `python -m estudio novo-episodio RJ` | Cria a pasta do episódio a partir do modelo |
| `python -m estudio validar [--episodio EP01] [--tudo]` | Roda o controle de qualidade |
| `python -m estudio prompts EP01` | Gera os pacotes de prompt com o adaptador manual |
| `python -m estudio avancar EP01 briefing_aprovado --aprovado-por "Nome"` | Registra uma aprovação e avança a etapa |
| `python -m estudio linha-do-tempo EP01` | Gera a lista de planos para importar no DaVinci |
