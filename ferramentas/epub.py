"""Monta a Bíblia inteira em EPUB 3, o formato que o Kindle e os outros leitores de livro aceitam.

É chamado por gerar.py, que grava baixar/traducao-publica.epub. Um arquivo por livro da Bíblia,
com índice de capítulos, notas e referências ligadas ao texto.
"""
import html
import io
import re
import uuid
import zipfile

from usfm import LIVROS, RAIZ, ler

ENDERECO = "https://github.com/MatheusCrivellaro/traducao-publica"
MODIFICADO = "2026-12-31T00:00:00Z"  # mude quando publicar uma versão nova do livro
CAPA = RAIZ / "identidade/capa-livro.jpg"

CSS = """body{margin:0 2%}
h1{text-align:center;font-size:1.9em;margin:2em 0 .6em;line-height:1.2}
h2{font-size:1.45em;margin:1.8em 0 .5em;page-break-after:avoid;break-after:avoid}
h3{font-size:1.05em;font-style:italic;font-weight:normal;margin:1.2em 0 .5em;page-break-after:avoid;break-after:avoid}
p{margin:0;text-indent:1.2em}
p.m{text-indent:0}
p.d{text-indent:0;font-style:italic;margin:.3em 0 .7em}
p.q1{text-indent:-2em;margin-left:2em;text-align:left}
p.q2{text-indent:-2em;margin-left:3.6em;text-align:left}
p.b{margin-top:.8em}
p.letra{text-indent:0;font-weight:bold;margin:.9em 0 .3em}
sup{font-size:.65em;line-height:0;vertical-align:super}
sup.v{font-weight:bold}
a.n{text-decoration:none;font-weight:bold}
.capitulos{text-align:center;text-indent:0;line-height:2.1;margin:1em 0 2em}
.capitulos a{text-decoration:none;padding:0 .35em}
.notas{page-break-before:always;break-before:page}
.nota p{text-indent:0;margin:0 0 .6em;font-size:.9em;text-align:left}
.sumario p{text-indent:0;margin:.45em 0}
.centro p{text-indent:0;margin:.8em 0;text-align:left}
"""

RECUO = {"p": "", "m": ' class="m"', "d": ' class="d"', "q1": "q1", "q2": "q2"}


def x(texto):
    return html.escape(texto, quote=False)


def pagina(titulo, corpo, classe=""):
    classe = f' class="{classe}"' if classe else ""
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" '
            'lang="pt-BR" xml:lang="pt-BR">\n'
            f'<head><title>{x(titulo)}</title><link rel="stylesheet" type="text/css" href="estilo.css"/></head>\n'
            f'<body{classe}>\n{corpo}\n</body>\n</html>\n')


def ligar_referencias(texto, livros, existe):
    """“Atos 4:25-26; Hebreus 1:5; 5:5” com cada passagem ligada ao versículo."""
    nomes = sorted(livros, key=len, reverse=True)
    padrao = re.compile(r"(?:(" + "|".join(map(re.escape, nomes)) + r") )?(\d+):(\d+)")
    atual = None

    def troca(m):
        nonlocal atual
        atual = livros[m[1]] if m[1] else atual
        alvo = f"{atual}-{m[2]}-{m[3]}"
        return f'<a href="{atual}.xhtml#v-{alvo}">{x(m[0])}</a>' if alvo in existe else x(m[0])

    return padrao.sub(troca, x(texto))


