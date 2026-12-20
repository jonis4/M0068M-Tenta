"""Validerar hela databas/: JSON Schema + kontroller som ett schema inte kan uttrycka.

Kör:  py verktyg/validera.py            (full kontroll: saknade referenser och att_gora är FEL)
      py verktyg/validera.py --delvis   (under uppbyggnad: saknade referenser och att_gora är VARNINGAR)

Avslutas med felkod 1 om något FEL hittas.
"""

import json
import os
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

import importera
import kalla as K

ROT = K.ROT
DB = Path(os.environ.get("DATABAS", ROT / "databas"))  # DATABAS kan peka på en testkopia
DELVIS = "--delvis" in sys.argv
fel, varningar = [], []


def FEL(msg):
    fel.append(msg)


def SAKNAS(msg):
    (varningar if DELVIS else fel).append(msg)


def ladda(p):
    return json.loads(p.read_text(encoding="utf-8"))


# ---------------------------------------------------------------- scheman
SCHEMAFILER = {p.name: ladda(p) for p in (DB / "schema").glob("*.schema.json")}
REG = Registry().with_resources([(s["$id"], Resource.from_contents(s)) for s in SCHEMAFILER.values()])


def validator(schema):
    return Draft202012Validator(schema, registry=REG)


def schemakontroll(obj, schema, namn):
    for e in sorted(validator(schema).iter_errors(obj), key=lambda e: list(e.path)):
        FEL(f"{namn}: schema: {'/'.join(map(str, e.path)) or '(rot)'}: {e.message[:200]}")


def def_schema(defnamn):
    return {"$ref": f"ovriga.schema.json#/$defs/{defnamn}"}


# ---------------------------------------------------------------- styrtecken
STYR = re.compile(r"[\t\f\a\b\v\x00-\x08\x0e-\x1f]")


