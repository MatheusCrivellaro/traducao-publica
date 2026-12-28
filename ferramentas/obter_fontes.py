#!/usr/bin/env python3
"""Baixa o grego (fontes/), o hebraico e o material de consulta (.cache/, fora do git), em versões fixadas.

Só baixa o que falta.

Uso: python3 ferramentas/obter_fontes.py
Licenças e créditos: ver ATRIBUICOES.md.
"""
from pathlib import Path
from urllib.request import urlopen

from usfm import ANTIGO, LIVROS

RAIZ = Path(__file__).resolve().parent.parent
CACHE = RAIZ / ".cache"
GITHUB = "https://raw.githubusercontent.com"
SBLGNT = "LogosBible/SBLGNT/489e9591fcb25c7d13c953247376aec4e3b5f431"
MACULA = "Clear-Bible/macula-greek/8423afe47b9e8f24b7772e808af45c7159a6fe7e"
OSHB = "openscriptures/morphhb/db6c5c9b46b8f39346f10915ddb1a70dcd429901/wlc"
UBS = "ubsicap/ubs-open-license/cead258c2b143966d9890bbe8e38d375b5fff6a7"

FONTES = {
    # O texto grego e o aparato são versionados no repositório, sem alterações.
    **{RAIZ / f"fontes/sblgnt/{l['sblgnt']}.txt": f"{SBLGNT}/data/sblgnt/text/{l['sblgnt']}.txt"
       for l in LIVROS.values() if "sblgnt" in l},
    **{RAIZ / f"fontes/sblgnt/{l['sblgnt']}-aparato.txt": f"{SBLGNT}/data/sblgntapp/text/{l['sblgnt']}.txt"
       for l in LIVROS.values() if "sblgnt" in l},
    # Hebraico com morfologia; hebraico.py extrai dele o texto versionado em fontes/wlc.
    **{CACHE / f"oshb/{l['wlc']}.xml": f"{OSHB}/{l['wlc']}.xml" for l in ANTIGO.values()},
    CACHE / "oshb/VerseMap.xml": f"{OSHB}/VerseMap.xml",
    # Apenas para consulta.
    CACHE / "macula.tsv": f"{MACULA}/SBLGNT/tsv/macula-greek-SBLGNT.tsv",
    CACHE / "ubs.json": f"{UBS}/dictionaries/greek/JSON/UBSGreekNTDic-v1.1-en.JSON",
    CACHE / "ubs-hebraico.json": f"{UBS}/dictionaries/hebrew/JSON/UBSHebrewDic-v0.9.4-en.JSON",
}

if __name__ == "__main__":
    for destino, caminho in FONTES.items():
        if destino.exists():  # as versões são fixas: não há o que atualizar
            continue
        destino.parent.mkdir(parents=True, exist_ok=True)
        with urlopen(f"{GITHUB}/{caminho}", timeout=120) as resposta:
            destino.write_bytes(resposta.read())
        print(f"{destino.relative_to(RAIZ)}  {destino.stat().st_size} bytes")
