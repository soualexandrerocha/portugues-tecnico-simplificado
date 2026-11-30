#!/usr/bin/env python3
"""gerar_vocabulario.py - gera references/vocabulario.md a partir de references/dicionario.csv.

O arquivo dicionario.csv é a fonte do vocabulário. Não edite vocabulario.md à mão.

Uso:
    python3 scripts/gerar_vocabulario.py          # escreve vocabulario.md
    python3 scripts/gerar_vocabulario.py --check  # código de saída 1 se vocabulario.md não está atualizado

Usa somente a biblioteca padrão do Python 3.
"""

import argparse
import csv
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CSV_PADRAO = RAIZ / "references" / "dicionario.csv"
MD_PADRAO = RAIZ / "references" / "vocabulario.md"

COLUNAS = [
    "palavra", "classe", "status", "sentido_n", "sentido", "formas_irregulares",
    "regencia", "complementos", "alternativas", "exemplo_pts", "exemplo_nao_pts", "ste", "nota",
]
CLASSES = {"v", "s", "adj", "adv", "prep", "pron", "conj", "art", "num"}
FUNCAO = {"art", "prep", "pron", "conj"}
STATUS = {"aprovada", "nao_aprovada"}
RESTRITO = "Não use com o sentido de: "

CABECALHO = """# Vocabulário recomendado do PTS

<!-- Arquivo gerado por scripts/gerar_vocabulario.py a partir de references/dicionario.csv. Não edite à mão. -->

Este vocabulário dá as palavras recomendadas do Português Técnico Simplificado (PTS).
Nós criamos esta lista. Ela não é uma tradução do dicionário do ASD-STE100.
A fonte desta lista é o arquivo `dicionario.csv`. O arquivo `dicionario.csv` também dá o sentido, a regência, um exemplo e a palavra correspondente do ASD-STE100.
Cada linha desta lista mostra uma palavra, a sua classe gramatical e as suas formas irregulares.

Formato: `PALAVRA (classe) [formas irregulares]`

Classes: v = verbo, s = substantivo, adj = adjetivo, adv = advérbio,
prep = preposição, pron = pronome, conj = conjunção, art = artigo, num = numeral.

Regras deste vocabulário:
- Use uma palavra somente com a classe gramatical que esta lista dá.
- O plural dos substantivos e dos adjetivos é permitido. O feminino dos adjetivos é permitido.
- Os verbos regulares são permitidos nas formas da regra 3.2. A ferramenta de verificação gera estas formas.
- Os verbos irregulares mostram as formas irregulares entre colchetes.
- Uma palavra que não está nesta lista é permitida somente como nome técnico ou verbo técnico. Consulte `substituicoes.md`.
- Algumas palavras têm um sentido restrito. Consulte a seção "Palavras com sentido restrito" no fim deste arquivo.
"""


def chave(texto):
    sem_acento = unicodedata.normalize("NFD", texto)
    sem_acento = "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")
    return (sem_acento.upper(), texto)


def ler_dicionario(caminho=CSV_PADRAO):
    """Lê o CSV, verifica as colunas e devolve a lista de linhas (dicionários)."""
    with open(caminho, encoding="utf-8", newline="") as fh:
        leitor = csv.DictReader(fh)
        if leitor.fieldnames != COLUNAS:
            raise ValueError(f"colunas de {caminho} diferentes de: {','.join(COLUNAS)}")
        linhas = list(leitor)
    erros = []
    vistos = set()
    for n, l in enumerate(linhas, start=2):
        if l["classe"] not in CLASSES:
            erros.append(f"linha {n}: classe desconhecida \"{l['classe']}\"")
        if l["status"] not in STATUS:
            erros.append(f"linha {n}: status desconhecido \"{l['status']}\"")
        if l["status"] == "nao_aprovada" and not l["alternativas"]:
            erros.append(f"linha {n}: palavra não aprovada sem alternativas")
        k = (l["palavra"], l["classe"], l["status"], l["sentido_n"])
        if k in vistos:
            erros.append(f"linha {n}: entrada repetida {k}")
        vistos.add(k)
    if erros:
        raise ValueError("\n".join(erros))
    return linhas


