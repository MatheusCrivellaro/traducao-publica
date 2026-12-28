"""Alertas do Antigo Testamento, usados por verificar.py --relatorio e repeticoes.py.

Nenhum alerta é erro: cada um pede que se olhe o versículo.
"""
import json
import re
from collections import Counter
from pathlib import Path

from hebraico import LEMAS

# Número da raiz (Strong) -> (nome, português esperado). Ver docs/glossario-hebraico.md.
TERMOS = {
    "3068": ("YHWH", r"\bSENHOR\b"), "430": ("elohim", r"\bDeus\b|deus|juíz"), "433": ("eloah", r"\bDeus\b|deus"),
    "7706": ("shaddai", r"Todo-Poderoso"), "5945": ("elyon", r"Altíssimo|superior|alt[oa]|cima"),
    "2617": ("hesed", r"amor|leal|bondade|favor|vergonha"), "1285": ("berit", r"aliança|acordo|tratado|pacto"),
    "8451": ("torah", r"\blei\b|\bleis\b|instru|ensin|\bLei\b"), "6666": ("tsedaqah", r"justi[çf]|just[oa]|direito"),
    "6664": ("tsedeq", r"just[içoa]|corret|exat"), "4941": ("mishpat", r"justiça|direito|sentença|decis|julga|juízo|norma|costume|regra|causa|lei"),
    "7585": ("sheol", r"mundo dos mortos|sepultura"), "1892": ("hevel", r"vapor|sopro|ilus|vazi|nada|inút|ídolos"),
    "2764": ("herem", r"destrui|consagrad|rede|condenad|exterm"), "3519": ("kavod", r"glória|glorios|honra|riqueza"),
    "2403": ("hatta't", r"peca"), "5771": ("avon", r"culpa|maldade|castigo|iniquidade"), "6588": ("pesha", r"rebeldia|rebeli|crime|transgress|ofensa|revolta"),
    "5930": ("olah", r"holocausto"), "1121": ("ben", r""), "7307": ("ruah", r"espírito|Espírito|vento|sopro|fôlego|ânimo|lado|ar\b|mente|coragem|respira"),
    "2009": ("hinneh", r""), "3541": ("koh amar", r""), "5002": ("ne'um", r"\bdiz\b|declara|oráculo|palavra"),
    "6918": ("qadosh", r"[Ss]ant"), "6944": ("qodesh", r"[Ss]ant|sagrad|consagr"), "1350": ("ga'al", r"resgat|redim|vingador|parente"),
    "6635": ("tsava", r"[Ee]xércit|serviço|guerra|tropa|combat|trabalho"),
}
NEGACAO = {"3808", "408", "369", "1077", "1115", "6435", "1097", "3809"}
NAO = r"\b(não|nem|ninguém|nada|nenhum|nenhuma|nunca|jamais|sem|para que .* não|deixe|deixou|deixar|evit|falta|impe|senão|exceto)"
FRASE_LONGA = 40


def _numeros(lemas):
    return [re.search(r"(\d+)", l[0].split("/")[-1])[1] for l in lemas if re.search(r"\d", l[0] or "")]


def ler_lemas(nome):
    dados = json.loads(LEMAS.read_text("utf-8"))[nome]
    return {tuple(map(int, r.split(":"))): v for r, v in dados.items()}


def nomes_proprios():
    """{número da raiz: forma portuguesa}, de nomes-hebraicos.tsv."""
    linhas = (Path(__file__).parent / "nomes-hebraicos.tsv").read_text("utf-8").splitlines()[1:]
    return {n: p for n, _, p, obs in (l.split("\t") for l in linhas) if "não é nome" not in obs}


def nomes_do_versiculo(lemas, nomes):
    for n, l in zip(_numeros(lemas), [l for l in lemas if re.search(r"\d", l[0] or "")]):
        if n in nomes and re.search(r"(^|/|[HA])Np", l[1] or ""):
            yield nomes[n]


