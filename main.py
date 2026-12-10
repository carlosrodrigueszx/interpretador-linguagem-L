import argparse
import sys
from parser import parse_arquivo
from interpretador import executar


def mostrar_passo(proximo_pc, memoria):
    variaveis = ", ".join(f"{nome}={valor}" for nome, valor in sorted(memoria.items()))
    print(f"({proximo_pc + 1}, [{variaveis}])")


def main():
    parser_args = argparse.ArgumentParser(description="Executa um programa da Linguagem L.")
    parser_args.add_argument("-v", "--verbose", action="store_true", help="exibe o estado após cada instrução")
    parser_args.add_argument("arquivo", help="caminho do programa em L")
    parser_args.add_argument("entradas", nargs="*", type=int, help="valores de X1, X2, ...")
    args = parser_args.parse_args()


    instrucoes, tabela_rotulos = parse_arquivo(args.arquivo)
    callback = mostrar_passo if args.verbose else None
    resultado = executar(instrucoes, tabela_rotulos, args.entradas, ao_executar_passo=callback)

    if args.verbose:
        print(f"Resultado final Y: {resultado}")
    else:
        print(resultado)


if __name__ == "__main__":
    main() 