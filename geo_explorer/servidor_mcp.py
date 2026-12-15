"""Servidor MCP local por stdio. Instale o extra [mcp] antes de iniciar."""

from mcp.server.fastmcp import FastMCP

from . import comandos

servidor = FastMCP(
    "Geo-Explorer",
    instructions="Consulte trilhas, apresente exercícios e emita certificados fictícios. "
    "Só informe concluido=true quando a pessoa confirmar a conclusão.",
)


@servidor.tool()
def trilha(tecnologia: str, nivel: str | None = None) -> comandos.Trilha:
    """Retorna módulos e carga horária para Python, JavaScript ou SQL."""
    return comandos.trilha(tecnologia, nivel)


@servidor.tool()
def desafio(tecnologia: str, nivel: str) -> comandos.DesafioCodigo:
    """Retorna um enunciado e critérios de aceitação para a tecnologia e o nível."""
    return comandos.desafio(tecnologia, nivel)


@servidor.tool()
def certificado(
    nome: str, tecnologia: str, nivel: str, concluido: bool
) -> comandos.Certificado:
    """Emite dados de um certificado fictício após confirmação explícita de conclusão."""
    return comandos.certificado(nome, tecnologia, nivel, concluido)


if __name__ == "__main__":
    servidor.run(transport="stdio")
