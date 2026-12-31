#!/usr/bin/env python3
"""Gera texto/<livro>/NN.md, json/<livro>.json e os pacotes de baixar/ a partir do USFM.

Uso: python3 ferramentas/gerar.py            grava os arquivos
     python3 ferramentas/gerar.py --conferir falha se os arquivos estiverem desatualizados
"""
import io
import json
import re
import sys
import zipfile

from epub import epub
from usfm import LIVROS, RAIZ, ler, versiculos

AVISO = "<!-- Gerado por ferramentas/gerar.py. Não edite: altere o arquivo USFM. -->"


def lugar(capitulo, verso):
    return f"{capitulo}.{verso}" if verso else f"{capitulo}, título"


def markdown(livro, i):
    capitulo = livro["capitulos"][i]
    n, total = capitulo["numero"], len(livro["capitulos"])
    linhas, notas, referencias = [AVISO, "", f"# {livro['curto']} {n}", ""], [], []
    em_poesia, verso = False, 0
    for bloco in capitulo["blocos"]:
        if bloco["tipo"] == "s1":
            if em_poesia:
                linhas.append("")
                em_poesia = False
            linhas += [f"## {bloco['partes'][0][1]}", ""]
            continue
        if bloco["tipo"] == "qa":
            if em_poesia:
                linhas.append("")
                em_poesia = False
            linhas += [f"**{bloco['partes'][0][1]}**", ""]
            continue
        if bloco["tipo"] == "b":
            if em_poesia:
                linhas.append(">")
                em_poesia = "estrofe"
            continue
        verso = 0 if bloco["tipo"] == "d" else verso
        texto = ""
        for parte in bloco["partes"]:
            if parte[0] == "versiculo":
                verso = parte[1]
                texto = f"{texto} <sup>**{verso}**</sup> " if texto else f"<sup>**{verso}**</sup> "
            elif parte[0] == "texto":
                texto += parte[1]
            elif parte[0] == "nota":
                notas.append(f"[^{len(notas) + 1}]: **{lugar(n, verso)}** {parte[2]}")
                texto += f"[^{len(notas)}]"
            else:
                referencias.append(f"**{lugar(n, verso)}** {parte[1]}")
        if not texto:
            continue
        if bloco["tipo"].startswith("q"):
            recuo = "&emsp;" if bloco["tipo"] == "q2" else ""
            if em_poesia is True:
                linhas[-1] += "<br>"
            linhas.append(f"> {recuo}{texto.strip()}")
            em_poesia = True
        else:
            if em_poesia:
                linhas.append("")
                em_poesia = False
            texto = texto.strip()
            linhas += [f"*{texto}*" if bloco["tipo"] == "d" else texto, ""]
    if em_poesia:
        linhas.append("")
    if referencias:
        linhas += ["---", "", f"**{livro['rotulo']}:** " + " · ".join(referencias), ""]
    navegacao = []
    if i:
        navegacao.append(f"[← {n - 1}]({n - 1:02}.md)")
    navegacao.append("[Início](../../README.md)")
    if i + 1 < total:
        navegacao.append(f"[{n + 1} →]({n + 1:02}.md)")
    linhas += ["---", "", " · ".join(navegacao), ""]
    if notas:
        linhas += notas + [""]
    return "\n".join(linhas)


LICENCA = {"licenca": "CC BY 4.0", "licenca_url": "https://creativecommons.org/licenses/by/4.0/deed.pt-br",
           "credito": "Tradução Pública (TP), CC BY 4.0, https://github.com/MatheusCrivellaro/traducao-publica",
           "uso_do_nome": "Se mudar o texto, indique a mudança e use outro nome."}


def arquivos():
    for nome, dados_do_livro in LIVROS.items():
        livro = ler(dados_do_livro["usfm"])
        livro["curto"] = dados_do_livro["nome"]
        livro["rotulo"] = "Referências" if "wlc" in dados_do_livro else "Citações do Antigo Testamento"
        for i, capitulo in enumerate(livro["capitulos"]):
            yield RAIZ / f"texto/{nome}/{capitulo['numero']:02}.md", markdown(livro, i)
        dados = {"traducao": "Tradução Pública", "versao": dados_do_livro["versao"], **LICENCA,
                 "idioma": "pt-BR", "livro": livro["curto"], "titulo": livro["titulo"],
                 "versiculos": versiculos(livro)}
        yield RAIZ / f"json/{nome}.json", json.dumps(dados, ensure_ascii=False, indent=1) + "\n"


