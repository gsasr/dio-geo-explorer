import asyncio
import importlib.util
import sys
import unittest


@unittest.skipUnless(importlib.util.find_spec("mcp"), "Instale o extra [mcp].")
class ServidorMcpTest(unittest.IsolatedAsyncioTestCase):
    async def test_descoberta_execucao_e_erro_via_stdio(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client

        servidor = StdioServerParameters(
            command=sys.executable,
            args=["-m", "geo_explorer.servidor_mcp"],
        )
        async with asyncio.timeout(20):
            async with stdio_client(servidor) as (entrada, saida):
                async with ClientSession(entrada, saida) as cliente:
                    inicializacao = await cliente.initialize()
                    self.assertEqual(inicializacao.serverInfo.name, "Geo-Explorer")

                    ferramentas = await cliente.list_tools()
                    self.assertEqual(
                        {item.name for item in ferramentas.tools}, {"trilha", "desafio", "certificado"}
                    )

                    trilha = await cliente.call_tool("trilha", {"tecnologia": "Python"})
                    self.assertFalse(trilha.isError)
                    self.assertEqual(len(trilha.structuredContent["planos"]), 3)

                    desafio = await cliente.call_tool(
                        "desafio", {"tecnologia": "SQL", "nivel": "avançado"}
                    )
                    self.assertFalse(desafio.isError)
                    self.assertEqual(desafio.structuredContent["titulo"], "Ranking mensal de trilhas")

                    dados = {"nome": "Ana Exemplo", "tecnologia": "Python", "nivel": "iniciante"}
                    certificado = await cliente.call_tool("certificado", {**dados, "concluido": True})
                    self.assertFalse(certificado.isError)
                    self.assertEqual(certificado.structuredContent["horas"], 8)

                    erro = await cliente.call_tool("certificado", {**dados, "concluido": False})
                    self.assertTrue(erro.isError)
                    self.assertIn("Confirme a conclusão", erro.content[0].text)
