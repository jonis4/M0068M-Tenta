"""Fas 6, steg 5 (utökning): söker i hela databasen efter avklippta officiella svarsutdrag.

Bakgrund: urvalet i steg 5 och granskningen i steg 6 hittade två utdrag som var ordagranna men
avklippta (M0055M_2025-03-13_u1 b: mitt i en formel; M0055M_2024-10-23_u7 a: mitt i en mening).
Enligt plan.md fas 6.5 utökas kontrollen när ett fel kan vara systematiskt. validera.py kontrollerar
bara att utdragen står ordagrant, inte att de är hela. Det här skriptet flaggar varje utdrag
(officiellt_md delas vid tomrad, som i validera.py) som
  - är en del av en längre formel och börjar eller slutar mitt i ett led (se GRANS_FORE/GRANS_EFTER)
  - börjar inne i en formel eller slutar inne i en formel
  - slutar på ett ord som kräver en fortsättning (enligt, att, som, och, är, av, med, för, där, ges, blir)
    eller på = eller : och följs av mer text i samma stycke, utom när nästa utdrag är just fortsättningen.
Varje flagga ska ha en förklaring i UNDANTAG nedan (läst och bedömd för hand), annars felkod 1.

Kör:  py verktyg/fas6/utdrag.py     skriver verktyg/fas6/ut/utdrag.txt
"""
import json, re, sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROT / "verktyg"))
import kalla as K  # noqa: E402

# "<uppgifts-id> <del>|<utdragets nummer>": förklaring. Fylls i efter att flaggorna lästs.
UNDANTAG = {
    "M0055M_2024-03-14_u4 b|1": "Deluppgift (b) frågar bara efter integralen med omvänd integrationsordning. "
                                "Värdet ”= 2e^{1/2} − e” som följer i lösningen är svaret på en annan deluppgift.",
}

FORTSATTNING = re.compile(r"(?:\b(?:enligt|att|som|och|är|av|med|för|där|ges|blir)|[=:])\s*$")
# Ett formelutdrag (innehållet i $…$) är helt om det börjar och slutar vid en gräns i den längre
# formeln: formelgräns, radbrytning (\\ eller ny rad), likhetstecken, &, komma, \quad, \text{…}, en
# implikation (\iff, \implies, \Rightarrow) eller en markering av svaret (\boxed{…}, \underline{…},
# \underbrace{…}, en rad i \begin{cases}).
# Sista raden i en lång räkning (”… = 9/4”) är alltså tillåten, men inte ett utdrag som börjar mitt i en
# produkt (”\cdot \frac13 (2,-2,1) = 10”).
GRANS_FORE = (r"(?:\$|\\\\(?:\[[^\]]*\])?|\n|=|&|,|\\quad|\\qquad|\\text\{[^}]*\}|\\left\(|\\Rightarrow|\\implies|\\iff"
              r"|\\boxed\{|\\underline\{|\\underbrace\{|\\begin\{cases\})\s*$")
GRANS_EFTER = r"\s*(?:\$|\\\\|\n|&|,|\.|\\quad|\\qquad|\\text\{|\\right\)|\\end\{|\}|\\implies|\\iff|\\Rightarrow)"


def dollar_fore(n, pos):
    """Antal $-tecken (inte \\$) före pos, räknade som formelgränser ($$ räknas som en)."""
    return len(re.findall(r"(?<!\\)\$\$|(?<!\\)\$", n[:pos]))


flaggor = []
antal_utdrag = 0
for p in sorted((ROT / "databas" / "uppgifter").glob("*.json")):
    r = json.loads(p.read_text(encoding="utf-8"))
    jfr = r["losning"]["text_md"] or ""
    if r["kategori"] == "ai-genererad":
        jfr += "\n" + K.las(K.K / "genererade-tentor" / f"losning_{r['id'][3]}.md")
    n = K.normalisera(jfr)
    for s in r["svar"]:
        if s["officiellt_md"] is None:
            continue
        bitar = s["officiellt_md"].split("\n\n")
        for i, bit in enumerate(bitar, 1):
            antal_utdrag += 1
            f = K.normalisera(bit)
            nyckel = f"{r['id']} {s['del'] or '-'}|{i}"
            pos = n.find(f)
            if pos < 0:
                m = re.fullmatch(r"\$+(.*?)\$+", f, re.S)
                inre = m[1].strip()
                # godkänt om någon förekomst i lösningen är hel (samma uttryck kan stå flera gånger)
                alla = [x.start() for x in re.finditer(re.escape(inre), n)]
                hela = [x for x in alla if re.search(GRANS_FORE, n[:x]) and re.match(GRANS_EFTER, n[x + len(inre):])]
                pos = alla[0]
                if not hela:
                    flaggor.append((nyckel, "del av en längre formel, avklippt mitt i ett led", f, n[max(0, pos - 60):pos + len(inre) + 60]))
                continue
            slut = pos + len(f)
            if dollar_fore(n, pos) % 2 == 1 and not f.startswith("$"):
                flaggor.append((nyckel, "börjar inne i en formel", f, n[max(0, pos - 60):slut + 60]))
            if dollar_fore(n, slut) % 2 == 1:
                flaggor.append((nyckel, "slutar inne i en formel", f, n[max(0, pos - 60):slut + 60]))
            resten = n[slut:].split("\n\n", 1)[0].strip()
            # en mening som fortsätter i nästa utdrag (t.ex. ”… enligt” följt av formeln) är hel
            nasta = K.normalisera(bitar[i]).strip("$ ") if i < len(bitar) else None
            fortsatter = nasta is not None and n[slut:].lstrip("$ \n").startswith(nasta[:40])
            if FORTSATTNING.search(f) and resten and not fortsatter:
                flaggor.append((nyckel, "slutar mitt i en mening", f, n[max(0, pos - 60):slut + 60]))

rader, fel = [], 0
for nyckel, varfor, f, ram in flaggor:
    forkl = UNDANTAG.get(nyckel)
    if not forkl:
        fel += 1
    rader.append(f"{nyckel}: {varfor}\n    utdrag: {f[:160]!r}\n    i lösningen: {ram!r}\n    {'FÖRKLARING: ' + forkl if forkl else 'OFÖRKLARAD'}")
inaktuella = sorted(set(UNDANTAG) - {k for k, *_ in flaggor})
rader.append(f"{antal_utdrag} utdrag lästa, {len(flaggor)} flaggade, {fel} oförklarade, {len(inaktuella)} inaktuella förklaringar {inaktuella}")
(ROT / "verktyg" / "fas6" / "ut" / "utdrag.txt").write_text("\n".join(rader) + "\n", encoding="utf-8")
print("\n".join(rader))
sys.exit(1 if fel or inaktuella else 0)
