"""Fas 4: renderar en pdf-sida ur kallmaterial/ till png (för figurkontroll). Läser bara källan.

Kör:  py verktyg/fas4/sida.py <dokument-id> <sida> <utmapp> [dpi] [x0 y0 x1 y1]
      Utsnittet anges som andelar 0–1 av sidan (för detaljer i hög upplösning).
"""
import json, sys
from pathlib import Path
import pymupdf as fitz

ROT = Path(__file__).resolve().parents[2]
dok = {d["id"]: d for d in json.loads((ROT / "databas" / "dokument.json").read_text(encoding="utf-8"))["poster"]}
did, sida, ut = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3])
dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 110
pdf = fitz.open(ROT / "kallmaterial" / dok[did]["fil"])
s = pdf[sida - 1]
clip = None
if len(sys.argv) > 8:
    x0, y0, x1, y1 = map(float, sys.argv[5:9])
    r = s.rect
    clip = fitz.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
pix = s.get_pixmap(dpi=dpi, clip=clip)
ut.mkdir(parents=True, exist_ok=True)
namn = ut / f"{did}_s{sida}_{dpi}{'_utsnitt' if clip else ''}.png"
pix.save(namn)
print(namn)
