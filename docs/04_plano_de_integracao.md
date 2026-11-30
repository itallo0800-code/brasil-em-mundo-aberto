# Plano de integração

Todo gerador externo entra por um **adaptador** com a mesma interface (`estudio/adaptadores/base.py`). Trocar ou somar ferramentas não muda o resto do estúdio.

## Interface comum

| Método | Faz | Chama a rede? |
| --- | --- | --- |
| `preparar(ficha, prompt, negativo, tipo, formato)` | Monta o pedido a partir da ficha de cena | não |
| `estimar_custo(pedido)` | Devolve o custo estimado ou `None` (desconhecido) | não |
| `gerar(pedido, destino)` | Executa a geração, **só se autorizado** | depende do adaptador |
| `registrar(pedido, arquivos, destino)` | Salva prompt, data e arquivos gerados em JSON | não |

Proteções: `gerar()` levanta `GeracaoNaoAutorizada` quando o adaptador é pago e `pago_autorizado` está `false` em `config/geradores.json`. O comando `prompts` nunca executa adaptador pago; só mostra a estimativa.

## Situação das integrações (2026-11-30)

| Integração | Situação | Como entra |
| --- | --- | --- |
| Adaptador `manual` | Pronto | Exporta prompts em `.txt` e `.json` para colar em qualquer ferramenta. Custo zero. |
| Adaptador `generico` | Esqueleto desligado | Lê URL e credencial do `.env` pelos nomes em `config/geradores.json`. `_executar()` recusa de propósito até haver ferramenta escolhida. |
| Conectores Canva, Adobe e Figma | Conectados à conta Claude da direção | Usados pelo Claude em conversa (ex.: quadros de referência). Geração por eles pode consumir créditos: só com autorização caso a caso. Não fazem parte do código Python. |
| Geradores de vídeo por IA | Não escolhidos | Decisão D7. Nenhuma API é citada no código até a escolha e a confirmação da documentação oficial. |
| DaVinci Resolve | Pronto (exportação) | Ver abaixo. |

## Como adicionar uma ferramenta nova

1. A direção escolhe a ferramenta.
2. Confirmar na documentação **oficial**: endpoint, autenticação, limites, preço, termos de uso comercial do que é gerado e suporte a 9:16.
3. Registrar em `docs/decisoes/Dnn_<ferramenta>.md` com os links oficiais.
4. Copiar `estudio/adaptadores/generico.py` para `estudio/adaptadores/<ferramenta>.py` e implementar `_executar()` e `estimar_custo()` seguindo só a documentação oficial.
5. Cadastrar em `estudio/adaptadores/__init__.py` (`REGISTRO`) e em `config/geradores.json` com `pago_autorizado: false`.
6. Colocar a credencial no `.env` (nunca em outro arquivo) e o nome da variável em `.env.example`.
7. Testar com uma única cena, mostrando a estimativa de custo antes.

## DaVinci Resolve

O Resolve tem uma API de script em Python documentada no próprio programa (menu Help → Documentation → Developer, pasta `Scripting`, arquivo README).

**Caminho principal (qualquer versão):** `python -m estudio linha-do-tempo EP01` gera em `episodios/EP01/pos/`:
- `lista_de_planos.csv` — ordem, cena, duração e timecodes;
- `linha_do_tempo.edl` — EDL CMX 3600 com o nome da cena como nome do clipe;
- `linha_do_tempo.otio` — se o pacote opcional `opentimelineio` estiver instalado.

No Resolve: importe as mídias (nomeadas `CENA_001.mp4`, `CENA_002.mp4`...) e depois File → Import → Timeline, escolhendo o EDL ou o OTIO.

**Caminho opcional (a confirmar):** um script que cria o projeto e a linha do tempo direto pela API. Pelo que consta na documentação conhecida, rodar scripts **de fora** do Resolve é recurso da versão Studio; a versão gratuita roda scripts pelo console interno. A decisão D8 (qual versão a direção usa) define se este caminho será construído. Confirme no README de scripting da sua instalação antes.

A pós-produção está fora da Missão 001.
