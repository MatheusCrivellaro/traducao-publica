#!/usr/bin/env python3
"""Verifica a tradução de um livro contra o texto grego ou hebraico e as regras do projeto.

Uso: python3 ferramentas/verificar.py              verificações obrigatórias (Romanos)
     python3 ferramentas/verificar.py 1corintios   outro livro
     python3 ferramentas/verificar.py --relatorio  também lista versículos a conferir
     python3 ferramentas/verificar.py --relatorio --raras  inclui as palavras gregas raras

Com o pacote usfm-grammar instalado, valida também a sintaxe USFM.
"""
import csv
import re
import statistics
import sys
from collections import Counter

from hebraico import ler_hebraico
from usfm import LIVROS, RAIZ, ler, ler_grego, livro_pedido, versiculos

# Exceções ao SBLGNT, justificadas em docs/<livro>/decisoes-textuais.md
OMITIDOS = {"romanos": {(16, 24)}}
ACRESCENTADOS = {
    # Falta no Códice de Leningrado; está em outros manuscritos e em Esdras 2:66.
    "neemias": {(7, 68)},
    "romanos": {(16, 25), (16, 26), (16, 27)},
    # João 7:53–8:11: só no aparato do SBLGNT (Robinson-Pierpont). Vai entre colchetes, com nota.
    "joao": {(7, 53)} | {(8, v) for v in range(1, 12)},
}
# Radical grego (sem acentos) -> português esperado no mesmo versículo
TERMOS_COMUNS = {
    r"\bδικαιοσυν": r"justi[çf]", r"\bπιστ(ις|ιν|ει|εως)\b": r"\bfé\b|fidelidade",
    r"\bχαρι(ς|ν|τι|τος)\b": r"graça|favor", r"\bαμαρτι": r"peca",
    r"\bνομ(ος|ου|ω|ον)\b": r"\blei\b|incircuncis", r"\bελπι(ς|δος|δι|δα)\b": r"esperança",
    r"\bοργη": r"\bira\b", r"\bδοξ(α|ης|η|αν)\b": r"glória|glorios",
    r"\bευαγγελι(ον|ου|ω)\b": r"evangelho", r"\bσωτηρι": r"salv",
    r"\bγενοιτο\b": r"Longe disso!", r"\bαγαπη(?!τ)": r"\bamor|\bAme|amad|amou",
    r"\bσαρ(ξ|κ)": r"carn|human|natura|ninguém|povo|materia|segundo ela|físic",
}

TERMOS = {"romanos": TERMOS_COMUNS, "1corintios": {
    **TERMOS_COMUNS,
    r"\bσοφ": r"sabedoria|sábi", r"\bσωμα": r"corp", r"\bγλωσσ": r"língua", r"\bοικοδομ": r"edific|constru",
    r"\bεκκλησι": r"igreja", r"\bσυνειδησ": r"consciência", r"\bμυστηρι": r"mistério",
    r"\bγνωσ(ις|ιν|ει|εως)\b": r"conhecimento", r"\bπερι δε\b": r"^Quanto (a|ao|aos|à|às)\b",
}}
TERMOS["2corintios"] = {
    **TERMOS_COMUNS, r"\bπαρακλησ": r"consol|pedido|insist", r"\bλυπ": r"trist", r"\bκαυχ": r"glori|orgulho",
    r"\bασθεν": r"frac|fraqueza", r"\bθλι(ψ|β)": r"afli", r"\bδιαθηκ": r"aliança", r"\bσυνειδησ": r"consciência",
}
TERMOS["galatas"] = TERMOS_COMUNS
TERMOS["efesios"] = TERMOS_COMUNS
TERMOS["colossenses"] = TERMOS_COMUNS
TERMOS["filipenses"] = TERMOS_COMUNS
TERMOS["1tessalonicenses"] = TERMOS_COMUNS
TERMOS["2tessalonicenses"] = TERMOS_COMUNS
TERMOS["1timoteo"] = TERMOS_COMUNS
TERMOS["tito"] = TERMOS_COMUNS
TERMOS["filemom"] = TERMOS_COMUNS
TERMOS["2timoteo"] = TERMOS_COMUNS
TERMOS["1joao"] = TERMOS["2joao"] = TERMOS["3joao"] = TERMOS["joao"] = {
    **TERMOS_COMUNS, r"\bαγαπ": r"\bam[aeo]|amor", r"\bμαρτυρ": r"testemunh", r"\bκοσμ(ος|ου|ω|ον)\b": r"mundo",
    r"\bαληθ|\bαληθει": r"verda", r"\bζω(η|ης|ην)\b": r"vida", r"\b(μενω|μενει|μενετε|μεν(ων|ειν)|μειν|εμειν)": r"permane|fic|hosped|mora",
    r"\bεντολ": r"mandamento|orde|mand", r"\bφωσ|\bφωτ": r"luz", r"\bσκοτ": r"escur",
}

