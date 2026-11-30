# Guia de uso

## O dia a dia em uma frase

Peça ao Claude Code a próxima etapa do episódio ("faça o briefing do Rio de Janeiro"), revise o que ele apresentar e aprove. Ele usa as Skills, roda o controle de qualidade e só avança de etapa com o seu OK.

## Fluxo de um episódio

| Etapa | Peça ao Claude | Skill | Você aprova? |
| --- | --- | --- | --- |
| Criar | "crie o episódio de Pernambuco" | — | não |
| Briefing | "faça o briefing do EP04" | `briefing-regional` | sim |
| Roteiro | "escreva o roteiro do EP04" | `roteiro-episodio` | sim |
| Storyboard | "monte o storyboard do EP04" | `storyboard` | sim |
| Fichas | "gere as fichas de cena do EP04" | `ficha-de-cena` | não (só QC) |
| Prompts | "prepare o pacote de geração do EP04" | `pacote-de-geracao` | sim |

Geração de imagens e vídeos, pós-produção e publicação ficam para missões futuras.

## Comandos

```bash
python -m estudio status                          # onde cada episódio está
python -m estudio novo-episodio PE                # cria EP04_pernambuco
python -m estudio validar                         # QC do projeto inteiro
python -m estudio validar --episodio EP04         # QC de um episódio
python -m estudio avancar EP04 briefing_aprovado --aprovado-por "Jasiele"
python -m estudio prompts EP04                    # prompts com o adaptador manual
python -m estudio linha-do-tempo EP04             # lista de planos e EDL para o DaVinci
```

## Regras que valem sempre

- Aprovação é sua: o Claude nunca registra aprovação sem você dizer que aprova.
- Mudanças na identidade visual, na bíblia ou nos personagens viram uma proposta em `docs/decisoes/` primeiro.
- Nada pago roda sem você ver e aprovar a estimativa de custo.
- Nada é apagado: versões antigas ganham sufixo `_v2` ou vão para `_arquivo/`.

## Salvar o trabalho

```bash
git add -A
git commit -m "EP04: briefing aprovado"
git push
```
Imagens e vídeos gerados (`geracoes/`, `pos/`) não vão para o GitHub: guarde-os no computador ou num drive.
