"""Gancho do Claude Code (PostToolUse): valida o projeto depois de cada edição relevante.

Recebe pela entrada padrão o JSON do evento. Se a edição tocou numa pasta de conteúdo e a validação tiver erros,
devolve os erros na saída de erro com código 2, para o Claude Code ver e corrigir.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

PASTAS_VIGIADAS = {"episodios", "biblioteca", "config", "templates", "schemas"}


def main() -> int:
    try:
        evento = json.load(sys.stdin)
    except Exception:  # noqa: BLE001
        return 0
    caminho = (evento.get("tool_input") or {}).get("file_path")
    if not caminho:
        return 0
    from estudio.caminhos import ErroEstudio, encontrar_raiz
    from estudio.validacao import validar_projeto

    try:
        raiz = encontrar_raiz()
        rel = Path(caminho).resolve().relative_to(raiz)
    except (ErroEstudio, ValueError):
        return 0
    if not rel.parts or rel.parts[0] not in PASTAS_VIGIADAS:
        return 0
    geral, por_ep = validar_projeto(raiz)
    erros = geral.erros + [o for r in por_ep.values() for o in r.erros]
    if not erros:
        return 0
    print(f"Controle de qualidade: {len(erros)} erro(s) após editar {rel.as_posix()}:", file=sys.stderr)
    for o in erros[:20]:
        print(f"- [{o.checagem}] {o.arquivo}: {o.mensagem}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