TERMOS["marcos"] = TERMOS["mateus"] = TERMOS["lucas"] = TERMOS["atos"] = {
    **TERMOS_COMUNS, r"\bβασιλει(α|αν|ας|αι)\b": r"rein", r"\bμαθητ(α|η|ω)": r"discípul", r"\bγραμματε": r"escriba|secretári",
    r"\bαρχιερε(ισ|ων|υσιν)": r"chefes dos sacerdotes", r"\bμετανο": r"arrepend", r"\bουραν": r"céu|celest",
    r"\bδαιμον": r"demôni|demon", r"\bπαραβολ": r"parábola|comparaç",
}
TERMOS["hebreus"] = TERMOS["tiago"] = TERMOS["1pedro"] = TERMOS["2pedro"] = TERMOS["judas"] = {
    **TERMOS_COMUNS, r"\bδιαθηκ": r"aliança|testamento", r"\bαρχιερε": r"sumo sacerdote", r"\bδιαβολ": r"Diabo",
}
TERMOS["apocalipse"] = {
    **TERMOS_COMUNS, r"\bαρνι": r"[Cc]ordeiro", r"\bθηρι": r"best|animais|feras", r"\bθρον": r"trono", r"\bζω(α|ον|ων|οισ)\b": r"seres? viv|quarto ser",
    r"\bνικ(α|ω|η)": r"venc|vitó", r"\bσφραγ": r"sel(o|a|ou)", r"\bμαρτυρ": r"testemunh",
}

# Conectivo grego -> marcas possíveis em português. A ausência pode ser legítima
# (dois-pontos, "é que", pergunta); o relatório só pede que se olhe.
CONECTIVOS = {
    "γαρ": r"\b(pois|porque|é que|já que|afinal|de fato|tanto que|por isso)\b",
    "ουν": r"\b(então|portanto|pois|assim|por isso|logo)\b",
    "αρα": r"\b(então|portanto|assim|logo)\b",
    "διο": r"\b(por isso|daí|foi isso)\b",
    "ωστε": r"\b(assim|portanto|modo|de jerusalém)\b",
    "αλλ(α|ʼ|’)?": r"\b(mas|contrário|em vez|porém|e sim|isto sim|senão|antes|só que|sim|entretanto|ainda assim|além do)\b",
}

# Palavras gregas que apoiam um conectivo de causa ou conclusão em português.
APOIO = r"\b(γαρ|οτι|διοτι|ουν|αρα|διο|ωστε|επει|ειπερ|εφ|δι|δια|τουτου|ενεκεν|χαριν)\b"
NEGACAO = (r"\b(ου|ουκ|ουχ|μη|ουδε|μηδε|ουδεν|ουδεις|μηδεις|μηδεν|μηδενι|μηκετι|ουκετι|ουτε|μητε|ουχι)\b",
           r"\b(não|nem|ninguém|nada|nenhum|nenhuma|nunca|jamais|sem|já não)\b")
TODO = (r"\b(πας|πασα|παν|παντος|παντι|παντα|παντες|παντων|πασιν|πασι|παντας|πασαν|πασης|παση|πασαι|πασας|οσοι|οσα|ολον|ολην|ολης|ολη|παντοτε)\b",
        r"\b(tod[oa]s?|tudo|qualquer|quem quer|quaisquer)\b|complet")
FRASE_LONGA = 35


def frases(texto):
    return [f for f in re.split(r"(?<=[.!?…])[”’)]*\s+", texto) if f]


