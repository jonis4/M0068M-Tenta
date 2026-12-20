"""Fas 2 – bygger databas/kategorier.json, personer.json och databas/taxonomi/*.json.

Källor (läses, ändras aldrig):
  kallmaterial/analys/knepkatalog.md           → knep.json (id + beskrivning ordagrant)
  kallmaterial/PLAN.md (Kursplanens innehåll)  → kursplanmoment.json (ordagrant)
  C:/Users/jonat/Desktop/M0068m/Sida/kurs.json → kapitel.json (id, titel, modul)
  kallmaterial/Boken.md                         → titlar för Adams-avsnitt som inte finns i kurs.json
  kallmaterial/uppgifter/*.md (fältet svarsform) → kontroll att mappningen täcker alla fritextvärden

Det som är skrivet för hand här (namn, mappningar) är markerat som bedömning i README.md.
Kör:  py verktyg/skapa_taxonomi.py
"""

import json
import re
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
K = ROT / "kallmaterial"
DB = ROT / "databas"
KURS_JSON = Path("C:/Users/jonat/Desktop/M0068m/Sida/kurs.json")


def skriv(p, beskrivning, poster, kalla=None):
    obj = {"schemaversion": 1, "beskrivning": beskrivning}
    if kalla:
        obj["kalla"] = kalla
    obj["poster"] = poster
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{p.relative_to(ROT).as_posix()}: {len(poster)} poster")


KATEGORIER = [
    {"id": "stromberg", "namn": "Thomas Strömbergs tentor (M0068M)", "kortnamn": "Strömberg", "ordning": 1, "riktig_tenta": True,
     "beskrivning_md": "De tre M0068M-tentorna 2026-05-29, 2026-08-27 och 2026-10-20. Examinator Thomas Strömberg, som också skriver tentan 2027-01-13. Sex uppgifter à 5 p. Väger tyngst."},
    {"id": "m0055m", "namn": "M0055M-tentor (den avvecklade kursen)", "kortnamn": "M0055M", "ordning": 2, "riktig_tenta": True,
     "beskrivning_md": "Tolv tentor 2024-01-09 – 2026-03-12 i den avvecklade kursen M0055M Flervariabelanalys. Okänd författare (inte Strömberg). Sju uppgifter, 3–6 p, totalt 30 p."},
    {"id": "problemseminarium", "namn": "Problemseminarier (John Fabricius, V26)", "kortnamn": "Seminarium", "ordning": 3, "riktig_tenta": False,
     "beskrivning_md": "Problemseminarium 1–5 (PS1, PS2, PS3a, PS3b, PS4, PS5) med lösningsförslag av John Fabricius. Ingen poäng. Sex uppgifter är kopior av M0055M-tentauppgifter."},
    {"id": "ai-genererad", "namn": "AI-genererade övningstentor", "kortnamn": "AI", "ordning": 4, "riktig_tenta": False,
     "beskrivning_md": "Tre övningstentor (A, B, C) genererade 2026-12-18 i Strömbergs stil utifrån analysen av hans tentor. **Inte riktiga tentauppgifter.** Varje uppgift har en motivering med belägg och ett kontrollskript."},
]

PERSONER = [
    {"id": "stromberg", "namn": "Thomas Strömberg", "roll_md": "Examinator för M0068M. Har skrivit alla tre M0068M-tentorna (besked från Jonatan 2026-11-20, försättsbladen anger \"Jourhavande lärare: Thomas Strömberg\")."},
    {"id": "fabricius", "namn": "John Fabricius", "roll_md": "Har sammanställt problemseminarierna V26 och skrivit deras lösningsförslag. Troligen också lösningsförslaget till M0068M 2026-10-20 (bedömning, medel)."},
    {"id": "m0055m-forfattare", "namn": "Okänd (M0055M)", "roll_md": "Den okända författaren till M0055M-tentorna 2024–2026 och deras lösningsförslag. Inte Strömberg (besked från Jonatan 2026-11-20)."},
    {"id": "okand", "namn": "Okänd", "roll_md": "Författaren är inte känd, t.ex. M0072M-alternativet till 2026-05-29 uppgift 6."},
    {"id": "ai", "namn": "AI (Claude)", "roll_md": "Har genererat övningstentorna A, B och C 2026-12-18 i Strömbergs stil."},
]

