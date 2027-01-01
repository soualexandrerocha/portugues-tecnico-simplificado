#!/usr/bin/env python3
"""pts_check.py - ferramenta de verificação do Português Técnico Simplificado (PTS).

Esta ferramenta encontra violações das regras de escrita do PTS em texto ou Markdown.
Ela usa somente a biblioteca padrão do Python 3.

Uso:
    python3 pts_check.py [--modo procedimento|descritivo|misto]
                         [--rigor pragmatico|estrito]
                         [--formato texto|json|agente]
                         [--vocabulario CAMINHO]
                         [--sem-vocabulario]
                         ARQUIVO...

    cat rascunho.txt | python3 pts_check.py --modo procedimento --formato agente

A ferramenta ignora blocos de código, código em linha, URLs, citações e cabeçalho YAML.
Diagramas Mermaid têm seus textos de nós e arestas validados conforme a Regra 10.2.
Código de saída 0 = sem erros. Código de saída 1 = um ou mais erros.

Adaptado de ste_check.py (simplified-technical-english, de 0xpili, licença MIT).
"""

import argparse
import glob
import json
import re
import sys
import unicodedata
from pathlib import Path

# ------------------------------------------------------------------ constantes

LIMITES = {"procedimento": 20, "descritivo": 25, "misto": 25}

SENT_SPLIT = re.compile(r"(?<=[.!?:])\s+")
WORDISH = re.compile(r"[\w'&/’-]+")
PALAVRA = re.compile(r"[^\W\d_]+(?:-[^\W\d_]+)*")

# Regra 3.5: gerúndio. Palavras que terminam como gerúndio mas não são gerúndio.
NAO_GERUNDIO = {
    "quando", "comando", "brando", "bando", "contrabando", "memorando",
    "nefando", "venerando", "ando", "mando", "demando", "desmando", "abrando",
    "adendo", "dividendo", "minuendo", "subtraendo", "remendo", "estupendo",
    "tremendo", "horrendo", "reverendo", "crescendo", "lindo", "vindo",
    "infindo", "redondo", "hediondo", "entendo", "defendo", "prendo",
    "acendo", "estendo", "pretendo", "suspendo", "dependo", "aprendo",
    "compreendo", "rendo", "ofendo", "fernando", "orlando", "armando",
    "rolando", "rondo",
}
GERUNDIO = re.compile(r"^[^\W\d_]{2,}(?:ando|endo|indo|ondo)$", re.IGNORECASE)

AUX_GERUNDIO = re.compile(
    r"\b(?:estar|está|estão|estou|estamos|estava|estavam|esteve|estará|estarão|"
    r"esteja|estejam|estiver|estiverem|ficar|fica|ficam|ficou|vai|vão|vou|vamos|"
    r"irá|irão|iremos|continua|continuam|continuar|continue|segue|seguem|"
    r"anda|andam|vem|vêm)\s+(?:[^\W\d_]+\s+)?([^\W\d_]+(?:ando|endo|indo|ondo))\b",
    re.IGNORECASE,
)

# Regra 3.4: particípios irregulares mais comuns.
PART_IRREG = (
    r"feit[oa]s?|dit[oa]s?|post[oa]s?|vist[oa]s?|escrit[oa]s?|abert[oa]s?|"
    r"cobert[oa]s?|aceit[oa]s?|entregues?|ganh[oa]s?|gast[oa]s?|pag[oa]s?|"
    r"impress[oa]s?|eleit[oa]s?|pres[oa]s?|solt[oa]s?|mort[oa]s?|aces[oa]s?|"
    r"suspens[oa]s?|extint[oa]s?|express[oa]s?|compost[oa]s?|dispost[oa]s?|"
    r"expost[oa]s?|repost[oa]s?|descrit[oa]s?|frit[oa]s?|sido"
)
PART = rf"(?:[^\W\d_]+(?:ad|id|íd)[oa]s?|{PART_IRREG})"
PART_SING = r"(?:[^\W\d_]+(?:ado|ido|ído)|feito|dito|posto|visto|escrito|aberto|coberto|aceito|entregue|ganho|gasto|pago|impresso|eleito|preso|solto|morto|aceso|suspenso|extinto|expresso|composto|disposto|exposto|reposto|descrito|sido)"

# Substantivos e adjetivos que parecem particípios.
NAO_PARTICIPIO = {
    "cuidado", "cuidados", "sentido", "sentidos", "lado", "lados", "estado",
    "estados", "resultado", "resultados", "dado", "dados", "teclado",
    "teclados", "cadeado", "mercado", "recado", "legado", "soldado", "ruído",
    "ruídos", "ouvido", "partido", "tecido", "fluido", "fluidos", "pedido",
    "pedidos", "significado", "significados", "marido", "vestido", "prado",
    "pecado", "bocado", "senado", "condado", "reinado", "atestado",
    "certificado", "certificados", "comunicado", "mandado", "ido",
}

TER_HAVER = (
    r"(?:tem|têm|tenho|temos|tinha|tinham|tínhamos|tive|teve|tiveram|tivemos|"
    r"terá|terão|teria|teriam|tenha|tenham|tiver|tiverem|tivesse|tivessem|ter|"
    r"tendo|há|hei|havia|haviam|houve|haverá|haveria|haja|hajam|houver|"
    r"houvesse|haver|havendo)"
)
TEMPO_COMPOSTO = re.compile(
    rf"\b{TER_HAVER}\s+(?:não\s+|já\s+|sempre\s+)?({PART_SING})\b", re.IGNORECASE
)

SER = (
    r"(?:é|são|foi|foram|era|eram|será|serão|seria|seriam|seja|sejam|for|forem|"
    r"fosse|fossem|ser|sendo|sido)"
)
PASSIVA_POR = re.compile(
    rf"\b{SER}\s+(?:[^\W\d_]+\s+)?({PART})\s+(?:por|pelo|pela|pelos|pelas)\b",
    re.IGNORECASE,
)
PASSIVA_COMPLEXA = re.compile(
    r"\b(?:deve|devem|deverá|deverão|deveria|deveriam|pode|podem|poderá|poderão|"
    r"poderia|poderiam|precisa|precisam|tem\s+que|têm\s+que|tem\s+de|têm\s+de|"
    r"vai|vão|irá|irão)\s+(?:não\s+)?ser\s+(" + PART + r")\b",
    re.IGNORECASE,
)
PASSIVA_SIMPLES = re.compile(rf"\b{SER}\s+({PART})\b", re.IGNORECASE)