def livro_em_xhtml(ident, nome, livro, livros, existe):
    curto = "Salmo" if ident == "salmos" else nome
    corpo = [f'<h1 id="l-{ident}">{x(livro["titulo"])}</h1>']
    if len(livro["capitulos"]) > 1:
        elos = " ".join(f'<a href="#c-{ident}-{c["numero"]}">{c["numero"]}</a>' for c in livro["capitulos"])
        corpo.append(f'<p class="capitulos">{elos}</p>')
    notas = []
    for capitulo in livro["capitulos"]:
        n, verso, estrofe = capitulo["numero"], 0, False
        corpo.append(f'<h2 id="c-{ident}-{n}">{x(curto)} {n}</h2>')
        for bloco in capitulo["blocos"]:
            tipo = bloco["tipo"]
            if tipo == "s1":
                corpo.append(f"<h3>{x(bloco['partes'][0][1])}</h3>")
                continue
            if tipo == "qa":
                corpo.append(f'<p class="letra">{x(bloco["partes"][0][1])}</p>')
                continue
            if tipo == "b":
                estrofe = True
                continue
            texto = ""
            for parte in bloco["partes"]:
                if parte[0] == "versiculo":
                    verso = parte[1]
                    texto = f"{texto.rstrip()} " if texto.strip() else ""
                    texto += f'<sup class="v" id="v-{ident}-{n}-{verso}">{verso}</sup>\u00a0'
                elif parte[0] == "texto":
                    texto += x(parte[1])
                else:
                    k = len(notas) + 1
                    if parte[0] == "nota":
                        conteudo = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", x(parte[2]))
                    else:
                        conteudo = "Ver " + ligar_referencias(parte[1], livros, existe)
                    lugar = f"{n}:{verso}" if verso else f"{n}, título"
                    notas.append(f'<aside epub:type="footnote" class="nota" id="n-{ident}-{k}"><p>'
                                 f'<a href="#r-{ident}-{k}"><b>{lugar}</b></a> {conteudo}</p></aside>')
                    texto += f'<sup><a class="n" epub:type="noteref" href="#n-{ident}-{k}" id="r-{ident}-{k}">*</a></sup>'
            if not texto.strip():
                continue
            if tipo in ("q1", "q2"):
                classe = f' class="{tipo}{" b" if estrofe else ""}"'
            else:
                classe = RECUO[tipo]
            estrofe = False
            corpo.append(f"<p{classe}>{texto.strip()}</p>")
    if notas:
        corpo.append(f'<section class="notas" epub:type="footnotes">\n<h2 id="notas-{ident}">Notas de {x(nome)}</h2>')
        corpo += notas + ["</section>"]
    return pagina(nome, "\n".join(corpo))


