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


def linha(**campos):
    return [campos.get(c, "") for c in gerar_vocabulario.COLUNAS]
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
                w.writerow(linha(palavra="AJUSTAR", classe="v", status="aprovada", ste="ADJUST"))
                w.writerow(linha(palavra="regular", classe="v", status="nao_aprovada", alternativas="AJUSTAR (v)", ste="regulate"))
            formas = pts_check.load_word_list(p)
        self.assertIn("ajuste", formas)
        self.assertNotIn("regule", formas)

    def test_nao_aprovada_exige_alternativas(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "d.csv"
            with open(p, "w", encoding="utf-8", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(gerar_vocabulario.COLUNAS)
                w.writerow(linha(palavra="regular", classe="v", status="nao_aprovada"))
            with self.assertRaises(ValueError):
                gerar_vocabulario.ler_dicionario(p)

    def test_verbos_em_ear(self):
        formas = pts_check._conjugar("bloquear")
        self.assertIn("bloqueie", formas)
        self.assertIn("bloqueia", formas)

    def test_verbos_tem_sentido_e_exemplo(self):
        for l in gerar_vocabulario.ler_dicionario(CSV):
            if l["classe"] == "v" and l["status"] == "aprovada":
                self.assertTrue(l["sentido"], l["palavra"])
                self.assertTrue(l["regencia"], l["palavra"])
                self.assertTrue(l["complementos"], l["palavra"])
                self.assertTrue(l["exemplo_pts"], l["palavra"])

    def test_aponta_palavra_nao_recomendada(self):
        report = pts_check.Report()
        pts_check.check_text("Retire o filtro do alojamento.", "procedimento", report, "t", None)
        msgs = [m for _, r, m in report.warnings if r == "1.1"]
        self.assertTrue(msgs)
        self.assertIn("REMOVER", msgs[0])
        self.assertEqual(report.nao_rec.get("RETIRAR"), 1)

    def test_homografo_aprovado_nao_e_apontado(self):
        report = pts_check.Report()
        pts_check.check_text("Remova o filtro. O filtro é leve.", "procedimento", report, "t", None)
        self.assertFalse([1 for _, r, _ in report.warnings if r == "1.1"])

    def test_exemplos_do_dicionario_passam_no_modo_estrito(self):
        aprovadas = pts_check.load_word_list(CSV)
        for l in gerar_vocabulario.ler_dicionario(CSV):
            if not l["exemplo_pts"]:
                continue
            report = pts_check.Report()
            pts_check.check_text(l["exemplo_pts"], "procedimento", report, l["palavra"], aprovadas,
                                 rigor="estrito")
            self.assertFalse(report.errors, (l["palavra"], report.errors))

    def test_homografo_nome_nao_e_apontado(self):
        report = pts_check.Report()
        pts_check.check_text("O cobre conduz a corrente. Substitua a junta.", "descritivo", report, "t", None)
        self.assertFalse([1 for _, r, _ in report.warnings if r == "1.1"])

    def _mensagem(self, texto):
        report = pts_check.Report()
        pts_check.check_text(texto, "misto", report, "t", None)
        return " ".join(m for _, r, m in report.warnings if r == "1.1")

    def test_alternativas_para_formulario_e_foto(self):
        self.assertIn("ESCREVER", self._mensagem("Indique o número da escada."))
        self.assertIn("COMPLETAR", self._mensagem("Preencha o formulário."))
        self.assertIn("FAZER (v) uma foto", self._mensagem("Envie a foto tirada hoje."))

    def test_nomes_tecnicos_e_palavras_apontadas_saem_da_lista_conferir(self):
        aprovadas = pts_check.load_word_list(CSV)
        aprovadas |= pts_check.load_nomes_tecnicos(pts_check.NOMES_TECNICOS_PADRAO)
        report = pts_check.Report()
        pts_check.check_text("Indique as escadas do navio e a zorblata.", "misto", report, "t",
                             aprovadas, rigor="estrito")
        self.assertEqual(list(report.unknown), ["zorblata"])
        self.assertEqual(report.nao_rec.get("INDICAR"), 1)

    def test_nomes_tecnicos_validos(self):
        with open(pts_check.NOMES_TECNICOS_PADRAO, encoding="utf-8", newline="") as fh:
            linhas = list(csv.DictReader(fh))
        palavras = [l["palavra"] for l in linhas]
        self.assertEqual(len(palavras), len(set(palavras)))
        for l in linhas:
            self.assertIn(l["classe"], {"s", "adj"}, l)
            self.assertIn(int(l["categoria"]), range(1, 20), l)


if __name__ == "__main__":
    unittest.main()
