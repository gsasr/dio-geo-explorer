import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from uuid import UUID

from geo_explorer import comandos
from geo_explorer.catalogo import ErroGeoExplorer, carregar_catalogo


class CatalogoTest(unittest.TestCase):
    def test_todas_as_combinacoes_do_catalogo(self):
        catalogo = carregar_catalogo()
        self.assertEqual(set(catalogo), {"python", "javascript", "sql"})
        for tecnologia, item in catalogo.items():
            self.assertEqual(set(item["niveis"]), {"iniciante", "intermediario", "avancado"})
            for nivel, plano in item["niveis"].items():
                with self.subTest(tecnologia=tecnologia, nivel=nivel):
                    self.assertEqual(comandos.trilha(tecnologia, nivel)["planos"][0]["nivel"], nivel)
                    self.assertGreater(plano["horas"], 0)
                    self.assertTrue(all(plano["modulos"]))
                    atividade = comandos.desafio(tecnologia, nivel)
                    self.assertTrue(atividade["titulo"])
                    self.assertTrue(atividade["enunciado"])
                    self.assertTrue(all(atividade["criterios"]))

    def test_certificado_com_dados_da_trilha(self):
        registro = comandos.certificado("  Ana   Exemplo  ", " JAVASCRIPT ", "avançado", True)
        self.assertEqual(registro["nome"], "Ana Exemplo")
        self.assertEqual(registro["nivel"], "avancado")
        self.assertEqual(registro["horas"], 16)
        self.assertEqual(registro["data_emissao_utc"], datetime.now(timezone.utc).date().isoformat())
        self.assertEqual(UUID(registro["codigo"]).version, 4)
        self.assertIn("fictício", registro["aviso"])

    def test_entradas_invalidas(self):
        with self.assertRaisesRegex(ErroGeoExplorer, "Tecnologia desconhecida"):
            comandos.trilha("Cobol")
        with self.assertRaisesRegex(ErroGeoExplorer, "Nível indisponível"):
            comandos.desafio("sql", "especialista")
        with self.assertRaisesRegex(ErroGeoExplorer, "Confirme a conclusão"):
            comandos.certificado("Ana", "sql", "iniciante", False)
        for nome in ("    ", "a" * 101, "Ana\x00"):
            with self.subTest(nome=nome), self.assertRaisesRegex(ErroGeoExplorer, "nome válido"):
                comandos.certificado(nome, "sql", "iniciante", True)


class CliTest(unittest.TestCase):
    def executar(self, *argumentos):
        return subprocess.run(
            [sys.executable, "-m", "geo_explorer", *argumentos],
            capture_output=True,
            encoding="utf-8",
            env={**os.environ, "PYTHONUTF8": "1"},
            timeout=10,
        )

    def test_trilha_com_todos_os_niveis(self):
        resultado = self.executar("trilha", " Python ")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        for texto in ("Iniciante", "Intermediario", "Avancado", "Funções e listas"):
            self.assertIn(texto, resultado.stdout)

    def test_desafio_do_nivel_solicitado(self):
        resultado = self.executar("desafio", "SQL", "avançado")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn("Ranking mensal de trilhas", resultado.stdout)
        self.assertIn("DENSE_RANK", resultado.stdout)

    def test_erros_da_cli(self):
        for args, mensagem in (
            (("trilha", "Cobol"), "Tecnologia desconhecida"),
            (("trilha", "SQL", "--nivel", "outro"), "Nível indisponível"),
            (("certificado", "SQL", "iniciante", "--nome", "Ana"), "Confirme a conclusão"),
        ):
            with self.subTest(args=args):
                resultado = self.executar(*args)
                self.assertEqual(resultado.returncode, 2)
                self.assertEqual(resultado.stdout, "")
                self.assertIn(mensagem, resultado.stderr)

    def test_certificado_html_escapa_o_nome_e_preserva_arquivo_existente(self):
        with tempfile.TemporaryDirectory() as pasta:
            saida = Path(pasta) / "certificado.html"
            args = (
                "certificado", "Python", "iniciante", "--nome", "<script>Ana & Bia</script>",
                "--concluido", "--saida", str(saida),
            )
            resultado = self.executar(*args)
            self.assertEqual(resultado.returncode, 0, resultado.stderr)
            self.assertIn("Certificado salvo", resultado.stdout)
            html = saida.read_text(encoding="utf-8")
            self.assertIn("&lt;script&gt;Ana &amp; Bia&lt;/script&gt;", html)
            self.assertNotIn("<script>", html)
            self.assertIn("sem validade oficial", html)

            segunda_emissao = self.executar(*args)
            self.assertEqual(segunda_emissao.returncode, 2)
            self.assertIn("já existe", segunda_emissao.stderr)
            self.assertEqual(saida.read_text(encoding="utf-8"), html)
