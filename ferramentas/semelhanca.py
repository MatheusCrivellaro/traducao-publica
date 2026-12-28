#!/usr/bin/env python3
"""Mede a semelhança de um livro com outras traduções em português.

Uso: python3 ferramentas/semelhanca.py             Romanos
     python3 ferramentas/semelhanca.py 1corintios  outro livro

Baixa as outras traduções para a memória e imprime SÓ referências e números.
Nenhum texto alheio é mostrado nem gravado, e nenhum deve ser copiado para cá.

  índice    parte das nossas sequências de 5 palavras que a outra versão
            também tem no mesmo versículo
  revisar   versículos com 9 ou mais palavras seguidas em comum, quando as
            traduções livres coincidem em pelo menos 3 palavras a menos.
            Voltam ao esboço literal do original.

O índice é um alarme, não um parecer: não prova cópia nem afasta plágio.
"""
import json
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher

from usfm import LIVROS, ler, livro_pedido, versiculos

URL = "https://github.com/damarals/biblias/releases/latest/download/{}.json"
LIVRES = ["TB", "ALM1911", "BLIVRE"]  # domínio público ou licença livre, segundo a coletânea
OUTRAS = ["NAA", "AS21", "NVI", "JFAA", "ARA", "ARC", "ACF", "KJA", "NVT", "NTLH", "NBV", "VFL", "OL"]
MINIMO, FOLGA = 9, 2


def palavras(texto):
    return re.findall(r"\w+", re.sub(r"<[^>]+>", "", texto).lower())


def baixar(sigla, posicao):
    """Retorna os versículos do livro ou, em caso de falha, o nome do erro."""
    try:
        with urllib.request.urlopen(URL.format(sigla), timeout=45) as resposta:
            capitulos = json.loads(resposta.read().decode("utf-8-sig"))[posicao]["chapters"]
    except (OSError, ValueError, KeyError, IndexError) as erro:
        return type(erro).__name__
    return {(c, v): palavras(t) for c, cap in enumerate(capitulos, 1) for v, t in enumerate(cap, 1)}


def sequencias(p):
    return {tuple(p[i:i + 5]) for i in range(len(p) - 4)}


def maior_trecho(a, b):
    return SequenceMatcher(None, a, b, autojunk=False).find_longest_match(0, len(a), 0, len(b)).size


def main():
    livro = LIVROS[livro_pedido()]
    nossa = {(v["capitulo"], v["versiculo"]): palavras(v["texto"])
             for v in versiculos(ler(livro["usfm"]))}
    total = sum(len(sequencias(p)) for p in nossa.values())
    livres, siglas = {}, LIVRES + OUTRAS
    with ThreadPoolExecutor(6) as grupo:
        versoes = list(grupo.map(lambda s: baixar(s, livro["numero"] - 1), siglas))
    for sigla, outra in zip(siglas, versoes):
        if isinstance(outra, str):
            print(f"{sigla}: não medida ({outra})")
            continue
        comuns = sum(len(sequencias(p) & sequencias(outra.get(r, []))) for r, p in nossa.items())
        linha = f"{sigla:8}{comuns / total:6.1%}"
        if sigla in LIVRES:
            livres[sigla] = outra
            print(linha, " (livre)")
            continue
        iguais = [f"{c}:{v}" for (c, v), p in nossa.items() if p == outra.get((c, v))]
        revisar = []
        for (c, v), p in nossa.items():
            trecho = maior_trecho(p, outra.get((c, v), []))
            if trecho >= MINIMO:
                explicado = max((maior_trecho(p, l.get((c, v), [])) for l in livres.values()), default=0)
                if trecho - explicado > FOLGA:
                    revisar.append(f"{c}:{v} ({trecho})")
        print(linha, " idênticos:", ", ".join(iguais) or "nenhum")
        if revisar:
            print("          revisar:", ", ".join(revisar))


if __name__ == "__main__":
    main()
