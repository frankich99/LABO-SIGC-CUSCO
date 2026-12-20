"""Recorta únicamente márgenes de las capturas originales del entorno local."""

from pathlib import Path
from PIL import Image

IMG = Path(__file__).resolve().parents[1] / "img"

for origen, destino, limites in [
    ("curso_local_original.png", "curso_local.png", (28, 156, 1080, 756)),
    ("panel_local_original.png", "panel_local.png", (30, 95, 1080, 568)),
]:
    with Image.open(IMG / origen) as imagen:
        escala = imagen.width / 1120
        recorte = tuple(round(valor * escala) for valor in limites)
        imagen.crop(recorte).save(IMG / destino)
    print(destino)
