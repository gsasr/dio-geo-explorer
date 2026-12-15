"""Consultas ao catálogo usadas pela CLI e pelo servidor MCP."""

import json
import unicodedata
from importlib.resources import files
from typing import TypedDict


class Desafio(TypedDict):
    titulo: str
    enunciado: str
    criterios: list[str]


class Nivel(TypedDict):
    horas: int
    modulos: list[str]
    desafio: Desafio


class Tecnologia(TypedDict):
    nome: str
    niveis: dict[str, Nivel]


class ErroGeoExplorer(ValueError):
    """Entrada inválida ou item ausente no catálogo."""


def normalizar(texto: str) -> str:
    letras = unicodedata.normalize("NFD", texto.strip().casefold())
    return "".join(letra for letra in letras if not unicodedata.combining(letra))


def carregar_catalogo() -> dict[str, Tecnologia]:
    dados = files("geo_explorer").joinpath("dados", "trilhas.json")
    return json.loads(dados.read_text(encoding="utf-8"))


def consultar_trilha(
    tecnologia: str, nivel: str | None = None
) -> tuple[Tecnologia, dict[str, Nivel]]:
    catalogo = carregar_catalogo()
    chave = normalizar(tecnologia)
    if chave not in catalogo:
        disponiveis = ", ".join(item["nome"] for item in catalogo.values())
        raise ErroGeoExplorer(f"Tecnologia desconhecida. Disponíveis: {disponiveis}.")

    trilha = catalogo[chave]
    niveis = trilha["niveis"]
    if nivel is None:
        return trilha, niveis

    chave_nivel = normalizar(nivel)
    if chave_nivel not in niveis:
        disponiveis = ", ".join(niveis)
        raise ErroGeoExplorer(f"Nível indisponível em {trilha['nome']}. Disponíveis: {disponiveis}.")
    return trilha, {chave_nivel: niveis[chave_nivel]}
