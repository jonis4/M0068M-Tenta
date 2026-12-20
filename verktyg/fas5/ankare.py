"""Fas 5, steg 2: ankarbedömningen av Thomas 18 tentauppgifter (M0068M 2026-05-29, 2026-08-27, 2026-10-20).

Skriver `svarighet` i databas/manuellt/<id>.json och skriver ut rangordningen som en markdowntabell.
Kör:  py verktyg/fas5/ankare.py            (skriver filerna och tabellen)
      py verktyg/fas5/ankare.py --tabell   (bara tabellen)

Allt här är BEDÖMNING (x-ursprung bedomning), gjord 2026-12-18 ur uppgiftstexten och den officiella lösningen.
Kriterierna (0–2 vardera) följer plan.md fas 5: steg, räkning, insikt, fällor, ovanlighet.
Nivå ur kriteriesumman (0–10): ≤ 1 → 1, 2–3 → 2, 4–5 → 3, 6–7 → 4, ≥ 8 → 5. Nivå 3 = typisk Thomas-uppgift
(medianen bland ankarna är summa 5). Ingen ankaruppgift når 1 eller 5; de nivåerna är till för uppgifter som är
lättare respektive svårare än alla Thomas uppgifter.
Rangordningen nedan (lättast först) är den inbördes ordningen; inom samma summa avgör helhetsbedömningen.
percentil_mot_stromberg = andelen av de 18 ankarna som ligger före i rangordningen (lättare).
"""
import json, sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
DB = ROT / "databas" / "manuellt"
DATUM = "2026-12-18"
M, A, O = "M0068M_2026-05-29_u", "M0068M_2026-08-27_u", "M0068M_2026-10-20_u"


def K(steg, rakning, insikt, fallor, ovanlighet):
    return {"steg": steg, "rakning": rakning, "insikt": insikt, "fallor": fallor, "ovanlighet": ovanlighet}


