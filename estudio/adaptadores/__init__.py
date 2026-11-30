"""Adaptadores de geração. Todos seguem a interface de base.GeradorBase."""

from estudio.adaptadores.base import GeracaoNaoAutorizada, GeradorBase, Pedido
from estudio.adaptadores.generico import AdaptadorGenerico
from estudio.adaptadores.manual import AdaptadorManual

REGISTRO = {"manual": AdaptadorManual, "generico": AdaptadorGenerico}


def carregar(nome: str, raiz, config_geradores: dict) -> GeradorBase:
    if nome not in REGISTRO:
        raise KeyError(f"adaptador desconhecido: {nome}. Disponíveis: {', '.join(REGISTRO)}")
    cfg = config_geradores.get("adaptadores", {}).get(nome, {})
    return REGISTRO[nome](raiz, cfg)


__all__ = ["GeradorBase", "Pedido", "GeracaoNaoAutorizada", "AdaptadorManual", "AdaptadorGenerico", "carregar"]
