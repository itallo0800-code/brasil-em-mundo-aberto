"""Checagens do controle de qualidade. Cada função recebe a raiz do projeto e devolve um Resultado."""

from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

from jsonschema import Draft202012Validator

from estudio.caminhos import config, ler_json
from estudio.validacao.resultado import Resultado

ARQUIVOS_RAIZ = [
    "CLAUDE.md", "README.md", ".gitignore", ".env.example", "requirements.txt",
    "config/projeto.json", "config/episodios.json", "config/geradores.json", "config/qualidade.json",
    "docs/01_identidade_visual.md", "docs/02_biblia_cinematografica.md", "docs/03_personagens.md",
    "docs/04_plano_de_integracao.md", "docs/05_instalacao.md", "docs/06_guia_de_uso.md",
    "docs/07_controle_de_qualidade.md", "docs/08_direitos_e_conformidade.md", "docs/decisoes/README.md",
    "templates/briefing_regional.md", "templates/roteiro.md", "templates/storyboard.md", "templates/ficha_cena.json",
    "schemas/ficha_cena.schema.json", "schemas/episodio.schema.json", "schemas/personagem.schema.json",
    "biblioteca/prompts_base/estilo.txt", "biblioteca/prompts_base/negativo.txt", "biblioteca/prompts_base/formato.txt",
    "episodios/_modelo/episodio.json", "episodios/_modelo/LEIA-ME.md", ".claude/settings.json",
]
ARQUIVOS_EPISODIO = ["episodio.json", "01_briefing.md", "02_roteiro.md", "03_storyboard.md"]
PASTAS_EPISODIO = ["cenas", "referencias", "prompts", "geracoes", "pos", "qc"]
PASTAS_COM_NOMES_PADRONIZADOS = ["config", "docs", "templates", "schemas", "biblioteca", "episodios", "estudio", "tests"]
NOME_VALIDO = re.compile(r"^[a-z0-9_.\-]+$", re.IGNORECASE)
PLACEHOLDER = "[PREENCHER"
ESTADO_QUE_APROVA_DOC = {
    "01_briefing.md": "briefing_aprovado",
    "02_roteiro.md": "roteiro_aprovado",
    "03_storyboard.md": "storyboard_aprovado",
}


def _rel(raiz: Path, caminho: Path) -> str:
    return caminho.relative_to(raiz).as_posix()


def _ignorado(raiz: Path, caminho: Path, pastas: list[str]) -> bool:
    return any(parte in pastas for parte in caminho.relative_to(raiz).parts)


def _arquivos(raiz: Path, base: Path, ignoradas: list[str]):
    if not base.exists():
        return
    for caminho in sorted(base.rglob("*")):
        if caminho.is_file() and not _ignorado(raiz, caminho, ignoradas):
            yield caminho


def _ler_json_seguro(res: Resultado, raiz: Path, caminho: Path, checagem: str = "json"):
    try:
        return ler_json(caminho)
    except FileNotFoundError:
        res.erro(checagem, _rel(raiz, caminho), "arquivo não encontrado")
    except json.JSONDecodeError as e:
        res.erro(checagem, _rel(raiz, caminho), f"JSON inválido (linha {e.lineno}): {e.msg}")
    return None


def _validador(raiz: Path, nome: str) -> Draft202012Validator:
    return Draft202012Validator(ler_json(raiz / "schemas" / f"{nome}.schema.json"))


def _erros_schema(res: Resultado, raiz: Path, caminho: Path, dados, validador: Draft202012Validator) -> bool:
    erros = sorted(validador.iter_errors(dados), key=lambda e: list(e.path))
    for e in erros:
        local = "/".join(str(p) for p in e.path) or "(raiz)"
        res.erro("schema", _rel(raiz, caminho), f"{local}: {e.message}")
    return not erros


# ---------------------------------------------------------------- projeto


def checar_estrutura(raiz: Path) -> Resultado:
    res = Resultado()
    for rel in ARQUIVOS_RAIZ:
        if not (raiz / rel).is_file():
            res.erro("estrutura", rel, "arquivo obrigatório ausente")
    gitignore = raiz / ".gitignore"
    if gitignore.is_file() and ".env" not in gitignore.read_text(encoding="utf-8").split():
        res.erro("credenciais", ".gitignore", "o arquivo .env precisa estar no .gitignore")
    return res


