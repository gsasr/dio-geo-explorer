"""Operações compartilhadas entre a linha de comando e o MCP."""

from datetime import datetime, timezone
from typing import TypedDict
from uuid import uuid4

from .catalogo import ErroGeoExplorer, consultar_trilha


class Plano(TypedDict):
    nivel: str
    horas: int
    modulos: list[str]


class Trilha(TypedDict):
    tecnologia: str
    planos: list[Plano]


class DesafioCodigo(TypedDict):
    tecnologia: str
    nivel: str
    titulo: str
    enunciado: str
    criterios: list[str]


class Certificado(TypedDict):
    nome: str
    tecnologia: str
    nivel: str
    horas: int
    data_emissao_utc: str
    codigo: str
    aviso: str


def trilha(tecnologia: str, nivel: str | None = None) -> Trilha:
    item, niveis = consultar_trilha(tecnologia, nivel)
    planos = [
        {"nivel": chave, "horas": plano["horas"], "modulos": plano["modulos"]}
        for chave, plano in niveis.items()
    ]
    return {"tecnologia": item["nome"], "planos": planos}


def desafio(tecnologia: str, nivel: str) -> DesafioCodigo:
    item, niveis = consultar_trilha(tecnologia, nivel)
    chave, plano = next(iter(niveis.items()))
    return {"tecnologia": item["nome"], "nivel": chave, **plano["desafio"]}


def certificado(
    nome: str, tecnologia: str, nivel: str, concluido: bool
) -> Certificado:
    if not concluido:
        raise ErroGeoExplorer("Confirme a conclusão da trilha para emitir o certificado.")
    nome = " ".join(nome.split())
    if not nome or len(nome) > 100 or not nome.isprintable():
        raise ErroGeoExplorer("Informe um nome válido com até 100 caracteres.")

    item, niveis = consultar_trilha(tecnologia, nivel)
    chave, plano = next(iter(niveis.items()))
    return {
        "nome": nome,
        "tecnologia": item["nome"],
        "nivel": chave,
        "horas": plano["horas"],
        "data_emissao_utc": datetime.now(timezone.utc).date().isoformat(),
        "codigo": str(uuid4()),
        "aviso": "Certificado fictício para fins educacionais, sem validade oficial.",
    }