def relatorio(nome, traducao, hebraico):
    if not LEMAS.exists():
        print("Sem lemas: rode obter_fontes.py e hebraico.py")
        return
    lemas = ler_lemas(nome)
    texto = {r: v["texto"] for r, v in traducao.items()}
    def lista(refs):
        return ", ".join(f"{c}:{v}" for c, v in refs) or "nenhum"

    print("\nTermos sem a tradução esperada:")
    for n, (rotulo, esperado) in TERMOS.items():
        sem = [r for r, ls in lemas.items() if esperado and r in texto
               and n in _numeros(ls) and not re.search(esperado, texto[r], re.I)]
        if sem:
            print(f"  {rotulo}: {lista(sem)}")
    divino = {r: sum(x in ("3068", "3069", "3050") for x in _numeros(ls)) for r, ls in lemas.items()}
    print("Número de SENHOR diferente do de YHWH:",
          "; ".join(f"{r[0]}:{r[1]} hebr. {q} port. {texto[r].count('SENHOR')}" for r, q in divino.items()
                    if r in texto and texto[r].count("SENHOR") != q) or "nenhum")
    nega = {r: bool(NEGACAO & set(_numeros(ls))) for r, ls in lemas.items()}
    print("Negação hebraica sem negação em português:",
          lista([r for r, x in nega.items() if x and r in texto and not re.search(NAO, texto[r], re.I)]))
    print("Negação só no português:",
          lista([r for r, x in nega.items() if not x and r in texto and re.search(r"\b(não|nem|nunca|nenhuma?|ninguém)\b", texto[r], re.I)]))
    todo = {r: "3605" in _numeros(ls) or "3606" in _numeros(ls) for r, ls in lemas.items()}
    padrao = r"\b(tod[oa]s?|tudo|qualquer|cada|nenhum|nada|ninguém|quem|inteir|sempre|quaisquer)"
    print("\"Todo\" hebraico sem correspondência:",
          lista([r for r, x in todo.items() if x and r in texto and not re.search(padrao, texto[r], re.I)]))
    print("\"Todo\" só no português:",
          lista([r for r, x in todo.items() if not x and r in texto and re.search(r"\b(tod[oa]s?|tudo)\b", texto[r], re.I)]))
    nomes = nomes_proprios()
    faltam = {r: sorted({x for x in nomes_do_versiculo(ls, nomes)
                         if not any(re.search(re.escape(f.strip()[:max(4, len(f.strip()) - 2)]), texto[r], re.I) for f in x.split("/"))})
              for r, ls in lemas.items() if r in texto}
    print("Nomes que não aparecem na forma da lista:",
          "; ".join(f"{r[0]}:{r[1]} {', '.join(x)}" for r, x in faltam.items() if x) or "nenhum")
    # Nomes próprios e números ajudam a achar omissões.
    razao = {r: len(texto[r]) / max(len(re.sub(r"[\u0591-\u05C7]", "", hebraico[r])), 1) for r in texto if r in hebraico}
    media = sum(razao.values()) / len(razao)
    desvio = (sum((x - media) ** 2 for x in razao.values()) / len(razao)) ** .5
    print(f"Tamanho português/hebraico: média {media:.2f}. Fora de 2,5 desvios:",
          ", ".join(f"{r[0]}:{r[1]} ({x:.2f})" for r, x in razao.items() if abs(x - media) > 2.5 * desvio) or "nenhum")
    longas = [f"{r[0]}:{r[1]} ({len(f.split())})" for r, t in texto.items()
              for f in re.split(r"(?<=[.!?;:])\s+", t) if len(f.split()) > FRASE_LONGA]
    print(f"Trechos com mais de {FRASE_LONGA} palavras sem ponto:", ", ".join(longas) or "nenhum")
    inicio_e = [r for r, t in sorted(texto.items()) if re.match(r"[“‘(]*E\b", t)]
    seguidos = [b for a, b in zip(inicio_e, inicio_e[1:]) if a[0] == b[0] and b[1] == a[1] + 1]
    print(f"Versículos que abrem com \"E\": {len(inicio_e)} de {len(texto)}. Seguidos: {lista(seguidos)}")


def palavras_repetidas(nome):
    """{lema hebraico: {referências}} de verbos, nomes e adjetivos."""
    onde = {}
    for ref, ls in ler_lemas(nome).items():
        for lema, morfologia, palavra in ls:
            nucleo = (morfologia or "").split("/")
            if any(re.match(r"[HA]?(V|Nc|A[ar])", x) for x in nucleo) and re.search(r"\d", lema or ""):
                onde.setdefault(re.search(r"\d+.*", lema)[0], {"refs": set(), "forma": Counter()})
                onde[re.search(r"\d+.*", lema)[0]]["refs"].add(ref)
                onde[re.search(r"\d+.*", lema)[0]]["forma"][palavra] += 1
    return {(k, v["forma"].most_common(1)[0][0]): v["refs"] for k, v in onde.items()}
