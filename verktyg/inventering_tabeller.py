"""Fas 1 – skriver tabellerna till INVENTERING.md ur verktyg/ut/inventering.json.

Handskrivna fakta som inte kan läsas ur uppgiftsfilerna (kopior, AV-kopplingar som saknas i filerna,
M0072M-uppgiften) står i konstanterna nedan, med belägg i INVENTERING.md.

Kör:  py verktyg/inventering.py && py verktyg/inventering_tabeller.py
Skriver verktyg/ut/inventering_tabeller.md
"""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
D = json.loads((ROT / "verktyg" / "ut" / "inventering.json").read_text(encoding="utf-8"))

KATEGORI = {"M0068M-tenta": "Strömberg", "annan-kurs-tenta": "M0055M", "seminarie": "Seminarium"}

# Kopior (kontrollerade i fas 1 med textlikhet utan figurbeskrivningar, och genom läsning).
KOPIOR = {
    "M0068M_seminarie_PS2_u2": ("M0055M_2025-03-13_u2", "ordagrann (bara formatering skiljer)"),
    "M0068M_seminarie_PS2_u4": ("M0055M_2025-01-14_u3", "ordagrann"),
    "M0068M_seminarie_PS4_u5": ("M0055M_2025-05-28_u6", "ordagrann; seminariet har \"(se figur nedan)\""),
    "M0068M_seminarie_PS3b_u5": ("M0055M_2025-01-14_u5", "ordagrann utom en tillagd tipsrad"),
    "M0068M_seminarie_PS2_u3": ("M0055M_2026-01-13_u2", "samma funktion; seminariet har ett tips om Hessianen"),
    "M0068M_seminarie_PS3a_u2": ("M0055M_2025-03-13_u4", "samma område och fråga, omformulerad"),
}
# AV-nummer som hör till en uppgift men inte nämns i uppgiftsfilen.
AV_EXTRA = {"M0068M_2026-08-27_u6": [6], "M0068M_seminarie_PS2_u3": [13], "M0068M_seminarie_PS2_u10": [13]}


def losningstyp(u):
    k = u["losningskalla"]
    if u["losning_saknas"]:
        return "saknas"
    if "endast svar" in k:
        return "endast svar"
    if "svar och lösningsskisser" in k:
        return "svar + skisser"
    m = re.search(r"\((handskriven|maskinskriven)\)", k)
    return m[1] if m else "OSÄKER"


def delar(dl):
    if not dl:
        return "–"
    return ", ".join(f"{d['del']}" + (f" ({d['poang']})" if d["poang"] is not None else "") for d in dl)


def main():
    A, B, Dai = D["A"], D["B"], D["D"]
    kopierad_till = defaultdict(list)
    for kopia, (orig, _) in KOPIOR.items():
        kopierad_till[orig].append(kopia)

    ut = []
    # --- Tillfällen ---
    per_tf = defaultdict(list)
    for u in A.values():
        per_tf[u["tillfalle"]].append(u)
    ut.append("| Tillfälle | Kategori | Uppg. | Poäng per uppgift | Summa | Lösning | Frågekälla (konverterad) |")
    ut.append("|---|---|---|---|---|---|---|")
    ordning = sorted(per_tf, key=lambda t: ({"M0068M-tenta": 0, "annan-kurs-tenta": 1, "seminarie": 2}[per_tf[t][0]["kalltyp"]], t))
    for tf in ordning:
        us = sorted(per_tf[tf], key=lambda x: x["nr"])
        p = [x["poang"] for x in us]
        ps = "–" if all(x is None for x in p) else "-".join(str(x) if x is not None else "–" for x in p)
        summa = "–" if all(x is None for x in p) else str(sum(x for x in p if x is not None))
        lt = sorted({losningstyp(x) for x in us})
        filer = " + ".join(f"`{k['fil'].split('/')[-1]}`" for k in B[tf])
        ut.append(f"| {tf} | {KATEGORI[us[0]['kalltyp']]} | {len(us)} | {ps} | {summa} | {', '.join(lt)} | {filer} |")
    for b in "ABC":
        t = Dai[b]["uppgifter"]
        p = [t[str(n)]["poang"] for n in range(1, 7)]
        ut.append(f"| AI_{b} | AI-genererad | 6 | {'-'.join(map(str, p))} | {sum(p)} | AI-lösningsförslag | `tenta_{b}.md` |")
    ut.append("")
    ut.append("<!-- UPPGIFTER -->")
    ut.append("")
    # --- Uppgifter ---
    ut.append("| # | Id | Kat. | Nr | P | Deluppgifter (poäng) | Fig. uppg./lösn. | Lösning | Verifiering | AV | Kopia |")
    ut.append("|---|---|---|---|---|---|---|---|---|---|---|")
    i = 0
    for tf in ordning:
        for u in sorted(per_tf[tf], key=lambda x: x["nr"]):
            i += 1
            av = sorted(set(u["AV"]) | set(AV_EXTRA.get(u["id"], [])))
            avs = ", ".join(f"AV-{n}" for n in av) or "–"
            if u["id"] in KOPIOR:
                ko = f"kopia av {KOPIOR[u['id']][0]}"
            elif u["id"] in kopierad_till:
                ko = "kopierad till " + ", ".join(kopierad_till[u["id"]])
            else:
                ko = "–"
            p = u["poang"] if u["poang"] is not None else "–"
            ut.append(f"| {i} | {u['id']} | {KATEGORI[u['kalltyp']]} | {u['nr']} | {p} | {delar(u['deluppgifter'])} | "
                      f"{u['figurer_uppgift']}/{u['figurer_losning']} | {losningstyp(u)} | {u['verifiering']} | {avs} | {ko} |")
            if u["id"] == "M0068M_2026-05-29_u6":
                i += 1
                ut.append(f"| {i} | M0072M_2026-05-29_u6 *(ny post)* | Strömberg (tillfälle) | 6 (alt.) | OSÄKER | – | 0/0 | saknas | ej-verifierbar (essäfråga) | – | – |")
    for b in "ABC":
        for n in range(1, 7):
            i += 1
            u = Dai[b]["uppgifter"][str(n)]
            ut.append(f"| {i} | AI_{b}_u{n} | AI | {n} | {u['poang']} | {delar(u['deluppgifter'])} | {u['figurer']}/0 | AI-lösningsförslag | stämmer (`kontroll_{b}.py`) | – | – |")
    (ROT / "verktyg" / "ut" / "inventering_tabeller.md").write_text("\n".join(ut) + "\n", encoding="utf-8")
    print(f"{i} uppgiftsrader")
    skriv_inventering("\n".join(ut))


