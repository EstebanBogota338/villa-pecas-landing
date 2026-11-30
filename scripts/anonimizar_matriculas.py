#!/usr/bin/env python3
"""Anonimiza las matriculas de las fotos del parqueadero.

- Localiza cada placa por su color (verde saturado) dentro de una ventana
  aproximada, asi funciona a cualquier resolucion y no depende de coordenadas
  clavadas a mano.
- La difumina con un radio proporcional a su tamano.
- Recorta la franja inferior con maleza y devuelve la imagen a su tamano
  original, para no cambiar encuadre ni dimensiones.
- Guarda en WebP y baja la calidad si el archivo engorda respecto al original.

Uso:
    python scripts/anonimizar_matriculas.py                 # las dos fotos
    python scripts/anonimizar_matriculas.py ruta.webp ...   # las que se indiquen
"""

from __future__ import annotations

import os
import sys

import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Ventanas (x0, y0, x1, y1) en fraccion, una por vehiculo. Solo acotan la
# busqueda: la placa se encuentra dentro por color.
VENTANAS = [
    (0.12, 0.72, 0.34, 0.90),   # coche de la izquierda
    (0.72, 0.54, 0.94, 0.72),   # coche de la derecha
]

RECORTE_INFERIOR = 0.045        # franja de maleza que se va
CALIDAD = 84
CALIDAD_MINIMA = 72

POR_DEFECTO = [
    "assets/optimizado/ParqGal.webp",
    "img/ParqGal.webp",
]


def detecta(arr: np.ndarray, w: int, h: int, ventana) -> tuple[int, int, int, int] | None:
    """Caja de la placa dentro de la ventana, o None si no hay verde suficiente."""
    x0, y0, x1, y1 = (int(ventana[0] * w), int(ventana[1] * h),
                      int(ventana[2] * w), int(ventana[3] * h))
    sub = arr[y0:y1, x0:x1]
    if sub.size == 0:
        return None
    r, g, b = sub[..., 0], sub[..., 1], sub[..., 2]
    mascara = (g > 80) & (g > r + 45) & (g > b + 45)
    ys, xs = np.nonzero(mascara)
    if len(xs) < 40:
        return None
    bx0, bx1 = np.percentile(xs, [1, 99]).astype(int)
    by0, by1 = np.percentile(ys, [1, 99]).astype(int)
    return x0 + bx0, y0 + by0, x0 + bx1, y0 + by1


def anonimiza(im: Image.Image) -> int:
    w, h = im.size
    im = im.convert("RGB")
    arr = np.asarray(im).astype(int)
    tapadas = 0

    for ventana in VENTANAS:
        caja = detecta(arr, w, h, ventana)
        if caja is None:
            continue
        bx0, by0, bx1, by1 = caja
        # un poco de aire para que no quede el borde nítido
        aire = max(4, int((bx1 - bx0) * 0.10))
        zona = (max(0, bx0 - aire), max(0, by0 - aire),
                min(w, bx1 + aire), min(h, by1 + aire))
        radio = max(8, int((by1 - by0) * 0.60))
        im.paste(im.crop(zona).filter(ImageFilter.GaussianBlur(radio)), zona)
        tapadas += 1

    # fuera la franja inferior con maleza, y de vuelta al tamano original
    im = im.crop((0, 0, w, int(h * (1 - RECORTE_INFERIOR)))).resize((w, h), Image.LANCZOS)
    return tapadas


def guarda(im: Image.Image, ruta: str, tope_kb: float) -> int:
    calidad = CALIDAD
    while True:
        im.save(ruta, "WEBP", quality=calidad, method=6)
        if os.path.getsize(ruta) / 1024 <= tope_kb or calidad <= CALIDAD_MINIMA:
            return calidad
        calidad -= 4


def main() -> int:
    rutas = sys.argv[1:] or [os.path.join(ROOT, p) for p in POR_DEFECTO]
    for ruta in rutas:
        if not os.path.exists(ruta):
            print("falta %s" % ruta)
            continue
        kb0 = os.path.getsize(ruta) / 1024
        im = Image.open(ruta)
        tam = im.size
        tapadas = anonimiza(im)
        calidad = guarda(im, ruta, kb0)
        print("%-36s %dx%d  %.0f KB -> %.0f KB  q=%d  placas=%d" % (
            os.path.relpath(ruta, ROOT), tam[0], tam[1], kb0,
            os.path.getsize(ruta) / 1024, calidad, tapadas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
