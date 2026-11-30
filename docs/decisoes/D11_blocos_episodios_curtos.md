# D11 — Tempos dos blocos em episódios com menos de 90 s

- **Data:** 2026-11-30
- **Status:** aprovada em princípio (Jasiele Ferreira, 2026-11-30: "encurtar a missão e o fechamento"); o texto definitivo da regra está na proposta D13 (bíblia v0.2)

## Contexto
A bíblia cinematográfica v0.1 (seção 2) fixa os blocos em tempos absolutos: gancho 0–3 s, chegada 3–12 s, exploração 12–50 s, missão 50–75 s e fechamento 75–90 s. Com a duração-alvo de 75 s do EP01 (`episodio.json`), o fechamento ficaria sem tempo.

## Opções
1. **Comprimir missão e fechamento quando o episódio tiver menos de 90 s** (recomendada): gancho, chegada e exploração mantêm os tempos; a missão termina 7 s antes do fim e o fechamento ocupa os últimos 7 s. Para 75 s: missão 50–68 s, fechamento 68–75 s.
2. Aumentar o EP01 para 90 s: mantém a tabela da bíblia, mas alonga o vídeo e reduz a retenção.
3. Tratar como exceção só do EP01, sem regra geral.

## Proposta
Opção 1. Se aprovada, a bíblia passa para v0.2 com uma nota na seção 2: "Em episódios com duração-alvo menor que 90 s, o fechamento ocupa os últimos 7 s e a missão termina onde ele começa. Os demais blocos mantêm os tempos."

## Consequência
Nenhuma mudança na bíblia até a aprovação. O rascunho do conceito narrativo do EP01 já usa a opção 1.

## Atualização (2026-11-30)
A direção pediu também que o tempo seja distribuído pela importância narrativa, sem número rígido de cenas. A regra fixa de 7 s da opção 1 foi substituída, na proposta D13, por faixas proporcionais.
