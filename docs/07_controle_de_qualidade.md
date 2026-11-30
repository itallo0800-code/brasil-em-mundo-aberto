# Controle de qualidade

`python -m estudio validar` roda todas as checagens. **Erros** bloqueiam o avanço de etapa e fazem o comando terminar com código 1; **avisos** só aparecem no relatório. Cada episódio ganha um relatório em `episodios/<EP>/qc/relatorio.md`.

O Claude Code também roda a validação automaticamente depois de editar arquivos em `episodios/`, `biblioteca/`, `config/`, `templates/` ou `schemas/` (gancho em `.claude/settings.json` → `estudio/gancho.py`).

## Checagens

| Checagem | O que verifica | Nível |
| --- | --- | --- |
| `estrutura` | Arquivos e pastas obrigatórios do projeto e de cada episódio | erro |
| `json` | Todo JSON é legível | erro |
| `config` | Formato 9:16; catálogo com 27 episódios sem repetição | erro |
| `nomes` | Nomes sem acento/espaço; `EPnn_slug`; `CENA_nnn.json` | erro |
| `schema` | Fichas de cena, episódios e personagens passam no JSON Schema | erro |
| `referencias_cruzadas` | Personagens existem; id bate com o arquivo; storyboard e fichas se correspondem | erro |
| `secoes_obrigatorias` | Títulos `##` do modelo presentes; `[PREENCHER]` vira erro quando a etapa é aprovada | erro / aviso |
| `aprovacoes` | Cada etapa que exige aprovação está registrada; geração bloqueada nesta missão | erro |
| `termos_proibidos` | Marcas e franquias protegidas em episódios, biblioteca e modelos | erro |
| `credenciais` | Padrões de chave/token em qualquer arquivo; `.env` no `.gitignore`; `.env.example` sem valores | erro |
| `duracao` | Soma das cenas dentro de 60–90 s (± tolerância) | aviso |
| `formato` | Imagens de `referencias/` e `geracoes/` em 9:16 | aviso |
| `fontes_e_licencas` | Imagens de referência listadas em `referencias/fontes.md` | aviso |
| `geradores` | Adaptador pago com `pago_autorizado=true` | aviso |

## Ajustes sem mexer em código

Em `config/qualidade.json`: `termos_proibidos`, `padroes_credencial`, `tolerancia_duracao_s`, `tolerancia_proporcao`, `secoes_obrigatorias`, pastas varridas e ignoradas.

## Testes

`pytest` roda os testes de `tests/`, que criam cópias temporárias do projeto e confirmam que cada checagem pega o problema que deveria (termo proibido, credencial, ficha inválida, aprovação ausente etc.).
