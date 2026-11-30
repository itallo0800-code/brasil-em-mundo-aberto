---
name: pacote-de-geracao
description: Monta os pacotes de prompt de imagem e vídeo de um episódio com o adaptador configurado, sem chamar serviços pagos. Use quando as fichas estiverem válidas.
---

# Pacote de geração

1. Confira que o status é `fichas_validas`.
2. Rode `python -m estudio prompts <EP>` (usa o adaptador padrão, `manual`). Os arquivos vão para `episodios/<EP>/prompts/`.
3. Leia alguns prompts gerados e peça ao `revisor-conformidade` e ao `continuidade` uma revisão.
4. **Nunca** use um adaptador pago sem a pessoa aprovar a estimativa de custo. Nunca mude `pago_autorizado` sozinho.
5. Nunca implemente integração com uma ferramenta sem documentação oficial confirmada (ver `docs/04_plano_de_integracao.md`).
6. Apresente o pacote e peça aprovação. Depois do OK: `python -m estudio avancar <EP> pronto_para_geracao --aprovado-por "<nome>"`.