def auditar_portugues(traducao, grego, livro):
    """Alertas de leitura e de fidelidade. Nenhum é erro: cada um pede que se olhe."""
    todas = [(ref, f) for ref, v in sorted(traducao.items()) for f in frases(v["texto"])]
    pois = [bool(re.match(r"[“‘(]*Pois\b", f)) for _, f in todas]
    por_capitulo = Counter(ref[0] for (ref, _), p in zip(todas, pois) if p)
    print(f"\nFrases que abrem com \"Pois\": {sum(pois)} de {len(todas)}."
          f" Por capítulo: {dict(por_capitulo)}")
    seguidos = [_ref(b[0]) for a, b, x, y in zip(todas, todas[1:], pois, pois[1:]) if x and y]
    print("  seguidas:", ", ".join(seguidos) or "nenhuma")
    # Frases podem atravessar versículos: junta até a pontuação final.
    longas, inicio, conta = [], None, 0
    for ref, f in todas:
        inicio = inicio or ref
        conta += len(f.split())
        if re.search(r"[.!?…][”’)]*$", f):
            if conta > FRASE_LONGA:
                longas.append(f"{_ref(inicio)} ({conta})")
            inicio, conta = None, 0
    print(f"Frases com mais de {FRASE_LONGA} palavras:", ", ".join(longas) or "nenhuma")
    dobradas = [_ref(r) for r, v in traducao.items() if re.search(r"\b(\w+) \1\b", v["texto"], re.I)]
    print("Palavra repetida em seguida:", ", ".join(dobradas) or "nenhuma")

    def compara(titulo, padrao_grego, padrao_portugues, falta_no_portugues=True):
        achados = []
        for ref, g in grego.items():
            if ref in traducao:
                no_grego = bool(re.search(padrao_grego, limpo(g)))
                no_portugues = bool(re.search(padrao_portugues, traducao[ref]["texto"], re.I))
                if no_grego != no_portugues and no_grego == falta_no_portugues:
                    achados.append(_ref(ref))
        print(f"{titulo}:", ", ".join(achados) or "nenhum")

    compara("Conectivo português sem apoio no grego", APOIO, r"\b(pois|porque|portanto|por isso)\b", False)
    compara("Negação grega sem negação em português", *NEGACAO)
    compara("Negação só no português", *NEGACAO, False)
    compara("\"Todo\" grego sem correspondência", *TODO)
    compara("\"Todo\" só no português", *TODO, False)
    dados = RAIZ / ".cache/macula.tsv"
    if dados.exists():
        with dados.open(encoding="utf-8") as arquivo:
            linhas = [l for l in csv.DictReader(arquivo, delimiter="\t", quoting=csv.QUOTE_NONE)
                      if l["ref"].startswith(livro["macula"] + " ")]
        total = Counter(l["lemma"] for l in linhas)
        unicas = [f"{l['ref'][4:].split('!')[0]} {l['lemma']}" for l in linhas
                  if total[l["lemma"]] == 1 and l["class"] != "" and not l["lemma"][0].isupper()]
        print(f"Palavras que ocorrem uma só vez no livro: {len(unicas)} (lista com --raras)")
        if "--raras" in sys.argv:
            print("  " + "; ".join(unicas))


def _ref(ref):
    return f"{ref[0]}:{ref[1]}"


def sem_acentos(texto):
    import unicodedata
    base = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in base if not unicodedata.combining(c))


def limpo(texto):
    return sem_acentos(re.sub(r"[⸀⸁⸂⸃]", "", texto))


