#!/usr/bin/env python3
"""Genera assets/og-image.jpg a partir de una foto existente.

La imagen es lo unico que ve quien recibe el enlace por WhatsApp, que es el
canal principal del negocio: lleva marca, claim y tarifa.

Uso:
    python scripts/generar_og_image.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "optimizado" / "TurcGal.webp"
OUT = ROOT / "assets" / "og-image.jpg"
W, H = 1200, 630

VERDE = (49, 90, 70)        # #315A46
OSCURO = (17, 29, 22)       # #111D16
CREMA = "#FEFDF8"
TEXTO = "#F3EFE1"
ORO = "#D8C48C"

SERIF = [
    r"C:\Windows\Fonts\georgiab.ttf",
    r"C:\Windows\Fonts\georgia.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
]
SANS = [
    r"C:\Windows\Fonts\segoeui.ttf",
    r"C:\Windows\Fonts\arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def f(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def cover(im, w, h):
    """Recorte 'cover' centrado: llena w x h sin deformar."""
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


def main():
    base = cover(Image.open(SRC).convert("RGB"), W, H)

    # Velo verde al 55 %: unifica el color con la marca.
    base = Image.blend(base, Image.new("RGB", (W, H), VERDE), 0.55)

    # Degradado desde la izquierda para que el texto tenga contraste.
    fila = Image.new("L", (W, 1))
    fila.putdata([int(205 * max(0.0, 1 - x / (W * 0.74)) ** 1.15) for x in range(W)])
    mascara = fila.resize((W, H))
    base = Image.composite(Image.new("RGB", (W, H), OSCURO), base, mascara)

    draw = ImageDraw.Draw(base)

    def tracked(x, y, text, font, fill, tracking):
        for ch in text:
            draw.text((x, y), ch, font=font, fill=fill)
            x += draw.textlength(ch, font=font) + tracking

    tracked(72, 150, "VILLA PECAS", f(SERIF, 82), CREMA, 8)
    draw.text((72, 268), "Casa entera con piscina", font=f(SANS, 38), fill=TEXTO)
    draw.text((72, 322), "Restrepo, Meta · hasta 22 personas", font=f(SANS, 30), fill=TEXTO)
    draw.text((72, 420), "$1.320.000 / noche", font=f(SANS, 42), fill=ORO)

    base.save(OUT, "JPEG", quality=88, optimize=True)
    print(OUT, OUT.stat().st_size // 1024, "KB")

    # Vista previa al tamano en que aparece en WhatsApp (fuera del repo).
    import tempfile

    prev = base.copy()
    prev.thumbnail((300, 300), Image.LANCZOS)
    prev_dest = Path(tempfile.gettempdir()) / "villapecas-og-preview.png"
    prev.save(prev_dest)
    print(prev_dest)


if __name__ == "__main__":
    main()