def _entrada(l):
    texto = f"{l['palavra']} ({l['classe']})"
    if l["formas_irregulares"]:
        texto += " [" + ", ".join(l["formas_irregulares"].split("|")) + "]"
    return texto


def gerar(linhas):
    aprovadas = []
    vistas = set()
    for l in linhas:
        # Uma palavra com dois sentidos aparece uma vez na lista.
        if l["status"] == "aprovada" and (l["palavra"], l["classe"]) not in vistas:
            vistas.add((l["palavra"], l["classe"]))
            aprovadas.append(l)
    funcao = sorted((l for l in aprovadas if l["classe"] in FUNCAO), key=lambda l: chave(l["palavra"]))
    numerais = [l for l in aprovadas if l["classe"] == "num"]
    outras = sorted((l for l in aprovadas if l["classe"] not in FUNCAO | {"num"}),
                    key=lambda l: chave(l["palavra"]))

    partes = [CABECALHO, "## Palavras de função\n\nArtigos, preposições, contrações, pronomes e conjunções.\n"]
    partes.append("\n".join(_entrada(l) for l in funcao) + "\n")
    letra = None
    bloco = []
    for l in outras:
        inicial = chave(l["palavra"])[0][0]
        if inicial != letra:
            if bloco:
                partes.append("\n".join(bloco) + "\n")
            partes.append(f"## {inicial}\n")
            letra, bloco = inicial, []
        bloco.append(_entrada(l))
    if bloco:
        partes.append("\n".join(bloco) + "\n")
    partes.append("## Numerais\n")
    partes.append("\n".join(_entrada(l) for l in numerais) + "\n")

    restritas = [l for l in linhas if l["status"] == "aprovada" and l["nota"].startswith(RESTRITO)]
    if restritas:
        partes.append("## Palavras com sentido restrito\n\n"
                      "Estas palavras têm um único sentido no PTS. Não use estas palavras com outro sentido.\n")
        tabela = ["| Palavra | Sentido no PTS | Não use com o sentido de |", "|---|---|---|"]
        for l in sorted(restritas, key=lambda l: chave(l["palavra"])):
            nao = l["nota"][len(RESTRITO):].rstrip(".")
            tabela.append(f"| {l['palavra']} ({l['classe']}) | {l['sentido']} | {nao} |")
        partes.append("\n".join(tabela) + "\n")

    nao_aprovadas = sorted((l for l in linhas if l["status"] == "nao_aprovada"),
                           key=lambda l: chave(l["palavra"]))
    if nao_aprovadas:
        partes.append("## Palavras não recomendadas\n\n"
                      "Não use estas palavras. Use uma das alternativas.\n")
        tabela = ["| Palavra | Alternativas |", "|---|---|"]
        for l in nao_aprovadas:
            tabela.append(f"| {l['palavra']} ({l['classe']}) | {l['alternativas']} |")
        partes.append("\n".join(tabela) + "\n")
    return "\n".join(partes)


def main():
    ap = argparse.ArgumentParser(description="Gera vocabulario.md a partir de dicionario.csv.")
    ap.add_argument("--csv", default=str(CSV_PADRAO))
    ap.add_argument("--saida", default=str(MD_PADRAO))
    ap.add_argument("--check", action="store_true",
                    help="não escreve; falha se o arquivo de saída não está atualizado")
    args = ap.parse_args()
    try:
        texto = gerar(ler_dicionario(args.csv))
    except ValueError as e:
        print(f"dicionario.csv: {e}", file=sys.stderr)
        return 1
    saida = Path(args.saida)
    if args.check:
        if not saida.exists() or saida.read_text(encoding="utf-8") != texto:
            print(f"{saida} não está atualizado. Execute: python3 scripts/gerar_vocabulario.py",
                  file=sys.stderr)
            return 1
        return 0
    saida.write_text(texto, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
