"""Fas 5, steg 3: gemensamma hjälpfunktioner för bedömningen av övriga uppgifter mot ankarna.

Nivå ur kriteriesumman (samma regel som ankare.py): ≤ 1 → 1, 2–3 → 2, 4–5 → 3, 6–7 → 4, ≥ 8 → 5.
percentil_mot_stromberg för icke-ankare = 100 · (antal ankare med lägre summa + ½ · antal med samma summa) / 18
(mittrang bland ankarna; ankarnas egen percentil kommer från rangordningen i ankare.py).
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ankare  # noqa: E402

ROT = ankare.ROT
DB = ROT / "databas" / "manuellt"
DATUM = "2026-12-18"
ANKARSUMMA = {i: ankare.summa(i) for i in ankare.ORDNING}
KORT = {ankare.kort_namn(i): i for i in ankare.ORDNING}  # "maj u1" -> id
niva = ankare.niva


def SV(steg, rakning, insikt, fallor, ovanlighet, jamfort, motivering, sakerhet="medel", per_del=None):
    """jamfort: lista av (ankare, relation), där ankare är kortnamn ('maj u1') eller id och relation är
    'lattare' | 'ungefar-som' | 'svarare' (den här uppgiften jämfört med ankaret)."""
    k = {"steg": steg, "rakning": rakning, "insikt": insikt, "fallor": fallor, "ovanlighet": ovanlighet}
    for v in k.values():
        assert v in (0, 1, 2), k
    s = sum(k.values())
    assert jamfort, "minst ett namngivet ankare krävs (plan.md fas 5.3)"
    jm = []
    for a, rel in jamfort:
        aid = KORT.get(a, a)
        assert aid in ANKARSUMMA, f"okänt ankare: {a}"
        assert rel in ("lattare", "ungefar-som", "svarare"), rel
        jm.append({"id": aid, "relation": rel})
    lagre = sum(1 for v in ANKARSUMMA.values() if v < s)
    lika = sum(1 for v in ANKARSUMMA.values() if v == s)
    d = {"niva": niva(s), "percentil_mot_stromberg": round(100 * (lagre + 0.5 * lika) / 18, 1),
         "jamfort_med": jm, "kriterier": k, "motivering_md": f"Kriteriesumma {s}/10. " + motivering,
         "sakerhet": sakerhet, "bedomd": DATUM, "ej_bedomd_skal": None}
    if per_del:
        assert all(1 <= v <= 5 for v in per_del.values()), per_del
        d["per_del"] = per_del
    return d


def EJ(skal, motivering, sakerhet="hog"):
    """För uppgifter som inte går att jämföra med ankarna (t.ex. ren essäfråga)."""
    return {"niva": None, "percentil_mot_stromberg": None, "jamfort_med": [], "kriterier": {},
            "motivering_md": motivering, "sakerhet": sakerhet, "bedomd": DATUM, "ej_bedomd_skal": skal}


def skriv(P):
    """P: {uppgifts-id: svarighet}. Skriver bara fältet svarighet i databas/manuellt/<id>.json."""
    for uid, sv in P.items():
        p = DB / f"{uid}.json"
        assert p.is_file(), f"saknar manuell fil: {p.name}"
        g = json.loads(p.read_text(encoding="utf-8"))
        g["svarighet"] = sv
        p.write_text(json.dumps(g, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("skrev svarighet för", len(P), "uppgifter")
