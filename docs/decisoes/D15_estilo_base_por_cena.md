# D15 — Ajustes no estilo base dos prompts (proposta)

- **Data:** 2026-12-01
- **Status:** proposta (aguardando aprovação de Jasiele Ferreira). `biblioteca/prompts_base/` **não foi alterado**.
- **Origem:** revisões de fotografia e continuidade das fichas de cena do EP01.

## Problema
O estilo base (`estilo.txt`) e o formato (`formato.txt`) entram em todos os prompts e, em algumas cenas, contradizem a ficha aprovada:

| Trecho do texto base | Conflito | Cenas do EP01 |
| --- | --- | --- |
| "dramatic sky with large clouds" | As fichas pedem céu limpo e sol nítido na linha do mar; uma nuvem grande pode cobrir o sol e quebrar a rima entre o gancho e o clímax | todas, principalmente 001, 022 e 023 |
| "recognizable Brazilian architecture" | Cenas sem nenhuma arquitetura (mata, sagui, mão, sol no mar) | 004, 010, 011, 014, 018, 022 |
| "cinematic still" | Em prompt de vídeo, induz um quadro parado | todos os prompts de vídeo |
| "subject centered in the middle third, strong vertical lines" | Planos de horizonte, zenital e o final com o centro livre para a assinatura | 001, 007, 022, 023, 024 |

## Proposta
1. Trocar "dramatic sky with large clouds" por um trecho que vem do campo `luz.clima` da ficha (céu limpo, poucas nuvens etc.).
2. Incluir "recognizable Brazilian architecture" só quando a locação tiver arquitetura.
3. Usar "cinematic shot" nos prompts de vídeo e manter "cinematic still" nos de imagem.
4. Manter "vertical 9:16 composition, 1080x1920" sempre e deixar a composição ("subject centered...") a cargo da ficha.

## O que já foi aplicado nas fichas do EP01
Só o item 3: os prompts de vídeo das fichas usam "cinematic shot". Os itens 1, 2 e 4 aguardam a sua aprovação; até lá, o texto base entra completo, e o QC confere céu e composição quadro a quadro.