def montar():
    ordem = sorted(LIVROS.items(), key=lambda i: i[1]["numero"])
    lidos = [(ident, d["nome"], "wlc" in d, ler(d["usfm"])) for ident, d in ordem]
    livros = {nome: ident for ident, nome, _, _ in lidos}
    livros["Salmo"] = "salmos"
    existe = {f"{ident}-{c['numero']}-{p[1]}" for ident, _, _, livro in lidos for c in livro["capitulos"]
              for b in c["blocos"] for p in b["partes"] if p[0] == "versiculo"}

    arquivos, espinha = {"estilo.css": CSS}, []

    def acrescentar(ident, conteudo):
        arquivos[f"{ident}.xhtml"] = conteudo
        espinha.append(ident)

    acrescentar("capa", pagina("Capa", '<div epub:type="cover" style="text-align:center">'
                '<img src="capa.jpg" alt="Capa: Tradução Pública, a Bíblia em português do Brasil" '
                'style="max-width:100%;max-height:100%"/></div>'))
    acrescentar("sobre", pagina("Sobre esta Bíblia", f"""<h1>Tradução Pública</h1>
<p>A Bíblia inteira em português do Brasil, com os 66 livros, traduzida do hebraico, do aramaico e do grego com ajuda de inteligência artificial.</p>
<p><b>Para se localizar.</b> O índice do leitor mostra todos os livros e capítulos. No começo de cada livro há também uma lista de capítulos para tocar.</p>
<p><b>Notas.</b> O asterisco no texto abre uma nota, que mostra outra leitura possível, uma explicação ou uma passagem ligada. As notas de cada livro também ficam reunidas no fim dele.</p>
<p><b>Uso livre.</b> Leia, copie, imprima, adapte ou venda. Não precisa pedir licença, só dar este crédito:</p>
<p>Tradução Pública (TP), CC BY 4.0, <a href="{ENDERECO}">{ENDERECO.replace("https://", "")}</a></p>
<p>O nome Tradução Pública e a sigla TP identificam o texto publicado neste projeto. Se você mudar o texto, indique que mudou e use outro nome.</p>
<p>Licença: <a href="https://creativecommons.org/licenses/by/4.0/deed.pt-br">Creative Commons Atribuição 4.0</a></p>
<p>Achou um erro ou uma frase estranha? Avise em <a href="{ENDERECO}/issues">{ENDERECO.replace("https://", "")}/issues</a></p>""", "centro"))

    sumario = ['<h1 id="sumario">Sumário</h1>']
    for titulo, antigo in (("Antigo Testamento", True), ("Novo Testamento", False)):
        sumario.append(f"<h2>{titulo}</h2>")
        sumario += [f'<p><a href="{i}.xhtml">{x(nome)}</a></p>' for i, nome, at, _ in lidos if at is antigo]
    acrescentar("sumario", pagina("Sumário", "\n".join(sumario), "sumario"))

    for ident, nome, _, livro in lidos:
        acrescentar(ident, livro_em_xhtml(ident, nome, livro, livros, existe))

    # Índice do leitor: livro > capítulos, em nav (EPUB 3) e NCX (leitores antigos)
    nav, ncx, ponto = [], [], 0

    def item(rotulo, destino):
        nonlocal ponto
        ponto += 1
        return (f'<navPoint id="p{ponto}" playOrder="{ponto}"><navLabel><text>{x(rotulo)}</text></navLabel>'
                f'<content src="{destino}"/>')

    for rotulo, ident in (("Sobre esta Bíblia", "sobre"), ("Sumário", "sumario")):
        nav.append(f'<li><a href="{ident}.xhtml">{rotulo}</a></li>')
        ncx.append(item(rotulo, f"{ident}.xhtml") + "</navPoint>")
    for ident, nome, _, livro in lidos:
        curto = "Salmo" if ident == "salmos" else nome
        ncx.append(item(nome, f"{ident}.xhtml"))
        sub = ""
        if len(livro["capitulos"]) > 1:
            for c in livro["capitulos"]:
                destino = f"{ident}.xhtml#c-{ident}-{c['numero']}"
                sub += f'<li><a href="{destino}">{x(curto)} {c["numero"]}</a></li>'
                ncx.append(item(f"{curto} {c['numero']}", destino) + "</navPoint>")
            sub = f"<ol>{sub}</ol>"
        ncx.append("</navPoint>")
        nav.append(f'<li><a href="{ident}.xhtml">{x(nome)}</a>{sub}</li>')
    marcos = ('<nav epub:type="landmarks" hidden="hidden"><ol>'
              '<li><a epub:type="cover" href="capa.xhtml">Capa</a></li>'
              '<li><a epub:type="toc" href="sumario.xhtml">Sumário</a></li>'
              '<li><a epub:type="bodymatter" href="genesis.xhtml">Início</a></li></ol></nav>')
    arquivos["nav.xhtml"] = pagina("Índice", '<nav epub:type="toc" id="toc"><h1>Índice</h1><ol>\n'
                                   + "\n".join(nav) + f"\n</ol></nav>\n{marcos}")
    codigo = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, ENDERECO))
    arquivos["toc.ncx"] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                           '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1" xml:lang="pt-BR"><head>'
                           f'<meta name="dtb:uid" content="{codigo}"/><meta name="dtb:depth" content="2"/></head>'
                           "<docTitle><text>Bíblia: Tradução Pública</text></docTitle><navMap>\n"
                           + "\n".join(ncx) + "\n</navMap></ncx>\n")
    manifesto = "\n".join(f'<item id="{i}" href="{i}.xhtml" media-type="application/xhtml+xml"/>' for i in espinha)
    # Ids que começam com número não valem em XML
    manifesto = re.sub(r'id="(\d)', r'id="l\1', manifesto)
    ordem_de_leitura = "".join(f'<itemref idref="{"l" + i if i[0].isdigit() else i}"/>' for i in espinha)
    arquivos["livro.opf"] = f"""<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="codigo" xml:lang="pt-BR">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="codigo">{codigo}</dc:identifier>
<dc:title>Bíblia: Tradução Pública</dc:title>
<dc:language>pt-BR</dc:language>
<dc:creator>Tradução Pública</dc:creator>
<dc:description>A Bíblia inteira em português do Brasil, traduzida do hebraico, do aramaico e do grego.</dc:description>
<dc:rights>Tradução Pública (TP), CC BY 4.0, {ENDERECO}</dc:rights>
<dc:source>{ENDERECO}</dc:source>
<meta property="dcterms:modified">{MODIFICADO}</meta>
<meta name="cover" content="imagem-da-capa"/>
</metadata>
<manifest>
<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
<item id="estilo" href="estilo.css" media-type="text/css"/>
<item id="imagem-da-capa" href="capa.jpg" media-type="image/jpeg" properties="cover-image"/>
{manifesto}
</manifest>
<spine toc="ncx">{ordem_de_leitura}</spine>
<guide><reference type="cover" title="Capa" href="capa.xhtml"/><reference type="toc" title="Sumário" href="sumario.xhtml"/></guide>
</package>
"""
    return arquivos


def epub():
    """O arquivo .epub, sempre igual para o mesmo conteúdo."""
    memoria = io.BytesIO()
    with zipfile.ZipFile(memoria, "w") as z:
        def gravar(nome, dados, metodo=zipfile.ZIP_DEFLATED):
            info = zipfile.ZipInfo(nome, (2026, 1, 1, 0, 0, 0))
            info.compress_type, info.external_attr = metodo, 0o644 << 16
            z.writestr(info, dados)

        gravar("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
        gravar("META-INF/container.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
               '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles>'
               '<rootfile full-path="OEBPS/livro.opf" media-type="application/oebps-package+xml"/>'
               "</rootfiles></container>\n")
        for nome, conteudo in montar().items():
            gravar(f"OEBPS/{nome}", conteudo.encode("utf-8"))
        gravar("OEBPS/capa.jpg", CAPA.read_bytes(), zipfile.ZIP_STORED)
    return memoria.getvalue()