# Regra 3.8: "-se" passivo ou indeterminado.
SE_ERRO = {
    "recomenda", "recomendam", "sugere", "sugerem", "aconselha", "aconselham",
    "deve", "devem", "pode", "podem", "solicita", "solicitam", "pede", "pedem",
    "sabe", "verifica", "verificam", "observa", "observam", "nota", "utiliza",
    "utilizam", "usa", "usam", "faz", "fazem", "tem", "considera", "consideram",
    "espera", "esperam", "precisa", "precisam", "necessita", "necessitam",
    "exige", "exigem", "permite", "permitem", "proíbe", "proíbem", "instala",
    "instalam", "procede", "efetua", "efetuam", "realiza", "realizam",
    "executa", "executam", "configura", "configuram", "aplica", "aplicam",
    "remove", "removem", "cria", "criam", "inicia", "iniciam", "desliga",
    "desligam", "ajusta", "ajustam", "abre", "abrem", "fecha", "fecham",
}
SE_OK = {
    "certifique", "certifiquem", "assegure", "assegurem", "lembre", "lembrem",
    "afaste", "afastem", "mantenha", "mantenham", "dirija", "dirijam",
    "abstenha", "abstenham", "aproxime", "aproximem", "posicione",
    "posicionem", "cadastre", "cadastrem", "inscreva", "inscrevam", "conecte",
    "conectem", "desconecte", "desconectem", "proteja", "protejam", "sente",
    "sentem", "levante", "levantem", "deite", "deitem", "identifique",
    "identifiquem", "acomode", "acomodem", "prepare", "preparem",
}
SE_ENCLITICO = re.compile(r"\b([^\W\d_]+)-se\b", re.IGNORECASE)
SE_PROCLITICO = re.compile(
    r"\b(?:não|que|já|onde|como|também|nunca)\s+se\s+"
    r"(?:recomenda|sugere|aconselha|deve|devem|pode|podem|solicita|pede|"
    r"exige|permite|precisa|usa|usam|faz|fazem|instala|instalam|executa|"
    r"executam|configura|configuram|inicia|iniciam|remove|removem|altera|"
    r"alteram|aplica|aplicam|verifica|verificam)\b",
    re.IGNORECASE,
)

# Regra 3.9: futuro do pretérito e pretérito imperfeito.
CONDICIONAL = {
    w + s
    for w in (
        "deveria", "poderia", "seria", "teria", "haveria", "faria", "iria",
        "estaria", "precisaria", "gostaria", "conviria", "recomendaria",
        "diria", "traria", "viria", "daria", "ficaria", "causaria",
        "funcionaria", "aconteceria", "ocorreria", "permitiria", "mostraria",
        "existiria", "afetaria", "resultaria",
    )
    for s in ("", "m")
} | {"deveríamos", "poderíamos", "seríamos", "teríamos", "faríamos", "iríamos"}
CONDICIONAL_GENERICO = re.compile(r"^[^\W\d_]{2,}(?:aria|eria|iria)(?:m)?$|^[^\W\d_]+ríamos$")
NAO_CONDICIONAL = {
    "bateria", "baterias", "galeria", "engenharia", "padaria", "secretaria",
    "portaria", "maquinaria", "carpintaria", "serralheria", "tesouraria",
    "livraria", "joalheria", "cervejaria", "sorveteria", "lavanderia",
    "pizzaria", "loteria", "artilharia", "cavalaria", "infantaria", "ferraria",
    "olaria", "drogaria", "papelaria", "relojoaria", "marcenaria", "funilaria",
    "alvenaria", "tinturaria", "varia", "variam", "avaria", "avarias",
    "contraria", "contrariam", "maria", "ferragem", "hamburgueria",
    "camaria", "chaveiraria", "ourivesaria", "mercearia", "gritaria",
    "concessionaria", "auditoria", "consultoria",
}
IMPERFEITO = {
    "era", "eram", "éramos", "estava", "estavam", "estávamos", "tinha",
    "tinham", "tínhamos", "havia", "haviam", "fazia", "faziam", "podia",
    "podiam", "devia", "deviam", "ia", "iam", "vinha", "vinham", "existia",
    "existiam", "funcionava", "funcionavam", "ficava", "ficavam", "precisava",
    "precisavam", "queria", "queriam", "sabia", "sabiam", "dizia", "diziam",
}
IMPERFEITO_GENERICO = re.compile(r"^[^\W\d_]{2,}(?:avam|ávamos)$")

# Palavras e expressões proibidas ou não recomendadas.
VAGAS = {
    "talvez": "escreva o fato ou a condição",
    "possivelmente": "escreva o fato ou a condição",
    "provavelmente": "escreva o fato ou a condição",
    "eventualmente": "use \"às vezes\" ou \"no fim\"",
    "convém": "use o imperativo",
    "outrossim": "use \"também\"",
    "ademais": "use \"também\"",
    "supracitado": "repita o nome do item",
    "supracitada": "repita o nome do item",
    "aludido": "repita o nome do item",
    "aludida": "repita o nome do item",
    "mediante": "use \"com\" ou \"por meio de\"",
    "utilizar": "use \"usar\"",
    "possuir": "use \"ter\"",
}
TER_QUE = re.compile(r"\b(?:ter|tem|têm|temos|tenho|teve|terá|tenha|tenham)\s+(?:que|de)\s+[^\W\d_]+(?:ar|er|ir|or)\b", re.IGNORECASE)
COLOQUIAL = {
    "pra", "pras", "pro", "pros", "tá", "tô", "cê", "né", "vc", "vcs", "tb",
    "tbm", "pq", "blz", "q", "td", "tds", "msm", "ñ",
}
MESOCLISE = re.compile(
    r"\b[^\W\d_]+-(?:me|te|se|lhe|lhes|nos|vos|o|a|os|as|lo|la|los|las)-"
    r"(?:ei|ás|á|emos|eis|ão|ia|ias|íamos|íeis|iam)\b",
    re.IGNORECASE,
)
VERBO_SUPORTE = re.compile(
    r"\b(?:realiz|efetu|execut|proced|promov|providenci|fa[zç]|fiz|fe[zi])[^\W\d_]*\s+"
    r"(?:a|o|as|os|à|ao|às|aos|uma|um)\s+([^\W\d_]+(?:ção|ções|mento|mentos|agem|agens|são|sões))\b",
    re.IGNORECASE,
)
NAO_SUPORTE = {
    "procedimento", "procedimentos", "documento", "documentos", "equipamento",
    "equipamentos", "versão", "sessão", "conexão",
}
CADEIA_DE = re.compile(
    r"(?:\b(?:de|do|da|dos|das)\s+[^\W\d_]+\s+){3}(?:de|do|da|dos|das)\s+[^\W\d_]+",
    re.IGNORECASE,
)

# Regra 1.17: Filtro anti-slop e economia de tokens de IA
SLOP_ABERTURA = re.compile(
    r"^(?:"
    r"certamente|"
    r"com\s+certeza|"
    r"com\s+(?:todo\s+o\s+)?prazer|"
    r"olá|"
    r"oi|"
    r"bom\s+dia|"
    r"boa\s+(?:tarde|noite)|"
    r"saudações|"
    r"como\s+uma?\s+(?:ia|modelo\s+de\s+linguagem|assistente)|"
    r"claro\s+que\s+sim|"
    r"sem\s+dúvida|"
    r"perfeito|"
    r"excelente|"
    r"entendido|"
    r"compreendido|"
    r"aqui\s+está|"
    r"aqui\s+estão|"
    r"segue(?:\s+abaixo|\s+a\s+resposta)?"
    r")(?:\s*[,!.:]|\s*$)|"
    r"^claro(?:\s*[,!]|\s*$)",
    re.IGNORECASE,
)

