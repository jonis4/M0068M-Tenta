"""Gemensamma funktioner för att läsa källmaterialet ordagrant. Används av exempelposterna (fas 2) och importen (fas 3).

Regler:
- Ingen text skrivs av för hand. Allt som ska vara ordagrant klipps ut ur källfilen med de här funktionerna.
- Frontmattern läses bokstavligt (den är inte giltig YAML, se frontmatter()).
- Radslut normaliseras till \\n. Inget annat ändras.
"""

import hashlib
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
K = ROT / "kallmaterial"

FM_RAD = re.compile(r"^([a-z_]+): ?(.*)$")
DEL_RE = re.compile(r"^[ \t]*(?:- )?(?:\*\*)?\(?([a-h])\)(?:\*\*)?(?: |$)")
AVSNITT = ("Uppgift", "Officiell lösning", "Analys", "Verifiering")


def las(p):
    return Path(p).read_text(encoding="utf-8").replace("\r\n", "\n")


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def frontmatter(text):
    """Bokstavlig parser. "\\nabla" i dubbla citattecken skulle med YAML bli radbrytning + "abla"."""
    assert text.startswith("---\n"), "saknar frontmatter"
    slut = text.index("\n---\n", 4)
    fm = {}
    for rad in text[4:slut].split("\n"):
        m = FM_RAD.match(rad)
        assert m, f"oväntad frontmatterrad: {rad!r}"
        nyckel, v = m[1], m[2]
        assert nyckel not in fm, f"dubblerad nyckel {nyckel}"
        if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
            v = v[1:-1]
            assert '"' not in v, f"citattecken inuti värdet: {rad!r}"
        elif v.startswith("[") and v.endswith("]"):
            v = [x.strip() for x in v[1:-1].split(",") if x.strip()]
            v = [int(x) if x.isdigit() else x for x in v]
        elif v.isdigit():
            v = int(v)
        fm[nyckel] = v
    return fm, text[slut + 5:]


def avsnitt(kropp):
    """Delar kroppen i avsnitten '## Uppgift' osv. Texten mellan rubrikerna returneras utan inledande
    och avslutande tomrader; inget annat ändras."""
    delar, aktuell = {}, None
    for rad in kropp.split("\n"):
        m = re.match(r"^## (Uppgift|Officiell lösning|Analys|Verifiering)$", rad)
        if m:
            assert m[1] not in delar, f"avsnittet {m[1]} förekommer två gånger"
            aktuell = m[1]
            delar[aktuell] = []
        elif aktuell:
            delar[aktuell].append(rad)
    return {k: "\n".join(v).strip("\n") for k, v in delar.items()}


def uppgiftsfil(uid):
    p = K / "uppgifter" / f"{uid}.md"
    fm, kropp = frontmatter(las(p))
    return p, fm, avsnitt(kropp)


def dela_deluppgifter(text, avslutning_fran=None):
    """Delar en uppgiftstext i ingress + deluppgifter (+ ev. avslutning).

    En deluppgift börjar på en rad som matchar DEL_RE och sträcker sig till nästa sådan rad.
    'avslutning_fran' är en exakt textbit (radens början) där en avslutning för hela uppgiften börjar.
    Returnerar (ingress, [ {del, markor, text_md} ], avslutning) så att
    ingress + "\\n" + "\\n".join(markor + text) [+ "\\n" + avslutning] == text   (kontrolleras här).
    """
    rader = text.split("\n")
    starter = [(i, m) for i, r in enumerate(rader) if (m := DEL_RE.match(r))]
    if not starter:
        return None, [], None
    slut_index = len(rader)
    avslutning = None
    if avslutning_fran is not None:
        kand = [i for i, r in enumerate(rader) if r.startswith(avslutning_fran)]
        assert len(kand) == 1 and kand[0] > starter[-1][0], f"avslutningen '{avslutning_fran}' hittas inte entydigt"
        slut_index = kand[0]
        avslutning = "\n".join(rader[slut_index:])
    ingress = "\n".join(rader[:starter[0][0]])
    delar = []
    for k, (i, m) in enumerate(starter):
        j = starter[k + 1][0] if k + 1 < len(starter) else slut_index
        blocktext = "\n".join(rader[i:j])
        markor = m.group(0)
        delar.append({"del": m[1], "markor": markor, "text_md": blocktext[len(markor):]})
    # Ihopsättningskontroll
    ihop = ingress + "\n" + "\n".join(d["markor"] + d["text_md"] for d in delar)
    if avslutning is not None:
        ihop += "\n" + avslutning
    assert ihop == text, "deluppdelningen går inte att sätta ihop till originaltexten"
    return ingress, delar, avslutning