def checar_config(raiz: Path) -> Resultado:
    res = Resultado()
    projeto = _ler_json_seguro(res, raiz, raiz / "config/projeto.json")
    catalogo = _ler_json_seguro(res, raiz, raiz / "config/episodios.json")
    geradores = _ler_json_seguro(res, raiz, raiz / "config/geradores.json")
    _ler_json_seguro(res, raiz, raiz / "config/qualidade.json")
    if projeto:
        fmt = projeto.get("formato", {})
        if fmt.get("proporcao") != "9:16" or fmt.get("largura_px", 0) * 16 != fmt.get("altura_px", 0) * 9:
            res.erro("config", "config/projeto.json", "o formato precisa ser 9:16 (ex.: 1080x1920)")
    if catalogo:
        eps = catalogo.get("episodios", [])
        ids = [e["id"] for e in eps]
        ufs = [e["uf"] for e in eps]
        if len(eps) != 27:
            res.erro("config", "config/episodios.json", f"o catálogo deve ter 27 episódios (tem {len(eps)})")
        if len(set(ids)) != len(ids) or len(set(ufs)) != len(ufs):
            res.erro("config", "config/episodios.json", "ids ou UFs repetidos no catálogo")
        for e in eps:
            if not re.fullmatch(r"EP\d{2}_[a-z0-9\-]+", e.get("pasta", "")):
                res.erro("nomes", "config/episodios.json", f"pasta fora do padrão EPnn_slug: {e.get('pasta')}")
    if geradores:
        for nome, ad in geradores.get("adaptadores", {}).items():
            if ad.get("pago") and ad.get("pago_autorizado"):
                res.aviso("geradores", "config/geradores.json",
                          f"adaptador '{nome}' está com pago_autorizado=true: confirme que houve aprovação de custo")
            for chave, valor in ad.items():
                if chave.startswith("variavel_") and valor and not re.fullmatch(r"[A-Z0-9_]+", str(valor)):
                    res.erro("credenciais", "config/geradores.json",
                             f"'{nome}.{chave}' deve conter só o NOME da variável do .env, nunca o valor")
    return res


def checar_schemas_e_modelos(raiz: Path) -> Resultado:
    res = Resultado()
    for nome in ["ficha_cena", "episodio", "personagem"]:
        caminho = raiz / "schemas" / f"{nome}.schema.json"
        dados = _ler_json_seguro(res, raiz, caminho)
        if dados is not None:
            try:
                Draft202012Validator.check_schema(dados)
            except Exception as e:  # noqa: BLE001
                res.erro("schema", _rel(raiz, caminho), f"schema inválido: {e}")
    modelo = raiz / "templates" / "ficha_cena.json"
    dados = _ler_json_seguro(res, raiz, modelo)
    if dados is not None and (raiz / "schemas/ficha_cena.schema.json").is_file():
        _erros_schema(res, raiz, modelo, dados, _validador(raiz, "ficha_cena"))
    return res


def ids_personagens(raiz: Path) -> set[str]:
    base = raiz / "biblioteca" / "personagens"
    return {p.name for p in base.iterdir() if (p / "ficha.json").is_file()} if base.exists() else set()


def checar_personagens(raiz: Path) -> Resultado:
    res = Resultado()
    base = raiz / "biblioteca" / "personagens"
    if not base.exists():
        res.erro("estrutura", "biblioteca/personagens", "pasta ausente")
        return res
    validador = _validador(raiz, "personagem")
    for pasta in sorted(p for p in base.iterdir() if p.is_dir()):
        ficha = pasta / "ficha.json"
        dados = _ler_json_seguro(res, raiz, ficha)
        if dados is None:
            continue
        _erros_schema(res, raiz, ficha, dados, validador)
        if dados.get("id") != pasta.name:
            res.erro("referencias_cruzadas", _rel(raiz, ficha), f"id '{dados.get('id')}' diferente do nome da pasta")
        for img in dados.get("imagens_referencia", []):
            if not (pasta / img).is_file():
                res.erro("referencias_cruzadas", _rel(raiz, ficha), f"imagem de referência não encontrada: {img}")
    return res


def checar_nomes(raiz: Path, ignoradas: list[str]) -> Resultado:
    res = Resultado()
    for pasta in PASTAS_COM_NOMES_PADRONIZADOS:
        base = raiz / pasta
        if not base.exists():
            continue
        for caminho in sorted(base.rglob("*")):
            if _ignorado(raiz, caminho, ignoradas):
                continue
            if not NOME_VALIDO.match(caminho.name):
                res.erro("nomes", _rel(raiz, caminho), "use só letras sem acento, números, '_', '-' e '.'")
    return res


