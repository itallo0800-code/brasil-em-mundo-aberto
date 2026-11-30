"""Acumula erros e avisos do controle de qualidade e gera o relatório."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Ocorrencia:
    nivel: str  # "erro" ou "aviso"
    checagem: str
    arquivo: str
    mensagem: str


@dataclass
class Resultado:
    ocorrencias: list[Ocorrencia] = field(default_factory=list)

    def erro(self, checagem: str, arquivo: str, mensagem: str) -> None:
        self.ocorrencias.append(Ocorrencia("erro", checagem, arquivo, mensagem))

    def aviso(self, checagem: str, arquivo: str, mensagem: str) -> None:
        self.ocorrencias.append(Ocorrencia("aviso", checagem, arquivo, mensagem))

    def juntar(self, outro: "Resultado") -> None:
        self.ocorrencias.extend(outro.ocorrencias)

    @property
    def erros(self) -> list[Ocorrencia]:
        return [o for o in self.ocorrencias if o.nivel == "erro"]

    @property
    def avisos(self) -> list[Ocorrencia]:
        return [o for o in self.ocorrencias if o.nivel == "aviso"]

    @property
    def ok(self) -> bool:
        return not self.erros

    def texto(self) -> str:
        linhas = []
        for o in sorted(self.ocorrencias, key=lambda o: (o.nivel != "erro", o.checagem, o.arquivo)):
            marca = "ERRO " if o.nivel == "erro" else "aviso"
            linhas.append(f"  [{marca}] {o.checagem:<22} {o.arquivo}: {o.mensagem}")
        linhas.append(f"\n  Resumo: {len(self.erros)} erro(s), {len(self.avisos)} aviso(s).")
        return "\n".join(linhas)

    def markdown(self, titulo: str) -> str:
        agora = datetime.now().strftime("%Y-%m-%d %H:%M")
        partes = [
            f"# {titulo}",
            "",
            f"Gerado em {agora} por `python -m estudio validar`.",
            "",
            f"**{len(self.erros)} erro(s), {len(self.avisos)} aviso(s).** "
            + ("Pode avançar de etapa." if self.ok else "Corrija os erros antes de avançar de etapa."),
            "",
        ]
        if self.ocorrencias:
            partes += ["| Nível | Checagem | Arquivo | Mensagem |", "| --- | --- | --- | --- |"]
            for o in sorted(self.ocorrencias, key=lambda o: (o.nivel != "erro", o.checagem, o.arquivo)):
                msg = o.mensagem.replace("|", "\\|")
                partes.append(f"| {o.nivel} | {o.checagem} | `{o.arquivo}` | {msg} |")
        return "\n".join(partes) + "\n"
