import json

import pytest

from estudio import adaptadores, prompts
from estudio.adaptadores import GeracaoNaoAutorizada
from estudio.caminhos import config
from estudio.episodios import novo_episodio
from estudio.resolve import linha_do_tempo
from tests.test_validacao import _ficha_valida


def test_prompt_inclui_personagem_camera_e_formato(projeto):
    prompt, negativo = prompts.montar(projeto, _ficha_valida(), "video")
    assert "short black faded hair" in prompt  # descrição fixa de PER_rafa
    assert "drone flying forward" in prompt
    assert "9:16" in prompt
    assert "watermark" in negativo


def test_adaptador_manual_grava_arquivos(projeto, tmp_path):
    ad = adaptadores.carregar("manual", projeto, config(projeto, "geradores"))
    ficha = _ficha_valida()
    pedido = ad.preparar(ficha, *prompts.montar(projeto, ficha), "imagem", {"proporcao": "9:16"})
    assert ad.estimar_custo(pedido) == 0
    arquivos = ad.gerar(pedido, tmp_path / "saida")
    assert all(a.exists() for a in arquivos)


def test_adaptador_generico_recusa_sem_autorizacao(projeto, tmp_path):
    ad = adaptadores.carregar("generico", projeto, config(projeto, "geradores"))
    ficha = _ficha_valida()
    pedido = ad.preparar(ficha, "p", "n", "imagem", {})
    assert ad.estimar_custo(pedido) is None
    with pytest.raises(GeracaoNaoAutorizada):
        ad.gerar(pedido, tmp_path)


def test_adaptador_generico_nao_inventa_api_mesmo_autorizado(projeto, tmp_path):
    cfg = config(projeto, "geradores")
    cfg["adaptadores"]["generico"]["pago_autorizado"] = True
    ad = adaptadores.carregar("generico", projeto, cfg)
    with pytest.raises(NotImplementedError):
        ad.gerar(ad.preparar(_ficha_valida(), "p", "n", "imagem", {}), tmp_path)


def test_linha_do_tempo_timecodes(projeto):
    pasta = novo_episodio(projeto, "RJ")
    a, b = _ficha_valida(cid="CENA_001"), _ficha_valida(cid="CENA_002")
    b["duracao_s"] = 2.5
    for f in (a, b):
        (pasta / "cenas" / f"{f['id']}.json").write_text(json.dumps(f), encoding="utf-8")
    saidas = linha_do_tempo.gerar(pasta, fps=30)
    edl = (pasta / "pos" / "linha_do_tempo.edl").read_text(encoding="utf-8")
    assert "01:00:00:00 01:00:03:00" in edl
    assert "01:00:03:00 01:00:05:15" in edl
    assert "* FROM CLIP NAME: CENA_002" in edl
    assert any(s.suffix == ".csv" for s in saidas)


def test_timecode():
    assert linha_do_tempo.timecode(30 * 3600 + 45, 30) == "01:00:01:15"