SLOP_TRANSICAO = re.compile(
    r"\b(?:"
    r"vale\s+(?:destacar|ressaltar|lembrar|notar|pontuar|mencionar|frisar|salientar|enfatizar)|"
    r"é\s+(?:importante|crucial|fundamental|essencial|relevante|válido|vital|imperativo|bom)\s+(?:notar|destacar|ressaltar|lembrar|frisar|mencionar|pontuar|salientar|enfatizar|ter\s+em\s+mente|sublinhar)|"
    r"cabe\s+(?:destacar|ressaltar|lembrar|notar|mencionar|pontuar|salientar|enfatizar)|"
    r"cumpre\s+(?:notar|destacar|lembrar|ressaltar)|"
    r"importante\s+(?:notar|destacar|ressaltar|lembrar|frisar|mencionar|salientar)|"
    r"convém\s+(?:notar|lembrar|destacar|ressaltar)"
    r")\s+(?:que|:)\b",
    re.IGNORECASE,
)

SLOP_FECHAMENTO = re.compile(
    r"\b(?:"
    r"em\s+(?:suma|resumo|conclusão)|"
    r"espero\s+(?:ter\s+(?:ajudado|sido\s+útil)|que\s+(?:isso\s+)?ajude)|"
    r"(?:fique|sinta-se)\s+à\s+vontade\s+para|"
    r"(?:estou|fico|sempre)\s+à\s+disposição|"
    r"(?:se|caso)\s+(?:você\s+)?(?:tiver|tenha|precisar)\s+(?:alguma\s+dúvida|de\s+mais\s+(?:ajuda|alguma\s+coisa))|"
    r"qualquer\s+dúvida[,\s]|"
    r"restou\s+alguma\s+dúvida|"
    r"não\s+hesite\s+em\s+(?:perguntar|contatar|chamar)|"
    r"conte\s+comigo|"
    r"atenciosamente|"
    r"cordialmente"
    r")\b",
    re.IGNORECASE,
)

MERMAID_LABEL = re.compile(
    r"\[(?:\/|\\)?([a-zA-Zà-ÿÀ-ß0-9\s,.:;?!_-]+?)(?:\/|\\)?\]|"
    r"\{+([a-zA-Zà-ÿÀ-ß0-9\s,.:;?!_-]+?)\}+|"
    r"\(+([a-zA-Zà-ÿÀ-ß0-9\s,.:;?!_-]+?)\)+|"
    r"\|([^\|]+?)\||"
    r"\-\-\s*([^-\n]+?)\s*\-\->"
)

# ------------------------------------------------------------------ auxiliares


def contem_emoji(texto):
    """Detecta emojis em texto técnico."""
    for ch in texto:
        cp = ord(ch)
        if 0x1F300 <= cp <= 0x1FAFF or 0x2600 <= cp <= 0x27BF or 0xFE00 <= cp <= 0xFE0F:
            return True
        if unicodedata.category(ch) in ("So", "Sk") and cp > 0x2000:
            return True
    return False


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def tem_acento(s):
    return s != sem_acento(s)


def parece_participio(w):
    lw = w.lower()
    if lw in NAO_PARTICIPIO:
        return False
    # "válido", "rápido", "líquido": acento antes de "-ido" indica adjetivo.
    base = re.sub(r"(?:ído|ída|ídos|ídas)$", "", lw)
    if tem_acento(base):
        return False
    return True


def extract_mermaid_labels(line):
    """Extrai os textos descritivos de nós e arestas de diagramas Mermaid para validação PTS (Regra 10.2)."""
    matches = MERMAID_LABEL.findall(line)
    labels = []
    for m in matches:
        text = next((t for t in m if t), "").strip()
        if text and not re.match(r"^(?:TD|LR|TB|RL|BT|graph|flowchart|subgraph|end)$", text, re.IGNORECASE):
            labels.append(text)
    if labels:
        return ". ".join(labels) + "."
    return ""


def clean_markdown_lines(raw_text):
    """Substitui blocos não controlados por linhas vazias mantendo os números de linha exatos."""
    raw_text = raw_text.replace("\r\n", "\n")
    lines = raw_text.split("\n")
    cleaned = []
    in_yaml = False
    code_fence = None
    in_mermaid = False
    in_comment = False

    for idx, line in enumerate(lines):
        stripped = line.strip()

        # Cabeçalho YAML
        if idx == 0 and stripped == "---":
            in_yaml = True
            cleaned.append("")
            continue
        if in_yaml:
            if stripped == "---":
                in_yaml = False
            cleaned.append("")
            continue

        # Comentários HTML
        if in_comment:
            if "-->" in stripped:
                in_comment = False
            cleaned.append("")
            continue
        if stripped.startswith("<!--"):
            if not stripped.endswith("-->") or stripped == "<!--":
                in_comment = True
            cleaned.append("")
            continue

        # Fechamento ou conteúdo de bloco de código
        if code_fence:
            if stripped.startswith(code_fence):
                code_fence = None
                in_mermaid = False
                cleaned.append("")
                continue
            if in_mermaid:
                labels = extract_mermaid_labels(stripped)
                cleaned.append(f"- {labels}" if labels else "")
                continue
            cleaned.append("")
            continue

        # Abertura de bloco de código (``` ou ~~~)
        if stripped.startswith("```") or stripped.startswith("~~~"):
            fence = stripped[:3]
            # Bloco de código de uma linha só: ```codigo```
            if stripped.count(fence) >= 2 and stripped.endswith(fence) and len(stripped) > 3:
                cleaned.append("")
                continue
            code_fence = fence
            in_mermaid = "mermaid" in stripped.lower()
            cleaned.append("")
            continue

        # Citações (regra: ignora citações)
        if stripped.startswith(">"):
            cleaned.append("")
            continue

        # Linha de texto comum
        l = line
        # Entidades HTML (&nbsp;, &copy;, etc.) não contam como ponto e vírgula
        l = re.sub(r"&[a-zA-Z0-9#]+;", " ", l)
        l = re.sub(r"`[^`\n]+`", " CODE ", l)
        l = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", l)
        l = re.sub(r"https?://\S+", " URL ", l)
        l = re.sub(r"^>\s?", " ", l)
        # Texto entre aspas conta como uma palavra e não é controlado (regra 8.6)
        l = re.sub(r"\"[^\"\n]*\"|“[^”\n]*”|«[^»\n]*»", " QUOTED ", l)
        cleaned.append(l)

    return cleaned


def count_words(sentence):
    """Conta palavras com as convenções da seção 8."""
    s = re.sub(r"\([^)]*\)", " PAREN ", sentence)  # regra 8.5
    s = re.sub(r"\*\*|\*|__|_|#+", " ", s)  # marcas de Markdown
    return len(WORDISH.findall(s))  # palavra com hífen = 1 (regra 8.7)


def iter_sentences(block):
    for part in SENT_SPLIT.split(block):
        part = part.strip()
        if part and (WORDISH.search(part) or contem_emoji(part)):
            yield part


# ------------------------------------------------------------------ vocabulário


