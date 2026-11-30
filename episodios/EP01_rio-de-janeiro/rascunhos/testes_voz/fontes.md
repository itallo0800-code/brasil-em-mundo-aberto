# Testes de voz abertas — EP01 Rio (v1)

Gerado em 2026-11-30 pela Claude, no ambiente de nuvem, **sem custo, sem conta e sem cadastro**. Vozes sintéticas de modelos abertos. Nenhuma clonagem intencional: as vozes derivam de gravações de falantes reais, usadas conforme a licença de cada conjunto de dados. Model cards consultados em 2026-11-30. Uso: **só avaliação** até a direção escolher.

## Vozes usadas e licenças

| Voz | Programa | Licença | Uso comercial | Fonte (model card) |
| --- | --- | --- | --- | --- |
| cadu (masc.) | Piper | CC0 (conjunto de dados); base rdh, CC0 | Sim, sem crédito exigido (model card de 2026-11-30) | https://huggingface.co/rhasspy/piper-voices/blob/main/pt/pt_BR/cadu/medium/MODEL_CARD |
| jeff (masc.) | Piper | CC0; base rdh, CC0 | Sim, sem crédito exigido (model card de 2026-11-30) | https://huggingface.co/rhasspy/piper-voices/blob/main/pt/pt_BR/jeff/medium/MODEL_CARD |
| faber (masc.) | Piper | CC0; base hifi_tts_92 (Hi-Fi TTS, CC BY 4.0) | Sim, **com crédito obrigatório** ao Hi-Fi TTS (CC BY 4.0), pois a base é derivada dele | https://huggingface.co/rhasspy/piper-voices/blob/main/pt/pt_BR/faber/medium/MODEL_CARD |
| edresson (masc.) | Piper | CC BY 4.0 (TTS-Portuguese-Corpus) | Sim, **com crédito** ao corpus de Edresson Casanova | https://huggingface.co/rhasspy/piper-voices/blob/main/pt/pt_BR/edresson/low/MODEL_CARD |
| pf_dora (fem.) | Kokoro 82M | Apache 2.0 (pesos do modelo) | Sim, mantendo o aviso da licença | https://huggingface.co/hexgrad/Kokoro-82M |
| pm_alex (masc.) | Kokoro 82M | Apache 2.0 | Sim, mantendo o aviso da licença | https://huggingface.co/hexgrad/Kokoro-82M |
| pm_santa (masc.) | Kokoro 82M | Apache 2.0 | Sim, mantendo o aviso da licença | https://huggingface.co/hexgrad/Kokoro-82M |

Programas: Piper (`piper-tts` 1.8.0) e `kokoro-onnx`, ambos instalados pelo PyPI, sem custo. O repositório de vozes `rhasspy/piper-voices` declara licença MIT; cada voz segue a licença do seu model card.

### Observações de direitos

- As licenças declaradas não proíbem uso comercial; o Kokoro tem uma pendência sobre a origem dos dados de treino (abaixo). Mesmo assim, antes de publicar, a escolha final passa por `revisor-conformidade` e entra em `docs/decisoes/`.
- **Kokoro**: o próprio autor informa que parte do treino usou áudio sintético gerado por serviços de voz comerciais fechados. A licença Apache cobre os pesos, mas isso é um ponto a registrar: risco ainda não avaliado juridicamente.
- O Piper não tem voz feminina em português do Brasil; a única voz feminina aberta encontrada foi a **pf_dora** (Kokoro). Por isso a Luana tem duas versões da mesma voz, com ritmos diferentes.
- Direito à voz: os falantes originais são pessoas reais (licença cobre direito autoral, não necessariamente direito de personalidade). A voz "edresson" leva o nome do autor do corpus; não usar nomes de pessoas reais como rótulo de personagem. Antes de publicar, este ponto e o do Kokoro pedem consulta especializada.
- Créditos, se a voz for usada (um por voz): "TTS-Portuguese-Corpus, Edresson Casanova, CC BY 4.0, https://github.com/Edresson/TTS-Portuguese-Corpus"; "Hi-Fi TTS, CC BY 4.0, https://www.openslr.org/109/" (faber); "Kokoro-82M, hexgrad, Apache 2.0, https://huggingface.co/hexgrad/Kokoro-82M".
- Dependências: o Piper e o Kokoro usam o espeak-ng (GPL-3.0) para a fonética. Não afeta o áudio gerado, mas importa se o script ou binários forem distribuídos.

## Elenco proposto (duas opções por personagem)

| Personagem | Opção A | Opção B | Como diferenciei |
| --- | --- | --- | --- |
| Rafa (médio-grave, calmo) | cadu, 12% mais lento | alex (Kokoro), 8% mais lento | voz mais grave (cadu ~118 Hz) e ritmo pausado |
| Luana (clara, energética) | dora, 12% mais rápida | dora-calma, ritmo normal | única voz feminina; energia pelo ritmo |
| Dudu (leve, ágil) | santa (Kokoro), 12% mais rápido | jeff, 3% mais rápido | voz mais aguda (~150 Hz) e fala ligeira |
| Ambulante (adulto) | faber | edresson (qualidade baixa, 16 kHz; só comparação) | timbre e interpretação distintos do trio, nunca qualidade de áudio inferior |

## Conferência automática (transcrição de volta para texto)

Passei todos os áudios num transcritor aberto (Whisper small) para ver se as falas são entendidas:

- Bem entendidas: Rafa (cadu e alex), Luana (dora e dora-calma), Dudu **santa**, ambulante **faber**.
- "Ninguém derruba esse **mate**": a Dora fala "má-tchi", que é a pronúncia carioca correta; o transcritor confundiu, mas vale ouvir.
- Dudu **jeff**: a fala 1 ("Pôr do sol sem mate com biscoito") sai embolada. Recomendo **santa** para o Dudu.
- Ambulante **edresson**: voz de baixa qualidade e menos clara. Recomendo **faber**.
- Os modelos abertos têm sotaque brasileiro neutro; o "s" chiado carioca não aparece de forma consistente.

## Arquivos

- `teste_voz_<personagem>_<voz>_<n>.wav` — áudio original (fora do Git, regra do estúdio para mídia).
- `mp3/` — as mesmas falas em MP3 leve, para ouvir no celular.
- `gerar_testes_voz_abertas.py` — script que gerou tudo (refazível, sem custo).

Cópias locais dos model cards (consultados em 2026-11-30): `model_cards/`.
