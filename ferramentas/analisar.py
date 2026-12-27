#!/usr/bin/env python3
"""Mostra o grego com morfologia, domínio Louw-Nida, sentido e variantes.

Uso: python3 ferramentas/analisar.py 3:25        um versículo, palavra por palavra
     python3 ferramentas/analisar.py 3           um capítulo, palavra por palavra
     python3 ferramentas/analisar.py 3 --resumo  só palavras de conteúdo, sem repetir sentidos
     python3 ferramentas/analisar.py 1corintios 3   outro livro (sem nome: Romanos)

Requer as fontes baixadas por obter_fontes.py.
"""
import csv
import json
import re
import sys
import unicodedata
from collections import defaultdict

from usfm import LIVROS, RAIZ, ler_grego, livro_pedido

CONTEUDO = {"noun", "verb", "adj", "adv"}


def nfc(texto):
    return unicodedata.normalize("NFC", texto)


def ler_aparato(livro):
    notas, ref = defaultdict(list), None
    for linha in (RAIZ / f"fontes/sblgnt/{livro['sblgnt']}-aparato.txt").read_text("utf-8").splitlines():
        if linha.startswith(livro["aparato"] + " "):
            ref = linha[len(livro["aparato"]):].strip()
        elif ref and linha.strip():
            notas[ref].append(re.sub(r"^(• |[\d:]+ )", "", linha.strip()))
    return notas


def ler_palavras(livro):
    palavras = defaultdict(list)
    with open(RAIZ / ".cache/macula.tsv", encoding="utf-8", newline="") as arquivo:
        for p in csv.DictReader(arquivo, delimiter="\t", quoting=csv.QUOTE_NONE):
            if p["ref"].startswith(livro["macula"] + " "):
                palavras[p["ref"][4:].split("!")[0]].append(p)
    return palavras


def ler_sentidos(livro):
    """(lema, 'cap:vers') -> [(código Louw-Nida, definição, glosas)] no livro."""
    sentidos = defaultdict(list)
    for verbete in json.loads((RAIZ / ".cache/ubs.json").read_text("utf-8-sig")):
        lemas = {nfc(l) for l in [verbete["Lemma"], *(verbete["AlternateLemmas"] or [])]}
        for base in verbete["BaseForms"]:
            for s in base["LEXMeanings"] or []:
                refs = {f"{int(r[3:6])}:{int(r[6:9])}"
                        for r in s["LEXReferences"] or [] if r.startswith(f"{livro['numero']:03}")}
                en = s["LEXSenses"][0]
                item = (s["LEXEntryCode"], en["DefinitionShort"], ", ".join(en["Glosses"] or []))
                for lema in lemas:
                    for ref in refs:
                        sentidos[lema, ref].append(item)
    return sentidos


def main():
    nome = livro_pedido()
    livro = LIVROS[nome]
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    alvo, resumo = sys.argv[1], "--resumo" in sys.argv
    grego, aparato, palavras, sentidos = (
        ler_grego(nome), ler_aparato(livro), ler_palavras(livro), ler_sentidos(livro))
    vistos = set()
    for ref, texto in grego.items():
        if ref != alvo and ref.split(":")[0] != alvo:
            continue
        print(f"\n## {ref} {texto}")
        for nota in aparato.get(ref, []):
            print(f"   var: {nota}")
        linha = []
        for p in palavras[ref]:
            achados = sentidos.get((nfc(p["lemma"]), ref), [])
            if resumo:
                if p["class"] not in CONTEUDO:
                    continue
                for cod, _, glosas in achados or [(p["ln"], "", p["gloss"])]:
                    if (p["lemma"], cod) not in vistos:
                        vistos.add((p["lemma"], cod))
                        linha.append(f"{p['lemma']} {cod} {glosas}")
            else:
                print(f"   {p['text']:<18}{p['lemma']:<18}{p['morph']:<12}{p['ln']}")
                for cod, definicao, glosas in achados:
                    print(f"      [{cod}] {definicao} ({glosas})")
        if linha:
            print("   " + " | ".join(linha))


if __name__ == "__main__":
    main()
