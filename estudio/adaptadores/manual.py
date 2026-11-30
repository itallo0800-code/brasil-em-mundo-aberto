"""Adaptador manual: exporta os prompts em texto e JSON para colar em qualquer ferramenta. Custo zero, sem rede."""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from estudio.adaptadores.base import GeradorBase, Pedido


class AdaptadorManual(GeradorBase):
    nome = "manual"

    @property
    def pago(self) -> bool:
        return False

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

    def estimar_custo(self, pedido: Pedido) -> float:
        return 0.0

    def _executar(self, pedido: Pedido, destino: Path) -> list[Path]:
        destino.mkdir(parents=True, exist_ok=True)
        txt = destino / f"{pedido.cena}_{pedido.tipo}.txt"
        partes = [
            f"{pedido.episodio} · {pedido.cena} · {pedido.tipo.upper()} · {pedido.proporcao} ({pedido.largura_px}x{pedido.altura_px})",
        ]
        if pedido.duracao_s:
            partes.append(f"Duração: {pedido.duracao_s:g} s")
        partes += ["", "PROMPT:", pedido.prompt, "", "PROMPT NEGATIVO:", pedido.prompt_negativo]
        if pedido.referencias:
            partes += ["", "IMAGENS DE REFERÊNCIA:", *pedido.referencias]
        txt.write_text("\n".join(partes) + "\n", encoding="utf-8")
        js = destino / f"{pedido.cena}_{pedido.tipo}.json"
        js.write_text(json.dumps(asdict(pedido), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return [txt, js]

    def registrar(self, pedido, arquivos, destino):  # o próprio JSON exportado já é o registro
        return arquivos[-1]