def main():
    nome, erros = livro_pedido(), []
    livro = LIVROS[nome]
    caminho = livro["usfm"]
    bruto = caminho.read_text("utf-8")
    traducao = {(v["capitulo"], v["versiculo"]): v for v in versiculos(ler(caminho))}
    grego = {tuple(map(int, ref.split(":"))): texto for ref, texto in
             (ler_hebraico if "wlc" in livro else ler_grego)(nome).items()}

    esperados = (set(grego) - OMITIDOS.get(nome, set())) | ACRESCENTADOS.get(nome, set())
    if faltam := sorted(esperados - set(traducao)):
        erros.append(f"versículos ausentes: {faltam}")
    # títulos dos salmos: versículo 0 no JSON, também quando o hebraico os junta ao versículo 1
    titulos = {(c, 0) for c, v in traducao if v == 0} if nome == "salmos" else set()
    if sobram := sorted(set(traducao) - esperados - titulos):
        erros.append(f"versículos inesperados: {sobram}")
    ordem = [tuple(v) for v in _ordem(bruto)]
    if ordem != sorted(set(ordem)):
        erros.append("versículos repetidos ou fora de ordem")
    for ref, v in traducao.items():
        if len(v["texto"]) < 5 and v["versiculo"]:
            erros.append(f"{ref}: texto vazio ou curto demais")
        if re.search(r'"|\s[,.;:!?]|\.\.(?!\.)|,,', v["texto"]):
            erros.append(f"{ref}: pontuação suspeita")
    for abre, fecha in (("“", "”"), ("(", ")")):
        if bruto.count(abre) != bruto.count(fecha):
            erros.append(f"{abre}{fecha} desequilibrados: {bruto.count(abre)}/{bruto.count(fecha)}")
    # Cada nota deve citar o versículo em que está.
    atual = [0, 0]
    for m in re.finditer(r"^\\c (\d+)|\\v (\d+) |\\(?:fr|xo) (\d+)\.(\d+)", bruto, re.M):
        if m[1]:
            atual = [int(m[1]), 0]
        elif m[2]:
            atual[1] = int(m[2])
        elif [int(m[3]), int(m[4])] != atual:  # nos títulos dos Salmos, 3.0
            erros.append(f"nota {m[3]}.{m[4]} está em {atual[0]}.{atual[1]}")

    try:
        from usfm_grammar import USFMParser
        parser = USFMParser(bruto)
        if parser.errors:
            erros.append(f"usfm-grammar: {parser.errors[:5]}")
        else:
            print("usfm-grammar: sintaxe USFM válida")
    except ImportError:
        print("usfm-grammar não instalado: sintaxe verificada só pelo leitor do projeto")

    if "--relatorio" in sys.argv and "wlc" in livro:
        from relatorio_hebraico import relatorio
        relatorio(nome, traducao, grego)
    elif "--relatorio" in sys.argv:
        razoes = {r: len(traducao[r]["texto"]) / len(g) for r, g in grego.items() if r in traducao}
        media, desvio = statistics.mean(razoes.values()), statistics.stdev(razoes.values())
        print(f"\nTamanho português/grego: média {media:.2f}, desvio {desvio:.2f}. Fora de 2 desvios:")
        for ref, r in sorted(razoes.items(), key=lambda x: x[1]):
            if abs(r - media) > 2 * desvio:
                print(f"  {ref[0]}:{ref[1]}  {r:.2f}")
        print("\nTermos sem a tradução esperada:")
        total = Counter()
        for ref, g in grego.items():
            if ref not in traducao:
                continue
            for radical, esperado in TERMOS[nome].items():
                if re.search(radical, limpo(g)):
                    total[radical] += 1
                    if not re.search(esperado, traducao[ref]["texto"], re.I):
                        print(f"  {ref[0]}:{ref[1]}  {radical}")
        print("  ocorrências (versículos):", dict(total))
        print("\nConectivos sem marca em português (conferir se a ligação se percebe):")
        for conectivo, marcas in CONECTIVOS.items():
            sem = [f"{c}:{v}" for (c, v), g in grego.items() if (c, v) in traducao
                   and re.search(rf"\b{conectivo}\b", limpo(g))
                   and not re.search(marcas, traducao[c, v]["texto"], re.I)]
            print(f"  {conectivo}: {', '.join(sem) or 'nenhum'}")
        # διά com genitivo é meio ("por meio de"); só com acusativo é causa.
        meio = [f"{c}:{v}" for (c, v), g in grego.items() if (c, v) in traducao
                and re.search(r"\bδι(α|ʼ|’) (του|της|των)\b", limpo(g))
                and not re.search(r"\bδι(α|ʼ|’) (τον|την|το|τους|τας|τα)\b", limpo(g))
                and "por causa d" in traducao[c, v]["texto"].lower()]
        print(f"\n\"Por causa de\" onde o grego tem διά + genitivo: {', '.join(meio) or 'nenhum'}")
        auditar_portugues(traducao, grego, livro)

    print(f"{len(traducao)} versículos em {len({r[0] for r in traducao})} capítulos")
    if erros:
        sys.exit("ERROS:\n  " + "\n  ".join(erros))
    print("Tudo certo.")


def _ordem(bruto):
    capitulo = 0
    for m in re.finditer(r"^\\c (\d+)|^\\v (\d+) ", bruto, re.M):
        if m[1]:
            capitulo = int(m[1])
        else:
            yield capitulo, int(m[2])


if __name__ == "__main__":
    main()
