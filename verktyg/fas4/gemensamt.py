"""Fas 4: gemensamma hjälpfunktioner för skripten som skriver databas/manuellt/<id>.json.
Samma format som verktyg/fas4/pilot.py (som lämnas orörd)."""
import json, sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
DB = ROT / "databas" / "manuellt"


def S(del_, off, korr, maskin, form, plats, status="stammer", av=None):
    """Svar för en deluppgift. off = ordagrant ur lösningen (flera utdrag skiljs med tomrad)."""
    return {"del": del_, "officiellt_md": off, "korrekt_md": korr, "maskinlasbart": maskin, "status": status,
            "avvikelser": av or [], "svarsform": form, "plats_i_losning": plats}


def KAP(id_, roll, delar, mot):
    return {"id": id_, "roll": roll, "delar": delar, "motivering": mot}


def O(slag, besk, ekv=None, koord=None, exakt="ungefarlig", stil="", orient=None):
    d = {"slag": slag, "beskrivning": besk, "exakthet": exakt, "stil": stil, "orientering": orient}
    if ekv is not None:
        d["ekvation_md"] = ekv
    if koord is not None:
        d["koordinater"] = koord
    return d


def R(typ, ks, objekt, etiketter, syns, harlett, osakert, koll):
    return {"typ": typ, "koordinatsystem": ks, "objekt": objekt,
            "etiketter": [{"text": t, "placering": p} for t, p in etiketter],
            "syns_i_figuren": syns, "harlett": harlett, "osakert": osakert, "kontrollerad_mot": koll}


def F(id_, rek, besk=None, kritisk=False, del_=None):
    d = {"id": id_, "rekonstruktion": rek, "kritisk": kritisk, "status": "beskriven", "del": del_}
    if besk:
        d["beskrivning_md"] = besk
    return d


def AX(*axlar, **kw):
    return dict({"axlar": list(axlar), "axlar_syns": True}, **kw)


AX2 = {"axlar": ["x", "y"], "axlar_syns": True}


def skriv(P, etikett):
    """Skriver/uppdaterar databas/manuellt/<id>.json för varje post i P."""
    for uid, patch in P.items():
        p = DB / f"{uid}.json"
        gammal = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}
        gammal.update(patch)
        gammal["_kommentar"] = f"Manuellt ifyllda fält (fas 4, {etikett}). Läggs ovanpå den importerade posten av verktyg/importera.py."
        gammal = {"_kommentar": gammal.pop("_kommentar"), **gammal}
        p.write_text(json.dumps(gammal, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("skrev", p.name)