def inga_styrtecken(obj, namn, vag=""):
    if isinstance(obj, str):
        if STYR.search(obj):
            FEL(f"{namn}: styrtecken i {vag or '(rot)'}: {obj[max(0, STYR.search(obj).start() - 20):][:50]!r}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            inga_styrtecken(v, namn, f"{vag}.{k}" if vag else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            inga_styrtecken(v, namn, f"{vag}[{i}]")


# ---------------------------------------------------------------- taxonomi och register
def poster(fil, defnamn):
    obj = ladda(fil)
    schemakontroll(obj, def_schema("fil"), fil.name)
    for i, p in enumerate(obj["poster"]):
        schemakontroll(p, def_schema(defnamn), f"{fil.name}[{i}]")
    inga_styrtecken(obj, fil.name)
    ids = [p.get("id", p.get("nr")) for p in obj["poster"]]
    if len(ids) != len(set(ids)):
        FEL(f"{fil.name}: dubblerade id")
    return obj, set(ids)


_, KATEGORIER = poster(DB / "kategorier.json", "kategori")
_, PERSONER = poster(DB / "personer.json", "person")
DOKUMENT_OBJ, DOKUMENT = poster(DB / "dokument.json", "dokument")
_, TYPER = poster(DB / "taxonomi" / "uppgiftstyper.json", "uppgiftstyp")
_, MOMENT = poster(DB / "taxonomi" / "kursplanmoment.json", "kursplanmoment")
_, KNEP = poster(DB / "taxonomi" / "knep.json", "knep")
SVF_OBJ, SVARSFORMER = poster(DB / "taxonomi" / "svarsformer.json", "svarsform")
_, KAPITEL = poster(DB / "taxonomi" / "kapitel.json", "kapitel")
AVVIKELSER, LIKHETER, KONVFEL = set(), [], []
if (DB / "relationer" / "avvikelser.json").is_file():
    AV_OBJ, AVVIKELSER = poster(DB / "relationer" / "avvikelser.json", "avvikelse")
if (DB / "relationer" / "likheter.json").is_file():
    LIKHETER = poster(DB / "relationer" / "likheter.json", "likhet")[0]["poster"]
if (DB / "relationer" / "konverteringsfel.json").is_file():
    KONVFEL = poster(DB / "relationer" / "konverteringsfel.json", "konverteringsfel")[0]["poster"]
if (DB / "dokumentation.json").is_file():
    for d in poster(DB / "dokumentation.json", "dokumentation")[0]["poster"]:
        kalla = ROT / d["kalla"] if d["kalla"].startswith("databas/manuellt/") else K.K / d["kalla"]
        if not (ROT / d["fil"]).is_file() or not kalla.is_file() or K.sha256(ROT / d["fil"]) != d["kalla_sha256"] or K.sha256(kalla) != d["kalla_sha256"]:
            FEL(f"dokumentation {d['id']}: kopian eller källan stämmer inte (sha256)")

for d in DOKUMENT_OBJ["poster"]:
    for falt, sha in (("fil", "sha256"), ("konverterad", "konverterad_sha256")):
        if d[falt]:
            p = K.K / d[falt]
            if not p.is_file():
                FEL(f"dokument {d['id']}: filen {d[falt]} saknas")
            elif K.sha256(p) != d[sha]:
                FEL(f"dokument {d['id']}: sha256 stämmer inte för {d[falt]}")

# ---------------------------------------------------------------- uppgifter
UPPG_SCHEMA = SCHEMAFILER["uppgift.schema.json"]
uppgifter = {p.stem: ladda(p) for p in sorted((DB / "uppgifter").glob("*.json"))}
tillfallen = {p.stem: ladda(p) for p in sorted((DB / "tillfallen").glob("*.json"))}
PREFIX = {"stromberg": ("M0068M_20", "M0072M_20"), "m0055m": ("M0055M_",), "problemseminarium": ("M0068M_seminarie_",), "ai-genererad": ("AI_",)}


def finns_ordagrant(fragment, text):
    """officiellt_md ska stå ordagrant i lösningen. Flera utdrag skiljs med en tomrad; varje utdrag
    ska finnas, antingen som hela strängen eller som innehållet mellan $…$."""
    if "\n\n" in fragment:
        return all(finns_ordagrant(f, text) for f in fragment.split("\n\n"))
    n = K.normalisera(text)
    f = K.normalisera(fragment)
    if f in n:
        return True
    m = re.fullmatch(r"\$+(.*?)\$+", f)
    return bool(m and m[1].strip() in n)


def ref_uppgift(uid, namn, falt):
    if uid not in uppgifter:
        SAKNAS(f"{namn}: {falt} pekar på {uid}, som inte finns (ännu)")


def kalltexter(r):
    """Returnerar källtexterna (uppgift, lösning, analys, verifiering) som posten ska vara ordagrann mot."""
    if r["kategori"] == "ai-genererad":
        b, n = re.fullmatch(r"AI_([A-Z])_u(\d+)", r["id"]).groups()
        G = K.K / "genererade-tentor"
        u, _ = K.ai_avsnitt(G / f"tenta_{b}.md", rf"^### Uppgift {n}(?: \(\d+p\))?$")
        l, _ = K.ai_avsnitt(G / f"losning_{b}.md", rf"^## Uppgift {n}$")
        return {"Uppgift": u, "Officiell lösning": l}
    if r["id"].startswith("M0072M_"):
        if r["uppgift"]["text_md"] not in K.las(K.K / "tentor optimerade" / "2026-05-29 M0055M.md"):
            FEL(f"uppgift {r['id']}: text_md står inte ordagrant i källan")
        return None
    _, _, avs = K.uppgiftsfil(r["id"])
    return avs


for uid, r in uppgifter.items():
    namn = f"uppgift {uid}"
    schemakontroll(r, UPPG_SCHEMA, namn)
    inga_styrtecken(r, namn)
    if fel and any(f.startswith(namn + ": schema") for f in fel):
        continue  # resten bygger på att strukturen stämmer
    if r["id"] != uid:
        FEL(f"{namn}: id i filen är {r['id']}")
    if not uid.startswith(PREFIX[r["kategori"]]):
        FEL(f"{namn}: id passar inte kategorin {r['kategori']}")
    if not uid.startswith(r["tillfalle"].replace("M0068M_2026-05-29", "M0068M_2026-05-29") + "_u") and not uid.startswith("M0072M_"):
        FEL(f"{namn}: id passar inte tillfället {r['tillfalle']}")
    if r["tillfalle"] not in tillfallen:
        SAKNAS(f"{namn}: tillfället {r['tillfalle']} finns inte (ännu)")

    # Ordagrant mot källan
    kt = kalltexter(r)
    if kt is not None:
        if r["uppgift"]["text_md"] != kt["Uppgift"]:
            FEL(f"{namn}: uppgift.text_md är inte ordagrann mot källan")
        kl = kt.get("Officiell lösning")
        if r["losning"]["typ"] == "saknas":
            if r["losning"]["text_md"] is not None:
                FEL(f"{namn}: lösning saknas men text_md är satt")
        elif r["losning"]["text_md"] != kl:
            FEL(f"{namn}: losning.text_md är inte ordagrann mot källan")
        if r["kategori"] != "ai-genererad":
            if r["analys_md"] != kt["Analys"].replace('\\"', '"'):
                FEL(f"{namn}: analys_md är inte ordagrann mot källan (bortsett från \\\"-artefakten)")
            if r["verifiering"]["metod_md"] != kt["Verifiering"]:
                FEL(f"{namn}: verifiering.metod_md är inte ordagrann mot källan")

    # Ordagrant mot de kontrollerade konverteringarna (inte bara mot förra projektets uppgiftsfil)
    if r["kategori"] != "ai-genererad" and not uid.startswith("M0072M_"):
        for falt, kallor in (("uppgift", r["uppgift"]["kallor"]), ("losning", r["losning"]["kallor"])):
            text = r["uppgift"]["text_md"] if falt == "uppgift" else r["losning"]["text_md"]
            if not text:
                continue
            konv = {d["id"]: d["konverterad"] for d in DOKUMENT_OBJ["poster"]}[kallor[0]["dokument"]]
            if K.normalisera(text) not in K.normalisera(K.las(K.K / konv)):
                FEL(f"{namn}: {falt}stexten finns inte ordagrant i den konverterade källan {konv}")

    # Deluppgifter
    u = r["uppgift"]
    if u["deluppgifter"]:
        if K.satt_ihop(u["ingress_md"], u["deluppgifter"], u["avslutning_md"]) != u["text_md"]:
            FEL(f"{namn}: ingress + deluppgifter + avslutning ≠ text_md")
        dp = [d["poang"] for d in u["deluppgifter"]]
        if r["poang"] is not None and all(p is not None for p in dp) and sum(dp) != r["poang"]:
            FEL(f"{namn}: delpoäng {dp} summerar inte till {r['poang']}")
        delar = [d["del"] for d in u["deluppgifter"]]
        if delar != [chr(97 + i) for i in range(len(delar))]:
            FEL(f"{namn}: deluppgifternas bokstäver är {delar}")
        if r["svar"] and sorted(s["del"] or "" for s in r["svar"]) != sorted(delar):
            FEL(f"{namn}: svar finns för {[s['del'] for s in r['svar']]} men deluppgifterna är {delar}")
    elif r["svar"]:
        if u["ingress_md"] is not None or u["avslutning_md"] is not None:
            FEL(f"{namn}: ingress/avslutning satt utan deluppgifter")
        if [s["del"] for s in r["svar"]] != [None]:
            FEL(f"{namn}: uppgift utan deluppgifter ska ha exakt ett svar med del = null")

    # Svar
    for s in r["svar"]:
        sn = f"{namn}: svar[{s['del']}]"
        if s["officiellt_md"] is not None:
            jfr = r["losning"]["text_md"] or ""
            if r["kategori"] == "ai-genererad":
                jfr += "\n" + K.las(K.K / "genererade-tentor" / f"losning_{uid[3]}.md")
            if not jfr or not finns_ordagrant(s["officiellt_md"], jfr):
                FEL(f"{sn}: officiellt_md står inte ordagrant i lösningen")
        if (s["status"] == "avviker") != bool(s["avvikelser"]):
            FEL(f"{sn}: status 'avviker' kräver AV-nummer (och tvärtom)")
        if s["status"] == "endast-omraknat" and s["officiellt_md"] is not None:
            FEL(f"{sn}: endast-omraknat men officiellt_md är satt")
        if s["status"] == "stammer" and s["officiellt_md"] is None:
            FEL(f"{sn}: 'stammer' kräver ett officiellt svar")
        for a in s["avvikelser"]:
            if a not in AVVIKELSER:
                SAKNAS(f"{sn}: {a} finns inte i relationer/avvikelser.json (ännu)")
        for f in s["svarsform"]:
            if f not in SVARSFORMER:
                FEL(f"{sn}: okänd svarsform {f}")

    # Figurer
    for plats, text in (("uppgift", u["text_md"]), ("losning", r["losning"]["text_md"] or "")):
        rader = K.figurrader(text)
        ankare = [f["ankare"] for f in r["figurer"] if f["plats"] == plats and f["ankare"] is not None]
        if sorted(rader) != sorted(ankare):
            FEL(f"{namn}: figurerna i {plats} ({len(rader)} figurrader) motsvarar inte figurer[] ({len(ankare)})")
    if len({f["id"] for f in r["figurer"]}) != len(r["figurer"]):
        FEL(f"{namn}: två figurer med samma id")
    for f in r["figurer"]:
        if f["ankare"] is None and (not f["kalla"]["sidor"] or f["status"] == "att_gora" or f["rekonstruktion"] is None):
            FEL(f"{namn}: figur {f['id']} saknas i konverteringen (ankare null) och måste ha källsida och färdig beskrivning")
        if f["kalla"]["dokument"] not in DOKUMENT:
            FEL(f"{namn}: figur {f['id']}: okänt dokument {f['kalla']['dokument']}")
        if f["status"] != "att_gora" and f["rekonstruktion"] is None:
            FEL(f"{namn}: figur {f['id']} har status {f['status']} men ingen rekonstruktion")

    # Taxonomi och register
    k = r["klassificering"]
    for t in k["uppgiftstyper"]:
        if t not in TYPER:
            FEL(f"{namn}: okänd uppgiftstyp {t}")
    for m in k["kursplanmoment"]:
        if m not in MOMENT:
            FEL(f"{namn}: okänt kursplanmoment {m}")
    for t in k["knep"]:
        if t not in KNEP:
            FEL(f"{namn}: okänt knep {t}")
    kap_ids = [c["id"] for c in k["kapitel"]]
    for t in kap_ids:
        if t not in KAPITEL:
            FEL(f"{namn}: okänt kapitel {t}")
    if len(kap_ids) != len(set(kap_ids)):
        FEL(f"{namn}: samma kapitel står flera gånger")
    huvud = [c for c in k["kapitel"] if c["roll"] == "huvud"]
    if k["kapitel"] and len(huvud) != 1:
        FEL(f"{namn}: ska ha exakt ett huvudkapitel, har {len(huvud)}")
    alla_delar = [d["del"] for d in u["deluppgifter"]]
    for c in k["kapitel"]:
        for d in c["delar"]:
            if d not in alla_delar:
                FEL(f"{namn}: kapitel {c['id']} gäller del {d}, som inte finns")
    if alla_delar and k["kapitel"]:
        tackta = set(alla_delar) if any(not c["delar"] for c in k["kapitel"]) else {d for c in k["kapitel"] for d in c["delar"]}
        if set(alla_delar) - tackta:
            FEL(f"{namn}: deluppgift(er) {sorted(set(alla_delar) - tackta)} saknar kapitel")
    if (r["kategori"] == "stromberg" and not uid.startswith("M0072M_")) != (k["kapitel_kursverktyget"] is not None):
        FEL(f"{namn}: kapitel_kursverktyget ska vara satt för Thomas uppgifter och null för övriga")
    for roll in ("uppgift", "losning"):
        fb = r["forfattare"][roll]
        if fb and fb["person"] not in PERSONER:
            FEL(f"{namn}: okänd person {fb['person']}")
    for kh in u["kallor"] + r["losning"]["kallor"]:
        if kh["dokument"] not in DOKUMENT:
            FEL(f"{namn}: okänt dokument {kh['dokument']}")
    if r["kategori"] not in KATEGORIER:
        FEL(f"{namn}: okänd kategori")

    # Relationer och kopior
    for l in r["relationer"]["liknar"]:
        ref_uppgift(l["id"], namn, "relationer.liknar")
    if r["kopia"]:
        if r["kopia"]["av"]:
            ref_uppgift(r["kopia"]["av"], namn, "kopia.av")
            o = uppgifter.get(r["kopia"]["av"])
            if o and not (o["kopia"] and uid in o["kopia"]["kopierad_till"]):
                FEL(f"{namn}: {r['kopia']['av']} saknar {uid} i kopia.kopierad_till")
        for t in r["kopia"]["kopierad_till"]:
            ref_uppgift(t, namn, "kopia.kopierad_till")
            if t in uppgifter and not (uppgifter[t]["kopia"] and uppgifter[t]["kopia"]["av"] == uid):
                FEL(f"{namn}: {t} anges som kopia men pekar inte tillbaka")
        if not any(a["typ"] == "kopia" and a["synlig"] for a in r["anmarkningar"]):
            FEL(f"{namn}: kopia ska nämnas synligt i anmarkningar (beslut 6)")
    if r["ai"]:
        if r["kategori"] != "ai-genererad":
            FEL(f"{namn}: ai satt men kategorin är {r['kategori']}")
        for f in r["ai"]["belagg"]:
            ref_uppgift(f, namn, "ai.belagg")
        mot = K.las(K.K / "genererade-tentor" / "motivering.md")
        prog = K.las(K.K / "PROGRESS.md")
        for falt in ("mall_och_belagg_md", "knep_md", "motivering_md"):
            v = r["ai"][falt]
            if v and any(stycke not in mot for stycke in v.split("\n\n")):
                FEL(f"{namn}: ai.{falt} står inte ordagrant i motivering.md")
        for a in r["ai"]["andringar"]:
            if a["text_md"] not in mot and a["text_md"] not in prog:
                FEL(f"{namn}: ai.andringar står inte ordagrant i motivering.md eller PROGRESS.md: {a['text_md'][:50]}")
    elif r["kategori"] == "ai-genererad":
        FEL(f"{namn}: AI-uppgift utan ai-fält")

    # Övrigt
    v = r["verifiering"]["skript"]
    if v and not (ROT / v).is_file():
        FEL(f"{namn}: verifieringsskriptet {v} saknas")
    for kf in r["proveniens"]["kallfiler"]:
        p = K.K / kf["fil"]
        if not p.is_file() or K.sha256(p) != kf["sha256"]:
            FEL(f"{namn}: proveniens {kf['fil']} saknas eller har ändrats")
    if r["att_gora"] != importera.att_gora(r):
        FEL(f"{namn}: att_gora stämmer inte med vad som faktiskt saknas: {importera.att_gora(r)}")
    for a in r["att_gora"]:
        SAKNAS(f"{namn}: att_gora: {a}")
    if r["kategori"] == "stromberg" and not uid.startswith("M0072M_"):
        if r["kort"] != importera.kort_ur_kursverktyget(r["tillfalle"], r["nummer"]):
            FEL(f"{namn}: kort är inte ordagrant ur kurs.json")
        if r["klassificering"]["kapitel_kursverktyget"] != K.kursverktyg_kapitel(r["tillfalle"], r["nummer"]):
            FEL(f"{namn}: kapitel_kursverktyget är inte ordagrant ur kurs.json")
    if not r["svar"] and "svar" not in r["att_gora"]:
        FEL(f"{namn}: svar saknas")

# ---------------------------------------------------------------- relationsfiler
for l in LIKHETER:
    for uid in l["uppgifter"]:
        ref_uppgift(uid, f"likhet {l['id']}", "uppgifter")
for a in (AV_OBJ["poster"] if AVVIKELSER else []):
    for uid in a["uppgifter"]:
        ref_uppgift(uid, f"avvikelse {a['id']}", "uppgifter")
        if uid in uppgifter and not any(x["avvikelse"] == a["id"] for x in uppgifter[uid]["anmarkningar"]):
            FEL(f"avvikelse {a['id']}: {uid} saknar en anmärkning om den")
for uid, r in uppgifter.items():
    for s in r["svar"]:
        for a in s["avvikelser"]:
            if AVVIKELSER and uid not in next(x for x in AV_OBJ["poster"] if x["id"] == a)["uppgifter"]:
                FEL(f"uppgift {uid}: svaret hänvisar till {a}, men avvikelsen är inte kopplad till uppgiften")

# ---------------------------------------------------------------- tillfällen
TF_SCHEMA = SCHEMAFILER["tillfalle.schema.json"]
for tid, t in tillfallen.items():
    namn = f"tillfälle {tid}"
    schemakontroll(t, TF_SCHEMA, namn)
    inga_styrtecken(t, namn)
    if t["id"] != tid:
        FEL(f"{namn}: id i filen är {t['id']}")
    if t["antal_uppgifter"] != len(t["uppgifter"]):
        FEL(f"{namn}: antal_uppgifter {t['antal_uppgifter']} ≠ {len(t['uppgifter'])}")
    for uid in t["uppgifter"] + t["alternativa_uppgifter"]:
        ref_uppgift(uid, namn, "uppgifter")
        if uid in uppgifter and uppgifter[uid]["tillfalle"] != tid:
            FEL(f"{namn}: {uid} anger ett annat tillfälle")
    if all(u in uppgifter for u in t["uppgifter"]) and t["totalpoang"] is not None:
        s = sum(uppgifter[u]["poang"] or 0 for u in t["uppgifter"])
        if s != t["totalpoang"]:
            FEL(f"{namn}: uppgifternas poäng summerar till {s}, inte {t['totalpoang']}")
    for kh in t["fragedokument"] + t["losningsdokument"]:
        if kh["dokument"] not in DOKUMENT:
            FEL(f"{namn}: okänt dokument {kh['dokument']}")
for uid, r in uppgifter.items():
    t = tillfallen.get(r["tillfalle"])
    if t and uid not in t["uppgifter"] + t["alternativa_uppgifter"]:
        FEL(f"uppgift {uid}: finns inte i tillfällets uppgiftslista")

# ---------------------------------------------------------------- rapport
print(f"Validerat: {len(uppgifter)} uppgifter, {len(tillfallen)} tillfällen, {len(DOKUMENT)} dokument, "
      f"{len(TYPER)} uppgiftstyper, {len(KNEP)} knep, {len(SVARSFORMER)} svarsformer, {len(KAPITEL)} kapitel.")
for v in varningar:
    print("  VARNING:", v)
for f in fel:
    print("  FEL:", f)
print(f"{len(fel)} fel, {len(varningar)} varningar" + (" (delvis läge)" if DELVIS else ""))
sys.exit(1 if fel else 0)
