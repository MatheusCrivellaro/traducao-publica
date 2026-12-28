#!/usr/bin/env python3
"""Texto hebraico (WLC): grava fontes/wlc/ a partir do OSHB e lê os arquivos gravados.

Uso: python3 ferramentas/hebraico.py    grava os 39 arquivos (precisa de obter_fontes.py)

Cada linha: numeração em português <tab> numeração hebraica <tab> texto. Os títulos
dos Salmos ficam no versículo 0. Quando os manuscritos trazem uma forma escrita e
outra lida, o texto mostra "lida [escrita]"; [∅] quer dizer que só uma das duas existe.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET

from usfm import ANTIGO, RAIZ

OSHB = RAIZ / ".cache/oshb"
LEMAS = RAIZ / ".cache/lemas-hebraicos.json"
NS = "{http://www.bibletechnologies.net/2003/OSIS/namespace}"
# Onde o versículo português começa no meio do hebraico: palavras (sem vogais) que abrem a 2ª parte.
CORTES = {"1Kgs.18.34": "ויאמר שנו", "1Kgs.20.3": "כספך וזהבך", "1Kgs.22.21": "ויאמר יהוה",
          "Isa.63.19": "לוא קרעת", "Ps.13.6": "אשירה ליהוה"}


def _mapa():
    """{'Jonah.2.1': [('Jonah', 1, 17)]}, com duas entradas se o versículo se divide."""
    mapa = {}
    for v in ET.parse(OSHB / "VerseMap.xml").iter("{http://www.APTBibleTools.com/namespace}verse"):
        livro, c, n = re.sub(r"![ab]", "", v.get("kjv")).split(".")
        mapa.setdefault(re.sub(r"![ab]", "", v.get("wlc")), []).append((livro, int(c), int(n)))
    return mapa


def _palavras(verso):
    """Junta as palavras do versículo, com maqqef e formas lida/escrita."""
    texto, escrita = "", ""
    for e in verso:
        nome = e.tag.replace(NS, "")
        if nome == "w" and e.get("type") == "x-ketiv":
            escrita += (" " if escrita else "") + "".join(e.itertext())
        elif nome == "w":
            if escrita:  # escrita sem forma lida
                texto += f"∅ [{escrita}] "
                escrita = ""
            texto += "".join(e.itertext()) + " "
        elif nome == "note" and e.get("type") == "variant":
            lida = ""
            for x in e.iter():
                if x.tag == NS + "w":
                    lida += "".join(x.itertext()) + " "
                elif x.tag == NS + "seg" and x.get("type") == "x-maqqef":
                    lida = lida.rstrip() + "־"
            texto += f"{lida.strip() or '∅'} [{escrita or '∅'}] "
            escrita = ""
        elif nome == "seg" and e.get("type") == "x-maqqef":
            texto = texto.rstrip() + "־"
    if escrita:
        texto += f"∅ [{escrita}]"
    return re.sub(r"\s+", " ", texto.replace("/", "")).strip()


def sem_acentos_de_leitura(texto):
    """Tira os sinais de cantilação e deixa as vogais."""
    return re.sub(r"[\u0591-\u05AF\u05BD\u05C0\u05C3]", "", texto)


def consoantes(texto):
    return re.sub(r"[\u0591-\u05BD\u05BF-\u05C7]", "", texto).replace("־", " ")


def _divide(texto, inicio):
    palavras = texto.split(" ")
    alvo = inicio.split(" ")
    limpas = [consoantes(p) for p in palavras]
    for i in range(1, len(palavras)):
        if " ".join(limpas[i:]).startswith(" ".join(alvo)):
            return " ".join(palavras[:i]), " ".join(palavras[i:])
    raise ValueError(f"corte não encontrado: {inicio}")


def gravar():
    mapa, lemas = _mapa(), {}
    for nome, livro in ANTIGO.items():
        lemas[nome] = {}
        sigla, saida = livro["wlc"], {}
        for verso in ET.parse(OSHB / f"{sigla}.xml").iter(NS + "verse"):
            ref = verso.get("osisID")
            _, c, n = ref.split(".")
            c, n = int(c), int(n)
            texto = _palavras(verso)
            destinos = [(c2, n2) for _, c2, n2 in mapa.get(ref, [])]
            if ref == "1Sam.21.1":
                destinos = [(20, 42)]  # fim do versículo 42 nas Bíblias em português
            if not destinos:
                # Nos Salmos, o título é o versículo hebraico 1 (e às vezes o 2) quando a contagem anda.
                andou = sigla == "Ps" and any(f"Ps.{c}.{x}" in mapa for x in (2, 3))
                destinos = [(c, 0 if andou else n)]
            partes = [texto]
            if ref in CORTES:
                partes = _divide(texto, CORTES[ref])
                if len(destinos) == 1:  # só uma das partes muda de lugar
                    destinos.insert(0 if ref in ("1Kgs.22.21", "Isa.63.19") else 1, (c, n))
            for destino, parte in zip(destinos, partes):
                lemas[nome].setdefault("%d:%d" % destino, []).extend(
                    [w.get("lemma"), w.get("morph"), "".join(w.itertext())]
                    for w in verso.iter(NS + "w") if w.get("type") != "x-ketiv")
                antes = saida.get(destino)
                saida[destino] = ((antes[0] + "+" if antes else "") + f"{c}:{n}",
                                  (antes[1] + " " if antes else "") + parte)
        destino = RAIZ / f"fontes/wlc/{sigla}.txt"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text("".join(f"{c}:{n}\t{h}\t{t}\n" for (c, n), (h, t) in sorted(saida.items())), "utf-8")

    LEMAS.write_text(json.dumps(lemas, ensure_ascii=False), "utf-8")


def ler_hebraico(nome):
    """{'cap:vers': texto hebraico}, na numeração portuguesa."""
    linhas = (RAIZ / f"fontes/wlc/{ANTIGO[nome]['wlc']}.txt").read_text("utf-8").splitlines()
    return {l.split("\t")[0]: l.split("\t")[2] for l in linhas}


def numeracao_hebraica(nome):
    """{'cap:vers': 'cap:vers' hebraico}, só onde as duas diferem."""
    linhas = (RAIZ / f"fontes/wlc/{ANTIGO[nome]['wlc']}.txt").read_text("utf-8").splitlines()
    return {l.split("\t")[0]: l.split("\t")[1] for l in linhas if l.split("\t")[0] != l.split("\t")[1]}


if __name__ == "__main__":
    if not OSHB.exists():
        sys.exit("Rode antes: python3 ferramentas/obter_fontes.py")
    gravar()
    print("fontes/wlc/ gravado.")
