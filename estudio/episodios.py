"""Criação de episódios, avanço de etapas e painel de status."""

from __future__ import annotations

import copy
import shutil
from datetime import date
from pathlib import Path

from estudio.caminhos import ErroEstudio, config, gravar_json, ler_json
from estudio.validacao import validar_episodio

MODELOS_DOC = {
    "01_briefing.md": "briefing_regional.md",
    "02_roteiro.md": "roteiro.md",
    "03_storyboard.md": "storyboard.md",
}


def _item_catalogo(raiz: Path, chave: str) -> dict:
    chave = chave.upper()
    for item in config(raiz, "episodios")["episodios"]:
        if chave in (item["id"], item["uf"]):
            return item
    raise ErroEstudio(f"'{chave}' não é um id (EPnn) nem uma UF do catálogo config/episodios.json.")


def _substituir(texto: str, valores: dict) -> str:
    for chave, valor in valores.items():
        texto = texto.replace("{{" + chave + "}}", str(valor))
    return texto


def novo_episodio(raiz: Path, chave: str) -> Path:
    """Cria a pasta do episódio a partir de episodios/_modelo e templates/. Nunca sobrescreve uma pasta existente."""
    item = _item_catalogo(raiz, chave)
    destino = raiz / "episodios" / item["pasta"]
    if destino.exists():
        raise ErroEstudio(f"{destino.relative_to(raiz)} já existe. Nada foi alterado.")
    projeto = config(raiz, "projeto")
    valores = {
        "EP": item["id"], "UF": item["uf"], "ESTADO": item["estado"], "REGIAO": item.get("regiao", ""),
        "TITULO": item["titulo_provisorio"], "DATA": date.today().isoformat(),
        "VERSAO_IDENTIDADE": projeto["versao_identidade_visual"], "VERSAO_BIBLIA": projeto["versao_biblia_cinematografica"],
    }
    shutil.copytree(raiz / "episodios" / "_modelo", destino, ignore=shutil.ignore_patterns("LEIA-ME.md"))
    ep_json = destino / "episodio.json"
    ep_json.write_text(_substituir(ep_json.read_text(encoding="utf-8"), valores), encoding="utf-8")
    dados = ler_json(ep_json)
    dados["duracao_alvo_s"] = projeto["duracao_alvo_s"]["max"] - 15
    dados["historico"] = [{"data": valores["DATA"], "evento": "episódio criado", "status": "rascunho"}]
    gravar_json(ep_json, dados)
    for doc, modelo in MODELOS_DOC.items():
        texto = (raiz / "templates" / modelo).read_text(encoding="utf-8")
        (destino / doc).write_text(_substituir(texto, valores), encoding="utf-8")
    (destino / "referencias" / "fontes.md").write_text(
        f"# Fontes das referências — {item['id']} {item['estado']}\n\n"
        "| Arquivo | Origem (URL ou autor) | Licença | Data |\n| --- | --- | --- | --- |\n",
        encoding="utf-8",
    )
    return destino


def avancar(raiz: Path, ep_id: str, novo_estado: str, aprovado_por: str | None = None, observacao: str = ""):
    """Avança um episódio uma etapa, registrando a aprovação. Recusa se a validação do novo estado tiver erros."""
    item = _item_catalogo(raiz, ep_id)
    pasta = raiz / "episodios" / item["pasta"]
    if not pasta.exists():
        raise ErroEstudio(f"{item['id']} ainda não foi criado. Use: python -m estudio novo-episodio {item['uf']}")
    projeto = config(raiz, "projeto")
    estados = projeto["estados_do_fluxo"]
    if novo_estado not in estados:
        raise ErroEstudio(f"Estado desconhecido '{novo_estado}'. Estados: {', '.join(estados)}")
    ep_json = pasta / "episodio.json"
    atual = ler_json(ep_json)
    i_atual, i_novo = estados.index(atual["status"]), estados.index(novo_estado)
    if i_novo != i_atual + 1:
        raise ErroEstudio(f"Só é possível avançar uma etapa por vez: de '{atual['status']}' para '{estados[i_atual + 1] if i_atual + 1 < len(estados) else '-'}'.")
    if i_novo >= estados.index("gerado") and not projeto.get("geracao_autorizada"):
        raise ErroEstudio("Etapas de geração não estão autorizadas nesta missão (config/projeto.json: geracao_autorizada=false).")
    exige = novo_estado in projeto["estados_que_exigem_aprovacao"]
    if exige and not (aprovado_por or "").strip():
        raise ErroEstudio(f"A etapa '{novo_estado}' exige aprovação. Use --aprovado-por \"Nome de quem aprovou\".")

    hoje = date.today().isoformat()
    novo = copy.deepcopy(atual)
    novo["status"] = novo_estado
    if exige:
        registro = {"etapa": novo_estado, "aprovado_por": aprovado_por.strip(), "data": hoje}
        if observacao:
            registro["observacao"] = observacao
        novo["aprovacoes"].append(registro)
    novo.setdefault("historico", []).append({"data": hoje, "evento": f"avançou para {novo_estado}", "status": novo_estado})

    resultado = validar_episodio(raiz, pasta, episodio_override=novo)
    if not resultado.ok:
        return False, resultado
    gravar_json(ep_json, novo)
    return True, resultado


def status(raiz: Path) -> list[dict]:
    linhas = []
    for item in config(raiz, "episodios")["episodios"]:
        pasta = raiz / "episodios" / item["pasta"]
        if pasta.exists() and (pasta / "episodio.json").is_file():
            ep = ler_json(pasta / "episodio.json")
            cenas = len(list((pasta / "cenas").glob("CENA_*.json")))
            linhas.append({**item, "status": ep.get("status", "?"), "criado": True, "cenas": cenas})
        else:
            linhas.append({**item, "status": "não criado", "criado": False, "cenas": 0})
    return linhas
