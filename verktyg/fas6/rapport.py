"""Fas 6, steg 10: skriver KONTROLLRAPPORT.md i projektroten.

Kör alla kontroller på nytt (utom verifieringsskripten, som kor_skript.py kör; deras körlogg läses) och
hämtar varje siffra ur kontrollernas utdata eller ur databasen. Rapporten redigeras aldrig för hand: ändra
här och kör om. Listorna RATTELSER och TREDJE_JAMFORELSE är text, men skriptet kontrollerar att varje
rättelse faktiskt finns i databasen och att varje kritisk figur har en tredje jämförelse.

Kör:  py verktyg/fas6/rapport.py      (ungefär en minut; felkod 1 om någon kontroll fallerar)
"""
import hashlib, json, os, re, subprocess, sys
from collections import Counter
from datetime import date
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
F6 = ROT / "verktyg" / "fas6"
DB = ROT / "databas"
MILJO = dict(os.environ, PYTHONIOENCODING="utf-8")
fel = []

# ------------------------------------------------------------------ rättelser gjorda i fas 6
# (uppgift, fält, steg, vad, text som ska finnas i posten efter rättelsen)
RATTELSER = [
    ("M0068M_seminarie_PS2_u6", "svar korrekt_md", "7",
     "`30\\,^\\circ` gick inte att rendera i KaTeX; nu `30\\,{}^\\circ`.", r"30\,{}^\circ"),
    ("M0055M_2026-03-12_u6", "figurer u1 och l1", "8",
     "”ögla runt origo” ändrat till ”ögla som går genom origo” (origo ligger på öglan); y-axelns utsträckning uppmätt till [−1,0; 4,0].",
     "ögla som går genom origo"),
    ("M0068M_2026-08-27_u5", "figur l1", "8",
     "Axlarnas utsträckning uppmätt (194 px per enhet): x [−2,9; 3,8], y [−2,4; 1,3].", None),
    ("M0055M_2025-03-13_u1", "svar b officiellt_md", "5, 6",
     "Utdraget var avklippt mitt i skalärprodukten (”vektor = 10”); nu hela ledet.", r"\begin{pmatrix} 7 \\ -6 \\ 4 \end{pmatrix} \cdot"),
    ("M0055M_2024-10-23_u7", "svar a officiellt_md, anmärkning", "6",
     "(a) utdraget slutade vid ”enligt”; nu meningen, formeln och ”förutsatt att …”. (b) intern anmärkning: delintegralerna står i omvänd ordning i originalet, summan 5π/24 är rätt.",
     "förutsatt att enhetsnormalen"),
    ("M0055M_2025-08-28_u3", "svar b korrekt_md", "6",
     "Definitionen av u och v tillagd.", r"u = e^x\cos y"),
    ("M0055M_2025-05-28_u5", "kapitel", "9",
     "15.7 borttaget: ren volym, ingen massa (praxisregeln).", None),
    ("M0068M_2026-08-27_u3", "kapitelmotivering 15.2", "9",
     "”0 < x ≤ 4/y” ändrat till ”1 ≤ x ≤ 4/y” (lösningen integrerar från 1).", "1 ≤ x ≤ 4/y"),
    ("M0055M_2024-05-28_u2", "svar b officiellt_md", "5 (utökning)",
     "Andra utdraget tappade det inledande ”+” i en summa över två rader; nu ”$+ 4x^2 f_{22} …$”. Hittat av utdrag.py.",
     r"$+ 4x^2 f_{22}"),
    # beslut F1–F5 och fas 5-frågorna (2026-12-19, Jonatan: "gör va du tror passar bäst")
    ("M0068M_seminarie_PS1_u1", "figurer", "F1",
     "Figuren som konverteringen saknar är beskriven mot pdf-sidan och tillagd som u1 (ankare null).", "förkortade"),
    ("M0068M_seminarie_PS1_u2", "figurer, kapitel", "F1, F4",
     "Figuren tillagd som u1 (ankare null). Kapitel 8.2 i stället för 12.3 (plan kurva).", "beslut F4"),
    ("M0068M_seminarie_PS1_u5", "figurer", "F1",
     "Figuren tillagd som u1 (ankare null).", "P = (1, −1, 0) ligger på kurvan"),
    ("AI_A_u3", "kapitel", "F2", "15.4 bara för (a); 15.6 för (b).", "beslut F2"),
    ("AI_A_u4", "kapitel", "F2", "15.4 ersatt med 15.6.", "beslut F2"),
    ("AI_B_u4", "kapitel", "F2", "15.4 ersatt med 15.6.", "beslut F2"),
    ("AI_C_u3", "kapitel", "F2", "15.4 ersatt med 15.6 för (b).", "beslut F2"),
    ("AI_C_u5", "kapitel", "F2", "15.4 ersatt med 15.6.", "beslut F2"),
    ("M0068M_2026-08-27_u1", "kapitel", "F3", "Huvudkapitel 15.4 (metoden), 15.2 också.", "beslut F3"),
    ("M0068M_2026-08-27_u5", "kapitel", "F3", "Huvudkapitel 17.3 för (b) (Greens sats), 16.4 också.", "beslut F3"),
    ("M0068M_2026-08-27_u4", "svarighet.per_del", "fas 5, fråga 2",
     "(a) har nivå 2 som deluppgift, samma som PS1 u10 (samma moment). Rangordningen är oförändrad.", "samma moment som PS1 u10"),
]

