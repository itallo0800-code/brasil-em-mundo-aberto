"""Adaptador genérico: esqueleto para uma ferramenta oficial ainda não escolhida (decisão D7).

Este arquivo NÃO conhece nenhuma API real de propósito. Para integrar uma ferramenta:
1. Confirme a documentação oficial da API, os termos de uso comercial e o preço.
2. Registre a escolha em docs/decisoes/.
3. Copie este arquivo para estudio/adaptadores/<ferramenta>.py e implemente _executar() e estimar_custo()
   seguindo SOMENTE a documentação oficial.
4. Cadastre o adaptador em estudio/adaptadores/__init__.py e em config/geradores.json (pago_autorizado=false).
"""

from __future__ import annotations

from pathlib import Path

from estudio.adaptadores.base import GeradorBase, Pedido
from estudio.caminhos import ler_env


class AdaptadorGenerico(GeradorBase):
    nome = "generico"

    def preparar(self, ficha: dict, prompt: str, negativo: str, tipo: str, formato: dict) -> Pedido:
        return Pedido(
            episodio=ficha["episodio"],
            cena=ficha["id"],
            tipo=tipo,
            prompt=prompt,
            prompt_negativo=negativo,
            proporcao=formato.get("proporcao", "9:16"),
            largura_px=formato.get("largura_px", 1080),
            altura_px=formato.get("altura_px", 1920),
            duracao_s=ficha.get("duracao_s") if tipo == "video" else None,
            referencias=[r["arquivo"] for r in ficha.get("referencias", [])],
        )

    def estimar_custo(self, pedido: Pedido) -> float | None:
        return None  # desconhecido até existir uma ferramenta escolhida e documentada

    def credenciais_configuradas(self) -> bool:
        env = ler_env(self.raiz)
        return bool(env.get(self.cfg.get("variavel_url", ""))) and bool(env.get(self.cfg.get("variavel_credencial", "")))

    def _executar(self, pedido: Pedido, destino: Path) -> list[Path]:
        raise NotImplementedError(
            "Nenhuma ferramenta de geração foi escolhida e confirmada ainda (decisão D7). "
            "Use o adaptador 'manual' ou crie um adaptador específico a partir da documentação oficial."
        )
