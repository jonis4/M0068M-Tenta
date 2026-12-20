"""Fas 3 – importerar allt källmaterial till databas/.

Genererar (skriver över) varje gång:
  databas/uppgifter/<id>.json       173 poster (154 ur förra projektets uppgiftsfiler, 18 AI, 1 M0072M)
  databas/tillfallen/<id>.json      24 tillfällen
  databas/relationer/{avvikelser,konverteringsfel,likheter}.json
  databas/dokumentation/*.md + databas/dokumentation.json

Handarbete (fas 4) ligger i databas/manuellt/<id>.json och läggs ovanpå posten här, så en omimport
tappar aldrig något. 'att_gora' räknas fram här ur vad som fortfarande saknas.

All text som ska vara ordagrann klipps ut ur kallmaterial/ med verktyg/kalla.py. Inget skrivs av för hand.
Kör:  py verktyg/importera.py
"""

import json
import re
import shutil
import sys
from collections import defaultdict
from datetime import date

import kalla as K

DB = K.ROT / "databas"
IDAG = date.today().isoformat()
G = K.K / "genererade-tentor"
TO = K.K / "tentor optimerade"
OO = K.K / "Övningar optimerade"


def ladda(p):
    return json.loads(p.read_text(encoding="utf-8"))


def skriv(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


DOKUMENT = ladda(DB / "dokument.json")["poster"]
DOK_AV_FIL = {d["fil"]: d["id"] for d in DOKUMENT}
KNEP = {p["id"] for p in ladda(DB / "taxonomi" / "knep.json")["poster"]}

# ---------------------------------------------------------------- konstanter (belagda i INVENTERING.md)
KOPIOR = {  # kopia: (original, grad)
    "M0068M_seminarie_PS2_u2": ("M0055M_2025-03-13_u2", "ordagrann"),
    "M0068M_seminarie_PS2_u4": ("M0055M_2025-01-14_u3", "ordagrann"),
    "M0068M_seminarie_PS4_u5": ("M0055M_2025-05-28_u6", "ordagrann-med-tillagg"),
    "M0068M_seminarie_PS3b_u5": ("M0055M_2025-01-14_u5", "ordagrann-med-tillagg"),
    "M0068M_seminarie_PS2_u3": ("M0055M_2026-01-13_u2", "ordagrann-med-tillagg"),
    "M0068M_seminarie_PS3a_u2": ("M0055M_2025-03-13_u4", "samma-uppgift-omformulerad"),
}
GRAD_TEXT = {"ordagrann": "ordagrant", "ordagrann-med-tillagg": "ordagrant, med ett litet tillägg",
             "samma-uppgift-omformulerad": "som samma uppgift med annan formulering"}
# AV-13: avvikelser.md anger uppgifterna "3, 10", men "Klassificiering" står i PS2 u3 och "Änpunkter" i PS2 u9;
# u10 har inget av felen (kontrollerat i fas 4). Kopplingen rättad till u3 och u9, godkänt av Jonatan 2026-12-18.
# uppg_md behåller källans "3, 10" ordagrant.
AV_EXTRA = {6: ["M0068M_2026-08-27_u6"], 13: ["M0068M_seminarie_PS2_u3", "M0068M_seminarie_PS2_u9"]}
DELBOKSTAV_UNDANTAG = {"M0055M_2026-03-12_u6": "AV-4"}  # originalet har a, b, b
STROMBERG_TF = {"maj": "M0068M_2026-05-29", "aug": "M0068M_2026-08-27", "okt": "M0068M_2026-10-20"}
MANAD = ["", "jan", "feb", "mars", "april", "maj", "juni", "juli", "aug", "sep", "okt", "nov", "dec"]
PS_AMNE = {"PS1": "Kurvor, nivåytor, gradient, kedjeregeln", "PS2": "Taylor, kritiska punkter, extremvärden, Lagrange",
           "PS3a": "Dubbelintegraler", "PS3b": "Trippelintegraler", "PS4": "Kurvintegraler, konservativa fält, Green",
           "PS5": "Ytintegraler, Gauss, Stokes"}  # ur _INDEX.md, tabellen Problemseminarier


# ---------------------------------------------------------------- hjälpfunktioner
def tf_av(uid):
    return re.sub(r"_u\d+$", "", uid)


def kategori_av(uid):
    if uid.startswith("AI_"):
        return "ai-genererad"
    if "_seminarie_" in uid:
        return "problemseminarium"
    if uid.startswith("M0055M_"):
        return "m0055m"
    return "stromberg"


def tolka_kallor(s):
    """'tentor/X.pdf s. 2 (även tentor/Y.pdf, uppgiftssidorna s. 3–4)' → [{dokument, sidor}, …]"""
    ut = []
    for m in re.finditer(r"((?:tentor|Övningar)/[^()]+?\.pdf)(?:,? (?:uppgiftssidorna )?(?:s\. ([^()]+?)|(ark [^()]+?)))?(?= \(|\)|$)", s):
        fil = m[1]
        assert fil in DOK_AV_FIL, f"okänt dokument i källhänvisning: {fil}"
        sidor = (m[2] or m[3] or "").strip() or None
        ut.append({"dokument": DOK_AV_FIL[fil], "sidor": sidor})
    assert ut, f"kan inte tolka källhänvisningen {s!r}"
    return ut


def tolka_poang(v):
    if isinstance(v, int):
        return v
    m = re.match(r"^(\d+) \(", str(v))
    return int(m[1]) if m else None


def sida_for(text, pos, standard):
    """Sidan där en figurrad står: närmast föregående <!-- s. N --> eller <!-- ark N V -->, annars standard."""
    fore = text[:pos]
    m = list(re.finditer(r"<!-- (s\. \d+|ark \d+ [VH])", fore))
    if not m:
        return standard
    v = m[-1][1]
    return v[3:] if v.startswith("s. ") else v


def forsta_sida(kallor):
    s = kallor[0]["sidor"]
    if s is None:
        return None
    m = re.match(r"(ark \d+(?: [VH])?|\d+)", s)
    return m[1] if m else s


def figurer(text, plats, kallor):
    ut = []
    for i, rad in enumerate(K.figurrader(text), 1):
        pos = text.index(rad)
        besk = re.sub(r"^> \*\*\[[^\]]*\]\*\* ?", "", rad)
        ut.append({"id": f"{plats[0]}{i}", "plats": plats, "del": None, "ankare": rad, "beskrivning_md": besk,
                   "rekonstruktion": None,
                   "kalla": {"dokument": kallor[0]["dokument"], "sidor": sida_for(text, pos, forsta_sida(kallor))},
                   "kritisk": False, "status": "att_gora"})
    assert len({f["ankare"] for f in ut}) == len(ut), "två identiska figurrader i samma text"
    return ut


def manuell_avslutning(uid):
    p = DB / "manuellt" / f"{uid}.json"
    if p.is_file():
        return ladda(p).get("uppgift", {}).get("avslutning_fran")
    return None


def uppgiftsdel(uid, text):
    ingress, delar, avsl = K.dela_deluppgifter(text, manuell_avslutning(uid))
    anm = []
    if delar:
        bokst = [d["del"] for d in delar]
        rätt = [chr(97 + i) for i in range(len(delar))]
        if bokst != rätt:
            assert uid in DELBOKSTAV_UNDANTAG, f"{uid}: oväntade delbokstäver {bokst}"
            for d, b in zip(delar, rätt):
                d["del"] = b
            anm.append({"typ": "numreringsfel", "avvikelse": DELBOKSTAV_UNDANTAG[uid], "synlig": True,
                        "text_md": f"Originalet numrerar deluppgifterna {', '.join(bokst)}. Här används {', '.join(rätt)}; markörerna i texten står kvar som i originalet."})
        for d in delar:
            d["poang"] = K.poang_i_text(d["markor"] + d["text_md"])
    return {"text_md": text, "ingress_md": ingress, "deluppgifter": delar, "avslutning_md": avsl}, anm


def snabbsvar_ur(fil, nr):
    """Rader ur en snabbsvarstabell ('**Snabbsvar …**' eller '## Snabbsvar') för uppgift nr."""
    text = K.las(fil)
    m = re.search(r"(\*\*Snabbsvar[^\n]*\n|## Snabbsvar\n)(.*?)(\n\n(?!\|)|\n\*\*\*|\n## )", text, re.S)
    if not m:
        return []
    ut = []
    for rad in m[2].split("\n"):
        r = re.match(rf"^\| ({nr}[a-h]?) \| (.+) \|$", rad)
        if r:
            ut.append({"etikett": r[1], "svar_md": r[2], "kalla": f"{fil.relative_to(K.K).as_posix()}, snabbsvarstabellen"})
    return ut


def forfattare(fm):
    t = fm["tentaforfattare"]
    up = {"Thomas Strömberg": ("stromberg", None), "annan (okänd)": ("m0055m-forfattare", None),
          "John Fabricius (sammanställare)": ("fabricius", "sammanställare")}[t]
    assert fm["tentaforfattare_sakerhet"] == "hög"
    l, ls = fm["losningsforfattare"], fm["losningsforfattare_sakerhet"]
    los = {
        ("John Fabricius", "hög"): ("fabricius", "hog", None),
        ("John Fabricius (trolig)", "medel"): ("fabricius", "medel", "trolig"),
        ("Thomas Strömberg (trolig)", "medel"): ("stromberg", "medel", "trolig"),
        ("annan (okänd), troligen tentaförfattaren", "hög (inte Strömberg) / medel (samma som tentaförfattaren)"):
            ("m0055m-forfattare", "medel", "troligen tentaförfattaren; hög säkerhet att det inte är Strömberg"),
        ("annan (okänd), troligen tentaförfattaren", "medel"): ("m0055m-forfattare", "medel", "troligen tentaförfattaren"),
        ("saknas (ingen lösning)", "–"): None,
    }[(l, ls)]
    return {"uppgift": {"person": up[0], "sakerhet": "hog", "not": up[1]},
            "losning": None if los is None else {"person": los[0], "sakerhet": los[1], "not": los[2]}}


def losning_meta(lk):
    if lk.strip() == "saknas":
        return "saknas", None, "Ingen officiell lösning"
    if "endast svar" in lk:
        return "endast-svar", "maskinskriven", "Officiellt svar (endast svar)"
    if "svar och lösningsskisser" in lk:
        return "svar-och-skisser", "maskinskriven", "Officiella svar och lösningsskisser"
    if "(handskriven)" in lk:
        return "officiell", "handskriven", "Officiell lösning (handskriven)"
    if "(maskinskriven)" in lk:
        return "officiell", "maskinskriven", "Officiell lösning (maskinskriven)"
    raise ValueError(lk)


# ---------------------------------------------------------------- relationer ur förra analysen
def tabellrader(text):
    return [[c.strip() for c in r.strip().strip("|").split(" | ")] for r in text.split("\n")
            if r.startswith("| ") and not r.startswith("|---")]


def avvikelser(uppg_av):
    text = K.las(K.K / "analys" / "avvikelser.md")
    rader = [r for r in tabellrader(text) if r[0].startswith("AV-")]
    poster = []
    for c in rader:
        assert len(c) == 8, c
        n = int(c[0][3:])
        dok = sorted({DOK_AV_FIL[f] for f in DOK_AV_FIL if f.split("/")[-1] in c[1]} |
                     ({"PS4_sammanfattning"} if "PS4; sammanfattning" in c[1] else set()) |
                     ({"PS5_sammanfattning"} if "PS5; sammanfattning" in c[1] else set()))
        poster.append({"id": c[0], "dokument": dok, "kalla_md": c[1],
                       "uppgifter": sorted(uppg_av.get(n, [])), "uppg_md": c[2], "star_i_originalet_md": c[3],
                       "bor_vara_md": c[4], "paverkar_svaret": c[5].replace("*", "").startswith("ja"),
                       "paverkar_md": c[5], "upptackt_md": c[6], "status_md": c[7]})
    assert len(poster) == 23
    return poster


def konverteringsfel(alla_id):
    text = K.las(K.K / "analys" / "konverteringsfel.md")
    poster, fil = [], None
    for rad in text.split("\n"):
        m = re.match(r"^#{2,4} .*?`([^`]+)`", rad)
        if m:
            fil = m[1]
        if rad.startswith("| KF-"):
            c = [x.strip() for x in rad.strip().strip("|").split(" | ")]
            assert len(c) == 7, c
            kol = dict(zip(["#", "Sida", "Uppg.", "Konverteringen", "Originalet", "Grad", "Status"], c))
            kol["Fil (avsnittsrubrik)"] = fil
            poster.append({"id": c[0], "kolumner": kol, "uppgifter": []})
    assert len(poster) == 37, len(poster)
    return poster


def refs(cell, kontext):
    """Uppgifts-id ur korta hänvisningar i analys/inbordes-likheter.md."""
    ut = []
    for m in re.finditer(r"(?:(maj|aug|okt) u(\d+))|(?:(M0068M|M0055M)? ?(\d{4}-\d{2}-\d{2}) u(\d+))|(?:PS(\d[ab]?) u(\d+))", cell):
        if m[1]:
            ut.append(f"{STROMBERG_TF[m[1]]}_u{m[2]}")
        elif m[4]:
            kurs = m[3] or ("M0068M" if m[4].startswith("2026-") and m[4] in ("2026-05-29", "2026-08-27", "2026-10-20") else "M0055M")
            ut.append(f"{kurs}_{m[4]}_u{m[5]}")
        else:
            ut.append(f"M0068M_seminarie_PS{m[6]}_u{m[7]}")
    return ut


def likheter(alla_id):
    text = K.las(K.K / "analys" / "inbordes-likheter.md")
    poster = []
    avsnitt = re.split(r"\n(?=## \d\.)", text)
    for avs in avsnitt:
        h = re.match(r"## (\d)\. (.+)", avs)
        if not h:
            continue
        nr, typ = int(h[1]), {1: "kopia", 2: "samma-objekt", 3: "samma-mall"}[int(h[1])]
        delrubrik = h[2]
        for rad in avs.split("\n"):
            if rad.startswith("### "):
                delrubrik = rad[4:]
            if not rad.startswith("| ") or rad.startswith("|---"):
                continue
            c = [x.strip() for x in rad.strip().strip("|").split(" | ")]
            if c[0] in ("Original (M0055M-tenta)", "Uppgifter", "Mall", "Strömberg"):
                continue
            if nr == 1:
                ids, gem, andr = refs(c[0], "M0055M") + refs(c[1], ""), c[2], None
            elif nr == 2:
                ids, gem, andr = refs(c[0], ""), c[1], c[2]
            elif len(c) == 4 and delrubrik.startswith("Mellan"):
                ids, gem, andr = refs(c[0], "") + refs(c[1], "M0055M"), f"{c[2]} {c[3]}", None
            elif len(c) == 4:
                ids, gem, andr = refs(c[1], ""), f"{c[0]}: {c[2]}", c[3]
            else:
                ids, gem, andr = refs(c[1], "M0055M"), c[0], None
            ids = list(dict.fromkeys(ids))
            okanda = [i for i in ids if i not in alla_id]
            assert not okanda, f"okända id i inbordes-likheter.md: {okanda} ({rad[:80]})"
            assert len(ids) >= 2, f"färre än två uppgifter: {rad[:80]}"
            poster.append({"id": f"L{nr}-{len([p for p in poster if p['id'].startswith(f'L{nr}-')]) + 1}",
                           "uppgifter": ids, "typ": typ, "gemensamt_md": gem, "andrat_md": andr,
                           "kalla": f"analys/inbordes-likheter.md, avsnitt {nr} ({delrubrik})"})
    return poster


# ---------------------------------------------------------------- poster
def tom_post(uid):
    return {"schemaversion": 1, "id": uid, "kategori": kategori_av(uid), "tillfalle": tf_av(uid), "kurs": "M0068M",
            "nummer": None, "alternativ_till": None, "poang": None, "titel": None, "kort": None,
            "uppgift": None, "figurer": [], "losning": None, "svar": [],
            "verifiering": {"skript": None, "metod_md": None, "utdata": None, "kord": None},
            "klassificering": {"uppgiftstyper": [], "kursplanmoment": [], "knep": [], "kapitel": [], "kapitel_kursverktyget": None},
            "forfattare": None, "bok": {"adams_md": None, "koppling": None}, "analys_md": None, "kopia": None,
            "relationer": {"liknar": []}, "svarighet": None, "ai": None, "anmarkningar": [], "osakert": [],
            "forra_analysen": None, "proveniens": None, "att_gora": []}


def fran_uppgiftsfil(uid):
    p, fm, avs = K.uppgiftsfil(uid)
    r = tom_post(uid)
    r["kurs"] = fm["kurs"]
    r["nummer"] = int(fm["uppgift"])
    r["poang"] = tolka_poang(fm["poang"])
    fk = tolka_kallor(fm["fragekalla"])
    u, anm = uppgiftsdel(uid, avs["Uppgift"])
    u["kallor"] = fk
    r["uppgift"] = u
    r["anmarkningar"] += anm
    typ, form, rubrik = losning_meta(fm["losningskalla"])
    lk = [] if typ == "saknas" else tolka_kallor(fm["losningskalla"])
    if r["kategori"] == "problemseminarium":
        rubrik = "Lösningsförslag (Fabricius)"
    los_text = None if typ == "saknas" else avs["Officiell lösning"]
    r["losning"] = {"typ": typ, "form": form, "rubrik": rubrik, "text_md": los_text, "kallor": lk}
    r["figurer"] = figurer(u["text_md"], "uppgift", fk) + (figurer(los_text, "losning", lk) if los_text else [])
    r["verifiering"] = {"skript": f"verifiering/{uid}.py", "metod_md": avs["Verifiering"], "utdata": None, "kord": None}
    r["klassificering"].update({"uppgiftstyper": fm["uppgiftstyp"], "kursplanmoment": fm["kursplanmoment"], "knep": fm["knep"]})
    if r["kategori"] == "stromberg":
        r["klassificering"]["kapitel_kursverktyget"] = K.kursverktyg_kapitel(r["tillfalle"], r["nummer"])
        r["kort"] = kort_ur_kursverktyget(r["tillfalle"], r["nummer"])
    r["forfattare"] = forfattare(fm)
    r["bok"] = {"adams_md": fm["adams"], "koppling": fm["adams_koppling"]}
    r["analys_md"] = avs["Analys"].replace('\\"', '"')
    if '\\"' in avs["Analys"]:
        r["anmarkningar"].append({"typ": "import", "avvikelse": None, "synlig": False,
                                  "text_md": "Analystexten hade artefakten \\\" (backslash före citattecken) från förra projektets skript; ersatt med \" vid import."})
    konv = K.K / fk[0]["dokument"]  # används inte; konverterad fil hämtas nedan
    konv_md = next(d["konverterad"] for d in DOKUMENT if d["id"] == fk[0]["dokument"])
    snabb = snabbsvar_ur(K.K / konv_md, r["nummer"])
    r["forra_analysen"] = {"svar_officiellt": fm["svar_officiellt"], "svar_omraknat": fm["svar_omraknat"],
                           "svarsform": fm["svarsform"], "verifiering": fm["verifiering"], "snabbsvar": snabb}
    filer = [f"uppgifter/{uid}.md"] + list(dict.fromkeys(
        next(d["konverterad"] for d in DOKUMENT if d["id"] == k["dokument"]) for k in fk + lk))
    r["proveniens"] = {"kallfiler": [{"fil": f, "sha256": K.sha256(K.K / f)} for f in filer], "importerad": IDAG}
    return r


def kort_ur_kursverktyget(tf, nr):
    kurs = json.loads(K.KURS_JSON.read_text(encoding="utf-8"))
    t = [x for x in kurs["tentor"] if x["id"] == K.KURS_JSON_TENTA[tf]][0]
    return [u for u in t["uppgifter"] if u["nr"] == nr][0]["kort"]


def m0072m():
    uid = "M0072M_2026-05-29_u6"
    fil = TO / "2026-05-29 M0055M.md"
    text = K.las(fil)
    start = text.index("Om din kurskod är M0072M")
    slut = text.index("egenskaper?*", start) + len("egenskaper?*")
    r = tom_post(uid)
    r.update({"tillfalle": "M0068M_2026-05-29", "kurs": "M0072M", "nummer": 6, "alternativ_till": "M0068M_2026-05-29_u6", "poang": None,
              "titel": "Didaktisk uppgift för lärarutbildningen (M0072M)",
              "kort": "Alternativ uppgift 6 för M0072M: svårigheter med argument om tredimensionella figurer"})
    r["uppgift"] = {"text_md": text[start:slut], "ingress_md": None, "deluppgifter": [], "avslutning_md": None,
                    "kallor": [{"dokument": "2026-05-29_M0055M", "sidor": "2"}]}
    r["losning"] = {"typ": "saknas", "form": None, "rubrik": "Ingen officiell lösning", "text_md": None, "kallor": []}
    r["svar"] = [{"del": None, "officiellt_md": None, "korrekt_md": "Essäfråga utan facit. Ingen officiell lösning finns.",
                  "maskinlasbart": None, "status": "ej-verifierbar", "avvikelser": [], "svarsform": ["essa"], "plats_i_losning": None}]
    r["verifiering"] = {"skript": None, "metod_md": "Essäfråga om didaktik. Kan inte verifieras.", "utdata": None, "kord": None}
    r["klassificering"].update({"uppgiftstyper": ["annat"], "kursplanmoment": []})
    r["forfattare"] = {"uppgift": {"person": "okand", "sakerhet": "hog", "not": "finns bara i LTU-arkivets digitala kopia; författaren framgår inte"}, "losning": None}
    r["svarighet"] = {"niva": None, "percentil_mot_stromberg": None, "jamfort_med": [], "kriterier": {},
                      "motivering_md": "Essäfråga om didaktik; den går inte att jämföra med Thomas matteuppgifter (beslut 2026-12-18).",
                      "sakerhet": "hog", "bedomd": "2026-12-18", "ej_bedomd_skal": "essäfråga, inte en matteuppgift"}
    r["anmarkningar"] = [{"typ": "alternativ-uppgift", "avvikelse": None, "synlig": True,
                          "text_md": "Alternativ uppgift 6 för kurskod M0072M (lärarutbildning) i LTU-arkivets digitala version av tentan 2026-05-29. M0072M-studenter löste den här i stället för uppgift 6."}]
    r["osakert"] = [{"falt": "poang", "text": "Tentasystemet anger \"Totalpoäng: 10\" för alla sex uppgifter, medan uppgifts-pdf:en anger 5 p per uppgift. M0072M-uppgiften har bara systemets \"10\". Ingen poäng är vald (beslut 2026-12-18)."}]
    r["proveniens"] = {"kallfiler": [{"fil": fil.relative_to(K.K).as_posix(), "sha256": K.sha256(fil)}], "importerad": IDAG}
    return r


def ai_post(b, n, mot_text, prog_text):
    uid = f"AI_{b}_u{n}"
    text, rubrik = K.ai_avsnitt(G / f"tenta_{b}.md", rf"^### Uppgift {n}(?: \(\d+p\))?$")
    los, _ = K.ai_avsnitt(G / f"losning_{b}.md", rf"^## Uppgift {n}$")
    rad = K.tabellrad(G / "motivering.md", f"## Tenta {b}", str(n))
    assert len(rad) == 5, rad
    r = tom_post(uid)
    r["nummer"] = n
    u, anm = uppgiftsdel(uid, text)
    assert not anm
    m = re.search(r"\((\d+)p\)$", rubrik)
    r["poang"] = int(m[1]) if m else sum(d["poang"] for d in u["deluppgifter"])
    u["kallor"] = [{"dokument": f"tenta_{b}", "sidor": None, "not": rubrik}]
    r["uppgift"] = u
    r["losning"] = {"typ": "ai-genererad", "form": None, "rubrik": "AI-lösningsförslag (inte officiellt)", "text_md": los,
                    "kallor": [{"dokument": f"losning_{b}", "sidor": None, "not": f"## Uppgift {n}"}]}
    r["figurer"] = figurer(text, "uppgift", u["kallor"]) + figurer(los, "losning", r["losning"]["kallor"])
    r["verifiering"]["skript"] = f"verifiering/ai/kontroll_{b}.py"
    knep = re.findall(r"`([a-zA-Z0-9-]+)`", rad[3])
    r["klassificering"]["knep"] = [k for k in dict.fromkeys(knep) if k in KNEP]
    okanda = [k for k in knep if k not in KNEP]
    if okanda:
        r["osakert"].append({"falt": "klassificering.knep", "text": f"Motiveringen nämner knep som inte finns i knepkatalogen: {okanda}"})
    r["forfattare"] = {"uppgift": {"person": "ai", "sakerhet": "hog", "not": "genererad 2026-12-18 i Strömbergs stil"},
                       "losning": {"person": "ai", "sakerhet": "hog", "not": None}}
    foljer = list(dict.fromkeys(f"{STROMBERG_TF[t]}_u{x}" for t, x in re.findall(r"\b(maj|aug|okt) u(\d)", rad[2])))
    kod = re.compile(rf"(?<![A-Za-z0-9]){b}{n}[a-h]?(?![0-9])")
    egna = []
    for stycke in mot_text.split("## Ändringslogg", 1)[0].split("\n"):
        if kod.search(stycke) and not stycke.startswith("|"):
            egna.append(stycke)
    andr = []
    logg = mot_text.split("## Ändringslogg", 1)[1]
    for stycke in logg.split("\n"):
        if kod.search(stycke):
            andr.append({"kalla": "genererade-tentor/motivering.md, Ändringslogg", "text_md": stycke})
    prog_ai = prog_text.split("### Efter fas 7: tre genererade övningstentor", 1)[1]
    for stycke in prog_ai.split("\n"):
        if kod.search(stycke):
            andr.append({"kalla": "PROGRESS.md (förra projektet), Efter fas 7", "text_md": stycke})
    r["ai"] = {"genererad": "2026-12-18", "modell": None, "belagg": foljer, "avvikande": "**avvikande**" in rad[1] + rad[2],
               "mall_och_belagg_md": rad[2], "knep_md": rad[3], "motivering_md": "\n\n".join(egna) or None,
               "andringar": andr, "kontrollskript": f"verifiering/ai/kontroll_{b}.py", "inte_riktig_tenta": True}
    r["relationer"]["liknar"] = [{"id": f, "typ": "ai-belagg", "not_md": f"Nämns i motiveringens kolumn 'Mall och belägg': {rad[2]}"} for f in foljer]
    r["anmarkningar"] = [{"typ": "ovrigt", "avvikelse": None, "synlig": True,
                          "text_md": "AI-genererad övningsuppgift i Thomas Strömbergs stil. **Inte en riktig tentauppgift.**"}]
    r["forra_analysen"] = {"svar_officiellt": None, "svar_omraknat": None, "svarsform": None, "verifiering": None,
                           "snabbsvar": snabbsvar_ur(G / f"losning_{b}.md", n), "motiveringens_svar_md": rad[4]}
    filer = [f"genererade-tentor/tenta_{b}.md", f"genererade-tentor/losning_{b}.md", "genererade-tentor/motivering.md"] + (["PROGRESS.md"] if any(a["kalla"].startswith("PROGRESS") for a in andr) else [])
    r["proveniens"] = {"kallfiler": [{"fil": f, "sha256": K.sha256(K.K / f)} for f in filer], "importerad": IDAG}
    return r


# ---------------------------------------------------------------- manuellt och att_gora
TILLATNA_MANUELLA = {"_kommentar", "titel", "kort", "svar", "klassificering", "figurer", "svarighet", "bok",
                     "verifiering", "anmarkningar", "osakert", "relationer", "uppgift"}


def lagg_pa_manuellt(r):
    p = DB / "manuellt" / f"{r['id']}.json"
    if not p.is_file():
        return
    m = ladda(p)
    okand = set(m) - TILLATNA_MANUELLA
    assert not okand, f"{p.name}: otillåtna fält {okand}"
    for k, v in m.items():
        if k == "_kommentar":
            continue
        if k in ("klassificering", "bok", "verifiering"):
            r[k].update(v)
        elif k == "figurer":  # lista med {id, …} som slås ihop med importerade figurer på id
            idx = {f["id"]: f for f in r["figurer"]}
            for f in v:
                if f["id"] not in idx and f.get("ankare", "") is None:
                    # figur som finns i pdf:en men saknas i konverteringen (beslut F1 2026-12-19): läggs till hel
                    r["figurer"].append(f)
                    continue
                assert f["id"] in idx, f"{p.name}: figur {f['id']} finns inte"
                idx[f["id"]].update(f)
        elif k == "uppgift":  # bara delpoäng och var avslutningen börjar får sättas manuellt, aldrig text
            assert set(v) <= {"deluppgifter", "avslutning_fran"}, f"{p.name}: otillåtet i uppgift: {set(v)}"
            for d in v.get("deluppgifter", []):
                assert set(d) <= {"del", "poang"}, f"{p.name}: deluppgifter får bara ändra poang"
                [x for x in r["uppgift"]["deluppgifter"] if x["del"] == d["del"]][0]["poang"] = d["poang"]
        elif k in ("anmarkningar", "osakert"):
            r[k] += v
        elif k == "relationer":
            r[k]["liknar"] += v.get("liknar", [])
        else:
            r[k] = v


def att_gora(r):
    ut = []
    for f in ("titel", "kort"):
        if r[f] is None:
            ut.append(f)
    if not r["svar"]:
        ut.append("svar")
    k = r["klassificering"]
    if not k["uppgiftstyper"]:
        ut.append("uppgiftstyper")
    if not k["kursplanmoment"] and not r["id"].startswith("M0072M_"):
        ut.append("kursplanmoment")
    if not k["kapitel"] and not r["id"].startswith("M0072M_"):
        ut.append("kapitel")
    if r["verifiering"]["metod_md"] is None:
        ut.append("verifiering.metod_md")
    for f in r["figurer"]:
        if f["rekonstruktion"] is None:
            ut.append(f"figur {f['id']}: rekonstruktion")
    if r["svarighet"] is None:
        ut.append("svarighet")
    return ut


# ---------------------------------------------------------------- tillfällen
def forsattsblad(fil):
    text = K.las(fil)
    if "## Försättsblad" not in text:
        return None
    sek = text.split("## Försättsblad", 1)[1].split("\n## ", 1)[0]
    return {c[0]: c[1] for c in tabellrader(sek) if len(c) == 2 and c[0] != "Fält"}


def betyg(s):
    return [{"betyg": m[3], "fran": int(m[1]), "till": int(m[2])} for m in re.finditer(r"(\d+)–(\d+) → (\d)", s)]


def sidspann(kallor):
    tal = [int(x) for k in kallor if k["sidor"] for x in re.findall(r"\d+", k["sidor"]) if not k["sidor"].startswith("ark")]
    return (f"{min(tal)}–{max(tal)}" if min(tal) != max(tal) else str(min(tal))) if tal else None


def dok_lista(poster_, nyckel):
    per = defaultdict(list)
    for r in poster_:
        for k in (r["uppgift"]["kallor"] if nyckel == "uppgift" else r["losning"]["kallor"]):
            per[k["dokument"]].append(k)
    return [{"dokument": d, "sidor": sidspann(ks)} for d, ks in per.items()]


def tillfallen(alla):
    per = defaultdict(list)
    for r in alla.values():
        per[r["tillfalle"]].append(r)
    ut = {}
    for tid, rs in per.items():
        huvud = sorted([r for r in rs if not r["alternativ_till"]], key=lambda r: r["nummer"])
        alt = [r["id"] for r in rs if r["alternativ_till"]]
        kat = huvud[0]["kategori"]
        t = {"schemaversion": 1, "id": tid, "kategori": kat, "typ": "tenta", "namn": None, "kurs": "M0068M",
             "datum": None, "datum_not": None, "kurskoder_forsattsblad": [], "jourhavande_ordagrant": None,
             "antal_uppgifter": len(huvud), "totalpoang": None, "betygsgranser": None, "skrivtid_h": None,
             "hjalpmedel": None, "uppgifter": [r["id"] for r in huvud], "alternativa_uppgifter": alt,
             "fragedokument": dok_lista(huvud, "uppgift"), "losningsdokument": dok_lista(huvud, "losning"),
             "losning_typ": huvud[0]["losning"]["typ"], "forfattare": None, "ai": None, "beskrivning_md": None,
             "anmarkningar": [], "osakert": []}
        assert len({r["losning"]["typ"] for r in huvud}) == 1, tid
        if kat in ("stromberg", "m0055m"):
            d = re.search(r"(\d{4})-(\d{2})-(\d{2})", tid)
            t["datum"] = d[0]
            t["namn"] = f"Tenta {int(d[3])} {MANAD[int(d[2])]} {d[1]}"
            t["kurs"] = "M0068M" if kat == "stromberg" else "M0055M"
            t["totalpoang"] = sum(r["poang"] for r in huvud)
            fu, fl = huvud[0]["forfattare"]["uppgift"], huvud[0]["forfattare"]["losning"]
            t["forfattare"] = {"uppgifter": fu, "losningar": fl}
        if kat == "stromberg":
            fb = None
            for dk in t["fragedokument"]:
                konv = next(x["konverterad"] for x in DOKUMENT if x["id"] == dk["dokument"])
                fb = fb or forsattsblad(K.K / konv)
            if fb:
                t["kurskoder_forsattsblad"] = [x for x in re.split(r"[, ]+", fb["Kurskod"]) if x]
                jour = fb["Jourhavande lärare"]
                t["jourhavande_ordagrant"] = re.sub(r"\s*[\d-]{7,}$", "", jour)
                if t["jourhavande_ordagrant"] != jour:
                    t["anmarkningar"].append({"typ": "ovrigt", "avvikelse": None, "synlig": False,
                                              "text_md": "Försättsbladets telefonnummer till jourhavande lärare är utelämnat i databasen (står i källfilen)."})
                t["betygsgranser"] = betyg(fb["Betygsgränser"])
                t["skrivtid_h"] = int(fb["Antal timmar"])
                t["hjalpmedel"] = fb["Tillåtna hjälpmedel"]
                assert fb["Datum"] == t["datum"], tid
            else:
                t["anmarkningar"].append({"typ": "ovrigt", "avvikelse": None, "synlig": False,
                                          "text_md": "Försättsblad saknas i materialet, så kurskoder, betygsgränser, skrivtid och hjälpmedel är okända för just den här tentan."})
            t["beskrivning_md"] = "Thomas Strömbergs M0068M-tenta. Uppgifterna finns både i klassrummets fil och i LTU-arkivets kopia (identiska)."
            if alt:
                t["anmarkningar"].append({"typ": "alternativ-uppgift", "avvikelse": None, "synlig": True,
                                          "text_md": "LTU-arkivets digitala version har en alternativ uppgift 6 för M0072M (lärarutbildning)."})
                t["anmarkningar"].append({"typ": "ovrigt", "avvikelse": None, "synlig": False,
                                          "text_md": "Det digitala tentasystemet anger \"Totalpoäng: 10\" för varje uppgift, medan uppgifts-pdf:en anger 5 p."})
        if kat == "m0055m":
            t["beskrivning_md"] = "Digital tenta i den avvecklade kursen M0055M (inte Strömberg). Sju uppgifter, 30 p."
            if tid == "M0055M_2025-08-28":
                t["datum_not"] = "Klassrummets lista anger 2025-08-20, men filnamnet och lösningens sidhuvud säger 2025-08-28."
                t["anmarkningar"].append({"typ": "datum", "avvikelse": None, "synlig": False, "text_md": t["datum_not"]})
        if kat == "problemseminarium":
            ps = tid.split("_")[-1]
            t.update({"typ": "seminarium", "namn": f"Problemseminarium {ps[2:]}", "datum_not": "V26 (John Fabricius)",
                      "forfattare": {"uppgifter": {"person": "fabricius", "sakerhet": "hog", "not": "sammanställare"},
                                     "losningar": {"person": "fabricius", "sakerhet": "hog", "not": None}},
                      "beskrivning_md": f"{PS_AMNE[ps]}. Uppgifter av tentamenskaraktär med lösningsförslag av John Fabricius. Ingen poäng."})
        if kat == "ai-genererad":
            b = tid[-1]
            tenta = K.las(G / f"tenta_{b}.md")
            fb = {c[0]: c[1] for c in tabellrader(tenta.split("## Försättsblad", 1)[1].split("***", 1)[0]) if len(c) == 2 and c[0] != "Fält"}
            titel = re.search(r'^title: "(.+)"$', tenta, re.M)[1]
            roll = re.search(rf"^## Tenta {b}: (.+)$", K.las(G / "motivering.md"), re.M)[1]
            foljer = {"okt": "M0068M_2026-10-20", "maj": "M0068M_2026-05-29", "aug": "M0068M_2026-08-27"}[re.search(r"(okt|maj|aug)", roll)[1]]
            t.update({"typ": "ai-tenta", "namn": titel, "datum": "2026-12-18", "datum_not": "genererad",
                      "kurskoder_forsattsblad": [fb["Kurskod"]], "betygsgranser": betyg(fb["Betygsgränser"]),
                      "skrivtid_h": int(fb["Antal timmar"]), "hjalpmedel": fb["Tillåtna hjälpmedel"],
                      "totalpoang": sum(r["poang"] for r in huvud),
                      "forfattare": {"uppgifter": {"person": "ai", "sakerhet": "hog", "not": None}, "losningar": {"person": "ai", "sakerhet": "hog", "not": None}},
                      "ai": {"foljer_tillfalle": foljer, "roll": roll,
                             "dokument": [{"dokument": f"tenta_{b}", "sidor": None}, {"dokument": f"losning_{b}", "sidor": None},
                                          {"dokument": "motivering", "sidor": None}, {"dokument": f"kontroll_{b}", "sidor": None}]},
                      "beskrivning_md": f"AI-genererad övningstenta i Thomas Strömbergs stil ({roll}). **Inte en riktig tenta.**"})
        ut[tid] = t
    return ut


# ---------------------------------------------------------------- dokumentation
DOKUMENTATION = [
    ("ai-motivering", "genererade-tentor/motivering.md", "Motivering till AI-tentorna", "Principer, mall och belägg per uppgift, täckning, osäkerheter och ändringslogg för övningstentorna A, B och C.", ["ai-genererad"]),
    ("examinatorprofil", "analys/profil.md", "Examinatorprofil (Strömberg)", "Hur Thomas Strömberg konstruerar sina tentor, med förutsägelse efter blindtesten.", ["stromberg"]),
    ("frekvens", "analys/frekvens.md", "Frekvens av uppgiftstyper", "Uppgiftstyp × tenta, för M0068M och övriga kurser.", ["stromberg", "m0055m"]),
    ("knepkatalog", "analys/knepkatalog.md", "Knepkatalog", "Alla 39 knep med beskrivning och var de förekommer.", ["stromberg", "m0055m", "problemseminarium"]),
    ("forfattare", "analys/forfattare.md", "Författarbedömning", "Vem som skrivit uppgifter och lösningar, med belägg.", ["stromberg", "m0055m", "problemseminarium"]),
    ("bokkopplingar", "analys/bokkopplingar.md", "Kopplingar till Adams", "Jämförelse av varje uppgift med kursboken.", ["stromberg", "m0055m", "problemseminarium"]),
    ("inbordes-likheter", "analys/inbordes-likheter.md", "Likheter mellan uppgifter", "Kopior, samma objekt och samma mall mellan tentor och seminarier.", ["stromberg", "m0055m", "problemseminarium"]),
    ("avvikelser", "analys/avvikelser.md", "Fel i originalen", "Alla fel i uppgifter och officiella lösningar (AV-1 – AV-23).", ["stromberg", "m0055m", "problemseminarium"]),
    ("konverteringsfel", "analys/konverteringsfel.md", "Konverteringsfel", "Fel som hittades och rättades när pdf:erna konverterades till text (KF-1 – KF-37).", ["stromberg", "m0055m", "problemseminarium"]),
    ("blindtest", "analys/blindtest.md", "Blindtest – sammanställning", "Hur väl profilen förutsade varje Strömberg-tenta när den hölls utanför.", ["stromberg"]),
    ("blindtest-2", "analys/blindtest_2.md", "Blindtest 2 (aug utelämnad)", "Detaljer för blindtest 2.", ["stromberg"]),
    ("blindtest-3", "analys/blindtest_3.md", "Blindtest 3 (okt utelämnad)", "Detaljer för blindtest 3.", ["stromberg"]),
    ("profil-utan-maj", "analys/profil_utan_M0068M_2026-05-29.md", "Profil utan maj 2026", "Profilen byggd utan maj-tentan (blindtest 1).", ["stromberg"]),
    ("profil-utan-aug", "analys/profil_utan_M0068M_2026-08-27.md", "Profil utan aug 2026", "Profilen byggd utan aug-tentan (blindtest 2).", ["stromberg"]),
    ("profil-utan-okt", "analys/profil_utan_M0068M_2026-10-20.md", "Profil utan okt 2026", "Profilen byggd utan okt-tentan (blindtest 3).", ["stromberg"]),
]
# Texter skrivna i det här projektet (inte ur förra analysen). Källan ligger i databas/manuellt/dokumentation/.
DOKUMENTATION_MANUELL = [
    ("sa-vill-thomas", "Så vill Thomas ha det", "Hur Thomas Strömberg ställer upp sina lösningar, per uppgiftstyp, ur lösningsförslagen till maj och aug 2026. Granskad av Jonatan 2026-12-19.", ["stromberg"]),
]


def dokumentation():
    ut = DB / "dokumentation"
    if ut.exists():
        shutil.rmtree(ut)
    ut.mkdir(parents=True)
    poster = []
    for id_, kalla, titel, besk, galler in DOKUMENTATION:
        src = K.K / kalla
        shutil.copyfile(src, ut / f"{id_}.md")
        assert K.sha256(src) == K.sha256(ut / f"{id_}.md")
        poster.append({"id": id_, "titel": titel, "beskrivning": besk, "fil": f"databas/dokumentation/{id_}.md",
                       "kalla": kalla, "kalla_sha256": K.sha256(src), "galler": galler})
    for id_, titel, besk, galler in DOKUMENTATION_MANUELL:
        src = DB / "manuellt" / "dokumentation" / f"{id_}.md"
        shutil.copyfile(src, ut / f"{id_}.md")
        assert K.sha256(src) == K.sha256(ut / f"{id_}.md")
        poster.append({"id": id_, "titel": titel, "beskrivning": besk, "fil": f"databas/dokumentation/{id_}.md",
                       "kalla": f"databas/manuellt/dokumentation/{id_}.md", "kalla_sha256": K.sha256(src), "galler": galler})
    skriv(DB / "dokumentation.json", {"schemaversion": 1, "beskrivning": "Längre texter: ur förra analysen (kallmaterial/analys) och skrivna i projektet (databas/manuellt/dokumentation), kopierade oförändrade.", "poster": poster})
    return len(poster)


# ---------------------------------------------------------------- huvudprogram
def main():
    alla = {}
    for p in sorted((K.K / "uppgifter").glob("*.md")):
        alla[p.stem] = fran_uppgiftsfil(p.stem)
    mot, prog = K.las(G / "motivering.md"), K.las(K.K / "PROGRESS.md")
    for b in "ABC":
        for n in range(1, 7):
            r = ai_post(b, n, mot, prog)
            alla[r["id"]] = r
    r = m0072m()
    alla[r["id"]] = r
    assert len(alla) == 173, len(alla)

    # AV-kopplingar
    uppg_av = defaultdict(set)
    for uid in alla:
        if uid.startswith(("M0068M_", "M0055M_")):
            _, _, avs = K.uppgiftsfil(uid)
            for n in re.findall(r"\bAV-(\d+)\b", "\n".join(avs.values())):
                uppg_av[int(n)].add(uid)
    for n, ids in AV_EXTRA.items():
        uppg_av[n] |= set(ids)
    av = avvikelser(uppg_av)
    av_idx = {a["id"]: a for a in av}
    for a in av:
        for uid in a["uppgifter"]:
            r = alla[uid]
            if a["id"] == "AV-4":
                continue  # numreringsfelet har redan en egen anmärkning (uppgiftsdel)
            typ = "fel-i-originalet" if a["paverkar_svaret"] else ("stavfel" if "stavfel" in a["status_md"] else "ovrigt")
            r["anmarkningar"].append({"typ": typ, "avvikelse": a["id"], "synlig": a["paverkar_svaret"],
                                      "text_md": f"Fel i originalet ({a['id']}): där står {a['star_i_originalet_md']}; bör vara {a['bor_vara_md']}."})
    kf = konverteringsfel(set(alla))
    lik = likheter(set(alla))

    # Kopior
    for kopia, (orig, grad) in KOPIOR.items():
        o, k = alla[orig], alla[kopia]
        ps, nk = kopia.split("_")[2], k["nummer"]
        dat, no = orig.split("_")[1], o["nummer"]
        k["kopia"] = {"av": orig, "kopierad_till": [], "grad": grad,
                      "not_md": f"Samma uppgift som M0055M-tentan {dat}, uppgift {no}, tagen {GRAD_TEXT[grad]} till problemseminarium {ps[2:]}."}
        k["anmarkningar"].append({"typ": "kopia", "avvikelse": None, "synlig": True,
                                  "text_md": f"Den här uppgiften är en kopia av M0055M-tentan {dat}, uppgift {no} ({GRAD_TEXT[grad]})."})
        if o["kopia"] is None:
            o["kopia"] = {"av": None, "kopierad_till": [], "grad": grad,
                          "not_md": f"Uppgiften har kopierats till problemseminarium {ps[2:]}, uppgift {nk}."}
            o["anmarkningar"].append({"typ": "kopia", "avvikelse": None, "synlig": True,
                                      "text_md": f"Den här uppgiften finns också i problemseminarium {ps[2:]}, uppgift {nk}."})
        o["kopia"]["kopierad_till"].append(kopia)

    # Likheter → relationer.liknar (kopior hanteras ovan)
    for l in lik:
        if l["typ"] == "kopia":
            continue
        for uid in l["uppgifter"]:
            for annan in l["uppgifter"]:
                if annan != uid and not any(x["id"] == annan for x in alla[uid]["relationer"]["liknar"]):
                    alla[uid]["relationer"]["liknar"].append({"id": annan, "typ": l["typ"], "not_md": f"{l['gemensamt_md']} (Källa: {l['kalla']}.)"})

    # Manuellt + att_gora
    for r in alla.values():
        lagg_pa_manuellt(r)
        r["att_gora"] = att_gora(r)
    for p in (DB / "manuellt").glob("*.json"):
        assert p.stem in alla, f"manuell fil för okänd uppgift: {p.name}"

    tf = tillfallen(alla)
    assert len(tf) == 24, len(tf)

    # Skriv (uppgifter/ och tillfallen/ är helt genererade)
    for mapp in ("uppgifter", "tillfallen"):
        if (DB / mapp).exists():
            shutil.rmtree(DB / mapp)
    for uid, r in alla.items():
        skriv(DB / "uppgifter" / f"{uid}.json", r)
    for tid, t in tf.items():
        skriv(DB / "tillfallen" / f"{tid}.json", t)
    beskr = {"avvikelser": "Fel i originalen, ordagrant ur analys/avvikelser.md, med kopplade uppgifter.",
             "konverteringsfel": "Konverteringsfel (rättade i fas 1 av förra projektet), ordagrant ur analys/konverteringsfel.md.",
             "likheter": "Kopior, samma objekt och samma mall, ur analys/inbordes-likheter.md."}
    for namn, poster_ in (("avvikelser", av), ("konverteringsfel", kf), ("likheter", lik)):
        skriv(DB / "relationer" / f"{namn}.json", {"schemaversion": 1, "beskrivning": beskr[namn], "poster": poster_})
    nd = dokumentation()

    kat = defaultdict(int)
    for r in alla.values():
        kat[r["kategori"]] += 1
    print(f"{len(alla)} uppgifter {dict(kat)}, {len(tf)} tillfällen, {len(av)} avvikelser, {len(kf)} konverteringsfel, "
          f"{len(lik)} likheter, {nd} dokumentationstexter, {len(list((DB / 'manuellt').glob('*.json')))} manuella filer")


if __name__ == "__main__":
    sys.exit(main())
