"""Confere o que o motor precisa e diz como instalar o que falta. Uso: python3 verifica.py"""
import importlib, shutil, sys

falta = []
for modulo, pacote in (("numpy", "numpy"), ("numba", "numba"), ("PIL", "Pillow")):
    try: print(f"{pacote}: {importlib.import_module(modulo).__version__}")
    except ImportError: falta.append(pacote); print(f"{pacote}: FALTA")
print("ffmpeg:", shutil.which("ffmpeg") or "não achei; só faz falta para salvar .mp4 (o ciclo também sai em .webp ou .gif)")
if falta: sys.exit(f"\nInstale com:  {sys.executable} -m pip install {' '.join(falta)}\nSe o Python do sistema recusar, use um ambiente: python3 -m venv v && v/bin/pip install {' '.join(falta)}")
print("Tudo pronto. Na primeira pintura o motor se compila (de 10 a 60 segundos); depois fica guardado.")