def _plurais(w):
    if w.endswith("ão"):
        return {w[:-2] + "ões", w[:-2] + "ães", w + "s"}
    if w[-1] in "aeiouáéíóúâêôã":
        return {w + "s"}
    if w.endswith("m"):
        return {w[:-1] + "ns"}
    if w.endswith(("r", "z")):
        return {w + "es"}
    if w.endswith("n"):
        return {w + "s", w + "es"}
    if w.endswith("s"):
        return {w, sem_acento(w[-2:]).join([w[:-2], ""]) + "es"}
    if w.endswith("al") or w.endswith("ul"):
        return {w[:-1] + "is"}
    if w.endswith("el"):
        return {w[:-2] + "éis", w[:-2] + "eis"}
    if w.endswith("ol"):
        return {w[:-2] + "óis"}
    if w.endswith("il"):
        return {w[:-1] + "s", w[:-2] + "eis"}
    if w.endswith("x"):
        return {w}
    return {w + "s"}


def _flexionar(w, cls):
    out = {w} | _plurais(w)
    if cls in ("adj", "num", "pron"):
        fems = []
        if w.endswith("o"):
            fems.append(w[:-1] + "a")
        elif w.endswith("or"):
            fems.append(w + "a")
        elif w.endswith("ês"):
            fems.append(w[:-2] + "esa")
        elif w.endswith("ão"):
            fems.append(w[:-2] + "ã")
        for f in fems:
            out |= {f} | _plurais(f)
        if cls == "adj":
            base = fems[0] if fems else w
            out.add(sem_acento(base) + "mente")
    return out


def _conjugar(inf):
    """Gera as formas permitidas (regra 3.2) de um verbo regular."""
    out = {inf}
    if inf.endswith(("por", "pôr")) or len(inf) < 3:
        return out
    s, t = inf[:-2], inf[-2:]
    if t == "ar":
        se = s
        if s.endswith("c"):
            se = s[:-1] + "qu"
        elif s.endswith("g"):
            se = s + "u"
        elif s.endswith("ç"):
            se = s[:-1] + "c"
        out |= {s + x for x in ("o", "a", "am", "amos", "ou", "aram", "ará", "arão",
                                "aremos", "arei", "ar", "arem", "armos",
                                "ado", "ada", "ados", "adas")}
        out |= {se + x for x in ("ei", "e", "em", "emos")}
        if s.endswith("e"):
            # Verbos em "-ear" ("bloquear"): "bloqueio", "bloqueia", "bloqueie".
            out |= {s + x for x in ("io", "ia", "iam", "ie", "iem")}
    elif t == "er":
        sa = s
        if s.endswith("c"):
            sa = s[:-1] + "ç"
        elif s.endswith("g"):
            sa = s[:-1] + "j"
        out |= {s + x for x in ("e", "em", "emos", "i", "eu", "eram", "erá", "erão",
                                "eremos", "erei", "er", "erem", "ermos",
                                "ido", "ida", "idos", "idas")}
        out |= {sa + x for x in ("o", "a", "am", "amos")}
    elif t == "ir":
        if s.endswith("u") and not s.endswith(("gu", "qu")):
            out |= {s + x for x in ("o", "i", "em", "ímos", "í", "iu", "íram", "irá",
                                    "irão", "iremos", "irei", "a", "am", "amos",
                                    "ir", "írem", "irmos", "ído", "ída", "ídos", "ídas")}
            return out
        sa = s
        if s.endswith(("gu", "qu")):
            sa = s[:-1]
        elif s.endswith("g"):
            sa = s[:-1] + "j"
        elif s.endswith("c"):
            sa = s[:-1] + "ç"
        out |= {s + x for x in ("e", "em", "imos", "i", "iu", "iram", "irá", "irão",
                                "iremos", "irei", "ir", "irem", "irmos",
                                "ido", "ida", "idos", "idas")}
        out |= {sa + x for x in ("o", "a", "am", "amos")}
    return out


VOCAB_PADRAO = Path(__file__).resolve().parent.parent / "references" / "dicionario.csv"
_LINHA_MD = re.compile(r"^([^\W\d_a-zà-ÿ][^a-zà-ÿ\[\]()]*?)\s+\(([a-z, ]+)\)(?:\s+\[(.*?)\])?\s*$")


def ler_entradas(path, todas=False):
    """Devolve as palavras aprovadas como (palavra, classes, formas irregulares).

    Com todas=True, devolve também as palavras não aprovadas. As verificações de gramática
    (subjuntivo, sujeito) usam todas as palavras, porque o erro é de gramática e não de vocabulário.

    Lê dicionario.csv (a fonte do vocabulário) ou um arquivo no formato de vocabulario.md.
    """
    path = Path(path)
    entradas = []
    if path.suffix.lower() == ".csv":
        import csv
        with open(path, encoding="utf-8", newline="") as fh:
            for l in csv.DictReader(fh):
                if not todas and l.get("status", "aprovada") != "aprovada":
                    continue
                formas = [f.strip() for f in (l.get("formas_irregulares") or "").split("|") if f.strip()]
                entradas.append((l["palavra"].strip(), [l["classe"].strip()], formas))
        return entradas
    for line in path.read_text(encoding="utf-8").splitlines():
        m = _LINHA_MD.match(line.strip())
        if not m:
            continue
        head, classes, forms = m.groups()
        formas = [f.strip() for f in forms.split(",")] if forms else []
        entradas.append((head.strip(), [c.strip() for c in classes.split(",")], formas))
    return entradas


def load_word_list(path):
    """Lê o vocabulário (dicionario.csv ou vocabulario.md) e devolve o conjunto de formas permitidas."""
    approved = set()
    for head, cls_list, formas in ler_entradas(path):
        words = head.lower().split()
        for w in words:
            approved.add(w)
        for f in formas:
            for w in f.lower().split():
                approved.add(w)
                approved |= _plurais(w) if not w.endswith("s") else {w}
        for cls in cls_list:
            for w in words:
                if cls == "v":
                    approved |= _conjugar(w)
                elif cls in ("s", "adj", "num", "pron"):
                    approved |= _flexionar(w, cls)
    return approved


NOMES_TECNICOS_PADRAO = VOCAB_PADRAO.parent / "nomes-tecnicos.csv"


def load_nomes_tecnicos(path):
    """Lê uma lista de nomes técnicos (CSV com as colunas palavra e classe) e devolve as formas.

    Estas formas saem somente da lista CONFERIR. Elas não mudam a verificação de palavras
    não recomendadas.
    """
    import csv
    formas = set()
    with open(path, encoding="utf-8-sig", newline="") as fh:
        leitor = csv.DictReader(fh)
        if not {"palavra", "classe"} <= set(leitor.fieldnames or []):
            raise ValueError(f"{path}: as colunas \"palavra\" e \"classe\" são necessárias")
        for l in leitor:
            for w in (l["palavra"] or "").strip().lower().split():
                formas |= _flexionar(w, (l["classe"] or "s").strip())
    return formas


