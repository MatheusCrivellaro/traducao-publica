"""Pinta a óleo uma imagem de referência (foto sua, desenho, maquete ou cena montada por código).

Uso: python3 pintar.py referencia.png quadro.png [--largura 2400] [--solto 1.0] [--semente 1]
solto: tamanho geral da mão; 1.6 dá manchas largas, 0.7 dá pincel miúdo."""
import argparse
from cena import pinta_imagem

p = argparse.ArgumentParser(description="Pinta a óleo uma imagem de referência.")
p.add_argument("referencia"); p.add_argument("saida"); p.add_argument("--largura", type=int); p.add_argument("--solto", type=float, default=1.); p.add_argument("--semente", type=int, default=1)
a = p.parse_args(); pinta_imagem(a.referencia, a.saida, a.largura, solto=a.solto, semente=a.semente)
