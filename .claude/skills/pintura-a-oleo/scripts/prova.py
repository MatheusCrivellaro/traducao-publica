"""Folha de prova: o quadro inteiro, recortes a 100% e, se for capa, o contraste do título.

Uso: python3 prova.py quadro.png prova.png [--recorte .5,.4 ...] [--titulo "Texto" --onde .06,.3 --cor "#ffffff" --tamanho .06]
Recortes e posição em frações da imagem (x,y). Sem --recorte, mostra centro e cantos."""
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFont

p = argparse.ArgumentParser(description="Folha de prova de um quadro."); par = lambda s: tuple(float(v) for v in s.split(","))
p.add_argument("quadro"); p.add_argument("saida"); p.add_argument("--recorte", type=par, action="append"); p.add_argument("--titulo"); p.add_argument("--onde", type=par, default=(.06, .3))
p.add_argument("--cor", default="#ffffff"); p.add_argument("--tamanho", type=float, default=.06); p.add_argument("--fonte"); a = p.parse_args()
Image.MAX_IMAGE_PIXELS = None; im = Image.open(a.quadro).convert("RGB"); W, H = im.size


def lum(c): c = np.asarray(c, float) / 255; c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); return c @ np.array([.2126, .7152, .0722])


cheio = im.copy()
if a.titulo:
    t = max(10, int(a.tamanho * W)); f = ImageFont.truetype(a.fonte, t) if a.fonte else ImageFont.load_default(t); d = ImageDraw.Draw(cheio); o = (int(a.onde[0] * W), int(a.onde[1] * H)); tx = a.titulo.replace("\\n", "\n")
    x0, y0, x1, y1 = (int(v) for v in d.multiline_textbbox(o, tx, font=f)); L = lum(np.asarray(im.crop((max(0, x0), max(0, y0), min(W, x1), min(H, y1))))); c = float(lum([int(a.cor.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]))
    k = (np.maximum(L, c) + .05) / (np.minimum(L, c) + .05); pior, med = np.percentile(k, 5), np.median(k); d.multiline_text(o, tx, fill=a.cor, font=f)
    print(f"contraste do título: mediana {med:.1f}, pior trecho {pior:.1f}. Alvo: 3 ou mais no pior trecho para título grande; 4,5 para texto miúdo.", "OK" if pior >= 3 else "Escureça ou acalme o fundo atrás do texto, no guia.")
    if x1 > W or y1 > H: print("atenção: o título passa da borda; diminua --tamanho ou mude --onde")
r = min(1., 1200 / W, 1100 / H); g = cheio.resize((round(W * r), round(H * r)), Image.LANCZOS); lado = 400; cs = a.recorte or [(.5, .5), (.2, .25), (.8, .75)]
o = Image.new("RGB", (max(g.width, len(cs) * (lado + 8) - 8), g.height + 8 + min(lado, H)), "white"); o.paste(g, (0, 0))
for i, (x, y) in enumerate(cs): x, y = int(np.clip(x * W - lado / 2, 0, max(0, W - lado))), int(np.clip(y * H - lado / 2, 0, max(0, H - lado))); o.paste(im.crop((x, y, min(W, x + lado), min(H, y + lado))), (i * (lado + 8), g.height + 8))
o.save(a.saida); print(f"{a.saida}: quadro de {W} x {H}; embaixo, recortes a 100%")
