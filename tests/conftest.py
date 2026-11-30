import shutil
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))


@pytest.fixture
def projeto(tmp_path, monkeypatch):
    """Cópia temporária do projeto, sem episódios criados, para testar sem tocar nos arquivos reais."""
    destino = tmp_path / "projeto"
    shutil.copytree(
        RAIZ, destino,
        ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", ".pytest_cache", "*.png", "EP[0-9][0-9]_*", ".env"),
    )
    monkeypatch.setenv("BEMA_RAIZ", str(destino))
    return destino
