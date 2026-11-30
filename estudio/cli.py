"""Linha de comando do estúdio: python -m estudio <comando>."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from estudio import __version__
from estudio.caminhos import ErroEstudio, config, encontrar_raiz, ler_json, pasta_episodio


def _cmd_status(raiz: Path, args) -> int:
    from estudio.episodios import status

    linhas = status(raiz)
    criados = sum(1 for l in linhas if l["criado"])
    print(f"Brasil em Mundo Aberto — {criados}/{len(linhas)} episódios criados\n")
    print(f"  {'ID':<5} {'UF':<3} {'Estado':<22} {'Etapa':<22} Cenas")
    for l in linhas:
        print(f"  {l['id']:<5} {l['uf']:<3} {l['estado']:<22} {l['status']:<22} {l['cenas'] or ''}")
    return 0


def _cmd_novo(raiz: Path, args) -> int:
    from estudio.episodios import novo_episodio

    destino = novo_episodio(raiz, args.chave)
    print(f"Criado: {destino.relative_to(raiz)}")
    print("Próximo passo: preencher 01_briefing.md (Skill briefing-regional) e rodar python -m estudio validar.")
    return 0


def _cmd_validar(raiz: Path, args) -> int:
    from estudio.validacao import validar_projeto

    apenas = pasta_episodio(raiz, args.episodio) if args.episodio else None
    geral, por_ep = validar_projeto(raiz, apenas)
    print("== Projeto ==")
    print(geral.texto())
    total_erros = len(geral.erros)
    for pasta, res in por_ep.items():
        print(f"\n== {pasta.name} ==")
        print(res.texto())
        total_erros += len(res.erros)
        if not args.sem_relatorio:
            (pasta / "qc").mkdir(exist_ok=True)
            (pasta / "qc" / "relatorio.md").write_text(res.markdown(f"Relatório de qualidade — {pasta.name}"), encoding="utf-8")
    print(f"\nTOTAL: {total_erros} erro(s). " + ("Estrutura válida." if total_erros == 0 else "Corrija os erros acima."))
    return 0 if total_erros == 0 else 1


def _cmd_avancar(raiz: Path, args) -> int:
    from estudio.episodios import avancar

    ok, res = avancar(raiz, args.episodio, args.estado, args.aprovado_por, args.observacao or "")
    if ok:
        print(f"{args.episodio.upper()} avançou para '{args.estado}'.")
        if res.avisos:
            print(res.texto())
        return 0
    print(f"Não avancei {args.episodio.upper()}: a validação do novo estado tem erros.\n")
    print(res.texto())
    return 1


def _cmd_prompts(raiz: Path, args) -> int:
    from estudio import adaptadores, prompts
    from estudio.validacao import validar_episodio

    pasta = pasta_episodio(raiz, args.episodio)
    if not pasta.exists():
        raise ErroEstudio(f"{args.episodio} ainda não foi criado.")
    res = validar_episodio(raiz, pasta)
    erros_fichas = [o for o in res.erros if "/cenas/" in o.arquivo]
    if erros_fichas:
        print("As fichas de cena têm erros; corrija antes de gerar prompts:\n")
        for o in erros_fichas:
            print(f"  {o.arquivo}: {o.mensagem}")
        return 1
    fichas = sorted((pasta / "cenas").glob("CENA_*.json"))
    if not fichas:
        raise ErroEstudio("O episódio ainda não tem fichas de cena em cenas/.")
    adaptador = adaptadores.carregar(args.adaptador, raiz, config(raiz, "geradores"))
    formato = config(raiz, "projeto")["formato"]
    destino = pasta / "prompts"
    custo_total = 0.0
    pedidos = []
    for arquivo in fichas:
        ficha = ler_json(arquivo)
        for tipo in ("imagem", "video"):
            prompt, negativo = prompts.montar(raiz, ficha, tipo)
            pedido = adaptador.preparar(ficha, prompt, negativo, tipo, formato)
            custo = adaptador.estimar_custo(pedido)
            custo_total = None if custo is None or custo_total is None else custo_total + custo
            pedidos.append(pedido)
    print(f"{len(pedidos)} pedido(s) preparados com o adaptador '{adaptador.nome}'. "
          f"Custo estimado: {'desconhecido' if custo_total is None else f'{custo_total:.2f}'}.")
    if adaptador.pago:
        print("Este adaptador é pago. Nada foi executado: mostre a estimativa e peça aprovação primeiro.")
        return 0
    for pedido in pedidos:
        adaptador.gerar(pedido, destino)
    print(f"Prompts gravados em {destino.relative_to(raiz)}/")
    return 0


def _cmd_linha(raiz: Path, args) -> int:
    from estudio.resolve import linha_do_tempo

    pasta = pasta_episodio(raiz, args.episodio)
    fps = config(raiz, "projeto")["formato"]["fps"]
    for saida in linha_do_tempo.gerar(pasta, fps=fps):
        print(f"Gerado: {saida.relative_to(raiz)}")
    return 0


def construir_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="python -m estudio", description="Estúdio Brasil em Mundo Aberto")
    p.add_argument("--versao", action="version", version=f"estudio {__version__}")
    sub = p.add_subparsers(dest="comando", required=True)

    sub.add_parser("status", help="painel dos 27 episódios").set_defaults(func=_cmd_status)

    s = sub.add_parser("novo-episodio", help="cria a pasta de um episódio (por UF ou EPnn)")
    s.add_argument("chave", help="UF (ex.: RJ) ou id (ex.: EP01)")
    s.set_defaults(func=_cmd_novo)

    s = sub.add_parser("validar", help="roda o controle de qualidade")
    s.add_argument("--episodio", help="valida só este episódio (além das checagens gerais)")
    s.add_argument("--tudo", action="store_true", help="valida o projeto inteiro (padrão)")
    s.add_argument("--sem-relatorio", action="store_true", help="não grava qc/relatorio.md")
    s.set_defaults(func=_cmd_validar)

    s = sub.add_parser("avancar", help="avança um episódio uma etapa, registrando a aprovação")
    s.add_argument("episodio")
    s.add_argument("estado")
    s.add_argument("--aprovado-por")
    s.add_argument("--observacao")
    s.set_defaults(func=_cmd_avancar)

    s = sub.add_parser("prompts", help="gera os pacotes de prompt das cenas")
    s.add_argument("episodio")
    s.add_argument("--adaptador", default=None, help="padrão: adaptador_padrao de config/geradores.json")
    s.set_defaults(func=_cmd_prompts)

    s = sub.add_parser("linha-do-tempo", help="gera lista de planos/EDL para o DaVinci Resolve")
    s.add_argument("episodio")
    s.set_defaults(func=_cmd_linha)
    return p


def main(argv: list[str] | None = None) -> int:
    args = construir_parser().parse_args(argv)
    try:
        raiz = encontrar_raiz()
        if getattr(args, "adaptador", "x") is None:
            args.adaptador = config(raiz, "geradores").get("adaptador_padrao", "manual")
        return args.func(raiz, args)
    except ErroEstudio as e:
        print(f"Erro: {e}", file=sys.stderr)
        return 2
