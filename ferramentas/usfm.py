"""Leitor mínimo do subconjunto de USFM usado neste projeto."""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
# Por livro: arquivo da tradução, nome, versão e como cada fonte identifica o livro.
#   sblgnt: nome do arquivo e prefixo no texto; aparato: prefixo no aparato;
#   macula: código no MACULA; numero: Mateus 40 ... Apocalipse 66 (dicionário da UBS).
LIVROS = {
    "romanos": {"usfm": RAIZ / "usfm/46-ROM.usfm", "nome": "Romanos", "versao": "0.6",
                "sblgnt": "Rom", "aparato": "Romans", "macula": "ROM", "numero": 45},
    "1corintios": {"usfm": RAIZ / "usfm/47-1CO.usfm", "nome": "1 Coríntios", "versao": "0.3",
                   "sblgnt": "1Cor", "aparato": "1 Corinthians", "macula": "1CO", "numero": 46},
    "2corintios": {"usfm": RAIZ / "usfm/48-2CO.usfm", "nome": "2 Coríntios", "versao": "0.2",
                   "sblgnt": "2Cor", "aparato": "2 Corinthians", "macula": "2CO", "numero": 47},
    "galatas": {"usfm": RAIZ / "usfm/49-GAL.usfm", "nome": "Gálatas", "versao": "0.2",
                "sblgnt": "Gal", "aparato": "Galatians", "macula": "GAL", "numero": 48},
    "efesios": {"usfm": RAIZ / "usfm/50-EPH.usfm", "nome": "Efésios", "versao": "0.2",
                "sblgnt": "Eph", "aparato": "Ephesians", "macula": "EPH", "numero": 49},
    "colossenses": {"usfm": RAIZ / "usfm/52-COL.usfm", "nome": "Colossenses", "versao": "0.2",
                    "sblgnt": "Col", "aparato": "Colossians", "macula": "COL", "numero": 51},
    "filipenses": {"usfm": RAIZ / "usfm/51-PHP.usfm", "nome": "Filipenses", "versao": "0.2",
                   "sblgnt": "Phil", "aparato": "Philippians", "macula": "PHP", "numero": 50},
    "1tessalonicenses": {"usfm": RAIZ / "usfm/53-1TH.usfm", "nome": "1 Tessalonicenses", "versao": "0.2",
                         "sblgnt": "1Thess", "aparato": "1 Thessalonians", "macula": "1TH", "numero": 52},
    "2tessalonicenses": {"usfm": RAIZ / "usfm/54-2TH.usfm", "nome": "2 Tessalonicenses", "versao": "0.2",
                         "sblgnt": "2Thess", "aparato": "2 Thessalonians", "macula": "2TH", "numero": 53},
    "1timoteo": {"usfm": RAIZ / "usfm/55-1TI.usfm", "nome": "1 Timóteo", "versao": "0.2",
                 "sblgnt": "1Tim", "aparato": "1 Timothy", "macula": "1TI", "numero": 54},
    "2timoteo": {"usfm": RAIZ / "usfm/56-2TI.usfm", "nome": "2 Timóteo", "versao": "0.1",
                 "sblgnt": "2Tim", "aparato": "2 Timothy", "macula": "2TI", "numero": 55},
    "tito": {"usfm": RAIZ / "usfm/57-TIT.usfm", "nome": "Tito", "versao": "0.1",
             "sblgnt": "Titus", "aparato": "Titus", "macula": "TIT", "numero": 56},
    "filemom": {"usfm": RAIZ / "usfm/58-PHM.usfm", "nome": "Filemom", "versao": "0.1",
                "sblgnt": "Phlm", "aparato": "Philemon", "macula": "PHM", "numero": 57},
    "1joao": {"usfm": RAIZ / "usfm/63-1JN.usfm", "nome": "1 João", "versao": "0.2",
              "sblgnt": "1John", "aparato": "1 John", "macula": "1JN", "numero": 62},
    "2joao": {"usfm": RAIZ / "usfm/64-2JN.usfm", "nome": "2 João", "versao": "0.2",
              "sblgnt": "2John", "aparato": "2 John", "macula": "2JN", "numero": 63},
    "3joao": {"usfm": RAIZ / "usfm/65-3JN.usfm", "nome": "3 João", "versao": "0.2",
              "sblgnt": "3John", "aparato": "3 John", "macula": "3JN", "numero": 64},
    "joao": {"usfm": RAIZ / "usfm/44-JHN.usfm", "nome": "João", "versao": "0.3",
             "sblgnt": "John", "aparato": "John", "macula": "JHN", "numero": 43},
    "marcos": {"usfm": RAIZ / "usfm/42-MRK.usfm", "nome": "Marcos", "versao": "0.1",
             "sblgnt": "Mark", "aparato": "Mark", "macula": "MRK", "numero": 41},
    "mateus": {"usfm": RAIZ / "usfm/41-MAT.usfm", "nome": "Mateus", "versao": "0.2",
             "sblgnt": "Matt", "aparato": "Matthew", "macula": "MAT", "numero": 40},
    "lucas": {"usfm": RAIZ / "usfm/43-LUK.usfm", "nome": "Lucas", "versao": "0.1",
             "sblgnt": "Luke", "aparato": "Luke", "macula": "LUK", "numero": 42},
    "atos": {"usfm": RAIZ / "usfm/45-ACT.usfm", "nome": "Atos", "versao": "0.1",
             "sblgnt": "Acts", "aparato": "Acts", "macula": "ACT", "numero": 44},
    "hebreus": {"usfm": RAIZ / "usfm/59-HEB.usfm", "nome": "Hebreus", "versao": "0.1",
             "sblgnt": "Heb", "aparato": "Hebrews", "macula": "HEB", "numero": 58},
    "tiago": {"usfm": RAIZ / "usfm/60-JAS.usfm", "nome": "Tiago", "versao": "0.1",
             "sblgnt": "Jas", "aparato": "James", "macula": "JAS", "numero": 59},
    "1pedro": {"usfm": RAIZ / "usfm/61-1PE.usfm", "nome": "1 Pedro", "versao": "0.1",
             "sblgnt": "1Pet", "aparato": "1 Peter", "macula": "1PE", "numero": 60},
    "2pedro": {"usfm": RAIZ / "usfm/62-2PE.usfm", "nome": "2 Pedro", "versao": "0.1",
             "sblgnt": "2Pet", "aparato": "2 Peter", "macula": "2PE", "numero": 61},
    "judas": {"usfm": RAIZ / "usfm/66-JUD.usfm", "nome": "Judas", "versao": "0.2",
             "sblgnt": "Jude", "aparato": "Jude", "macula": "JUD", "numero": 65},
    "apocalipse": {"usfm": RAIZ / "usfm/67-REV.usfm", "nome": "Apocalipse", "versao": "0.2",
             "sblgnt": "Rev", "aparato": "Revelation", "macula": "REV", "numero": 66},
}
# Antigo Testamento: pasta, arquivo USFM, nome, nome do arquivo em fontes/wlc e versão ("-": ainda não traduzido).
# A ordem dá o número do livro: Gênesis 1 ... Malaquias 39.
_ANTIGO = """
genesis 01-GEN Gênesis Gen 0.3
exodo 02-EXO Êxodo Exod 0.2
levitico 03-LEV Levítico Lev 0.2
numeros 04-NUM Números Num 0.1
deuteronomio 05-DEU Deuteronômio Deut 0.2
josue 06-JOS Josué Josh 0.1
juizes 07-JDG Juízes Judg 0.2
rute 08-RUT Rute Ruth 0.3
1samuel 09-1SA 1_Samuel 1Sam 0.3
2samuel 10-2SA 2_Samuel 2Sam 0.3
1reis 11-1KI 1_Reis 1Kgs 0.2
2reis 12-2KI 2_Reis 2Kgs 0.3
1cronicas 13-1CH 1_Crônicas 1Chr 0.1
2cronicas 14-2CH 2_Crônicas 2Chr 0.1
esdras 15-EZR Esdras Ezra 0.3
neemias 16-NEH Neemias Neh 0.2
ester 17-EST Ester Esth 0.2
jo 18-JOB Jó Job 0.1
salmos 19-PSA Salmos Ps 0.2
proverbios 20-PRO Provérbios Prov 0.1
eclesiastes 21-ECC Eclesiastes Eccl 0.4
cantico 22-SNG Cântico_dos_Cânticos Song 0.1
isaias 23-ISA Isaías Isa 0.5
jeremias 24-JER Jeremias Jer 0.1
lamentacoes 25-LAM Lamentações Lam 0.1
ezequiel 26-EZK Ezequiel Ezek 0.1
daniel 27-DAN Daniel Dan 0.2
oseias 28-HOS Oseias Hos 0.2
joel 29-JOL Joel Joel 0.2
amos 30-AMO Amós Amos 0.3
obadias 31-OBA Obadias Obad 0.2
jonas 32-JON Jonas Jonah 0.5
miqueias 33-MIC Miqueias Mic 0.2
naum 34-NAM Naum Nah 0.1
habacuque 35-HAB Habacuque Hab 0.1
sofonias 36-ZEP Sofonias Zeph 0.2
ageu 37-HAG Ageu Hag 0.1
zacarias 38-ZEC Zacarias Zech 0.1
malaquias 39-MAL Malaquias Mal 0.1
"""
ANTIGO = {}
for _n, _linha in enumerate(_ANTIGO.split("\n")[1:-1], 1):
    _pasta, _arquivo, _nome, _wlc, _versao = _linha.split()
    ANTIGO[_pasta] = {"usfm": RAIZ / f"usfm/{_arquivo}.usfm", "nome": _nome.replace("_", " "),
                      "versao": _versao, "wlc": _wlc, "numero": _n}