# Namn och kursplanmoment per uppgiftstyp. Momenten är en hjälp för översikter; varje uppgift har egna moment.
UPPGIFTSTYPER = [
    ("extremvarden-kompakt-omrade", "Största och minsta värde på kompakt område", [5]),
    ("lagrange-bivillkor", "Optimering med bivillkor (Lagrange)", [5]),
    ("kritiska-punkter-klassificering", "Kritiska punkter och klassificering", [5]),
    ("riktningsderivata-gradient", "Gradient och riktningsderivata", [5]),
    ("kedjeregeln", "Kedjeregeln", [3]),
    ("tangentplan-normal-linjar-approximation", "Tangentplan, normal och linjär approximation", [4]),
    ("taylorutveckling", "Taylorutveckling", [3]),
    ("grans-kontinuitet-differentierbarhet", "Gränsvärde, kontinuitet och differentierbarhet", [2]),
    ("kurvor-ytor-parametrisering", "Kurvor, ytor och parametrisering", [1]),
    ("dubbelintegral", "Dubbelintegral", [6]),
    ("trippelintegral", "Trippelintegral", [6]),
    ("polara-koordinater", "Polära koordinater", [6]),
    ("cylindriska-koordinater", "Cylindriska koordinater", [6]),
    ("sfariska-koordinater", "Sfäriska koordinater", [6]),
    ("variabelbyte-jacobian", "Variabelbyte och jacobian", [6]),
    ("volym-massa-tillampning", "Volym, massa och andra tillämpningar", [6, 9]),
    ("kurvintegral", "Kurvintegral", [7]),
    ("konservativt-falt-potential", "Konservativt fält och potential", [7]),
    ("greens-sats", "Greens sats", [7]),
    ("flodesintegral", "Flödesintegral", [8]),
    ("parametriserad-yta", "Parametriserad yta", [1, 8]),
    ("gauss-sats", "Gauss sats (divergenssatsen)", [8]),
    ("stokes-sats", "Stokes sats", [8]),
    ("annat", "Annat (beskrivs i analysen)", []),
]

SVARSFORMER = [
    ("heltal", "Heltal"), ("rationellt", "Rationellt tal"), ("rotuttryck", "Uttryck med rötter"),
    ("pi-multipel", "Multipel av π"), ("uttryck-e", "Uttryck med e"), ("uttryck-ln", "Uttryck med ln"),
    ("uttryck-trig", "Uttryck med sin/cos"), ("uttryck", "Annat uttryck"), ("polynom", "Polynom"),
    ("vektor", "Vektor"), ("enhetsvektor", "Enhetsvektor"), ("vektorfalt", "Vektorfält"),
    ("punkter", "Punkter"), ("punkter-med-typ", "Punkter med typ (max/min/sadel)"),
    ("planekvation", "Planekvation"), ("linjeekvation", "Linjeekvation"), ("parametrisering", "Parametrisering"),
    ("intervall", "Intervall"), ("integrationsgranser", "Integrationsgränser"), ("ja-nej", "Ja/nej med motivering"),
    ("ord", "Ord eller beskrivning"), ("partiella-derivator", "Uttryck i partiella derivator"),
    ("visa", "Visa-uppgift"), ("styckvis", "Styckvis definierat uttryck"), ("parameter", "Uttryck med parameter"),
    ("integral", "Integral som svar"), ("enhet", "Med enhet"), ("essa", "Essäsvar"),
]

