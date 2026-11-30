# Instalação

Tudo aqui é gratuito.

## 1. Programas

| Programa | Versão | Onde obter |
| --- | --- | --- |
| Python | 3.10 ou mais novo | python.org (no Windows, marque "Add Python to PATH") |
| Git | qualquer recente | git-scm.com |
| Claude Code | atual | instruções oficiais em code.claude.com |
| DaVinci Resolve | gratuito ou Studio | blackmagicdesign.com (só para a pós-produção) |

## 2. Baixar o projeto

```bash
git clone <endereço do repositório privado>
cd brasil-em-mundo-aberto
```

## 3. Ambiente Python

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Opcional, para exportar OTIO para o DaVinci: `pip install opentimelineio`.

## 4. Credenciais (só quando houver gerador escolhido)

```bash
cp .env.example .env     # Windows: copy .env.example .env
```
Preencha o `.env` **somente no seu computador**. Ele está no `.gitignore` e o Claude Code está configurado para não lê-lo.

## 5. Conferir a instalação

```bash
python -m estudio validar --tudo   # esperado: "TOTAL: 0 erro(s). Estrutura válida."
pytest                             # esperado: todos os testes passando
python -m estudio status           # painel dos 27 episódios
```

## 6. Abrir no Claude Code

Abra o terminal na pasta do projeto e rode `claude`. Ele lê o `CLAUDE.md`, as Skills de `.claude/skills/` e os subagentes de `.claude/agents/`. Para conferir, peça: "liste as skills e subagentes do projeto".

## Problemas comuns

| Sintoma | Solução |
| --- | --- |
| `python` não encontrado | Use `python3` (macOS/Linux) ou reinstale o Python marcando "Add to PATH" |
| `No module named jsonschema` | Ative o ambiente (`.venv`) e rode `pip install -r requirements.txt` |
| "Não encontrei a raiz do projeto" | Rode os comandos dentro da pasta `brasil-em-mundo-aberto` |
| PowerShell bloqueia `Activate.ps1` | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
