#!/usr/bin/env python3
"""Verifica a tradução de Romanos contra o texto grego e as regras do projeto.

Uso: python3 ferramentas/verificar.py              verificações obrigatórias
     python3 ferramentas/verificar.py --relatorio  também lista versículos a conferir

Com o pacote usfm-grammar instalado, valida também a sintaxe USFM.
"""
import re
import statistics
import sys
from collections import Counter

from usfm import LIVROS, RAIZ, ler, versiculos

# Exceções ao SBLGNT, justificadas em docs/romanos/decisoes-textuais.md
OMITIDOS = {(16, 24)}
ACRESCENTADOS = {(16, 25), (16, 26), (16, 27)}
# Radical grego (sem acentos) -> português esperado no mesmo versículo
TERMOS = {
    r"\bδικαιοσυν": r"justi[çf]", r"\bπιστ(ις|ιν|ει|εως)\b": r"\bfé\b|fidelidade",
    r"\bχαρι(ς|ν|τι|τος)\b": r"graça|favor", r"\bαμαρτι": r"peca",
    r"\bνομ(ος|ου|ω|ον)\b": r"\blei\b|incircuncis", r"\bελπι(ς|δος|δι|δα)\b": r"esperança",
    r"\bοργη": r"\bira\b", r"\bδοξ(α|ης|η|αν)\b": r"glória|glorios",
    r"\bευαγγελι(ον|ου|ω)\b": r"evangelho", r"\bσωτηρι": r"salv",
    r"\bγενοιτο\b": r"Longe disso!", r"\bαγαπη(?!τ)": r"\bamor|\bAme|amad|amou",
    r"\bσαρ(ξ|κ)": r"carn|human|natura|ninguém|povo|materia|segundo ela|físic",
}

# Conectivo grego -> marcas possíveis em português. A ausência pode ser legítima
# (dois-pontos, "é que", pergunta); o relatório só pede que se olhe.
CONECTIVOS = {
    "γαρ": r"\b(pois|porque|é que|já que|afinal|de fato|tanto que|por isso)\b",
    "ουν": r"\b(então|portanto|pois|assim|por isso|logo)\b",
    "αρα": r"\b(então|portanto|assim|logo)\b",
    "διο": r"\b(por isso|daí|foi isso)\b",
    "ωστε": r"\b(assim|portanto|modo|de jerusalém)\b",
}


def sem_acentos(texto):
    import unicodedata
    base = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in base if not unicodedata.combining(c))


def limpo(texto):
    return sem_acentos(re.sub(r"[⸀⸁⸂⸃]", "", texto))


def main():
    erros, caminho = [], LIVROS["romanos"]
    bruto = caminho.read_text("utf-8")
    traducao = {(v["capitulo"], v["versiculo"]): v for v in versiculos(ler(caminho))}
    grego = {}
    for linha in (RAIZ / "fontes/sblgnt/Rom.txt").read_text("utf-8").splitlines():
        if linha.startswith("Rom "):
            ref, texto = linha[4:].split("\t", 1)
            grego[tuple(map(int, ref.split(":")))] = texto

    esperados = (set(grego) - OMITIDOS) | ACRESCENTADOS
    if faltam := sorted(esperados - set(traducao)):
        erros.append(f"versículos ausentes: {faltam}")
    if sobram := sorted(set(traducao) - esperados):
        erros.append(f"versículos inesperados: {sobram}")
    ordem = [tuple(v) for v in _ordem(bruto)]
    if ordem != sorted(set(ordem)):
        erros.append("versículos repetidos ou fora de ordem")
    for ref, v in traducao.items():
        if len(v["texto"]) < 5:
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
        elif [int(m[3]), int(m[4])] != atual:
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

    if "--relatorio" in sys.argv:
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
            for radical, esperado in TERMOS.items():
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
