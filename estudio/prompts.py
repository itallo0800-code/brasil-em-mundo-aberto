"""Monta os prompts de cada cena a partir da ficha, da biblioteca e da bíblia cinematográfica."""

from __future__ import annotations

from pathlib import Path

from estudio.caminhos import ler_json

ENQUADRAMENTO_EN = {
    "plano_aereo": "aerial establishing shot", "plano_geral": "wide shot", "plano_conjunto": "full group shot",
    "plano_medio": "medium shot", "plano_americano": "cowboy shot", "primeiro_plano": "medium close-up",
    "close": "close-up", "detalhe": "extreme close-up detail", "ponto_de_vista": "point of view shot",
}
MOVIMENTO_EN = {
    "fixo": "static camera", "panoramica": "slow pan", "inclinacao": "slow tilt", "travelling_frente": "slow dolly in",
    "travelling_tras": "slow dolly out", "travelling_lateral": "lateral tracking shot", "orbita": "slow orbit around the subject",
    "drone_subida": "drone rising", "drone_descida": "drone descending", "drone_avanco": "drone flying forward",
    "grua": "crane shot", "camera_na_mao_suave": "smooth handheld", "acompanhamento_veiculo": "tracking shot following the vehicle",
}
LUZ_EN = {
    "amanhecer": "sunrise, soft pink and orange light, light mist", "manha": "clean morning light",
    "meio_dia": "midday sun, hard shadows", "hora_dourada": "golden hour, warm orange and amber light, long shadows",
    "hora_azul": "blue hour, deep blue sky, city lights on", "noite": "night, purple and violet neon, wet reflective asphalt",
}
CLIMA_EN = {
    "ceu_limpo": "clear sky", "poucas_nuvens": "scattered clouds", "nublado": "overcast",
    "chuva": "rain", "pos_chuva": "after the rain, wet streets", "neblina": "fog",
}


def _base(raiz: Path, nome: str) -> str:
    arquivo = raiz / "biblioteca" / "prompts_base" / f"{nome}.txt"
    return arquivo.read_text(encoding="utf-8").strip() if arquivo.is_file() else ""


def descricao_personagem(raiz: Path, pid: str) -> str:
    ficha = raiz / "biblioteca" / "personagens" / pid / "ficha.json"
    return ler_json(ficha)["descricao_fixa_prompt"] if ficha.is_file() else pid


def montar(raiz: Path, ficha: dict, tipo: str = "imagem") -> tuple[str, str]:
    """Devolve (prompt, prompt_negativo). Um prompt escrito na ficha tem prioridade sobre o montado."""
    escrito = ficha.get("prompts", {}).get(tipo, "").strip()
    negativo = ", ".join(x for x in [_base(raiz, "negativo"), ficha.get("prompts", {}).get("negativo", "").strip()] if x)
    if escrito:
        return escrito, negativo

    loc = ficha["locacao"]
    cam = ficha["camera"]
    luz = ficha["luz"]
    personagens = []
    for p in ficha.get("personagens", []):
        desc = descricao_personagem(raiz, p["id"])
        if p.get("item_regional"):
            desc += f", wearing {p['item_regional']}"
        if p.get("acao"):
            desc += f", {p['acao']}"
        personagens.append(desc)

    partes = [
        _base(raiz, "estilo"),
        f"location: {loc['nome']}, {loc['cidade']}, Brazil — {loc['descricao']}",
        *personagens,
        f"action: {ficha['acao']}",
        f"{ENQUADRAMENTO_EN.get(cam['enquadramento'], cam['enquadramento'])}, {cam['lente_mm']}mm lens",
        LUZ_EN.get(luz["horario"], luz["horario"]) + ", " + CLIMA_EN.get(luz["clima"], luz["clima"]),
        _base(raiz, "formato"),
    ]
    if tipo == "video":
        partes[0] = partes[0].replace("cinematic still", "cinematic shot")  # D15
        partes.insert(5, f"camera movement: {MOVIMENTO_EN.get(cam['movimento'], cam['movimento'])}, natural and continuous")
        partes.append(f"duration {ficha['duracao_s']:g} seconds")
    return ", ".join(p for p in partes if p), negativo
