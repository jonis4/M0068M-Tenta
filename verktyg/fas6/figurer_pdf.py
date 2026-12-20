"""Fas 6, utökad kontroll (efter fynd i steg 5): saknar konverteringarna figurer som finns i pdf:erna?

Steg 5 fann att PS1 s. 1 har en figur som konverteringen saknar. Därför sållas ALLA sidor i alla pdf:er
som har en konvertering:
  - sidor med textlager (maskinskrivna): figurinnehåll = inbäddade bilder som inte täcker nästan hela sidan,
    eller vektorgrafik med kurvsegment (bezier) som inte är tecken
  - sidor utan textlager (inskannade/handskrivna) sållas inte här (hela sidan är en bild; deras figurer
    är beskrivna som [Handritad figur] och kontrollerades mot bilden i fas 4)
Jämförs med antalet figurrader ([Figur: …] eller [Handritad figur]) på samma sida i konverteringen
(sidorna markeras <!-- s. N --> eller <!-- ark N … --> där). Sidor med figurinnehåll men inga figurrader, och sidor med fler
inbäddade bilder än figurrader, listas för kontroll med ögat. Läser bara.

Kör:  py verktyg/fas6/figurer_pdf.py      (skriver verktyg/fas6/ut/figurer_pdf.txt)
"""
import json, re
from pathlib import Path
import pymupdf as fitz

ROT = Path(__file__).resolve().parents[2]
K = ROT / "kallmaterial"
DOK = json.loads((ROT / "databas" / "dokument.json").read_text(encoding="utf-8"))["poster"]


def figurrader_per_sida(md):
    per, sida = {}, 1
    for rad in md.splitlines():
        m = re.match(r"<!-- (?:s\.|ark) (\d+)(.*)", rad.strip())
        if m:  # i 2-on-1-filerna är ark = pdf-sida; "ark 1 H – ark 2 H" fortsätter på ark 2
            sida = max(int(x) for x in re.findall(r"\d+", m[1] + m[2].split("-->")[0]))
        if "[Figur" in rad or "Handritad figur" in rad:
            per[sida] = per.get(sida, 0) + 1
    return per


ut, flaggade, n_sidor, n_text = [], [], 0, 0
for d in DOK:
    if not d["fil"].endswith(".pdf") or not d["konverterad"]:
        continue
    pdf = fitz.open(K / d["fil"])
    per = figurrader_per_sida((K / d["konverterad"]).read_text(encoding="utf-8"))
    for i, s in enumerate(pdf, start=1):
        n_sidor += 1
        if len(s.get_text().strip()) < 30:
            continue
        n_text += 1
        yta = s.rect.width * s.rect.height
        bilder = 0
        for b in s.get_image_info():
            r = fitz.Rect(b["bbox"])
            if 0.005 * yta < r.width * r.height < 0.85 * yta:
                bilder += 1
        kurvor = sum(1 for dr in s.get_drawings() if any(it[0] == "c" for it in dr["items"]) and dr["rect"].width > 30 and dr["rect"].height > 20)
        rader = per.get(i, 0)
        status = "OK"
        if ((bilder or kurvor) and not rader) or bilder > rader:
            status = "KONTROLLERA"
            flaggade.append(f"{d['id']} s. {i}")
        ut.append(f"{status:11} {d['id']:45} s. {i:2}  bilder {bilder}  kurvgrafik {kurvor:3}  figurrader {rader}")

sammanf = f"{n_sidor} sidor, {n_text} med textlager. Flaggade (figurinnehåll utan figurrader, eller fler bilder än figurrader): {len(flaggade)}: {', '.join(flaggade)}"
(ROT / "verktyg" / "fas6" / "ut" / "figurer_pdf.txt").write_text("\n".join(ut + ["", sammanf]) + "\n", encoding="utf-8")
print("\n".join(x for x in ut if x.startswith("KONTROLLERA")))
print(sammanf)
