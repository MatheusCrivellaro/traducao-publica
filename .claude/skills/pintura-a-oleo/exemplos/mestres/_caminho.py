"""Deixa os exemplos acharem a pasta scripts/, de onde quer que sejam chamados."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "scripts"))
