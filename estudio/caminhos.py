"""Localização da raiz do projeto e leitura de arquivos de configuração."""

from __future__ import annotations

import json
import os
from pathlib import Path


class ErroEstudio(Exception):
    """Erro com mensagem amigável para a linha de comando."""


def encontrar_raiz(inicio: Path | None = None) -> Path:
    """Sobe a partir de `inicio` (ou da pasta atual) até achar CLAUDE.md + config/projeto.json."""
    if os.environ.get("BEMA_RAIZ"):
        return Path(os.environ["BEMA_RAIZ"]).resolve()
    atual = (inicio or Path.cwd()).resolve()
    for pasta in [atual, *atual.parents]:
        if (pasta / "CLAUDE.md").is_file() and (pasta / "config" / "projeto.json").is_file():
            return pasta
    raise ErroEstudio("Não encontrei a raiz do projeto (CLAUDE.md + config/projeto.json). Rode o comando dentro da pasta do projeto.")


def ler_json(caminho: Path):
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def gravar_json(caminho: Path, dados) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
        f.write("\n")


def config(raiz: Path, nome: str):
    return ler_json(raiz / "config" / f"{nome}.json")


def ler_env(raiz: Path) -> dict[str, str]:
    """Lê o arquivo .env (se existir) sem dependências externas. Variáveis do sistema têm prioridade."""
    valores: dict[str, str] = {}
    arquivo = raiz / ".env"
    if arquivo.is_file():
        for linha in arquivo.read_text(encoding="utf-8").splitlines():
            linha = linha.strip()
            if not linha or linha.startswith("#") or "=" not in linha:
                continue
            chave, valor = linha.split("=", 1)
            valores[chave.strip()] = valor.strip().strip('"').strip("'")
    for chave in list(valores):
        if chave in os.environ:
            valores[chave] = os.environ[chave]
    return valores


def pasta_episodio(raiz: Path, ep_id: str) -> Path:
    for item in config(raiz, "episodios")["episodios"]:
        if item["id"] == ep_id.upper():
            return raiz / "episodios" / item["pasta"]
    raise ErroEstudio(f"Episódio {ep_id} não está no catálogo config/episodios.json.")
