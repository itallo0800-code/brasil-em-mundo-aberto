"""Gera a lista de planos de um episódio para a pós-produção no DaVinci Resolve.

Saídas em episodios/<EP>/pos/:
- lista_de_planos.csv  — planilha com ordem, cena, duração e timecodes (abre em qualquer editor de planilhas)
- linha_do_tempo.edl   — EDL no formato CMX 3600, com o nome de cada cena como nome do clipe
- linha_do_tempo.otio  — somente se o pacote opcional `opentimelineio` estiver instalado

A importação de EDL e de OTIO no Resolve deve ser conferida na versão instalada (ver docs/04_plano_de_integracao.md).
Os clipes de mídia precisam ter o nome da cena (ex.: CENA_001.mp4) para o Resolve fazer a ligação.
"""

from __future__ import annotations

import csv
from pathlib import Path

from estudio.caminhos import ler_json


def timecode(quadros: int, fps: int) -> str:
    h, resto = divmod(quadros, fps * 3600)
    m, resto = divmod(resto, fps * 60)
    s, f = divmod(resto, fps)
    return f"{h:02d}:{m:02d}:{s:02d}:{f:02d}"


def carregar_cenas(pasta: Path) -> list[dict]:
    return [ler_json(p) for p in sorted((pasta / "cenas").glob("CENA_*.json"))]


def gerar(pasta: Path, fps: int = 30, inicio_horas: int = 1) -> list[Path]:
    cenas = carregar_cenas(pasta)
    if not cenas:
        raise ValueError("O episódio ainda não tem fichas de cena em cenas/.")
    destino = pasta / "pos"
    destino.mkdir(exist_ok=True)
    ep_id = cenas[0]["episodio"]
    inicio = inicio_horas * 3600 * fps

    planos, cursor = [], inicio
    for n, cena in enumerate(cenas, 1):
        quadros = round(cena["duracao_s"] * fps)
        planos.append({"ordem": n, "cena": cena["id"], "bloco": cena["bloco"], "duracao_s": cena["duracao_s"],
                       "quadros": quadros, "entrada": timecode(cursor, fps), "saida": timecode(cursor + quadros, fps),
                       "locacao": cena["locacao"]["nome"], "acao": cena["acao"]})
        cursor += quadros

    csv_path = destino / "lista_de_planos.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(planos[0]))
        w.writeheader()
        w.writerows(planos)

    edl = [f"TITLE: {ep_id}", "FCM: NON-DROP FRAME", ""]
    for p in planos:
        fonte_saida = timecode(p["quadros"], fps)
        edl.append(f"{p['ordem']:03d}  AX       V     C        00:00:00:00 {fonte_saida} {p['entrada']} {p['saida']}")
        edl.append(f"* FROM CLIP NAME: {p['cena']}")
        edl.append("")
    edl_path = destino / "linha_do_tempo.edl"
    edl_path.write_text("\n".join(edl), encoding="utf-8")
    saidas = [csv_path, edl_path]

    try:
        import opentimelineio as otio  # opcional
    except ImportError:
        return saidas
    linha = otio.schema.Timeline(name=ep_id)
    trilha = otio.schema.Track(name="V1")
    linha.tracks.append(trilha)
    for p in planos:
        intervalo = otio.opentime.TimeRange(otio.opentime.RationalTime(0, fps), otio.opentime.RationalTime(p["quadros"], fps))
        trilha.append(otio.schema.Clip(name=p["cena"], source_range=intervalo))
    otio_path = destino / "linha_do_tempo.otio"
    otio.adapters.write_to_file(linha, str(otio_path))
    saidas.append(otio_path)
    return saidas