# id: (kriterier, per_del eller None, säkerhet, motivering)
B = {
    O + "5": (K(1, 1, 1, 0, 0), {"a": 2, "b": 2, "c": 2}, "hog",
              "Standarduppgift om konservativa fält. (a) prövar villkoret $F_{1,y} = F_{2,x}$, (b) tar fram en potential steg för steg, och (c) ges direkt av potentialen i ändpunkterna, så ingen parametrisering behövs. Inga fällor utöver att välja potentialvägen."),
    A + "1": (K(1, 0, 1, 1, 0), None, "hog",
              "Kort volymuppgift: skärningskurvan blir en cirkel, skillnaden mellan ytorna blir rotationssymmetrisk och den polära integralen är elementär. Insikten är att se att skillnaden är $4(4 - x^2 - y^2)$; fällan är att avgöra vilken yta som ligger överst."),
    M + "2": (K(1, 1, 0, 1, 0), {"a": 2, "b": 3}, "hog",
              "(a) är rutin: minsta riktningsderivatan är $-\\lVert\\nabla f\\rVert$ i motsatt riktning mot gradienten (teckenfälla). (b) ger ett andragradssystem med två kritiska punkter, som klassificeras med kvadratkomplettering. Räknemängden är måttlig."),
    O + "3": (K(1, 1, 1, 1, 0), {"a": 2, "b": 3}, None,
              "(a) är en rak itererad integral av ett polynom mellan $y = x^2$ och $y = 2x$. (b) kräver att man ser att $\\sin(xy^2)$ är udda i $x$ och försvinner, och sedan en enkel integral i cylindriska koordinater. Lättare än aug u3, där (a) kräver byte av integrationsordning."),
    A + "2": (K(1, 1, 1, 1, 0), None, "hog",
              "Max/min på en halv cirkelskiva: en inre kritisk punkt ($y^3 = -8$), och randen i två delar där $f = 81 + 32y$ på bågen. Insikten är att bivillkoret förenklar $f$ på bågen; fällan är att glömma diametern eller hörnen."),
    M + "1": (K(1, 1, 1, 1, 0), None, "hog",
              "Max/min på en halv ellipsskiva: en inre kritisk punkt, och randen i två delar där $f = 2(x^2 + 4y^2) - x$ förenklas på bågen. Samma mall som aug u2. Lösningen har ett skrivfel (AV-2) men räkningen är kort."),
    O + "1": (K(2, 1, 0, 1, 0), None, "hog",
              "Max/min på en triangel: en inre kritisk punkt (där $(-\\sqrt2, 1)$ ska sorteras bort) och tre randsegment. Längs $y = x$ finns en egen kritisk punkt, $x = 4/3$. Fler steg än maj u1 och aug u2, men ingen särskild insikt behövs."),
    O + "4": (K(2, 1, 1, 1, 0), None, "medel",
              "Flöde genom en halvsfär med Gauss sats: slut med bottenskivan, divergensen $2z$ integreras i cylindriska koordinater, och bottenflödet räknas med nedåtriktad normal. Ledningen talar om att Gauss ska användas, vilket sänker insiktskravet. Bottenintegralen är enkel (konstant integrand)."),
    M + "5": (K(1, 2, 1, 1, 0), None, "medel",
              "Greens sats över en cirkelsektor ($0 \\le \\theta \\le \\pi/4$). Green tar bort $\\cos y$, men den polära integralen av $6x^2 + 2 + 3y^2$ kräver omskrivning med $\\cos 2\\theta$ och ger ett ojämnt svar. Fällan är sektorns gränser."),
    M + "4": (K(1, 2, 1, 1, 0), {"a": 3, "b": 3}, "medel",
              "Volym och massa av en sfärisk kalott. Gränserna följer av skärningen med $z = 2$; integralerna räknas i polära/cylindriska koordinater med substitution och ger otympliga tal ($13\\sqrt{13}$). Räknemängden är stor; själva lösningen har ett räknefel i (b)."),
    O + "2": (K(1, 2, 1, 1, 0), {"a": 2, "b": 4}, "medel",
              "(a) är rutin (största riktningsderivatan i gradientens riktning). (b) kräver produktregeln med $e^{x+y}$ i alla andraderivator och att systemet löses genom subtraktion ($y = x$). Klassificeringen av två punkter med exponentialfaktorer är räknetung."),
    A + "4": (K(2, 1, 1, 1, 1), {"a": 2, "b": 3, "c": 2}, "medel",
              "Kedjeregeln mellan kartesiska och polära koordinater, inbäddad i en berättelse med enheter. (a) är samma moment som PS1 u10 (nivå 2) och har därför nivå 2 som deluppgift (beslut 2026-12-19). (b) kräver att man löser ut $T_x$ ur sambandet för $T_r$ – åt andra hållet än vanligt – och anger enheter; (c) kräver att $\\overrightarrow{PQ}$ normeras. Många steg men lite räkning."),
    M + "6": (K(2, 1, 1, 2, 0), None, "medel",
              "Flöde genom en kon med Gauss sats: slut med locket, divergensen $2z$ integreras över konkroppen och lockets flöde dras ifrån. Ledningen ger metoden, men orienteringen (utåt på konen, uppåt på locket) och tecknet i slutsteget är fällor."),
    A + "5": (K(2, 1, 2, 1, 0), {"a": 2, "b": 4}, "medel",
              "(a) visar att fältet inte är konservativt. (b) kräver insikten att sluta halvcirkelbågen med en sträcka och använda Green på halvskivan, i stället för att parametrisera; sträckans bidrag är noll och orienteringen måste hållas rätt. Polär integral av $-2y$ över nedre halvskivan."),
    O + "6": (K(1, 1, 2, 1, 2), None, "medel",
              "Ovanlig formulering: välj den slutna kurva som maximerar kurvintegralen. Efter Green blir integranden $4 - x^2 - y^2$, och insikten är att området ska vara exakt där integranden är positiv. Själva räkningen (polärt över skivan med radie 2) är kort."),
    A + "3": (K(2, 1, 2, 1, 1), {"a": 4, "b": 3}, "medel",
              "(a) går bara att räkna i en ordning: integrera först i $x$ så att $4y\\sin(2xy)$ får en primitiv, över ett område begränsat av en hyperbel. (b) kräver att man ser att $z^2\\sin(2xy)$ är udda och sedan en integral över en kon i cylindriska koordinater. Två separata, krävande delar."),
    M + "3": (K(2, 1, 1, 2, 1), {"a": 1, "b": 4, "c": 3}, "medel",
              "(a) är rutin (trigonometriska ettan). (b) innehåller uppgiftens fälla: punkten svarar mot $t = -1$, inte $t = 1$, och $\\mathbf r'(t)$ kräver produktregeln. (c) kräver insikten att $\\mathbf n \\times \\mathbf v$ ger en tangentvektor till ytan som är vinkelrät mot $\\mathbf v$. Kurva på yta är ovanligare än standarduppgifterna."),
    A + "6": (K(1, 2, 1, 1, 2), {"a": 3, "b": 3, "c": 3}, "medel",
              "Helikoiden är en ovanlig yta, och (a) kräver att man känner igen och ritar den. (b) är en standardkryssprodukt med kontroll av orienteringen. (c) kräver partiell integration ($\\theta\\sin\\theta$) och $\\cos^2\\theta$ över $[0, \\pi]$. Ovanligast av ankarna tillsammans med okt u6."),
}
ORDNING = [O + "5", A + "1", M + "2", O + "3", A + "2", M + "1", O + "1", O + "4", M + "5", M + "4", O + "2",
           A + "4", M + "6", A + "5", O + "6", A + "3", M + "3", A + "6"]