_NAO_REC_CACHE = {}
# Formas de verbos não recomendados que, em texto técnico, quase sempre são nomes.
# Lista feita com base nos falsos alarmes medidos ("o cobre", "a junta").
HOMOGRAFOS_NOMES = {"cobre", "junta", "juntas"}


def nao_recomendadas(path=None):
    """Devolve {forma: (PALAVRA, alternativas)} das palavras com o status "nao_aprovada".

    Uma forma que também pertence a uma palavra aprovada ("leve", de LEVAR e de LEVE) fica fora.
    """
    path = Path(path) if path else VOCAB_PADRAO
    if path in _NAO_REC_CACHE:
        return _NAO_REC_CACHE[path]
    out = {}
    if path.suffix.lower() == ".csv" and path.exists():
        import csv
        aprovadas = load_word_list(path)
        with open(path, encoding="utf-8", newline="") as fh:
            for l in csv.DictReader(fh):
                if l.get("status") != "nao_aprovada":
                    continue
                head = l["palavra"].strip().lower()
                if " " in head:
                    continue
                formas = {head}
                if l["classe"] == "v":
                    formas |= _conjugar(head)
                elif l["classe"] in ("s", "adj"):
                    formas |= _flexionar(head, l["classe"])
                for f in (l.get("formas_irregulares") or "").split("|"):
                    if f.strip():
                        formas.add(f.strip().lower())
                for f in formas:
                    if f not in aprovadas and f not in HOMOGRAFOS_NOMES:
                        out[f] = (l["palavra"].strip(), l["alternativas"].strip())
    _NAO_REC_CACHE[path] = out
    return out


def check_nao_recomendadas(texto, report, loc, rigor="pragmatico", path=None):
    """Regra 1.1: aponta as palavras não recomendadas do dicionário e dá as alternativas."""
    tabela = nao_recomendadas(path)
    if not tabela:
        return
    fn = report.error if rigor == "estrito" else report.warn
    for word in PALAVRA.findall(texto):
        if word.isupper() or any(c.isupper() for c in word[1:]):
            continue
        lw = word.lower()
        if lw in tabela:
            palavra, alternativas = tabela[lw]
            report.nao_rec[palavra] = report.nao_rec.get(palavra, 0) + 1
            fn(loc, "1.1", f"palavra não recomendada \"{word}\" ({palavra}): use {alternativas}.")


CLITICOS = {"o", "a", "os", "as", "lo", "la", "los", "las", "no", "na", "nos",
            "nas", "me", "te", "se", "lhe", "lhes", "vos"}
INF_ACENTO = {"á": "ar", "ê": "er", "í": "ir", "ô": "or"}


def palavra_aprovada(lw, approved):
    if lw in approved or len(lw) <= 1:
        return True
    partes = [p for p in lw.split("-") if p]
    if len(partes) > 1 and partes[-1] in CLITICOS:
        base = partes[0]
        if partes[-1] in ("lo", "la", "los", "las"):
            if base[-1] in INF_ACENTO:
                base = base[:-1] + INF_ACENTO[base[-1]]
            elif base.endswith("i"):
                base = base + "r"
        return base in approved
    return all(p in approved for p in partes)


# ------------------------------------------------------------------ verificações


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.unknown = {}
        self.nao_rec = {}

    def error(self, loc, rule, msg):
        self.errors.append((loc, rule, msg))

    def warn(self, loc, rule, msg):
        self.warnings.append((loc, rule, msg))

    def to_dict(self):
        return {
            "valido": len(self.errors) == 0,
            "total_erros": len(self.errors),
            "total_avisos": len(self.warnings),
            "erros": [
                {"local": loc, "regra": rule, "tipo": "erro", "mensagem": msg}
                for loc, rule, msg in self.errors
            ],
            "avisos": [
                {"local": loc, "regra": rule, "tipo": "aviso", "mensagem": msg}
                for loc, rule, msg in self.warnings
            ],
            "palavras_desconhecidas": sorted(self.unknown, key=self.unknown.get, reverse=True) if self.unknown else [],
            "estatisticas": self.estatisticas(),
        }

    def estatisticas(self):
        """Contagem das ocorrências por regra e por palavra não recomendada."""
        por_regra = {}
        for _, rule, _ in self.errors + self.warnings:
            por_regra[rule] = por_regra.get(rule, 0) + 1
        return {
            "por_regra": dict(sorted(por_regra.items(), key=lambda x: -x[1])),
            "nao_recomendadas": dict(sorted(self.nao_rec.items(), key=lambda x: -x[1])),
        }

    def print_estatisticas(self):
        est = self.estatisticas()
        print("\nESTATÍSTICAS")
        print("Ocorrências por regra:")
        for rule, n in est["por_regra"].items():
            print(f"  {rule}: {n}")
        if est["nao_recomendadas"]:
            print("Palavras não recomendadas:")
            for p, n in est["nao_recomendadas"].items():
                print(f"  {p}: {n}")

    def print_text(self, rigor="pragmatico"):
        for loc, rule, msg in self.errors:
            print(f"ERRO    {loc} [regra {rule}] {msg}")
        for loc, rule, msg in self.warnings:
            print(f"AVISO   {loc} [regra {rule}] {msg}")
        if self.unknown and rigor == "estrito":
            words = sorted(self.unknown, key=self.unknown.get, reverse=True)
            print(f"\nCONFERIR {len(words)} palavras não estão no vocabulário.")
            print("         Cada uma deve ser um nome técnico ou um verbo técnico:")
            for chunk in [words[i:i + 10] for i in range(0, len(words), 10)]:
                print("         " + ", ".join(chunk))

        print(f"\nResultado: {len(self.errors)} erros, {len(self.warnings)} avisos.")
        if not self.errors:
            print("O texto obedece às regras estruturais do PTS que esta ferramenta pode verificar.")
            print("Esta ferramenta não sabe se cada palavra tem o sentido correto.")

    def print_agent(self, rigor="pragmatico"):
        for loc, rule, msg in self.errors:
            print(f"[ERRO] {loc} (regra {rule}): {msg}")
        for loc, rule, msg in self.warnings:
            print(f"[AVISO] {loc} (regra {rule}): {msg}")
        if self.unknown and rigor == "estrito":
            words = sorted(self.unknown, key=self.unknown.get, reverse=True)
            amostra = ", ".join(words[:15])
            print(f"[INFO] {len(words)} palavras fora do vocabulário: {amostra}")
        if not self.errors and not self.warnings:
            print("STATUS: OK (0 erros, 0 avisos)")
        elif not self.errors:
            print(f"STATUS: OK_COM_AVISOS (0 erros, {len(self.warnings)} avisos)")
        else:
            print(f"STATUS: ERRO ({len(self.errors)} erros, {len(self.warnings)} avisos)")

    def print_json(self):
        print(json.dumps(self.to_dict(), ensure_ascii=False, indent=2))