# Mappning från förra projektets fritextvärden till grundformer (union för hela uppgiften).
FRITEXT = {
    "(a) intervall; (b) rationellt": ["intervall", "rationellt"],
    "(a) ord; (b) vektor; (c) π": ["ord", "vektor", "pi-multipel"],
    "(a) rationellt; (b) uttryck med e": ["rationellt", "uttryck-e"],
    "(a) uttryck med sin/cos; (b) π-multipel": ["uttryck-trig", "pi-multipel"],
    "(a) vektoruttryck; (b) uttryck med π och e": ["vektor", "pi-multipel", "uttryck-e"],
    "(a) π-multipel med rotuttryck; (b) π-multipel (rationell)": ["pi-multipel", "rotuttryck"],
    "enhetsvektor med rationella komponenter, heltal; punkter med typ": ["enhetsvektor", "heltal", "punkter-med-typ"],
    "enhetsvektor; uttryck med e": ["enhetsvektor", "uttryck-e"],
    "gränser": ["integrationsgranser"],
    "heltal": ["heltal"],
    "heltal (med punkter)": ["heltal", "punkter"],
    "heltal och rationellt (med punkter)": ["heltal", "rationellt", "punkter"],
    "heltal; rotuttryck": ["heltal", "rotuttryck"],
    "heltal; uttryck": ["heltal", "uttryck"],
    "ja/nej med potentialer": ["ja-nej", "uttryck"],
    "linjeekvation; heltal": ["linjeekvation", "heltal"],
    "ln": ["uttryck-ln"],
    "parametrisering": ["parametrisering"],
    "planekvation": ["planekvation"],
    "planekvation med heltal; vektor; ja/nej": ["planekvation", "vektor", "ja-nej"],
    "planekvation; punkter": ["planekvation", "punkter"],
    "planekvation; vektor": ["planekvation", "vektor"],
    "polynom": ["polynom"],
    "polynom med π": ["polynom", "pi-multipel"],
    "punkt med typ": ["punkter-med-typ"],
    "punkter": ["punkter"],
    "punkter med typ": ["punkter-med-typ"],
    "punkter; rationellt; uttryck med ln och e": ["punkter", "rationellt", "uttryck-ln", "uttryck-e"],
    "rationella tal med enheter, rotuttryck": ["rationellt", "enhet", "rotuttryck"],
    "rationellt": ["rationellt"],
    "rationellt; gränser": ["rationellt", "integrationsgranser"],
    "rationellt; ln": ["rationellt", "uttryck-ln"],
    "rationellt; π-multipel": ["rationellt", "pi-multipel"],
    "riktningsvektorer": ["vektor"],
    "rotuttryck": ["rotuttryck"],
    "rotuttryck med punkter": ["rotuttryck", "punkter"],
    "rotuttryck; rationellt": ["rotuttryck", "rationellt"],
    "styckvis uttryck; rationellt": ["styckvis", "rationellt"],
    "uttryck": ["uttryck"],
    "uttryck i partiella derivator": ["partiella-derivator"],
    "uttryck i partiella derivator; visa-uppgift": ["partiella-derivator", "visa"],
    "uttryck med e": ["uttryck-e"],
    "uttryck med ln": ["uttryck-ln"],
    "uttryck med parameter": ["parameter"],
    "uttryck med sin": ["uttryck-trig"],
    "uttryck med π (rationell + π-multipel)": ["rationellt", "pi-multipel"],
    "uttryck med π och e": ["pi-multipel", "uttryck-e"],
    "uttryck/ord": ["uttryck", "ord"],
    "uttryck; vektor; polynom": ["uttryck", "vektor", "polynom"],
    "vektor": ["vektor"],
    "vektor; heltal": ["vektor", "heltal"],
    "vektor; linjeekvation": ["vektor", "linjeekvation"],
    "vektor; polynom": ["vektor", "polynom"],
    "vektor; rationellt": ["vektor", "rationellt"],
    "vektor; rotuttryck": ["vektor", "rotuttryck"],
    "vektor; uttryck": ["vektor", "uttryck"],
    "vektor; uttryck med e": ["vektor", "uttryck-e"],
    "vektorer": ["vektor"],
    "vektorer (heltal och π-multiplar)": ["vektor", "heltal", "pi-multipel"],
    "vektorfält": ["vektorfalt"],
    "vektoruttryck": ["vektor"],
    "π": ["pi-multipel"],
    "π-multipel": ["pi-multipel"],
    "π-multipel (heltal)": ["pi-multipel"],
    "π-multipel (rationell)": ["pi-multipel"],
    "π-multipel med parameter": ["pi-multipel", "parameter"],
    "π-multipel med rot": ["pi-multipel", "rotuttryck"],
    "π-multipel; integral": ["pi-multipel", "integral"],
}


def knep():
    text = (K / "analys" / "knepkatalog.md").read_text(encoding="utf-8")
    poster = []
    for rad in text.split("\n"):
        m = re.match(r"^\| `([^`]+)` \| (.+?) \| \d+ \| \d+/\d+/\d+ \| [^|]+ \|$", rad)
        if m:
            besk = m[2]
            poster.append({"id": m[1], "beskrivning_md": besk,
                           "stilmarkor": "Stilmarkör" in besk, "metodval": "Metodval" in besk})
    assert len(poster) == 39, f"väntade 39 knep, fick {len(poster)}"
    return poster


