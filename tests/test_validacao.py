import json

from estudio.episodios import avancar, novo_episodio
from estudio.validacao import validar_episodio, validar_projeto


def _erros(raiz):
    geral, por_ep = validar_projeto(raiz)
    return geral.erros + [o for r in por_ep.values() for o in r.erros]


def _ficha_valida(ep="EP01", cid="CENA_001"):
    return {
        "id": cid, "episodio": ep, "versao": 1, "status": "rascunho", "bloco": "gancho", "duracao_s": 3,
        "locacao": {"nome": "Mirante", "cidade": "Rio de Janeiro", "descricao": "Vista da baía ao entardecer"},
        "luz": {"horario": "hora_dourada", "clima": "poucas_nuvens"},
        "camera": {"enquadramento": "plano_aereo", "lente_mm": 16, "movimento": "drone_avanco"},
        "personagens": [{"id": "PER_rafa"}], "acao": "A câmera revela a cidade",
        "prompts": {"imagem": "", "video": "", "negativo": ""}, "referencias": [], "aprovacoes": [],
    }


def test_projeto_limpo_nao_tem_erros(projeto):
    assert _erros(projeto) == []


def test_novo_episodio_valido_e_nao_sobrescreve(projeto):
    pasta = novo_episodio(projeto, "RJ")
    assert pasta.name == "EP01_rio-de-janeiro"
    assert validar_episodio(projeto, pasta).ok
    try:
        novo_episodio(projeto, "EP01")
        assert False, "deveria recusar pasta existente"
    except Exception as e:
        assert "já existe" in str(e)


def test_termo_proibido_e_bloqueado(projeto):
    pasta = novo_episodio(projeto, "SP")
    roteiro = pasta / "02_roteiro.md"
    roteiro.write_text(roteiro.read_text(encoding="utf-8") + "\nIgual ao GTA!\n", encoding="utf-8")
    assert any(o.checagem == "termos_proibidos" for o in _erros(projeto))


def test_credencial_e_bloqueada(projeto):
    (projeto / "biblioteca" / "nota.txt").write_text("chave = sk-" + "a" * 30, encoding="utf-8")
    assert any(o.checagem == "credenciais" for o in _erros(projeto))


def test_env_exemplo_com_valor_e_bloqueado(projeto):
    (projeto / ".env.example").write_text("GERADOR_GENERICO_CHAVE=abc\n", encoding="utf-8")
    assert any(o.checagem == "credenciais" for o in _erros(projeto))


def test_ficha_fora_do_schema_e_bloqueada(projeto):
    pasta = novo_episodio(projeto, "RJ")
    ficha = _ficha_valida()
    ficha["camera"]["movimento"] = "zoom_maluco"
    (pasta / "cenas" / "CENA_001.json").write_text(json.dumps(ficha), encoding="utf-8")
    assert any(o.checagem == "schema" for o in validar_episodio(projeto, pasta).erros)


def test_personagem_inexistente_e_bloqueado(projeto):
    pasta = novo_episodio(projeto, "RJ")
    ficha = _ficha_valida()
    ficha["personagens"] = [{"id": "PER_fantasma"}]
    (pasta / "cenas" / "CENA_001.json").write_text(json.dumps(ficha), encoding="utf-8")
    assert any(o.checagem == "referencias_cruzadas" for o in validar_episodio(projeto, pasta).erros)


def test_avancar_exige_aprovacao_e_briefing_preenchido(projeto):
    pasta = novo_episodio(projeto, "RJ")
    try:
        avancar(projeto, "EP01", "briefing_aprovado")
        assert False, "deveria exigir --aprovado-por"
    except Exception as e:
        assert "exige aprovação" in str(e)
    ok, res = avancar(projeto, "EP01", "briefing_aprovado", "Teste")
    assert not ok  # briefing ainda tem [PREENCHER]
    briefing = pasta / "01_briefing.md"
    briefing.write_text(briefing.read_text(encoding="utf-8").replace("[PREENCHER", "[ok"), encoding="utf-8")
    ok, res = avancar(projeto, "EP01", "briefing_aprovado", "Teste")
    assert ok, res.texto()
    dados = json.loads((pasta / "episodio.json").read_text(encoding="utf-8"))
    assert dados["status"] == "briefing_aprovado"
    assert dados["aprovacoes"][0]["aprovado_por"] == "Teste"


def test_nao_pula_etapas(projeto):
    novo_episodio(projeto, "RJ")
    try:
        avancar(projeto, "EP01", "roteiro_aprovado", "Teste")
        assert False
    except Exception as e:
        assert "uma etapa por vez" in str(e)


def test_status_editado_a_mao_sem_aprovacao_e_erro(projeto):
    pasta = novo_episodio(projeto, "RJ")
    ep = json.loads((pasta / "episodio.json").read_text(encoding="utf-8"))
    ep["status"] = "roteiro_aprovado"
    (pasta / "episodio.json").write_text(json.dumps(ep), encoding="utf-8")
    assert any(o.checagem == "aprovacoes" for o in validar_episodio(projeto, pasta).erros)


def test_storyboard_e_fichas_se_correspondem(projeto):
    pasta = novo_episodio(projeto, "RJ")
    (pasta / "cenas" / "CENA_002.json").write_text(json.dumps(_ficha_valida(cid="CENA_002")), encoding="utf-8")
    msgs = [o.mensagem for o in validar_episodio(projeto, pasta).erros]
    assert any("CENA_001 está no storyboard" in m for m in msgs)
    assert any("ficha sem linha" in m for m in msgs)
