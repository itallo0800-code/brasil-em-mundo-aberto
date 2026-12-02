# EP01: montagem v1 sem custo (plano A), 2026-12-02

**Status:** para revisão de Jasiele Ferreira. Nada foi publicado e o estado do episódio não mudou.

## Arquivos
- Vídeo: `/mnt/project-files/ep01_rio/video_v1/EP01_rio_v1.mp4` (75 s, 1080×1920, 30 fps, áudio AAC a cerca de -15 LUFS).
- Quadros: `/mnt/project-files/ep01_rio/video_v1/quadros/CENA_001.png` a `CENA_024.png`. As 5 versões reprovadas ficam em `quadros/_arquivo_v1_reprovados/`.
- Scripts: `montar_video_v1.py` (movimento de câmera, interface e legendas) e `trilha_provisoria_v1.py` (trilha).

## Como foi feito
- **Quadros:** 24 imagens do gerador de IA do Canva, já incluído no plano Canva da conta, sem compra. CENA_003 serviu de referência para manter o elenco.
- **Movimento:** cada quadro ganha o movimento do storyboard (avanço, subida de drone, travelling, câmera na mão leve), com as durações das fichas de cena (72 s) e a cartela final de 3 s.
- **Interface original do estúdio:** rótulo de região, selo "nova região desbloqueada", cronômetro, avisos e cartela, com as fontes da D9 (Anton, Oswald, Inter, Permanent Marker) e as cores da identidade visual. Não copia interface, minimapa nem fontes de jogos.
- **Elementos desenhados na edição:** o mapa na tela do celular (CENA_004) e o cartão "ACABOU" na mão do ambulante (CENA_008).
- **Legendas:** as 8 falas aparecem escritas na tela, no terço inferior, com no máximo 2 linhas.

## O que falta para a versão de publicação
1. **Vozes:** as amostras da D14 são textos de apresentação, não as falas do roteiro (transcrição feita localmente com Whisper). Só a fala do Dudu na cena 016 existe e está no vídeo. Faltam 7 falas: Rafa nas cenas 003 e 019, Luana nas cenas 005, 014 e 020, o Ambulante e o Dudu na cena 009. O "Partiu!" do Rafa não está em nenhum áudio existente, ao contrário do que a D16 previa. Até lá, essas falas aparecem só como legenda.
2. **Trilha:** a trilha é **provisória**: um samba instrumental simples a 105 BPM, sintetizado por código, sem amostras de terceiros. Ela segue as indicações das fichas (pausas, silêncio de meio segundo na 022, acorde final). Pode ser trocada por uma trilha original definitiva.
3. **Cartela final:** falta o contorno do mapa de São Paulo. Hoje mostra só o texto "PRÓXIMA REGIÃO: SÃO PAULO".
4. **Pontos de QC que continuam:**
   - O carro saiu vermelho, não coral, e tem um friso cromado na frente. Ficou consistente entre as cenas.
   - A CENA_024 tem a marca d'água de IA do gerador no canto inferior direito (estrela de quatro pontas, parecida com a de um modelo do Google). Ela foi mantida de propósito: removê-la pode violar os termos e a divulgação de IA. Isso indica que o Canva usa um modelo de outra empresa, o que entra na checagem do item 6.
   - A CENA_006 tem uma placa de trânsito legível com "Copacabana / Praia". É nome de lugar público, sem marca.
   - A CENA_003 mostra o Museu do Amanhã, obra arquitetônica em lugar público (art. 48 da Lei 9.610/98). Anotar no briefing.
   - Os celulares das CENA_003 e CENA_009 lembram um modelo real, sem logotipo visível. Nas próximas gerações, pedir traseira lisa.
5. **Divulgação:** marcar "contém imagens e vozes geradas por IA" na descrição e no rótulo de conteúdo sintético das plataformas (D14).
6. **Uso comercial:** antes de publicar, confirmar os termos do Canva para imagens geradas por IA (e o modelo usado), os termos do TTS preview das vozes (D14) e conferir se a melodia da trilha provisória não lembra um samba conhecido.

## Conformidade
- **Logotipo de marca esportiva** nas meias do Rafa e na lingueta de um tênis, nas CENA_003, 016, 021 e 023. Foi removido na edição (retoque local nos quadros), e os originais ficam em `quadros/_arquivo_com_logo/`. Nas próximas gerações, pedir "plain white socks, unbranded plain sneakers".
- **Tela de vitória (CENA_023):** usa o selo em pílula do estúdio, sem o letreiro grande com contorno, para não lembrar telas de jogos conhecidos.
- Revisão do `revisor-conformidade` feita em 2026-12-02. Os itens acima já foram tratados.
- D12: sem Cristo Redentor (CENA_005 e CENA_014 foram refeitas) e sem asa-delta.
- Os carrinhos de praia não têm marca nem texto (CENA_009 e CENA_017 foram refeitas).
- Nas legendas aparece "biscoito", sem marca.
