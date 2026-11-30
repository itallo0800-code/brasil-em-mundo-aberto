# D7 — Geradores externos

- **Data:** 2026-11-30
- **Status:** aprovada (Jasiele Ferreira)

## Decisão
A estrutura começa com dois adaptadores: `manual` (exporta prompts, custo zero) e `generico` (esqueleto desligado). Nenhuma ferramenta específica de geração é integrada até a direção escolher qual usar e a documentação oficial da API ser confirmada.

## Próximo passo
Quando a ferramenta for escolhida: verificar documentação oficial, termos de uso comercial e preço; registrar aqui; criar `estudio/adaptadores/<ferramenta>.py` a partir de `generico.py`.
