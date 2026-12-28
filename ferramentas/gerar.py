#!/usr/bin/env python3
"""Gera texto/<livro>/NN.md e json/<livro>.json a partir do USFM.

Uso: python3 ferramentas/gerar.py            grava os arquivos
     python3 ferramentas/gerar.py --conferir falha se os arquivos estiverem desatualizados
"""
import json
import sys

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


def arquivos():
    for nome, dados_do_livro in LIVROS.items():
        livro = ler(dados_do_livro["usfm"])
        livro["curto"] = dados_do_livro["nome"]
        livro["rotulo"] = "Referências" if "wlc" in dados_do_livro else "Citações do Antigo Testamento"
        for i, capitulo in enumerate(livro["capitulos"]):
            yield RAIZ / f"texto/{nome}/{capitulo['numero']:02}.md", markdown(livro, i)
        dados = {"traducao": "Tradução Pública", "versao": dados_do_livro["versao"], "licenca": "CC0 1.0",
                 "idioma": "pt-BR", "livro": livro["curto"], "titulo": livro["titulo"],
                 "versiculos": versiculos(livro)}
        yield RAIZ / f"json/{nome}.json", json.dumps(dados, ensure_ascii=False, indent=1) + "\n"


if __name__ == "__main__":
    conferir, diferentes = "--conferir" in sys.argv, []
    for destino, conteudo in arquivos():
        if conferir:
            if not destino.exists() or destino.read_text("utf-8") != conteudo:
                diferentes.append(str(destino.relative_to(RAIZ)))
        else:
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(conteudo, "utf-8")
    if diferentes:
        sys.exit("Desatualizados (rode gerar.py): " + ", ".join(diferentes))
    print("Arquivos gerados em dia." if conferir else "Arquivos gerados.")