# Regra 3.2 / RG-1: indicativo depois de "certifique-se de que".
SUBJ_IRREG = {
    "esteja", "estejam", "seja", "sejam", "haja", "hajam", "tenha", "tenham",
    "possa", "possam", "faça", "façam", "vá", "dê", "deem", "saiba", "saibam",
    "queira", "queiram", "venha", "venham", "ponha", "ponham", "traga", "tragam",
    "diga", "digam", "veja", "vejam", "leia", "leiam", "ouça", "ouçam",
    "perca", "percam", "meça", "meçam", "peça", "peçam", "caiba", "caibam",
    "contenha", "contenham", "mantenha", "mantenham", "obtenha", "obtenham",
    "cubra", "cubram", "suba", "subam", "sirva", "sirvam", "siga", "sigam",
}
DETERMINANTES = {
    "o", "a", "os", "as", "um", "uma", "uns", "umas", "de", "do", "da", "dos", "das",
    "no", "na", "nos", "nas", "ao", "aos", "à", "às", "pelo", "pela", "pelos", "pelas",
    "em", "com", "por", "para", "sem", "sob", "entre", "este", "esta", "estes", "estas",
    "esse", "essa", "esses", "essas", "seu", "sua", "seus", "suas", "cada", "todo",
    "toda", "todos", "todas", "outro", "outra", "outros", "outras", "nenhum", "nenhuma",
    "qualquer", "mesmo", "mesma", "novo", "nova",
}
# Palavras comuns que coincidem com uma forma do subjuntivo de um verbo do vocabulário.
# Regra 4.2: sujeito explícito depois de "se" e "quando".
SE_QUANDO_VERBO = re.compile(
    r"(?:^|[,:]\s*|\b(?:e|mas|ou|somente|só)\s+)se\s+(?:não\s+)?([^\W\d_]+)\b"
    r"|\bquando\s+(?:não\s+)?([^\W\d_]+)\b",
    re.IGNORECASE,
)
FUT_SUBJ_IRREG = {
    "fizer", "fizerem", "puder", "puderem", "tiver", "tiverem", "estiver", "estiverem",
    "vier", "vierem", "puser", "puserem", "quiser", "quiserem", "souber", "souberem",
    "disser", "disserem", "trouxer", "trouxerem", "der", "derem", "vir", "virem",
    "mantiver", "mantiverem", "obtiver", "obtiverem", "contiver", "contiverem",
    "retiver", "retiverem", "puderem", "couber", "couberem", "fizermos",
}
# Verbos impessoais: não têm sujeito ("Se houver vazamentos", "Quando for necessário").
FUT_SUBJ_IMPESSOAL = {"houver", "for", "forem", "fizer-se"}
_FUT_SUBJ_CACHE = None


def formas_futuro_subjuntivo(path=None):
    """Devolve as formas de 3.ª pessoa do futuro do subjuntivo dos verbos do vocabulário."""
    global _FUT_SUBJ_CACHE
    if _FUT_SUBJ_CACHE is not None and path is None:
        return _FUT_SUBJ_CACHE
    if path is None:
        path = VOCAB_PADRAO
    out = set(FUT_SUBJ_IRREG)
    if Path(path).exists():
        for head, classes, formas in ler_entradas(path, todas=True):
            if "v" not in classes or " " in head:
                continue
            inf = head.lower()
            irreg = {f.lower() for f in formas if f.lower().endswith(("er", "erem"))}
            out |= irreg
            # Sem forma irregular, o futuro do subjuntivo é igual ao infinitivo.
            if not irreg and inf.endswith(("ar", "er", "ir")):
                out |= {inf, inf + "em"}
    _FUT_SUBJ_CACHE = out - FUT_SUBJ_IMPESSOAL
    return _FUT_SUBJ_CACHE


def check_sujeito_condicao(sent, report, loc):
    formas = formas_futuro_subjuntivo()
    for m in SE_QUANDO_VERBO.finditer(sent):
        verbo = (m.group(1) or m.group(2)).lower()
        if verbo in formas:
            report.error(loc, "4.2", f"oração sem sujeito \"{m.group(0).strip()}\": escreva o sujeito. "
                         f"Exemplo: \"Se você remover o painel\".")
            return


# RG-7: abreviaturas latinas e abreviaturas de palavras comuns.
ABREVIATURA = re.compile(
    r"(?<![\w.])(?:e\.\s?g\.|i\.\s?e\.|etc\.|cf\.|vs\.|viz\.|et\s+al\.|p\.\s?ex\.|obs\.)",
    re.IGNORECASE,
)

# RG-9: formas duplas e formas fora do VOLP.
FORMA_DUPLA = re.compile(r"\b[^\W\d_]+\((?:a|as|os|o)\)(?![\w])", re.IGNORECASE)
FORMA_NAO_VOLP = re.compile(
    r"\b(?:todes|elu|delu|nelu|amigues|[^\W\d_]{2,}x(?=s?\b)(?<!ex)(?<!ax)(?<!ix)(?<!ox)(?<!ux)s?|[^\W\d_]+@s?(?![\w.]))",
    re.IGNORECASE,
)

# Regra 2.3: somente "este" e "isto" como demonstrativos.
DEMONSTRATIVO_ESSE = {
    "esse", "essa", "esses", "essas", "isso", "desse", "dessa", "desses", "dessas",
    "disso", "nesse", "nessa", "nesses", "nessas", "nisso",
}
NAO_SUBJ = {"este", "estes", "esse", "esses", "leve", "leves", "entre", "sobre", "cobre"}
QUE_INDICATIVO = re.compile(
    r"\b(?:certifique-se|certifiquem-se|assegure-se|assegurem-se|garanta|garantam)"
    r"\s+(?:de\s+)?que\s+([^,.;:!?]+)",
    re.IGNORECASE,
)
_SUBJ_CACHE = None


def _subjuntivo_regular(inf):
    """Formas de 3.ª pessoa do presente do subjuntivo e do indicativo de um verbo regular."""
    if len(inf) < 3 or inf.endswith(("por", "pôr")):
        return set(), set()
    s, t = inf[:-2], inf[-2:]
    if t == "ar":
        se = s
        if s.endswith("c"):
            se = s[:-1] + "qu"
        elif s.endswith("g"):
            se = s + "u"
        elif s.endswith("ç"):
            se = s[:-1] + "c"
        if s.endswith("e"):
            return {s + "ie", s + "iem"}, {s + "ia", s + "iam", s + "io"}
        return {se + "e", se + "em"}, {s + "a", s + "am", s + "o"}
    if t in ("er", "ir"):
        sa = s
        if s.endswith(("gu", "qu")) and t == "ir":
            sa = s[:-1]
        elif s.endswith("g"):
            sa = s[:-1] + "j"
        elif s.endswith("c"):
            sa = s[:-1] + "ç"
        return {sa + "a", sa + "am"}, {s + "e", s + "em", sa + "o"}
    return set(), set()


def formas_subjuntivo(path=None):
    """Devolve as formas do presente do subjuntivo dos verbos do vocabulário."""
    global _SUBJ_CACHE
    if _SUBJ_CACHE is not None and path is None:
        return _SUBJ_CACHE
    if path is None:
        path = VOCAB_PADRAO
    subj, ind = set(SUBJ_IRREG), set()
    if Path(path).exists():
        for head, classes, _ in ler_entradas(path, todas=True):
            if "v" in classes and " " not in head:
                a, b = _subjuntivo_regular(head.lower())
                subj |= a
                ind |= b
    # Formas curtas como "de" (de "dar") são palavras comuns. "dê" está em SUBJ_IRREG.
    _SUBJ_CACHE = {w for w in subj - ind - NAO_SUBJ if len(w) > 2 or w in SUBJ_IRREG}
    return _SUBJ_CACHE


