#!/usr/bin/env python3
"""test_dicionario.py - Testes do dicionário em CSV e do gerador de vocabulario.md."""

import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "scripts"))

import gerar_vocabulario  # noqa: E402
import pts_check  # noqa: E402

CSV = ROOT_DIR / "references" / "dicionario.csv"
MD = ROOT_DIR / "references" / "vocabulario.md"


class TestDicionario(unittest.TestCase):

    def test_csv_valido(self):
        linhas = gerar_vocabulario.ler_dicionario(CSV)
        self.assertGreater(len(linhas), 700)

    def test_vocabulario_md_atualizado(self):
        texto = gerar_vocabulario.gerar(gerar_vocabulario.ler_dicionario(CSV))
        self.assertEqual(MD.read_text(encoding="utf-8"), texto,
                         "Execute: python3 scripts/gerar_vocabulario.py")

    def test_csv_e_md_dao_as_mesmas_formas(self):
        self.assertEqual(pts_check.load_word_list(CSV), pts_check.load_word_list(MD))

    def test_nao_aprovada_fica_fora_do_vocabulario(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "d.csv"
            with open(p, "w", encoding="utf-8", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(gerar_vocabulario.COLUNAS)
                w.writerow(["AJUSTAR", "v", "aprovada", "", "", "", "", "", "", "", "ADJUST", ""])
                w.writerow(["regular", "v", "nao_aprovada", "", "", "", "", "AJUSTAR (v)", "", "", "regulate", ""])
            formas = pts_check.load_word_list(p)
        self.assertIn("ajuste", formas)
        self.assertNotIn("regule", formas)

    def test_nao_aprovada_exige_alternativas(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "d.csv"
            with open(p, "w", encoding="utf-8", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(gerar_vocabulario.COLUNAS)
                w.writerow(["regular", "v", "nao_aprovada", "", "", "", "", "", "", "", "", ""])
            with self.assertRaises(ValueError):
                gerar_vocabulario.ler_dicionario(p)


if __name__ == "__main__":
    unittest.main()