def satt_ihop(ingress, delar, avslutning):
    """Omvändningen till dela_deluppgifter (används av valideringen)."""
    if not delar:
        return None
    t = ingress + "\n" + "\n".join(d["markor"] + d["text_md"] for d in delar)
    if avslutning is not None:
        t += "\n" + avslutning
    return t


def poang_i_text(t):
    p = re.findall(r"\((\d+) ?p\)", t)
    return sum(int(x) for x in p) if p else None


def normalisera(t):
    """För ordagrant-jämförelser: tar bort sidmarkörer och slår ihop blanksteg. Inget annat."""
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    return re.sub(r"\s+", " ", t).strip()


def figurrader(text):
    """Rader som är figurbeskrivningar ('> **[Figur…]**', '> **[Handritad figur]**' …)."""
    return [r for r in text.split("\n") if re.match(r"^> \*\*\[(Figur|Handritad|Handritade)", r)]


def ai_avsnitt(fil, rubrik_re):
    """Klipper ut texten under en rubrik (t.ex. '### Uppgift 5') fram till nästa rubrik på samma eller högre nivå."""
    text = las(fil)
    rader = text.split("\n")
    start = [i for i, r in enumerate(rader) if re.match(rubrik_re, r)]
    assert len(start) == 1, f"{fil}: rubriken {rubrik_re} hittas {len(start)} gånger"
    niva = len(re.match(r"^(#+)", rader[start[0]])[1])
    slut = len(rader)
    for i in range(start[0] + 1, len(rader)):
        m = re.match(r"^(#+) ", rader[i])
        if (m and len(m[1]) <= niva) or rader[i].strip() == "***":
            slut = i
            break
    return "\n".join(rader[start[0] + 1:slut]).strip("\n"), rader[start[0]]


KURS_JSON = Path("C:/Users/jonat/Desktop/M0068m/Sida/kurs.json")
KURS_JSON_TENTA = {"M0068M_2026-05-29": "2026-05-29", "M0068M_2026-08-27": "2026-08", "M0068M_2026-10-20": "2026-10-20"}


def kursverktyg_kapitel(tillfalle, nr):
    """Kapitlen som kursverktygets kurs.json anger för en av Thomas uppgifter (läses, ändras aldrig)."""
    import json
    kurs = json.loads(KURS_JSON.read_text(encoding="utf-8"))
    t = [x for x in kurs["tentor"] if x["id"] == KURS_JSON_TENTA[tillfalle]]
    assert len(t) == 1, tillfalle
    u = [x for x in t[0]["uppgifter"] if x["nr"] == nr]
    assert len(u) == 1, (tillfalle, nr)
    return list(u[0]["kapitel"])


def tabellrad(fil, sektion_rubrik, forsta_cell):
    """Returnerar cellerna i en markdown-tabellrad under en viss rubrik, ordagrant."""
    text = las(fil)
    sek = text.split(sektion_rubrik, 1)[1]
    sek = re.split(r"\n## ", sek, maxsplit=1)[0]
    for rad in sek.split("\n"):
        if rad.startswith(f"| {forsta_cell} |"):
            return [c.strip() for c in rad.strip().strip("|").split(" | ")]
    raise KeyError(f"{fil}: ingen rad '{forsta_cell}' under {sektion_rubrik}")
