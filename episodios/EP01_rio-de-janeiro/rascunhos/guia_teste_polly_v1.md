# Guia do teste de vozes na Amazon Polly (v1)

- **Autorização:** criação de conta gratuita aprovada por Jasiele Ferreira em 2026-11-30. Só teste para avaliação, dentro da cota grátis. Nada pago.
- **Quem faz o cadastro:** a própria Jasiele. A AWS pede e-mail, cartão e verificação por telefone, que são dados pessoais dela. O Claude não cria a conta e nunca recebe senha, cartão ou chave pelo chat.
- **Custo esperado:** US$ 0. O teste inteiro tem menos de 3 mil caracteres, e a cota grátis da Polly (página de preços lida em 2026-11-30) é de 100 mil caracteres por mês no motor Generative e 1 milhão no Neural, nos primeiros 12 meses. A mesma página diz que contas novas recebem até US$ 200 em créditos do nível gratuito; as regras do nível gratuito para contas novas podem ter mudado, então confira na tela de cadastro qual plano está sendo oferecido.

## 1. Criar a conta com proteção contra gasto
1. Criar a conta em aws.amazon.com (botão de criar conta), escolhendo o plano **gratuito (Free)** e não o pago, se a AWS oferecer os dois.
2. Logo depois, no console, abrir **Billing and Cost Management > Budgets** e criar um orçamento de **US$ 1,00** com alerta por e-mail. O orçamento **só avisa, não bloqueia** cobranças; por isso o teste fica restrito às falas abaixo.
3. Abrir o serviço **Amazon Polly** no console. A tela **Text-to-Speech** permite digitar o texto, escolher idioma, voz e motor, ouvir e baixar o MP3.

## 2. Configuração de cada teste
Idioma: **Portuguese, Brazilian**. Gere cada fala em cada voz da tabela e baixe o MP3 com o nome indicado.

| Personagem | Voz | Motor | Nome do arquivo |
| --- | --- | --- | --- |
| Rafa | Thiago | Neural | `teste_voz_rafa_thiago_<n>.mp3` |
| Luana | Camila | Generative | `teste_voz_luana_camila_<n>.mp3` |
| Luana | Carolina | Generative | `teste_voz_luana_carolina_<n>.mp3` |
| Dudu | Leo | Generative | `teste_voz_dudu_leo_<n>.mp3` |
| Ambulante | Ricardo | Standard | `teste_voz_ambulante_ricardo_<n>.mp3` |
| Ambulante | Thiago | Neural (comparação) | `teste_voz_ambulante_thiago_<n>.mp3` |

`<n>` é o número da fala na lista abaixo. O Ricardo só existe no motor Standard, de qualidade menor; por isso o ambulante também é testado com uma voz Neural, para que ele não fique com a voz pior do elenco. Se uma voz não aparecer no motor indicado, o console mostra erro, não cobra nada: anote e siga.

## 3. Falas
**Rafa**
1. Partiu, Dudu!
2. Segura firme que eu conheço um atalho.
3. Nova região desbloqueada! Bora explorar?

**Luana**
1. Eu acho o caminho lá de cima!
2. Caraca, tá lá! Mas tá fechando!
3. Ninguém derruba esse mate!
4. Olha isso! Ninguém me falou desse lugar.
5. Nova região desbloqueada! Bora explorar?

**Dudu**
1. Pôr do sol sem mate com biscoito? Não dá.
2. Valeu, parceiro!
3. Deixa comigo, já combinei tudo com o pessoal da barraca.
4. Nova região desbloqueada! Bora explorar?

(A fala neutra do Dudu foi trocada: a anterior falava de comida, e a revisão de conformidade pediu que o humor dele não dependa de fome.)

**Ambulante**
1. Meu parceiro em São Conrado ainda tem!

## 4. Depois de gerar
- Ouça as falas de cada personagem em sequência, de olhos fechados, e dê nota com a tabela da seção 4 de `testes_de_voz_v2.md`.
- Os MP3 são de teste e **não vão para o vídeo publicado** sem nova decisão sobre uso comercial (os termos da Polly para uso comercial ainda não foram verificados).
- Para eu ouvir junto e organizar a avaliação, envie os MP3 aqui no projeto. Eles ficam fora do Git.
- Se quiser que eu gere os testes direto, sem você clicar fala por fala, isso pede uma chave de acesso com permissão **só** de `polly:SynthesizeSpeech`, que você grava nas configurações do ambiente do projeto. **Nunca cole chave, senha ou cartão no chat.** Esse caminho precisa de nova aprovação sua antes de eu usar a chave, e prefiro seguir por ele só depois do primeiro teste manual.