def checar_termos_proibidos(raiz: Path, qualidade: dict) -> Resultado:
    res = Resultado()
    termos = qualidade.get("termos_proibidos", [])
    if not termos:
        return res
    padrao = re.compile(r"\b(" + "|".join(re.escape(t) for t in termos) + r")\b", re.IGNORECASE)
    ignorados = set(qualidade.get("arquivos_ignorados_termos", []))
    extensoes = set(qualidade.get("extensoes_texto", []))
    for pasta in qualidade.get("pastas_varridas_termos", []):
        for caminho in _arquivos(raiz, raiz / pasta, qualidade.get("pastas_ignoradas_na_varredura", [])):
            rel = _rel(raiz, caminho)
            if rel in ignorados or caminho.suffix.lower() not in extensoes:
                continue
            texto = caminho.read_text(encoding="utf-8", errors="ignore")
            for n, linha in enumerate(texto.splitlines(), 1):
                for m in padrao.finditer(linha):
                    res.erro("termos_proibidos", f"{rel}:{n}", f"termo protegido '{m.group(1)}' (ver docs/08_direitos_e_conformidade.md)")
    return res


def checar_credenciais(raiz: Path, qualidade: dict) -> Resultado:
    res = Resultado()
    padroes = [re.compile(p) for p in qualidade.get("padroes_credencial", [])]
    extensoes = set(qualidade.get("extensoes_texto", [])) | {""}
    ignoradas = qualidade.get("pastas_ignoradas_na_varredura", [])
    for caminho in _arquivos(raiz, raiz, ignoradas):
        nome = caminho.name
        if nome == ".env" or (nome.startswith(".env.") and nome != ".env.example"):
            continue  # o .env é o lugar certo das credenciais (e fica fora do Git)
        if caminho.suffix.lower() not in extensoes and nome not in {".env.example", ".gitignore"}:
            continue
        texto = caminho.read_text(encoding="utf-8", errors="ignore")
        for n, linha in enumerate(texto.splitlines(), 1):
            if any(p.search(linha) for p in padroes):
                res.erro("credenciais", f"{_rel(raiz, caminho)}:{n}", "possível credencial em arquivo versionado: mova para o .env")
    env_exemplo = raiz / ".env.example"
    if env_exemplo.is_file():
        for n, linha in enumerate(env_exemplo.read_text(encoding="utf-8").splitlines(), 1):
            linha = linha.strip()
            if linha and not linha.startswith("#") and "=" in linha and linha.split("=", 1)[1].strip():
                res.erro("credenciais", f".env.example:{n}", "o .env.example deve ter só os nomes das variáveis, com valores vazios")
    return res


# ---------------------------------------------------------------- episódio


def _secoes(texto: str) -> dict[str, str]:
    secoes, atual, buffer = {}, None, []
    for linha in texto.splitlines():
        if linha.startswith("## "):
            if atual is not None:
                secoes[atual] = "\n".join(buffer)
            atual, buffer = linha[3:].strip(), []
        elif atual is not None:
            buffer.append(linha)
    if atual is not None:
        secoes[atual] = "\n".join(buffer)
    return secoes


def _ordem(projeto: dict, estado: str) -> int:
    estados = projeto["estados_do_fluxo"]
    return estados.index(estado) if estado in estados else -1


def _ids_storyboard(texto: str) -> list[str]:
    return re.findall(r"^\|\s*(CENA_\d{3})\s*\|", texto, flags=re.MULTILINE)


