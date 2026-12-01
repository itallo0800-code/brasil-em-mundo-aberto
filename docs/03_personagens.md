# Personagens — elenco fixo v0.1

> Decisão D6 (2026-11-30): os três personagens do painel de referência são o ponto de partida, com nomes e fichas fictícias novas. Nenhum deles pode se parecer com uma pessoa real.

As fichas completas ficam em `biblioteca/personagens/<id>/ficha.json` (validadas por `schemas/personagem.schema.json`). As imagens de referência aprovadas de cada personagem vão para `biblioteca/personagens/<id>/referencias/`.

| Id | Nome | Papel | Essência |
| --- | --- | --- | --- |
| `PER_rafa` | Rafa | Piloto e guia | Confiante, conhece atalhos, adora dirigir (quem dirige reveza entre os três, bíblia v0.3) |
| `PER_luana` | Luana | Exploradora | Curiosa, descobre os lugares escondidos de cada estado |
| `PER_dudu` | Dudu | Negociador | Esperto, puxa conversa com todo mundo, resolve a logística da missão (v3, D16: papel, descrição de pele no mesmo padrão dos outros e tênis no lugar do chinelo; versões anteriores em `biblioteca/personagens/PER_dudu/_arquivo/`) |

Os nomes Rafa, Luana e Dudu foram aprovados na decisão D10 (2026-11-30). Mudanças na aparência ou no figurino base passam por nova aprovação.

## Regras de consistência

1. A descrição física da ficha (`descricao_fixa_prompt`) é copiada literalmente em todo prompt em que o personagem aparece.
2. O figurino base não muda; itens regionais são acrescentados e registrados na ficha de cena.
3. Cada personagem tem até 3 imagens de referência aprovadas; geradores que aceitam imagem de referência devem recebê-las.
4. Novos personagens recorrentes entram somente com ficha aprovada.
5. Figurantes são genéricos e não precisam de ficha.
6. Nada de sexualização, violência explícita ou armas em destaque.