LEIA = """Tradução Pública (TP)
A Bíblia em português do Brasil, com licença Creative Commons Atribuição 4.0 (CC BY 4.0).
Use, copie, adapte, imprima ou venda. Não precisa pedir licença, só dar o crédito:

Tradução Pública (TP), CC BY 4.0, https://github.com/MatheusCrivellaro/traducao-publica

O nome Tradução Pública e a sigla TP identificam o texto publicado neste projeto.
Se você mudar o texto, indique que mudou e use outro nome.
Licença: https://creativecommons.org/licenses/by/4.0/deed.pt-br

{conteudo}

Versão mais nova e documentação:
https://github.com/MatheusCrivellaro/traducao-publica
"""


def pacote(conteudos):
    """Um .zip sempre igual para o mesmo conteúdo (data fixa, ordem fixa)."""
    memoria = io.BytesIO()
    with zipfile.ZipFile(memoria, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for nome, conteudo in conteudos:
            info = zipfile.ZipInfo(nome, (2026, 1, 1, 0, 0, 0))
            info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            z.writestr(info, conteudo.encode("utf-8"))
    return memoria.getvalue()


def livro_em_markdown(livro):
    """Os capítulos num arquivo só; as notas ganham o número do capítulo para não se repetirem."""
    partes = []
    for i, capitulo in enumerate(livro["capitulos"]):
        texto = markdown(livro, i).replace(AVISO + "\n\n", "")
        texto = re.sub(r"---\n\n[^\n]*\[Início\][^\n]*\n", "", texto)
        partes.append(re.sub(r"\[\^(\d+)\]", rf"[^{capitulo['numero']}-\1]", texto).strip() + "\n")
    return "\n".join(partes)


def pacotes():
    """baixar/: a Bíblia inteira, um arquivo por formato."""
    em_json, em_markdown, em_usfm, biblia = [], [], [], []
    for ordem, (nome, d) in enumerate(sorted(LIVROS.items(), key=lambda x: x[1]["numero"]), 1):
        livro = ler(d["usfm"])
        livro["curto"], hebraico = d["nome"], "wlc" in d
        livro["rotulo"] = "Referências" if hebraico else "Citações do Antigo Testamento"
        versos = versiculos(livro)
        biblia.append({"ordem": ordem, "id": nome, "livro": d["nome"], "testamento": "AT" if hebraico else "NT",
                       "versao": d["versao"], "versiculos": versos})
        em_json.append((f"livros/{ordem:02}-{nome}.json", json.dumps(biblia[-1], ensure_ascii=False, indent=1) + "\n"))
        em_markdown.append((f"{ordem:02} {d['nome']}.md", livro_em_markdown(livro)))
        em_usfm.append((d["usfm"].name, d["usfm"].read_text("utf-8")))
    tudo = {"traducao": "Tradução Pública", "sigla": "TP", **LICENCA, "idioma": "pt-BR", "livros": biblia}
    for formato, arqs, conteudo in (
            ("json", [("biblia.json", json.dumps(tudo, ensure_ascii=False, separators=(",", ":")) + "\n"), *em_json],
             "biblia.json: os 66 livros num arquivo só.\nlivros/: os mesmos dados, um arquivo por livro."),
            ("markdown", em_markdown, "Um arquivo por livro, com títulos, poesia, notas e referências."),
            ("usfm", em_usfm, "Um arquivo por livro, no padrão usado por programas de tradução, como o Paratext.")):
        yield RAIZ / f"baixar/traducao-publica-{formato}.zip", pacote([("LEIA-ME.txt", LEIA.format(conteudo=conteudo)), *arqs])
    yield RAIZ / "baixar/traducao-publica.epub", epub()


def abre(dados):
    with zipfile.ZipFile(io.BytesIO(dados)) as z:
        return {n: z.read(n) for n in z.namelist()}


if __name__ == "__main__":
    conferir, diferentes = "--conferir" in sys.argv, []
    for destino, conteudo in arquivos():
        if conferir:
            if not destino.exists() or destino.read_text("utf-8") != conteudo:
                diferentes.append(str(destino.relative_to(RAIZ)))
        else:
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(conteudo, "utf-8")
    for destino, dados in pacotes():
        if not conferir:
            destino.parent.mkdir(exist_ok=True)
            destino.write_bytes(dados)
        elif not destino.exists() or abre(destino.read_bytes()) != abre(dados):
            diferentes.append(str(destino.relative_to(RAIZ)))
    if diferentes:
        sys.exit("Desatualizados (rode gerar.py): " + ", ".join(diferentes))
    print("Arquivos gerados em dia." if conferir else "Arquivos gerados.")