def validar_episodio(raiz: Path, pasta: Path, episodio_override: dict | None = None) -> Resultado:
    """Valida uma pasta de episódio. `episodio_override` permite simular um novo estado antes de gravá-lo."""
    res = Resultado()
    projeto = config(raiz, "projeto")
    qualidade = config(raiz, "qualidade")
    rel_pasta = _rel(raiz, pasta)

    for nome in ARQUIVOS_EPISODIO:
        if not (pasta / nome).is_file():
            res.erro("estrutura", f"{rel_pasta}/{nome}", "arquivo obrigatório ausente")
    for nome in PASTAS_EPISODIO:
        if not (pasta / nome).is_dir():
            res.erro("estrutura", f"{rel_pasta}/{nome}/", "pasta obrigatória ausente")

    ep_arquivo = pasta / "episodio.json"
    episodio = episodio_override or (_ler_json_seguro(res, raiz, ep_arquivo) if ep_arquivo.is_file() else None)
    if episodio is None:
        return res
    _erros_schema(res, raiz, ep_arquivo, episodio, _validador(raiz, "episodio"))

    catalogo = {e["id"]: e for e in config(raiz, "episodios")["episodios"]}
    item = catalogo.get(episodio.get("id"))
    if not item:
        res.erro("referencias_cruzadas", _rel(raiz, ep_arquivo), f"episódio {episodio.get('id')} não está no catálogo")
    elif item["pasta"] != pasta.name:
        res.erro("nomes", rel_pasta, f"a pasta deveria se chamar {item['pasta']}")

    status = episodio.get("status", "rascunho")
    nivel_status = _ordem(projeto, status)

    # Aprovações: toda etapa com aprovação até o estado atual precisa estar registrada.
    aprovadas = {a.get("etapa") for a in episodio.get("aprovacoes", [])}
    for etapa in projeto["estados_que_exigem_aprovacao"]:
        if 0 <= _ordem(projeto, etapa) <= nivel_status and etapa not in aprovadas:
            res.erro("aprovacoes", _rel(raiz, ep_arquivo), f"estado '{status}' exige aprovação registrada da etapa '{etapa}'")
    if _ordem(projeto, "gerado") <= nivel_status and not projeto.get("geracao_autorizada"):
        res.erro("aprovacoes", _rel(raiz, ep_arquivo), "geração ainda não autorizada em config/projeto.json (geracao_autorizada=false)")

    # Personagens do episódio existem na biblioteca.
    biblioteca = ids_personagens(raiz)
    for pid in episodio.get("personagens", []):
        if pid not in biblioteca:
            res.erro("referencias_cruzadas", _rel(raiz, ep_arquivo), f"personagem {pid} não existe em biblioteca/personagens")

    # Seções obrigatórias e campos sem preencher.
    for nome, obrigatorias in qualidade.get("secoes_obrigatorias", {}).items():
        doc = pasta / nome
        if not doc.is_file():
            continue
        texto = doc.read_text(encoding="utf-8")
        secoes = _secoes(texto)
        for s in obrigatorias:
            if s not in secoes:
                res.erro("secoes_obrigatorias", f"{rel_pasta}/{nome}", f"falta a seção '## {s}'")
        pendentes = texto.count(PLACEHOLDER)
        if pendentes:
            etapa = ESTADO_QUE_APROVA_DOC.get(nome)
            msg = f"{pendentes} campo(s) [PREENCHER] sem preencher"
            if etapa and nivel_status >= _ordem(projeto, etapa):
                res.erro("secoes_obrigatorias", f"{rel_pasta}/{nome}", msg + f" (bloqueia '{etapa}')")
            else:
                res.aviso("secoes_obrigatorias", f"{rel_pasta}/{nome}", msg)

    # Fichas de cena.
    validador = _validador(raiz, "ficha_cena")
    fichas: dict[str, dict] = {}
    for arquivo in sorted((pasta / "cenas").glob("*")) if (pasta / "cenas").is_dir() else []:
        if arquivo.name == ".gitkeep":
            continue
        if not re.fullmatch(r"CENA_\d{3}\.json", arquivo.name):
            res.erro("nomes", _rel(raiz, arquivo), "fichas de cena se chamam CENA_nnn.json")
            continue
        dados = _ler_json_seguro(res, raiz, arquivo)
        if dados is None:
            continue
        _erros_schema(res, raiz, arquivo, dados, validador)
        if dados.get("id") != arquivo.stem:
            res.erro("referencias_cruzadas", _rel(raiz, arquivo), f"id '{dados.get('id')}' diferente do nome do arquivo")
        if dados.get("episodio") != episodio.get("id"):
            res.erro("referencias_cruzadas", _rel(raiz, arquivo), f"ficha aponta para {dados.get('episodio')}, mas está em {episodio.get('id')}")
        for p in dados.get("personagens", []):
            if p.get("id") not in biblioteca:
                res.erro("referencias_cruzadas", _rel(raiz, arquivo), f"personagem {p.get('id')} não existe na biblioteca")
        for ref in dados.get("referencias", []):
            if not (pasta / "referencias" / ref.get("arquivo", "")).is_file():
                res.aviso("fontes_e_licencas", _rel(raiz, arquivo), f"referência não encontrada em referencias/: {ref.get('arquivo')}")
        fichas[arquivo.stem] = dados

    # Storyboard x fichas.
    storyboard = pasta / "03_storyboard.md"
    if storyboard.is_file() and (fichas or nivel_status >= _ordem(projeto, "fichas_validas")):
        ids_sb = set(_ids_storyboard(storyboard.read_text(encoding="utf-8")))
        for cid in sorted(ids_sb - set(fichas)):
            res.erro("referencias_cruzadas", f"{rel_pasta}/03_storyboard.md", f"{cid} está no storyboard mas não tem ficha em cenas/")
        for cid in sorted(set(fichas) - ids_sb):
            res.erro("referencias_cruzadas", f"{rel_pasta}/cenas/{cid}.json", "ficha sem linha correspondente no storyboard")
    if nivel_status >= _ordem(projeto, "fichas_validas") and not fichas:
        res.erro("estrutura", f"{rel_pasta}/cenas/", f"estado '{status}' exige ao menos uma ficha de cena")

    # Duração.
    if fichas:
        total = sum(f.get("duracao_s", 0) for f in fichas.values())
        alvo = projeto["duracao_alvo_s"]
        tol = qualidade.get("tolerancia_duracao_s", 0)
        if not (alvo["min"] - tol <= total <= alvo["max"] + tol):
            res.aviso("duracao", rel_pasta, f"soma das cenas = {total:g}s; alvo {alvo['min']}–{alvo['max']}s (tolerância {tol}s)")

    # Formato 9:16 e fontes das referências.
    res.juntar(_checar_imagens(raiz, pasta, qualidade))
    return res


