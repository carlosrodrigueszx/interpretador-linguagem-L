"""Testes da CLI e integração com os módulos entregues pelos colegas."""

import contextlib
import io
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import main


RAIZ = Path(__file__).resolve().parents[1]
MODULOS_PRESENTES = all((RAIZ / nome).is_file() for nome in ("parser.py", "interpretador.py"))


class TestCLI(unittest.TestCase):
    def chamar(self, argumentos):
        saida, erros = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(erros):
            codigo = main.main(argumentos)
        return codigo, saida.getvalue(), erros.getvalue()

    def test_modo_padrao_imprime_apenas_resultado(self):
        with patch.object(main, "executar_programa", return_value=7) as executar:
            self.assertEqual(self.chamar(["soma.l", "3", "4"]), (0, "7\n", ""))
        executar.assert_called_once_with("soma.l", [3, 4], False)

    def test_entradas_invalidas_nao_iniciam_execucao(self):
        for valor in ("-1", "2.5", "abc"):
            with self.subTest(valor=valor), patch.object(main, "executar_programa") as executar:
                with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as erro:
                    main.main(["programa.l", valor])
                self.assertEqual(erro.exception.code, 2)
                executar.assert_not_called()

    def test_sem_entradas(self):
        with patch.object(main, "executar_programa", return_value=0) as executar:
            self.assertEqual(self.chamar(["programa.l"]), (0, "0\n", ""))
        executar.assert_called_once_with("programa.l", [], False)

    def test_erros_nao_contaminam_saida_padrao(self):
        for erro in (FileNotFoundError("arquivo ausente"), SyntaxError("Erro na linha 5: comando inválido")):
            with self.subTest(erro=erro), patch.object(main, "executar_programa", side_effect=erro):
                codigo, saida, erros = self.chamar(["programa.l"])
                self.assertEqual((codigo, saida), (1, ""))
                self.assertIn(str(erro), erros)

    def test_contrato_novo_preserva_instrucoes_e_encaminha_callback(self):
        original = {"label": None, "op": "GOTO", "var": "X1", "target": "E"}
        instrucoes, rotulos, entradas = [original], {}, [1]
        analisar = Mock(return_value=(instrucoes, rotulos))

        # Assinatura explícita: um nome de parâmetro antigo deve falhar.
        def nucleo(instrucoes, tabela_rotulos, entradas, ao_executar_passo=None):
            return 0

        executar = Mock(side_effect=nucleo)
        modulos = {"parser": SimpleNamespace(parse_arquivo=analisar), "interpretador": SimpleNamespace(executar=executar)}
        with patch.dict(sys.modules, modulos):
            for verbose in (False, True):
                with self.subTest(verbose=verbose):
                    self.assertEqual(main.executar_programa("programa.l", entradas, verbose=verbose), 0)
                    analisar.assert_called_with("programa.l")
                    executar.assert_called_with(
                        instrucoes, rotulos, entradas,
                        ao_executar_passo=main.mostrar_passo if verbose else None,
                    )
                    self.assertIs(executar.call_args.args[0], instrucoes)
        self.assertNotIn("destino", original)
        self.assertEqual(original["target"], "E")

    def test_verbose_exibe_estado_pos_instrucao_em_base_um(self):
        def executar(caminho, entradas, verbose):
            self.assertTrue(verbose)
            main.mostrar_passo(1, {"Y": 1, "X1": 0})
            return 1

        with patch.object(main, "executar_programa", side_effect=executar):
            self.assertEqual(self.chamar(["-v", "programa.l", "0"]), (0, "(2, [X1=0, Y=1])\nResultado final Y: 1\n", ""))


@unittest.skipUnless(MODULOS_PRESENTES, "aguardando parser.py e interpretador.py dos colegas")
class TestIntegracao(unittest.TestCase):
    def executar_cli(self, *argumentos):
        return subprocess.run([sys.executable, str(RAIZ / "main.py"), *argumentos], cwd=RAIZ, capture_output=True, text=True, timeout=10)

    def test_programas(self):
        for nome, operacao in (("soma", lambda a, b: a + b), ("multiplicacao", lambda a, b: a * b)):
            for a, b in ((3, 4), (0, 0), (0, 4), (4, 0), (1, 5), (5, 1)):
                with self.subTest(programa=nome, entradas=(a, b)):
                    resultado = self.executar_cli(str(RAIZ / "programas" / (nome + ".l")), str(a), str(b))
                    self.assertEqual(resultado.returncode, 0, resultado.stderr)
                    self.assertEqual(resultado.stdout, str(operacao(a, b)) + "\n")
                    self.assertEqual(resultado.stderr, "")

    def test_terceiro_programa(self):
        for valor in (0, 1, 7):
            with self.subTest(valor=valor):
                resultado = self.executar_cli(str(RAIZ / "programas/sucessor.l"), str(valor))
                self.assertEqual(resultado.returncode, 0, resultado.stderr)
                self.assertEqual(resultado.stdout, str(valor + 1) + "\n")

    def test_verbose_real(self):
        resultado = self.executar_cli("-v", str(RAIZ / "programas/sucessor.l"), "0")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(resultado.stdout.splitlines(), ["(2, [X1=0, Y=0])", "(3, [X1=0, Y=1])", "(8, [X1=0, Y=1])", "Resultado final Y: 1"])

    def test_arquivo_externo_identidade_e_decremento_zero(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "externo.l"
            caminho.write_text("Y <- Y - 1\nY <- Y\nY <- Y + 1\n", encoding="utf-8")
            resultado = self.executar_cli(str(caminho))
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(resultado.stdout, "1\n")

    def test_sintaxe_invalida(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "invalido.l"
            caminho.write_text("Y <- Y + 1\ninvalido\n", encoding="utf-8")
            resultado = self.executar_cli(str(caminho))
        self.assertEqual(resultado.returncode, 1)
        self.assertEqual(resultado.stdout, "")
        self.assertIn("2", resultado.stderr)


if __name__ == "__main__":
    unittest.main()