LIVROS = {**{k: l for k, l in ANTIGO.items() if l["versao"] != "-"}, **LIVROS}
BLOCOS = {"p", "m", "q1", "q2", "d", "b"}  # d: título de salmo; b: espaço entre estrofes
CABECALHO = {"id", "usfm", "ide", "h", "toc1", "toc2", "toc3", "mt1", "mt2"}
NOTA = re.compile(r"\\(f|x) [+-] (.*?)\\\1\*")


def livro_pedido():
    """Tira o nome do livro dos argumentos; sem nome, Romanos."""
    for argumento in sys.argv[1:]:
        if argumento in LIVROS:
            sys.argv.remove(argumento)
            return argumento
    return "romanos"


def ler_grego(nome):
    """{'cap:vers': texto grego} do SBLGNT."""
    sigla, versos = LIVROS[nome]["sblgnt"], {}
    for linha in (RAIZ / f"fontes/sblgnt/{sigla}.txt").read_text("utf-8").splitlines():
        if linha.startswith(sigla + " "):
            ref, texto = linha.split("\t", 1)
            versos[ref.split()[-1]] = texto.strip()
    return versos


def texto_da_nota(conteudo):
    """Retorna (texto, texto com as palavras citadas entre asteriscos)."""
    partes = re.split(r"\\(fr|ft|fqa|xo|xt) ", conteudo)[1:]
    simples, marcado = "", ""
    for marca, trecho in zip(partes[::2], partes[1::2]):
        if marca in ("fr", "xo"):
            continue
        simples += trecho
        if marca == "fqa" and trecho.strip():
            nucleo = trecho.strip()
            trecho = trecho.replace(nucleo, f"*{nucleo}*")
        marcado += trecho
    return simples.strip(), marcado.strip()


