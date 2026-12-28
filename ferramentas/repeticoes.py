#!/usr/bin/env python3
"""Mostra a mesma palavra grega ou hebraica traduzida de jeitos diferentes no mesmo livro.

Uso: python3 ferramentas/repeticoes.py              Romanos
     python3 ferramentas/repeticoes.py 1corintios   outro livro

Para cada palavra grega que se repete, acha a palavra portuguesa que mais a
acompanha e lista os versículos em que ela não aparece. É só uma lista para
conferir: sentidos diferentes pedem mesmo palavras diferentes.
Precisa do MACULA (python3 ferramentas/obter_fontes.py).
"""
import csv
import re
import sys
import unicodedata
from collections import Counter, defaultdict

from usfm import LIVROS, RAIZ, ler, livro_pedido, versiculos

DADOS = RAIZ / ".cache/macula.tsv"
CLASSES = {"noun", "verb", "adj"}
# Verbos de uso tão geral que a lista não ajuda.
GERAIS = {"εἰμί", "ἔχω", "λέγω", "γίνομαι", "ποιέω", "δίδωμι", "ἔρχομαι", "θέλω", "δύναμαι"}
VAZIAS = set("para como pela pelo pelas pelos mas nao que com dos das uma por quem voces isso este esta "
             "esse essa seus suas nosso nossa sejam porque todos todo tudo mesmo tambem quando entre nos".split())


def radical(palavra):
    """Começo da palavra, sem acentos: junta 'vazio' e 'vazia', 'edifica' e 'edificar'."""
    base = unicodedata.normalize("NFD", palavra.lower())
    base = "".join(c for c in base if not unicodedata.combining(c))
    return "" if len(base) < 3 or base in VAZIAS else base[:4] if len(base) < 6 else base[:5]


def main():
    nome = livro_pedido()
    livro = LIVROS[nome]
    if "sblgnt" in livro and not DADOS.exists():
        sys.exit("Falta o MACULA. Rode antes: python3 ferramentas/obter_fontes.py")
    texto = {(v["capitulo"], v["versiculo"]): v["texto"] for v in versiculos(ler(livro["usfm"]))}
    radicais = {ref: {radical(p) for p in re.findall(r"\w+", t)} - {""} for ref, t in texto.items()}
    fundo = Counter(r for conjunto in radicais.values() for r in conjunto)

    onde = defaultdict(set)
    if "wlc" in livro:
        from relatorio_hebraico import palavras_repetidas
        for (numero, forma), refs in palavras_repetidas(nome).items():
            onde[f"{forma} {numero}"] = refs & set(texto)
    else:
        with DADOS.open(encoding="utf-8") as arquivo:
            for linha in csv.DictReader(arquivo, delimiter="\t", quoting=csv.QUOTE_NONE):
                if linha["ref"].startswith(livro["macula"] + " ") and linha["class"] in CLASSES:
                    ref = tuple(map(int, linha["ref"].split()[1].split("!")[0].split(":")))
                    if ref in texto and linha["lemma"] not in GERAIS and not linha["lemma"][0].isupper():
                        onde[linha["lemma"]].add(ref)

    achados = 0
    for lema, refs in sorted(onde.items(), key=lambda x: (-len(x[1]), x[0])):
        if len(refs) < 2:
            continue
        vezes = Counter(r for ref in refs for r in radicais[ref])
        # O que passa do acaso: presença aqui menos a esperada pelo uso no livro.
        melhor = max(vezes, key=lambda r: (vezes[r] - len(refs) * fundo[r] / len(texto), r))
        faltam = sorted(ref for ref in refs if melhor not in radicais[ref])
        if faltam:
            achados += 1
            print(f"{lema} ({len(refs)}) {melhor}-: falta em " + ", ".join(f"{c}:{v}" for c, v in faltam))
    print(f"{achados} palavras a conferir, de {sum(len(r) > 1 for r in onde.values())} repetidas")


if __name__ == "__main__":
    main()
