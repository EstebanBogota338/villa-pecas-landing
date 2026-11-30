#!/usr/bin/env python3
"""Genera assets/optimizado/mapa.webp: mapa estático del acceso a Villa Pecas.

Se compone a partir de teselas de OpenStreetMap, que permiten su uso en un sitio
propio siempre que se acredite la fuente. NO se usan capturas de Google Maps ni de
Waze: su licencia no lo permite.

Uso:
    python scripts/generar_mapa.py                    # zoom 16, teselas OSM
    python scripts/generar_mapa.py --zoom 15
    python scripts/generar_mapa.py --provider carto    # más detalle en zonas rurales
"""

from __future__ import annotations

import argparse
import io
import math
import time
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "optimizado" / "mapa.webp"

# Punto exacto de la casa (autorizado por el dueño).
LAT, LON = 4.294732, -73.55911

W, H = 1130, 1040          # 2x del hueco de escritorio (565x520)
TILE = 256

UA = "VillaPecas-landing/1.0 (+https://estebanbogota338.github.io/villa-pecas-landing/)"

PROVIDERS = {
    "osm": "https://tile.openstreetmap.org/{z}/{x}/{y}.png",
    # CARTO Voyager: más detalle en zonas rurales. Atribución: OSM + CARTO.
    "carto": "https://basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}.png",
}
ATRIBUCION = {
    "osm": "© OpenStreetMap",
    "carto": "© OpenStreetMap · © CARTO",
}

VERDE = (49, 90, 70)
CREMA = (254, 253, 248)
ORO = (196, 169, 104)


def deg2num(lat: float, lon: float, z: int) -> tuple[float, float]:
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    lat_rad = math.radians(lat)
    y = (1.0 - math.log(math.tan(lat_rad) + 1.0 / math.cos(lat_rad)) / math.pi) / 2.0 * n
    return x, y


def fetch_tile(url: str, cache: Path) -> Image.Image:
    if cache.exists():
        return Image.open(cache).convert("RGB")
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_bytes(data)
    return Image.open(io.BytesIO(data)).convert("RGB")


def build_base(z: int, provider: str, cache_dir: Path) -> Image.Image:
    cx, cy = deg2num(LAT, LON, z)
    world_px_x, world_px_y = cx * TILE, cy * TILE

    left = world_px_x - W / 2
    top = world_px_y - H / 2

    x0, x1 = math.floor(left / TILE), math.floor((left + W) / TILE)
    y0, y1 = math.floor(top / TILE), math.floor((top + H) / TILE)

    canvas = Image.new("RGB", ((x1 - x0 + 1) * TILE, (y1 - y0 + 1) * TILE), (240, 238, 232))
    template = PROVIDERS[provider]

    for ty in range(y0, y1 + 1):
        for tx in range(x0, x1 + 1):
            url = template.format(z=z, x=tx, y=ty)
            cache = cache_dir / f"{provider}_{z}_{tx}_{ty}.png"
            try:
                tile = fetch_tile(url, cache)
            except Exception as exc:  # tesela ausente: se deja el fondo
                print(f"  aviso: {tx},{ty} -> {exc}")
                continue
            canvas.paste(tile, ((tx - x0) * TILE, (ty - y0) * TILE))
            time.sleep(0.15)  # cortesía con el servidor de teselas

    ox = left - x0 * TILE
    oy = top - y0 * TILE
    recorte = canvas.crop((round(ox), round(oy), round(ox) + W, round(oy) + H))

    # La base de OSM es muy pálida: se realza un poco para que caminos y río se
    # lean al tamaño real del hueco (565 px), sin alterar la geografía.
    recorte = ImageEnhance.Color(recorte).enhance(1.55)
    recorte = ImageEnhance.Contrast(recorte).enhance(1.40)
    return recorte


def font(paths: list[str], size: int):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


BOLD = [r"C:\Windows\Fonts\arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
REG = [r"C:\Windows\Fonts\arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def draw_marker(img: Image.Image) -> None:
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = W // 2, H // 2

    # Halo suave para que la chincheta se lea sobre cualquier color de mapa.
    for r, a in ((46, 40), (34, 60), (24, 90)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(VERDE[0], VERDE[1], VERDE[2], a))

    # Chincheta: círculo con borde claro y punto interior.
    r = 16
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ORO, outline=CREMA, width=5)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=VERDE)

    # Etiqueta de dos líneas, arriba a la derecha del marcador.
    f1 = font(BOLD, 32)
    f2 = font(REG, 21)
    l1, l2 = "VILLA PECAS", "vía Restrepo / Cumaral"
    tw = max(d.textlength(l1, font=f1), d.textlength(l2, font=f2))
    pad_x, pad_y = 20, 13
    alto = 32 + 8 + 21

    bx0, by0 = cx + 44, cy - 118
    bx1, by1 = bx0 + tw + pad_x * 2, by0 + alto + pad_y * 2

    d.rounded_rectangle([bx0, by0, bx1, by1], radius=12, fill=(254, 253, 248, 238),
                        outline=(49, 90, 70, 255), width=3)
    d.text((bx0 + pad_x, by0 + pad_y - 3), l1, font=f1, fill=VERDE)
    d.text((bx0 + pad_x, by0 + pad_y + 39), l2, font=f2, fill=(90, 110, 96))

    # Guía de la etiqueta al marcador.
    d.line([(bx0 + 6, by1), (cx + 12, cy - 16)], fill=(49, 90, 70, 190), width=3)


def draw_attribution(img: Image.Image, provider: str) -> None:
    d = ImageDraw.Draw(img, "RGBA")
    f = font(REG, 24)
    texto = ATRIBUCION[provider]
    tw = d.textlength(texto, font=f)
    pad = 10
    x1, y1 = W - 12, H - 12
    x0, y0 = x1 - tw - pad * 2, y1 - 24 - pad
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, fill=(255, 255, 255, 215))
    d.text((x0 + pad, y0 + 4), texto, font=f, fill=(40, 50, 44))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zoom", type=int, default=16)
    ap.add_argument("--provider", choices=sorted(PROVIDERS), default="osm")
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--cache", type=Path, default=Path(__file__).resolve().parent / ".tiles")
    args = ap.parse_args()

    print(f"Teselas: {args.provider} z={args.zoom} · {W}x{H}")
    img = build_base(args.zoom, args.provider, args.cache)
    draw_marker(img)
    draw_attribution(img, args.provider)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    img.save(args.out, "WEBP", quality=82, method=6)
    kb = args.out.stat().st_size // 1024
    print(f"{args.out} · {img.size[0]}x{img.size[1]} · {kb} KB")


if __name__ == "__main__":
    main()