assert sorted(ORDNING) == sorted(B) and len(ORDNING) == 18


def niva(summa):
    return 1 if summa <= 1 else 2 if summa <= 3 else 3 if summa <= 5 else 4 if summa <= 7 else 5


def summa(i):
    return sum(B[i][0].values())


def kort_namn(i):
    return {M: "maj", A: "aug", O: "okt"}[i[:-1]] + " u" + i[-1]


def jamfor(i):
    """Grannarna i rangordningen och ankare av samma uppgiftstyp; relationen anger den här uppgiften jämfört med ankaret."""
    r = ORDNING.index(i)
    typer = set(json.loads((ROT / "databas" / "uppgifter" / f"{i}.json").read_text(encoding="utf-8"))["klassificering"]["uppgiftstyper"])
    ut = []
    for j in ORDNING:
        if j == i:
            continue
        tj = set(json.loads((ROT / "databas" / "uppgifter" / f"{j}.json").read_text(encoding="utf-8"))["klassificering"]["uppgiftstyper"])
        if abs(ORDNING.index(j) - r) == 1 or typer & tj:
            rel = "ungefar-som" if summa(j) == summa(i) else ("svarare" if ORDNING.index(j) < r else "lattare")
            ut.append({"id": j, "relation": rel})
    return ut


def post(i):
    krit, per_del, sak, mot = B[i]
    d = {"niva": niva(summa(i)), "percentil_mot_stromberg": round(100 * ORDNING.index(i) / 18, 1),
         "jamfort_med": jamfor(i), "kriterier": krit,
         "motivering_md": f"Ankare {ORDNING.index(i) + 1} av 18 (lättast = 1), kriteriesumma {summa(i)}/10. " + mot,
         "sakerhet": sak or "medel", "bedomd": DATUM, "ej_bedomd_skal": None}
    if per_del:
        d["per_del"] = per_del
    return d


def tabell():
    print("| Rang | Uppgift | Kort | Steg | Räkn. | Insikt | Fällor | Ovanl. | Summa | Nivå | Per del | Säkerhet |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for n, i in enumerate(ORDNING, 1):
        u = json.loads((ROT / "databas" / "uppgifter" / f"{i}.json").read_text(encoding="utf-8"))
        k = B[i][0]
        pd = ", ".join(f"{a} {b}" for a, b in (B[i][1] or {}).items()) or "–"
        print(f"| {n} | {kort_namn(i)} | {u['kort']} | {k['steg']} | {k['rakning']} | {k['insikt']} | {k['fallor']} | {k['ovanlighet']} | "
              f"{summa(i)} | {niva(summa(i))} | {pd} | {B[i][2] or 'medel'} |")


if __name__ == "__main__":
    if "--tabell" not in sys.argv:
        for i in ORDNING:
            p = DB / f"{i}.json"
            g = json.loads(p.read_text(encoding="utf-8"))
            g["svarighet"] = post(i)
            p.write_text(json.dumps(g, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("skrev svarighet för", len(ORDNING), "ankare")
    tabell()
