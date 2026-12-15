"""Interface de linha de comando do Geo-Explorer."""

import argparse
import sys
from pathlib import Path

from . import comandos
from .catalogo import ErroGeoExplorer
from .certificado_html import renderizar


def criar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="geo-explorer", description="Explore trilhas fictícias.")
    sub = parser.add_subparsers(dest="comando", required=True)

    plano = sub.add_parser("trilha", help="apresenta um plano de estudos")
    plano.add_argument("tecnologia")
    plano.add_argument("--nivel")

    atividade = sub.add_parser("desafio", help="apresenta um desafio de código")
    atividade.add_argument("tecnologia")
    atividade.add_argument("nivel")

    conclusao = sub.add_parser("certificado", help="emite um certificado fictício")
    conclusao.add_argument("tecnologia")
    conclusao.add_argument("nivel")
    conclusao.add_argument("--nome", required=True)
    conclusao.add_argument("--concluido", action="store_true", help="declara conclusão da trilha")
    conclusao.add_argument("--saida", type=Path, help="caminho de um novo arquivo HTML")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = criar_parser().parse_args(argv)
    try:
        if args.comando == "trilha":
            plano = comandos.trilha(args.tecnologia, args.nivel)
            print(f"Trilha de {plano['tecnologia']}")
            for etapa in plano["planos"]:
                print(f"\n{etapa['nivel'].capitalize()} · {etapa['horas']} h")
                for indice, modulo in enumerate(etapa["modulos"], 1):
                    print(f"{indice}. {modulo}")
        elif args.comando == "desafio":
            atividade = comandos.desafio(args.tecnologia, args.nivel)
            print(f"{atividade['titulo']} · {atividade['tecnologia']} ({atividade['nivel']})")
            print(f"\n{atividade['enunciado']}\n\nCritérios de aceitação")
            for criterio in atividade["criterios"]:
                print(f"- {criterio}")
        else:
            conclusao = comandos.certificado(args.nome, args.tecnologia, args.nivel, args.concluido)
            if args.saida:
                if args.saida.suffix.lower() != ".html":
                    raise ErroGeoExplorer("O caminho de saída deve terminar em .html.")
                with args.saida.open("x", encoding="utf-8") as arquivo:
                    arquivo.write(renderizar(conclusao))
                print(f"Certificado salvo em {args.saida}")
            print(f"{conclusao['nome']} concluiu {conclusao['tecnologia']} ({conclusao['nivel']}).")
            print(f"Carga horária: {conclusao['horas']} h")
            print(f"Data de emissão (UTC): {conclusao['data_emissao_utc']}")
            print(f"Código: {conclusao['codigo']}")
            print(conclusao["aviso"])
    except FileExistsError:
        print("Erro: o arquivo de saída já existe. Escolha outro caminho.", file=sys.stderr)
        return 2
    except (ErroGeoExplorer, OSError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 2
    return 0
