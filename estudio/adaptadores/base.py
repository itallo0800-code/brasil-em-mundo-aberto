"""Interface comum dos adaptadores de geração de imagem e vídeo.

Regras (ver CLAUDE.md):
- Nenhum adaptador chama serviço pago sem `pago_autorizado: true` em config/geradores.json.
- Antes de gerar, a estimativa de custo precisa ser mostrada e aprovada.
- Credenciais vêm só do .env, pelo NOME da variável indicado na configuração.
"""

from __future__ import annotations

import json
from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path


class GeracaoNaoAutorizada(RuntimeError):
    """Levantada quando um adaptador pago tenta gerar sem autorização."""


@dataclass
class Pedido:
    episodio: str
    cena: str
    tipo: str  # "imagem" ou "video"
    prompt: str
    prompt_negativo: str
    proporcao: str = "9:16"
    largura_px: int = 1080
    altura_px: int = 1920
    duracao_s: float | None = None
    referencias: list[str] = field(default_factory=list)
    extras: dict = field(default_factory=dict)


class GeradorBase(ABC):
    nome = "base"

    def __init__(self, raiz: Path, cfg: dict):
        self.raiz = Path(raiz)
        self.cfg = cfg or {}

    @property
    def pago(self) -> bool:
        return bool(self.cfg.get("pago", True))

    @property
    def autorizado(self) -> bool:
        return (not self.pago) or bool(self.cfg.get("pago_autorizado", False))

    @abstractmethod
    def preparar(self, ficha: dict, prompt: str, negativo: str, tipo: str, formato: dict) -> Pedido:
        """Monta o pedido a partir da ficha de cena. Nunca faz chamada externa."""

    @abstractmethod
    def estimar_custo(self, pedido: Pedido) -> float | None:
        """Custo estimado na moeda da ferramenta, ou None se desconhecido."""

    @abstractmethod
    def _executar(self, pedido: Pedido, destino: Path) -> list[Path]:
        """Executa a geração de fato. Só é chamado por gerar() depois da checagem de autorização."""

    def gerar(self, pedido: Pedido, destino: Path) -> list[Path]:
        if not self.autorizado:
            raise GeracaoNaoAutorizada(
                f"O adaptador '{self.nome}' é pago e não está autorizado. "
                "Mostre a estimativa de custo, peça aprovação e só então ajuste pago_autorizado em config/geradores.json."
            )
        arquivos = self._executar(pedido, destino)
        self.registrar(pedido, arquivos, destino)
        return arquivos

    def registrar(self, pedido: Pedido, arquivos: list[Path], destino: Path) -> Path:
        destino.mkdir(parents=True, exist_ok=True)
        registro = destino / f"{pedido.cena}_{pedido.tipo}_registro.json"
        dados = {
            "adaptador": self.nome,
            "data": datetime.now().isoformat(timespec="seconds"),
            "pedido": asdict(pedido),
            "arquivos": [Path(a).name for a in arquivos],
        }
        registro.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return registro