def _checar_imagens(raiz: Path, pasta: Path, qualidade: dict) -> Resultado:
    res = Resultado()
    try:
        from PIL import Image
    except ImportError:
        res.aviso("formato", _rel(raiz, pasta), "Pillow não instalado: checagem de 9:16 ignorada")
        return res
    extensoes = set(qualidade.get("extensoes_imagem", []))
    alvo = qualidade.get("proporcao_alvo", 9 / 16)
    tol = qualidade.get("tolerancia_proporcao", 0.01)
    fontes_md = pasta / "referencias" / "fontes.md"
    fontes = fontes_md.read_text(encoding="utf-8") if fontes_md.is_file() else ""
    for sub in ["referencias", "geracoes"]:
        base = pasta / sub
        if not base.is_dir():
            continue
        for img in sorted(base.rglob("*")):
            if img.suffix.lower() not in extensoes:
                continue
            try:
                with Image.open(img) as im:
                    largura, altura = im.size
            except Exception:  # noqa: BLE001
                res.erro("formato", _rel(raiz, img), "imagem ilegível ou corrompida")
                continue
            if abs(largura / altura - alvo) > tol:
                res.aviso("formato", _rel(raiz, img), f"{largura}x{altura} não é 9:16")
            if sub == "referencias" and img.name not in fontes:
                res.aviso("fontes_e_licencas", _rel(raiz, img), "imagem sem origem/licença em referencias/fontes.md")
    return res


def pastas_episodios(raiz: Path) -> list[Path]:
    base = raiz / "episodios"
    return sorted(p for p in base.iterdir() if p.is_dir() and re.match(r"EP\d{2}_", p.name)) if base.exists() else []


def validar_projeto(raiz: Path, apenas_episodio: Path | None = None) -> tuple[Resultado, dict[Path, Resultado]]:
    """Roda as checagens gerais e as de cada episódio. Devolve (resultado_geral, {pasta: resultado})."""
    geral = Resultado()
    geral.juntar(checar_estrutura(raiz))
    geral.juntar(checar_config(raiz))
    if not geral.ok and any(o.checagem == "json" for o in geral.erros):
        return geral, {}
    qualidade = config(raiz, "qualidade")
    ignoradas = qualidade.get("pastas_ignoradas_na_varredura", [])
    geral.juntar(checar_schemas_e_modelos(raiz))
    geral.juntar(checar_personagens(raiz))
    geral.juntar(checar_nomes(raiz, ignoradas))
    geral.juntar(checar_termos_proibidos(raiz, qualidade))
    geral.juntar(checar_credenciais(raiz, qualidade))
    por_episodio = {}
    for pasta in pastas_episodios(raiz):
        if apenas_episodio is None or pasta == apenas_episodio:
            por_episodio[pasta] = validar_episodio(raiz, pasta)
    return geral, por_episodio


def sem_acentos(texto: str) -> str:
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