def kursplanmoment():
    text = (K / "PLAN.md").read_text(encoding="utf-8")
    del_ = text.split("**Kursplanens innehåll**", 1)[1].split("- **Närliggande kurser**", 1)[0]
    poster = [{"nr": int(m[1]), "text": m[2].strip()} for m in re.finditer(r"^\s+(\d)\. (.+)$", del_, re.M)]
    assert [p["nr"] for p in poster] == list(range(1, 10)), poster
    return poster


def kapitel():
    kurs = json.loads(KURS_JSON.read_text(encoding="utf-8"))
    poster = [{"id": k["id"], "titel": k["titel"], "modul": k["modul"], "i_kursverktyget": True} for k in kurs["kapitel"]]
    finns = {p["id"] for p in poster}
    # Adams-avsnitt som uppgiftsfilernas adams-fält hänvisar till men som inte finns i kursverktyget.
    anvanda = set()
    for f in (K / "uppgifter").glob("*.md"):
        for rad in f.read_text(encoding="utf-8").split("\n"):
            if rad.startswith("adams:"):
                anvanda |= set(re.findall(r"\b(1[2-7]\.\d+|8\.\d+)\b", rad))
    bok = (K / "Boken.md").read_text(encoding="utf-8")
    for a in sorted(anvanda - finns, key=lambda s: tuple(map(int, s.split(".")))):
        m = re.search(rf"^## {re.escape(a)} (.+)$", bok, re.M)
        assert m, f"hittar inte avsnitt {a} i Boken.md"
        poster.append({"id": a, "titel": m[1].strip(), "modul": None, "i_kursverktyget": False})
    return poster


def main():
    skriv(DB / "kategorier.json", "De fyra kategorierna uppgifterna delas in i efter ursprung.", KATEGORIER)
    skriv(DB / "personer.json", "Personer som förekommer som författare av uppgifter eller lösningar.", PERSONER)
    skriv(DB / "taxonomi" / "uppgiftstyper.json",
          "Kontrollerad lista över uppgiftstyper (samma 24 värden som förra analysen). Kursplanmomenten per typ är en hjälp för översikter.",
          [{"id": i, "namn": n, "kursplanmoment": m} for i, n, m in UPPGIFTSTYPER])
    skriv(DB / "taxonomi" / "kursplanmoment.json", "Kursplanens innehåll för M0068M, ordagrant.",
          kursplanmoment(), kalla="kallmaterial/PLAN.md, avsnittet Kursplanens innehåll")
    skriv(DB / "taxonomi" / "knep.json", "Knepkatalogen. Id och beskrivning ordagrant ur förra analysens slutversion.",
          knep(), kalla="kallmaterial/analys/knepkatalog.md")
    skriv(DB / "taxonomi" / "kapitel.json",
          "Adams-avsnitt. De med i_kursverktyget=true är kopierade ur kursverktygets kurs.json (id, titel, modul); övriga är avsnitt som uppgifterna hänvisar till, med titel ur Boken.md.",
          kapitel(), kalla="C:/Users/jonat/Desktop/M0068m/Sida/kurs.json (läst 2026-12-18) och kallmaterial/Boken.md")

    # Svarsformer + kontroll att mappningen täcker exakt de fritextvärden som finns.
    finns = set()
    for f in (K / "uppgifter").glob("*.md"):
        for rad in f.read_text(encoding="utf-8").split("\n"):
            if rad.startswith("svarsform: "):
                finns.add(rad[len("svarsform: "):])
    saknas, overflodiga = finns - set(FRITEXT), set(FRITEXT) - finns
    giltiga = {i for i, _ in SVARSFORMER}
    okanda = {t for v in FRITEXT.values() for t in v} - giltiga
    if saknas or overflodiga or okanda:
        print("FEL i svarsformsmappningen:", {"saknas": saknas, "overflodiga": overflodiga, "okanda": okanda})
        sys.exit(1)
    obj_poster = [{"id": i, "namn": n} for i, n in SVARSFORMER]
    p = DB / "taxonomi" / "svarsformer.json"
    obj = {"schemaversion": 1,
           "beskrivning": "Grundformer för svar. Ett svar kan ha flera. 'fran_fritext' mappar förra projektets fritextvärden (per hel uppgift) till grundformer; i databasen anges formen per deluppgift (fas 4).",
           "poster": obj_poster,
           "fran_fritext": dict(sorted(FRITEXT.items()))}
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"databas/taxonomi/svarsformer.json: {len(obj_poster)} poster, {len(FRITEXT)} fritextvärden mappade (alla {len(finns)} täckta)")


if __name__ == "__main__":
    main()