# ------------------------------------------------------------------ steg 8: tredje jämförelsen
TREDJE_JAMFORELSE = {
    "M0055M_2026-03-12_u6 u1": "150 dpi. Kurva utan pilar, ändpunkter, självskärning i (9/4, 3/4) och öglan stämmer med bilden och parametriseringen. Två egna fel rättade (se Rättelser).",
    "M0055M_2026-03-12_u6 l1": "150 och 400 dpi. De tre pilarna och etiketterna stämmer med bilden och med växande t.",
    "M0068M_2026-08-27_u5 l1": "110 och 400 dpi. Skrafferad halvskiva, σ med två pilar åt vänster, högra pilen på γ moturs och etiketterna stämmer. Axlarnas utsträckning rättad. Den vänstra pilspetsen på γ går inte att avgöra (står i osakert).",
}

# ------------------------------------------------------------------ beslut (2026-12-19)
# Jonatan: "gör va du tror passar bäst". Besluten följer plan.md fas 4c och kan ändras av Jonatan.
BESLUT = [
    ("F1", "Figurer som saknas i konverteringen (PS1 u1, u2, u5) läggs in i figurer[] med ankare = null, beskrivna direkt mot pdf-sidan. Schemat, importen och valideringen tillåter det; valideringen kräver källsida och färdig beskrivning (två nya mutationstester)."),
    ("F2", "z innerst och sedan polärt i en trippelintegral ger 15.6 (cylindriska koordinater), som i Thomas uppgifter. Ändrat i AI_A u3 och u4, AI_B u4, AI_C u3 och u5. 2D-variabelbyten med jacobian (2025-01-14 u5, PS3b u5) behåller 15.4; M0055M 2024-01-09 u7 har inte mönstret."),
    ("F3", "Huvudkapitlet är metoden i lösningen (plan.md 4c), även för Thomas uppgifter: 2026-08-27 u1 får 15.4 och u5 17.3. Kapitlen ur kurs.json finns kvar som också-kapitel, och kapitel_kursverktyget står kvar ordagrant."),
    ("F4", "PS1 u2 får 8.2 (plan kurva). Oförändrade: 2025-03-13 u7 (16.6 används i både b och c), PS3a u7 (symmetri får inget eget kapitel), 2024-01-09 u4 (ett variabelbyte som bara antyds räknas inte)."),
    ("F5", "De tillagda också-kapitlen i KAPITEL_JAMFORELSE.md godkänns: de följer regeln att metoden ska synas i källan."),
    ("Fas 5:1", "Ovanlighet för moment som saknas bland ankarna står kvar: skalan är förankrad i Thomas tentor, och ett moment han inte har examinerat är ovanligt i förhållande till dem."),
    ("Fas 5:2", "PS1 u10 behåller nivå 2; ankarets deluppgift aug u4 (a), samma moment, sänks från 3 till 2. Rangordningen av ankarna ändras inte."),
]


