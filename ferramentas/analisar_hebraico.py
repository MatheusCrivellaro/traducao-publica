#!/usr/bin/env python3
"""Mostra o hebraico de um livro com o sentido das palavras menos comuns e a forma dos nomes.

Uso: python3 ferramentas/analisar_hebraico.py jonas 2      um capítulo
     python3 ferramentas/analisar_hebraico.py jonas        o livro inteiro
     python3 ferramentas/analisar_hebraico.py jonas 2 --todas  todas as palavras de conteúdo

Para cada versículo: referência portuguesa (e hebraica, se for outra), texto com
vogais e, por palavra, os sentidos do dicionário da UBS naquele versículo e quantas
vezes a raiz aparece no Antigo Testamento (até 60, salvo com --todas).
Requer obter_fontes.py e hebraico.py.
"""
import json
import re
import sys
from collections import Counter, defaultdict

from hebraico import LEMAS, ler_hebraico, numeracao_hebraica, sem_acentos_de_leitura
from relatorio_hebraico import nomes_do_versiculo, nomes_proprios
from usfm import ANTIGO, RAIZ

LIMITE = 60


def numero(lema):
    """'c/m/6440' -> '6440'; prefixos não contam."""
    achado = re.search(r"(\d+)(?: ?([a-z]))?$", lema or "")
    return achado[1] if achado else ""


def sentidos(livro):
    """{'cap:vers' hebraico: [(strongs, lema, definição, glosas)]}."""
    saida, prefixo = defaultdict(list), f"{livro['numero']:03}"
    for verbete in json.loads((RAIZ / ".cache/ubs-hebraico.json").read_text("utf-8-sig")):
        strongs = {s.lstrip("HA").lstrip("0") for s in verbete["StrongCodes"] or []}
        for base in verbete["BaseForms"] or []:
            for s in base["LEXMeanings"] or []:
                refs = {f"{int(r[3:6])}:{int(r[6:9])}" for r in s["LEXReferences"] or [] if r.startswith(prefixo)}
                if refs and s["LEXSenses"]:
                    x = s["LEXSenses"][0]
                    for ref in refs:
                        saida[ref].append((strongs, verbete["Lemma"], x["DefinitionShort"] or "", x["Glosses"] or []))
    return saida


def main():
    nome = next((a for a in sys.argv[1:] if a in ANTIGO), None)
    if not nome:
        sys.exit("Diga o livro: " + ", ".join(ANTIGO))
    capitulo = next((int(a) for a in sys.argv[1:] if a.isdigit()), None)
    tudo = "--todas" in sys.argv
    lemas = json.loads(LEMAS.read_text("utf-8"))
    vezes = Counter(numero(l[0]) for livro in lemas.values() for v in livro.values() for l in v)
    nomes = nomes_proprios()
    dicionario, hebraica = sentidos(ANTIGO[nome]), numeracao_hebraica(nome)
    for ref, texto in ler_hebraico(nome).items():
        if capitulo and int(ref.split(":")[0]) != capitulo:
            continue
        outra = hebraica.get(ref)
        print(f"\n{ref}" + (f" (hebr. {outra})" if outra else "") + "  " + sem_acentos_de_leitura(texto))
        proprios = list(dict.fromkeys(nomes_do_versiculo(lemas[nome][ref], nomes)))
        if proprios:
            print("   Nomes: " + ", ".join(proprios))
        vistos = set()
        aqui = [d for r in (outra or ref).split("+") for d in dicionario.get(r, [])]
        for lema, morfologia, palavra in lemas[nome][ref]:
            n = numero(lema)
            if not n or n in vistos or (vezes[n] > LIMITE and not tudo):
                continue
            vistos.add(n)
            achados = [d for d in aqui if n in d[0]]
            if any(d for d in achados) and n not in nomes:
                ditos = "; ".join(f"{', '.join(g) or d}" + (f" ({d[:90]})" if vezes[n] <= 15 and g and d else "")
                                  for _, _, d, g in achados[:3])
                print(f"   {sem_acentos_de_leitura(palavra).replace('/', '')} [{achados[0][1]} {vezes[n]}x {morfologia}] {ditos}")


if __name__ == "__main__":
    main()