def check_que_indicativo(sent, report, loc):
    m = QUE_INDICATIVO.search(sent)
    if not m:
        return
    subj = formas_subjuntivo()
    anterior = ""
    for word in PALAVRA.findall(m.group(1)):
        lw = word.lower()
        # Depois de artigo, preposição ou determinante, a palavra é um substantivo
        # ("o teste", "do controle"), e não um verbo.
        if lw in subj and anterior not in DETERMINANTES:
            report.error(loc, "3.2", f"subjuntivo \"{word}\" depois de \"que\": use o indicativo. "
                         f"Exemplo: \"Certifique-se de que a válvula está fechada.\"")
            return
        anterior = lw


def check_abreviaturas(texto, report, loc):
    """RG-7. Verifica o bloco inteiro, porque o ponto da abreviatura divide a frase."""
    for m in ABREVIATURA.finditer(texto):
        report.error(loc, "RG-7", f"abreviatura \"{m.group(0)}\": escreva as palavras completas "
                     f"(por exemplo, \"por exemplo\" ou \"isto é\").")


def check_sentence(sent, mode, report, loc, rigor="pragmatico"):
    limit = LIMITES[mode]
    n = count_words(sent)
    head = sent if len(sent) <= 60 else sent[:57] + "..."
    tolerancia_zero = (rigor == "pragmatico" or mode == "procedimento")

    # Limites de palavras
    if n > 25:
        report.error(loc, "5.1/6.3", f"frase com {n} palavras (máx. {limit}): \"{head}\"")
    elif n > 20:
        if mode == "procedimento":
            report.error(loc, "5.1", f"frase com {n} palavras (máx. 20): \"{head}\"")
        elif mode == "misto":
            report.warn(loc, "5.1", f"frase com {n} palavras (máx. 20 em procedimento): \"{head}\"")

    # Ponto e vírgula
    if ";" in sent:
        report.error(loc, "8.1", f"ponto e vírgula: \"{head}\". Escreva duas frases.")

    # Regra 1.17: Filtro anti-slop e economia de tokens
    if contem_emoji(sent):
        report.error(loc, "1.17", f"emoji detectado: \"{head}\". Não use emojis em procedimentos ou comunicação técnica.")

    m_abertura = SLOP_ABERTURA.search(sent.strip())
    if m_abertura:
        report.error(loc, "1.17", f"abertura de cortesia \"{m_abertura.group(0).strip()}\": seja direto, remova a saudação.")

    m_trans = SLOP_TRANSICAO.search(sent)
    if m_trans:
        report.error(loc, "1.17", f"clichê de transição \"{m_trans.group(0)}\": remova o meta-comentário e escreva o fato diretamente.")

    m_fech = SLOP_FECHAMENTO.search(sent)
    if m_fech:
        report.error(loc, "1.17", f"fechamento prolixo \"{m_fech.group(0)}\": remova a frase vazia.")

    # Estruturas verbais complexas
    m = TEMPO_COMPOSTO.search(sent)
    if m and parece_participio(m.group(1)):
        report.error(loc, "3.4", f"tempo composto \"{m.group(0)}\": use o pretérito perfeito.")

    m = PASSIVA_COMPLEXA.search(sent)
    if m and parece_participio(m.group(1)):
        report.error(loc, "3.4", f"passiva complexa \"{m.group(0)}\": use o imperativo ou a voz ativa.")
    else:
        m = PASSIVA_POR.search(sent)
        if m and parece_participio(m.group(1)):
            report.error(loc, "3.6", f"voz passiva \"{m.group(0)}\": coloque o agente como sujeito.")
        else:
            m = PASSIVA_SIMPLES.search(sent)
            if m and parece_participio(m.group(1)):
                fn = report.error if mode == "procedimento" else report.warn
                fn(loc, "3.6", f"\"ser\" + particípio \"{m.group(0)}\": use a voz ativa. Para um estado, use \"estar\".")

    m = AUX_GERUNDIO.search(sent)
    if m and m.group(1).lower() not in NAO_GERUNDIO:
        report.error(loc, "3.5", f"locução com gerúndio \"{m.group(0)}\": use um tempo simples.")

    for m in SE_ENCLITICO.finditer(sent):
        verbo = m.group(1).lower()
        if verbo in SE_ERRO:
            report.error(loc, "3.8", f"\"{m.group(0)}\": não use \"-se\" passivo ou indeterminado. Use a voz ativa ou o imperativo.")
        elif verbo not in SE_OK:
            fn = report.error if tolerancia_zero else report.warn
            fn(loc, "3.8", f"\"{m.group(0)}\": voz passiva com \"-se\" não é permitida. Use a voz ativa ou o imperativo.")

    m = SE_PROCLITICO.search(sent)
    if m:
        report.error(loc, "3.8", f"\"{m.group(0)}\": não use \"se\" passivo ou indeterminado. Use a voz ativa ou o imperativo.")

    check_que_indicativo(sent, report, loc)
    m = FORMA_DUPLA.search(sent) or FORMA_NAO_VOLP.search(sent)
    if m:
        report.error(loc, "RG-9", f"forma \"{m.group(0)}\": use \"você\", \"a pessoa\" ou um substantivo coletivo.")
    check_sujeito_condicao(sent, report, loc)

    m = TER_QUE.search(sent)
    if m:
        report.error(loc, "3.9", f"\"{m.group(0)}\": use \"deve\" + infinitivo.")

    m = MESOCLISE.search(sent)
    if m:
        report.error(loc, "4.6", f"mesóclise \"{m.group(0)}\": reescreva com o substantivo.")

    m = VERBO_SUPORTE.search(sent)
    if m and m.group(1).lower() not in NAO_SUPORTE:
        fn = report.error if tolerancia_zero else report.warn
        fn(loc, "3.7", f"verbo genérico + substantivo \"{m.group(0)}\": use o verbo direto.")

    m = CADEIA_DE.search(sent)
    if m:
        report.warn(loc, "2.1", f"mais de três complementos com \"de\": \"{m.group(0)}\".")

    for word in PALAVRA.findall(sent):
        if word.isupper() and len(word) > 1:
            continue  # sigla, placa ou aviso em maiúsculas
        lw = word.lower()
        if lw in COLOQUIAL:
            report.error(loc, "4.2", f"forma coloquial \"{word}\": escreva a palavra completa.")
        elif lw in DEMONSTRATIVO_ESSE:
            report.error(loc, "2.3", f"demonstrativo \"{word}\": use \"este\" para o documento ou para o que vem depois. "
                         f"Para um item já mostrado, repita o nome com um artigo.")
        elif lw in CONDICIONAL:
            report.error(loc, "3.9", f"futuro do pretérito \"{word}\": use o presente, \"deve\" ou \"pode\".")
        elif lw in IMPERFEITO:
            report.error(loc, "3.2", f"pretérito imperfeito \"{word}\": use o presente ou o pretérito perfeito.")
        elif lw in VAGAS:
            report.error(loc, "1.16", f"\"{word}\" não é recomendado: {VAGAS[lw]}.")
        elif CONDICIONAL_GENERICO.match(lw) and lw not in NAO_CONDICIONAL:
            report.error(loc, "3.9", f"futuro do pretérito \"{word}\": use o presente, \"deve\" ou \"pode\".")
        elif IMPERFEITO_GENERICO.match(lw):
            report.warn(loc, "3.2", f"\"{word}\": confirme que não é pretérito imperfeito.")
        elif GERUNDIO.match(lw) and lw not in NAO_GERUNDIO:
            fn = report.error if tolerancia_zero else report.warn
            fn(loc, "3.5", f"gerúndio \"{word}\": use o infinitivo, o imperativo ou uma oração com 'quando' ou 'se'.")