def ler(caminho):
    """Converte o USFM em {'titulo', 'capitulos': [{'numero', 'blocos'}]}.

    Cada bloco tem 'tipo' (s1, p, m, q1, q2) e 'partes': tuplas
    ('versiculo', n), ('texto', t), ('nota', simples, marcado) e ('ref', t).
    """
    livro, capitulo = {"titulo": "", "capitulos": []}, None
    for n, linha in enumerate(caminho.read_text("utf-8").splitlines(), 1):
        achado = re.match(r"\\([a-z]+\d?)(?: (.*))?$", linha)
        if not achado:
            raise ValueError(f"linha {n}: sem marcador reconhecido: {linha[:60]}")
        marca, resto = achado[1], achado[2] or ""
        if marca in CABECALHO:
            if marca == "toc1":
                livro["titulo"] = resto
        elif marca == "c":
            capitulo = {"numero": int(resto), "blocos": []}
            livro["capitulos"].append(capitulo)
        elif marca in ("s1", "qa"):  # qa: letra que abre a estrofe num acróstico
            capitulo["blocos"].append({"tipo": marca, "partes": [("texto", resto)]})
        elif marca in BLOCOS:
            capitulo["blocos"].append({"tipo": marca, "partes": partes_do_texto(resto)})
        elif marca == "v":
            numero, texto = resto.split(" ", 1)
            capitulo["blocos"][-1]["partes"] += [("versiculo", int(numero)),
                                                 *partes_do_texto(texto)]
        else:
            raise ValueError(f"linha {n}: marcador não previsto \\{marca}")
    return livro


def partes_do_texto(texto):
    texto = re.sub(r"\\(tl|qs) (.*?)\\\1\*", r"\2", texto)
    partes, fim = [], 0
    for nota in NOTA.finditer(texto):
        if nota.start() > fim:
            partes.append(("texto", texto[fim:nota.start()]))
        simples, marcado = texto_da_nota(nota[2])
        partes.append(("nota", simples, marcado) if nota[1] == "f" else ("ref", simples))
        fim = nota.end()
    if texto[fim:]:
        partes.append(("texto", texto[fim:]))
    if any("\\" in p[1] for p in partes if p[0] != "versiculo"):
        raise ValueError(f"marcador não fechado ou não previsto: {texto[:80]}")
    return partes


def versiculos(livro):
    """Lista de {'capitulo', 'versiculo', 'texto', 'notas', 'referencias'}."""
    saida, atual = [], None
    for capitulo in livro["capitulos"]:
        for bloco in capitulo["blocos"]:
            if bloco["tipo"] in ("s1", "qa", "b"):
                continue
            if bloco["tipo"] == "d":  # título de salmo: versículo 0
                atual = {"capitulo": capitulo["numero"], "versiculo": 0,
                         "texto": "", "notas": [], "referencias": []}
                saida.append(atual)
            novo_bloco = True
            for parte in bloco["partes"]:
                if parte[0] == "versiculo":
                    atual = {"capitulo": capitulo["numero"], "versiculo": parte[1],
                             "texto": "", "notas": [], "referencias": []}
                    saida.append(atual)
                elif parte[0] == "texto":
                    espaco = " " if novo_bloco and atual["texto"] else ""
                    atual["texto"] += espaco + parte[1]
                    novo_bloco = False
                elif parte[0] == "nota":
                    atual["notas"].append(parte[1])
                else:
                    atual["referencias"].append(parte[1])
    for v in saida:
        v["texto"] = re.sub(r"\s+", " ", v["texto"]).strip()
    return saida
