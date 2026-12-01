# D14 — Vozes do elenco (EP01 em diante)

- **Data:** 2026-11-30
- **Status:** escolhida por Jasiele Ferreira, **origem informada; uso comercial provável, com ressalvas (ver pendências)**
- **Contexto:** testes com vozes abertas (Piper e Kokoro, ver `episodios/EP01_rio-de-janeiro/rascunhos/testes_voz/fontes.md`). Depois de ouvir, Jasiele enviou as próprias amostras e pediu: "utilize essas vozes aqui".

## Decisão

| Personagem | Arquivo de referência | Observação |
| --- | --- | --- |
| Rafa | `episodios/EP01_rio-de-janeiro/rascunhos/vozes_escolhidas/05-rafa-carioca-toma-2.mp3` | voz calma, ritmo pausado |
| Luana | `.../vozes_escolhidas/02-luana-carioca.mp3` | |
| Dudu | `.../vozes_escolhidas/03-dudu-carioca.mp3` | |
| Dudu (fala nova, cena 016) | `.../vozes_escolhidas/06-dudu-carioca-fala-nova.mp3` | "Vai lá, Rafa, ela já separou o nosso!" (D16), enviada por Jasiele em 2026-12-01 |
| Ambulante | `.../vozes_escolhidas/04-ambulante-carioca.mp3` | personagem masculino; a voz fica como está (decisão de 2026-11-30) |

As vozes abertas dos testes ficam como reserva.

## Pendências antes de gerar ou publicar

1. **Origem e licença (atualizado 2026-11-30):** segundo Jasiele, as quatro vozes cariocas e a toma 2 do Rafa foram geradas no gerador de fala do Lovable com **Google Gemini TTS** (vozes prontas do Google, sem clonagem). Ela também usou OpenAI gpt-4o-mini-tts (voz onyx) numa narração e Google Lyria numa trilha, fora do fluxo do estúdio.
   - **Lovable:** é o cliente das APIs. Pelos termos de produto, o que for gerado é do cliente, "sujeito a direitos de terceiros nos modelos" (https://lovable.dev/product-terms).
   - **Gemini TTS:** o Google não reivindica a posse do conteúdo gerado e pode gerar algo parecido para outras pessoas. O usuário responde pelo uso (Gemini API Additional Terms, https://ai.google.dev/gemini-api/terms). Não há proibição de uso comercial nesses termos. **Risco:** os modelos de TTS do Gemini costumam sair como "preview", e alguns termos de produtos preview do Google vetam uso comercial ou em produção. Confirmar a versão do modelo usado no Lovable.
   - **OpenAI TTS (narração):** a saída pertence ao cliente, mas os termos exigem **avisar claramente que a voz é gerada por IA** (https://openai.com/policies/service-terms/).
   - **Google Lyria (trilha):** toda faixa leva marca d'água SynthID. O uso comercial ainda não está claro nas fontes públicas, e algumas variantes estão em preview. A bíblia v0.2 pede trilha instrumental original; tratar a Lyria como pendente.
   - **Recomendação:** marcar os vídeos como "contém vozes geradas por IA" na descrição e no rótulo de conteúdo sintético das plataformas, e guardar o nome do modelo e a data de cada geração. Até a confirmação acima, as vozes valem para produção interna e avaliação.
2. **Marca:** a amostra do ambulante cita "biscoito Globo". Nas falas finais, a marca sai (aprovado por Jasiele em 2026-11-30); usar "biscoito de polvilho".
3. Revisar com `revisor-conformidade` quando a origem for confirmada.
5. **Modelo confirmado (2026-12-01):** segundo a Lovable, as vozes do elenco foram geradas com **Google Gemini 3.1 Flash TTS Preview**. É modelo preview: pode mudar ou ser descontinuado; não há restrição geral de uso comercial nos termos consultados (detalhes na D17, seção 7). Guardar o nome do modelo com os arquivos.
4. **Falas que mudaram com a D16 (2026-12-01):** a fala da cena 003 ("Pôr do sol sem mate com biscoito? Não dá.") passou para o Rafa e precisa ser gerada na voz dele (05, toma 2). A fala do Dudu na cena 016 já chegou (06). O "Partiu!" do Rafa na cena 019 sai do áudio existente, na edição.