def check_vocab(text, report, approved):
    for word in PALAVRA.findall(text):
        if word.isupper() or any(c.isupper() for c in word[1:]):
            continue  # sigla, identificador ou texto de placa
        lw = word.lower()
        if palavra_aprovada(lw, approved):
            continue
        if lw in nao_recomendadas():
            continue  # a regra 1.1 já aponta esta palavra
        report.unknown[lw] = report.unknown.get(lw, 0) + 1


def check_paragraph(par, mode, report, loc, approved, rigor="pragmatico"):
    check_abreviaturas(par, report, loc)
    check_nao_recomendadas(par, report, loc, rigor=rigor)
    sents = list(iter_sentences(par))
    if len(sents) > 6:
        report.error(loc, "6.6", f"parágrafo com {len(sents)} frases (máx. 6).")
    for s in sents:
        check_sentence(s, mode, report, loc, rigor=rigor)
    if approved:
        check_vocab(par, report, approved)


def check_text(raw_text, mode, report, name, approved, rigor="pragmatico"):
    cleaned_lines = clean_markdown_lines(raw_text)
    bullet = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+(.*)")

    i = 0
    n_lines = len(cleaned_lines)
    while i < n_lines:
        line = cleaned_lines[i]
        stripped = line.strip()

        # Linha vazia, cabeçalho markdown (#) ou tabela (|) conta como título
        if not stripped or stripped.startswith("#") or stripped.startswith("|"):
            i += 1
            continue

        # Item de lista vertical (regra 8.4)
        m_bullet = bullet.match(line)
        if m_bullet:
            item_parts = [m_bullet.group(1).strip()]
            loc = f"{name}:{i + 1}"
            i += 1
            while i < n_lines:
                curr = cleaned_lines[i]
                curr_strip = curr.strip()
                if not curr_strip or curr_strip.startswith("#") or curr_strip.startswith("|") or bullet.match(curr):
                    break
                item_parts.append(curr_strip)
                i += 1

            item_text = " ".join(item_parts)
            check_abreviaturas(item_text, report, loc)
            check_nao_recomendadas(item_text, report, loc, rigor=rigor)
            for s in iter_sentences(item_text):
                check_sentence(s, mode, report, loc, rigor=rigor)
            if approved and rigor == "estrito":
                check_vocab(item_text, report, approved)
            continue

        # Parágrafo contínuo
        par_start = i + 1
        par_parts = []
        while i < n_lines:
            curr = cleaned_lines[i]
            curr_strip = curr.strip()
            if not curr_strip or curr_strip.startswith("#") or curr_strip.startswith("|") or bullet.match(curr):
                break
            par_parts.append(curr.strip())
            i += 1

        par_text = " ".join(par_parts)
        if par_text and WORDISH.search(par_text):
            loc = f"{name}:{par_start}"
            check_paragraph(par_text, mode, report, loc, approved if rigor == "estrito" else None, rigor=rigor)


# ------------------------------------------------------------------ principal


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Verifica um texto com as regras de escrita do PTS.")
    ap.add_argument("arquivos", nargs="*", help="arquivos para verificar (padrão: entrada padrão)")
    ap.add_argument("--modo", choices=["procedimento", "descritivo", "misto"],
                    default="misto", help="tipo de texto (padrão: misto)")
    ap.add_argument("--rigor", choices=["estrito", "pragmatico"],
                    default="pragmatico", help="nível de rigor: pragmatico (software/agentes, padrão) ou estrito (indústria/aeroespacial)")
    ap.add_argument("--formato", choices=["texto", "json", "agente"],
                    default="texto", help="formato de saída: texto (padrão), json ou agente")
    ap.add_argument("--vocabulario", default=None,
                    help="caminho para o vocabulário: dicionario.csv ou vocabulario.md (padrão: ../references/dicionario.csv)")
    ap.add_argument("--nomes-tecnicos", action="append", default=[], metavar="CSV",
                    help="lista de nomes técnicos do seu projeto (colunas palavra e classe), "
                         "somada a ../references/nomes-tecnicos.csv")
    ap.add_argument("--estatisticas", action="store_true",
                    help="no fim, mostra a contagem das ocorrências por regra e por palavra não recomendada")
    ap.add_argument("--sem-vocabulario", action="store_true",
                    help="não compara as palavras com o vocabulário")
    args = ap.parse_args()

    rigor = args.rigor
    if args.sem_vocabulario:
        rigor = "pragmatico"

    approved = None
    if rigor == "estrito":
        wl = args.vocabulario
        if wl is None:
            default = VOCAB_PADRAO
            wl = default if default.exists() else None
        if wl:
            approved = load_word_list(wl)
            listas = [NOMES_TECNICOS_PADRAO] if NOMES_TECNICOS_PADRAO.exists() else []
            for lista in listas + args.nomes_tecnicos:
                try:
                    approved |= load_nomes_tecnicos(lista)
                except (OSError, ValueError) as e:
                    print(f"Erro: lista de nomes técnicos: {e}", file=sys.stderr)
                    return 1

    report = Report()
    if args.arquivos:
        expanded_files = []
        for pattern in args.arquivos:
            if any(ch in pattern for ch in ("*", "?", "[")):
                matches = glob.glob(pattern)
                if matches:
                    expanded_files.extend(matches)
                else:
                    expanded_files.append(pattern)
            else:
                expanded_files.append(pattern)

        for f in expanded_files:
            p = Path(f)
            if not p.exists():
                print(f"Erro: arquivo não encontrado: {f}", file=sys.stderr)
                return 1
            check_text(p.read_text(encoding="utf-8"), args.modo, report, f, approved, rigor=rigor)
    else:
        data = sys.stdin.buffer.read().decode("utf-8", errors="replace")
        check_text(data, args.modo, report, "entrada", approved, rigor=rigor)

    if args.formato == "json":
        report.print_json()
    elif args.formato == "agente":
        report.print_agent(rigor=rigor)
    else:
        report.print_text(rigor=rigor)
    if args.estatisticas and args.formato != "json":
        report.print_estatisticas()

    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