def skriv_inventering(tabeller):
    """Sätter ihop INVENTERING.md av mallen och tabellerna. Sammanfattningen räknas ur uppgiftstabellen."""
    tf, up = tabeller.split("<!-- UPPGIFTER -->")
    rader = [[c.strip() for c in r.strip().strip("|").split("|")] for r in up.split("\n") if re.match(r"^\| \d+ \|", r)]
    kat_av = lambda k: "Strömberg" if k.startswith("Strömberg") else k
    ordn = ["Strömberg", "M0055M", "Seminarium", "AI"]
    namn = {"Strömberg": "**Strömberg** (Thomas tentor, M0068M)", "M0055M": "**M0055M** (\"den andra tentan\")",
            "Seminarium": "**Problemseminarium** (Fabricius)", "AI": "**AI-genererad** (tenta A, B, C)"}
    tillf = {"Strömberg": 3, "M0055M": 12, "Seminarium": 6, "AI": 3}
    s = ["| Kategori | Tillfällen | Uppgifter | Med deluppgifter | Med figur i uppgiften | Med figur i lösningen | Lösningstyp (antal uppgifter) |",
         "|---|---|---|---|---|---|---|"]
    tot = [0, 0, 0, 0, 0]
    for k in ordn:
        rr = [r for r in rader if kat_av(r[2]) == k]
        n = len(rr)
        dl = sum(1 for r in rr if r[5] != "–")
        fu = sum(1 for r in rr if int(r[6].split("/")[0]) > 0)
        fl = sum(1 for r in rr if int(r[6].split("/")[1]) > 0)
        lt = Counter(r[7] for r in rr)
        for j, v in enumerate([tillf[k], n, dl, fu, fl]):
            tot[j] += v
        s.append(f"| {namn[k]} | {tillf[k]} | {n} | {dl} | {fu} | {fl} | " + ", ".join(f"{a}: {b}" for a, b in sorted(lt.items())) + " |")
    s.append(f"| **Summa** | **{tot[0]}** | **{tot[1]}** | **{tot[2]}** | **{tot[3]}** | **{tot[4]}** | |")
    mall = (ROT / "verktyg" / "mallar" / "INVENTERING_mall.md").read_text(encoding="utf-8")
    ut = mall.replace("{{SAMMANFATTNING}}", "\n".join(s)).replace("{{TILLFALLEN}}", tf.strip()).replace("{{UPPGIFTER}}", up.strip())
    assert "{{" not in ut
    (ROT / "INVENTERING.md").write_text(ut, encoding="utf-8")
    print("INVENTERING.md skriven")


if __name__ == "__main__":
    main()