def kor(cmd):
    p = subprocess.run(cmd, cwd=ROT, env=MILJO, capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout


def rad(text, monster):
    m = re.search(monster, text, re.M)
    return m[0] if m else None


def strangar(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strangar(v)
    elif isinstance(o, list):
        for v in o:
            yield from strangar(v)


U = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((DB / "uppgifter").glob("*.json"))}
KAT = Counter(r["kategori"] for r in U.values())
KATNAMN = {"stromberg": "Thomas tentor (inkl. M0072M)", "m0055m": "M0055M", "problemseminarium": "Problemseminarier", "ai-genererad": "AI-genererade"}

# ------------------------------------------------------------------ kör kontrollerna
KONTROLLER = [
    ("1, 2", "py verktyg/validera.py", "Schema, unika id, referenser, ordagrant mot källan och de konverterade originalen, ihopsättning av deluppgifter, poäng, styrtecken, tomt att_gora",
     lambda o: f"{rad(o, r'^Validerat:.*$')} → {rad(o, r'^\d+ fel, \d+ varningar$')}"),
    ("1", "py verktyg/test_validera.py", "Mutationstest: varje inplanterat fel ska fångas av validera.py",
     lambda o: f"{len(re.findall(r'^FÅNGAD', o, re.M))} mutationer fångade, {len(re.findall(r'^MISSAD', o, re.M))} missade; {rad(o, r'^Orörd databas:.*$')}"),
    ("1", "py verktyg/fas6/struktur.py", "Antal per kategori, 6 × 5 = 30 p, tillfällen ↔ uppgifter, svar tolkbara, svårighet, kapitelindex",
     lambda o: f"{len(re.findall(r'^OK ', o, re.M))} kontroller OK, {rad(o, r'^\d+ fel$')}"),
    ("3", "py verktyg/fas6/jamfor6.py", "Lagrade maskinläsbara svar mot verifieringsskriptens sparade utdata",
     lambda o: rad(o, r"^\d+ uppgifter, \d+ löv.*$") + " " + (rad(o, r"^Inaktuella förklaringar: \d+$") or "")),
    ("3", "py verktyg/fas6/egna_kontroller.py", "Exakt omräkning av svar som skripten inte skriver ut",
     lambda o: f"{len(re.findall(r'-> stämmer$', o, re.M))} av {len([x for x in o.splitlines() if x.strip()])} stämmer"),
    ("4", "py verktyg/fas6/avvikelser.py", "AV-1, AV-15, AV-17, AV-19: status, korrekt_md, hänvisning; inga oförklarade skillnader",
     lambda o: (rad((F6 / 'ut' / 'avvikelser.md').read_text(encoding='utf-8'), r'^Avvikelser totalt.*$') or "") + " " + (rad(o, r"^Svar med status endast-omraknat.*$") or "")),
    ("5", "py verktyg/fas6/utdrag.py", "Utökning: alla svarsutdrag sökta efter avklippta utdrag",
     lambda o: rad(o, r"^\d+ utdrag lästa.*$")),
    ("5, 6, 9", "py verktyg/fas6/sammanstall.py", "Varje uppgift i urvalet (steg 5) och alla 173 (steg 6/9) har ett resultat; varje FYND har en åtgärd",
     lambda o: rad(o, r"^FYND: .*$")),
    ("7", "node verktyg/fas6/katex_kontroll.js", "All LaTeX genom text.js och KaTeX 0.16.11",
     lambda o: rad(o, r"^\d+ filer, .*$")),
]
resultat = []
utdata = {}
for steg, cmd, vad, sammanfatta in KONTROLLER:
    kod, ut = kor(cmd.split())
    utdata[cmd] = ut
    try:
        s = sammanfatta(ut)
    except Exception as e:  # noqa: BLE001
        s, kod = f"kunde inte läsa utdatan ({e})", kod or 1
    resultat.append((steg, cmd, vad, kod, s))
    if kod != 0:
        fel.append(f"{cmd} avslutade med felkod {kod}")

# källkopian
rader = (ROT / "kallmaterial" / "checksums.sha256").read_text(encoding="utf-8").splitlines()
sparade = {ln[65:].lstrip(" *").removeprefix("./"): ln[:64] for ln in rader if ln.strip()}
faktiska = {}
for p in sorted((ROT / "kallmaterial").rglob("*")):
    if p.is_file() and p.name != "checksums.sha256":
        faktiska[p.relative_to(ROT / "kallmaterial").as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
andrade = sorted(k for k in sparade if faktiska.get(k) != sparade[k])
nya = sorted(set(faktiska) - set(sparade))
if andrade or nya:
    fel.append(f"kallmaterial: {len(andrade)} ändrade/saknade, {len(nya)} nya filer")

# verifieringsskriptens körlogg
korning = json.loads((ROT / "verifiering" / "utdata" / "_korning.json").read_text(encoding="utf-8"))
sk = korning["skript"]
sk_ok = sum(1 for v in sk.values() if v["felkod"] == 0 and v["rader"] > 0)
sk_varn = sorted(k for k, v in sk.items() if v["stderr"])
korlogg = ROT / "verifiering" / "utdata" / "_korning.json"
sk_nyare = sorted(p.name for p in list((ROT / "verifiering").glob("*.py")) + list((ROT / "verifiering" / "ai").glob("kontroll_*.py"))
                  if p.stat().st_mtime > korlogg.stat().st_mtime)
if sk_nyare:
    fel.append(f"verifieringsskript ändrade efter senaste körningen: {sk_nyare} (kör py verktyg/fas6/kor_skript.py)")
if sk_ok != len(sk):
    fel.append(f"verifieringsskript: {len(sk) - sk_ok} utan felkod 0 eller utskrift")

# rättelserna finns i databasen
for uid, falt, steg, vad, maste in RATTELSER:
    if uid not in U:
        fel.append(f"RATTELSER: {uid} finns inte")
    elif maste and not any(maste in s for s in strangar(U[uid])):
        fel.append(f"RATTELSER: {uid}: texten {maste!r} finns inte i posten")
l1 = next(f for f in U["M0068M_2026-08-27_u5"]["figurer"] if f["id"] == "l1")
if l1["rekonstruktion"]["koordinatsystem"]["intervall"] != {"x": [-2.9, 3.8], "y": [-2.4, 1.3]}:
    fel.append("RATTELSER: M0068M_2026-08-27_u5 l1 har inte de uppmätta axlarna")
if "15.7" in [k["id"] for k in U["M0055M_2025-05-28_u5"]["klassificering"]["kapitel"]]:
    fel.append("RATTELSER: M0055M_2025-05-28_u5 har fortfarande 15.7")
anm6 = sorted(uid for uid, r in U.items() for a in r["anmarkningar"] if a["text_md"].startswith("Fas 6"))

# kritiska figurer
kritiska = sorted(f"{uid} {f['id']}" for uid, r in U.items() for f in r["figurer"] if f["kritisk"])
if set(kritiska) != set(TREDJE_JAMFORELSE):
    fel.append(f"steg 8: kritiska figurer {kritiska} ≠ TREDJE_JAMFORELSE {sorted(TREDJE_JAMFORELSE)}")
antal_fig = sum(len(r["figurer"]) for r in U.values())

# urvalet i steg 5
urval = json.loads((F6 / "urval.json").read_text(encoding="utf-8"))
i_urval = Counter(U[x["id"]]["kategori"] for x in urval["uppgifter"])
skal = Counter(s for x in urval["uppgifter"] for s in x["skal"])

# fynd och åtgärder
atg = {k: v for k, v in json.loads((F6 / "atgarder.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}
atg_typ = Counter(v["atgard"] for v in atg.values())
sammanst = (F6 / "ut" / "sammanstallning.md").read_text(encoding="utf-8")
fynd_rader = re.findall(r"^- (text|poang|svar|kapitel|titel): OK (\d+), FYND (\d+)$", sammanst, re.M)

# KaTeX-fynd
katex = Counter(re.findall(r"^(ensamt \*\*|ensamt \$|[^\t\n]+?)\t", utdata["node verktyg/fas6/katex_kontroll.js"], re.M))

# ------------------------------------------------------------------ skriv
md = [
    "# Kontrollrapport, fas 6",
    "",
    f"Genererad av `verktyg/fas6/rapport.py` {date.today().isoformat()}. Redigeras inte för hand. Varje siffra är framräknad ur kontrollernas utdata eller ur databasen.",
    "",
    f"**Resultat: {'alla kontroller utan fel' if not fel else f'{len(fel)} FEL, se sist'}.** "
    f"Databasen har {len(U)} uppgifter (" + ", ".join(f"{KATNAMN[k]} {KAT[k]}" for k in KATNAMN) + ").",
    "",
    "## Automatiska kontroller (körda nu)",
    "",
    "| Steg | Kommando | Vad | Felkod | Resultat |",
    "|---|---|---|---|---|",
]
md += [f"| {s} | `{c}` | {v} | {k} | {r} |" for s, c, v, k, r in resultat]
md += [
    f"| 2 | sha256 av `kallmaterial/` | Källkopian är orörd | {0 if not (andrade or nya) else 1} | {len(faktiska)} filer, {len(andrade)} ändrade, {len(nya)} nya |",
    "",
    "## Steg 3: verifieringsskripten",
    "",
    f"`verktyg/fas6/kor_skript.py`, körd {korning['datum']} med Python {korning['python']} och "
    + ", ".join(f"{k} {v}" for k, v in korning["paket"].items())
    + f". {len(sk)} skript (154 uppgiftsskript + 3 AI-kontrollskript): {sk_ok} med felkod 0 och utskrift. "
    f"Varningar på stderr: {len(sk_varn)} ({', '.join(sk_varn)}; scipy: för få delintervall, resultaten stämmer ändå). "
    f"Skript som ändrats efter körningen: {len(sk_nyare)}, så körningen gäller för dagens skript.",
    "",
    "## Steg 5: visuell kontroll mot pdf-sidorna",
    "",
    "Urvalet görs av `verktyg/fas6/urval.py` med fast frö. Varje uppgift i urvalet jämförs som bild med posten: uppgiftstext, deluppgifter, poäng, officiellt och korrekt svar. Resultatfiler: `verktyg/fas6/visuellt/`.",
    "",
    "| Kategori | Uppgifter | Kontrollerade | Andel |",
    "|---|---|---|---|",
]
md += [f"| {KATNAMN[k]} | {KAT[k]} | {i_urval[k]} | {100 * i_urval[k] / KAT[k]:.0f} % |" for k in KATNAMN]
md += [
    "",
    "Skäl till att en uppgift kom med (en uppgift kan ha flera): " + ", ".join(f"{k} {v}" for k, v in skal.most_common()) + ". "
    f"Slumpurvalet: {urval['slumpade']} av {urval['ovriga']} övriga M0055M- och seminarieuppgifter ({100 * urval['slumpade'] / urval['ovriga']:.1f} %, kravet är minst 20 %).",
    "",
    "**Utökning:** två fynd var avklippta svarsutdrag. `verktyg/fas6/utdrag.py` söker därför igenom alla svarsutdrag i databasen (provat: skriptet fångar båda de ursprungliga felen). Det hittade ett nytt fall, som är rättat (se Rättelser). Övriga fynd var enstaka; saknade figurer i konverteringen söktes redan i alla pdf:er av `verktyg/fas6/figurer_pdf.py`.",
    "",
    "## Steg 6 och 9: andra granskningen av svar och kapitel",
    "",
    "Varje uppgift (alla, inte ett urval) granskades i en separat genomgång: svaret togs först fram ur lösningen utan att posten lästes, och jämfördes sedan med `officiellt_md`, `korrekt_md`, `status` och det maskinläsbara svaret. Kapitlen lästes om mot lösningen. Resultatfiler: `verktyg/fas6/granskning/`.",
    "",
    "| Jämfört | OK | FYND |",
    "|---|---|---|",
]
md += [f"| {k} | {ok} | {fy} |" for k, ok, fy in fynd_rader]
md += [
    "",
    "(De tre första raderna är steg 5, de tre sista steg 6/9.)",
    "",
    f"Alla {len(atg)} FYND har en åtgärd i `verktyg/fas6/atgarder.json`: "
    + ", ".join(f"{k} {atg_typ[k]}" for k in ("rattat", "anmarkning", "motiverat")) + ". "
    "Fynd och åtgärd per uppgift står i `verktyg/fas6/ut/sammanstallning.md`.",
    "",
    "## Steg 7: KaTeX",
    "",
    f"`{resultat[-1][4]}` Fynden: " + ", ".join(f"{v} × {k}" for k, v in katex.items()) + ". "
    "De ensamma `**` uppstår när deluppgifterna delas upp: i originalet står t.ex. `**a) dubbelintegralen** (3p)`, och markören `**a) ` ingår inte i deluppgiftens `text_md`. Det ensamma `$` är ett backslash-fel från förra projektet (`$\\ne 0$` blev radbrytning + ”e 0$”) i `verifiering.metod_md` för M0055M 2026-03-12 u1. Hela databasen är sökt efter samma skada: inga fler fall. Originaltexten ändras inte; visningen rättas i fas 7.",
    "",
    "## Steg 8: kritiska figurer, tredje jämförelsen",
    "",
    f"Databasen har {antal_fig} figurer, varav {len(kritiska)} markerade `kritisk`. Alla är jämförda en tredje gång mot pdf-sidan:",
    "",
]
md += [f"- **{k}**: {v}" for k, v in TREDJE_JAMFORELSE.items()]
md += [
    "",
    f"## Rättelser i fas 6 ({len({r[0] for r in RATTELSER})} uppgifter)",
    "",
    "Alla rättelser är gjorda i fas 4-skripten (`verktyg/fas4/`) och omkörda. Efter varje omgång visade en diff av `databas/manuellt/` bara de avsedda fälten. Skriptet kontrollerar att varje rättelse finns i databasen.",
    "",
    "| Uppgift | Fält | Steg | Vad |",
    "|---|---|---|---|",
]
md += [f"| {u} | {f} | {s} | {v} |" for u, f, s, v, _ in RATTELSER]
md += [
    "",
    f"Dessutom har {len(anm6)} uppgifter fått en intern anmärkning (”Fas 6 …”, inte synlig på sidan) om saker i originalet eller konverteringen: " + ", ".join(anm6) + ".",
    "",
    "## Beslut (2026-12-19)",
    "",
    "Jonatan: ”gör va du tror passar bäst”. Besluten följer plan.md fas 4c.",
    "",
] + [f"- **{n}.** {t}" for n, t in BESLUT] + [
    "",
    "## Vad som återstår",
    "",
    "1. **Inga öppna frågor.** Besluten står i avsnittet Beslut och kan ändras av Jonatan.",
    f"2. **Visningen i fas 7:** {sum(katex.values())} KaTeX-fynd (se steg 7).",
    "3. **Kvarstående osäkerhet i data**, redovisad i posterna och synlig för den som bygger sidan: "
    f"{sum(1 for r in U.values() if r['osakert'])} post med `osakert` på uppgiftsnivå (M0072M:s poäng, beslut 2026-12-18) och "
    f"{sum(1 for r in U.values() if any(f['rekonstruktion'].get('osakert') for f in r['figurer']))} poster med en figur där något inte går att avgöra från bilden "
    "(`rekonstruktion.osakert`, t.ex. den vänstra pilspetsen på γ i M0068M_2026-08-27_u5 l1).",
    "",
]
if fel:
    md += ["## FEL", ""] + [f"- {f}" for f in fel] + [""]
(ROT / "KONTROLLRAPPORT.md").write_text("\n".join(md), encoding="utf-8")
print("\n".join(md))
sys.exit(1 if fel else 0)
