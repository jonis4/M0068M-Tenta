"""Fas 1 – inventering. Läser bara kallmaterial/ och skriver verktyg/ut/inventering.json.

Räknar uppgifterna oberoende på flera sätt och jämför:
  A  uppgiftsfilerna i kallmaterial/uppgifter/
  B  uppgiftsrubrikerna i de konverterade tentorna/seminarierna (båda kopiorna för Strömberg)
  C  poängsekvenserna i _INDEX.md (M0055M)
  D  AI-tentorna: tenta_X.md, losning_X.md, motivering.md (tabeller) och snabbsvarstabellerna

Dessutom per uppgift: deluppgifter, poäng per del, figurer, lösningstyp, verifiering, AV-nr,
att uppgiftstexten finns ordagrant i den konverterade källfilen, och textlikhet mellan alla uppgifter.

Kör:  py verktyg/inventering.py
"""

import difflib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path



ROT = Path(__file__).resolve().parent.parent
K = ROT / "kallmaterial"
UT = ROT / "verktyg" / "ut"
TO = K / "tentor optimerade"
OO = K / "Övningar optimerade"

STOPP_RE = re.compile(r"^## (Lösningsförslag|Handskrivna lösningar|Svar)\b")
RUBRIK_RE = re.compile(r"^#{2,3} Uppgift (\d+)(?: \((\d+) p\))?\s*$")
DEL_RE = re.compile(r"^\s*(?:- )?(?:\*\*)?\(?([a-h])\)(?:\*\*)?(?=\s|$)")
POANG_RE = re.compile(r"\((\d+) ?p\)")
AV_RE = re.compile(r"\bAV-(\d+)\b")


def las(p):
    return p.read_text(encoding="utf-8")


FM_RAD = re.compile(r"^([a-z_]+): ?(.*)$")


def frontmatter_och_kropp(text):
    """Bokstavlig parser. Frontmattern är INTE giltig YAML: "\\nabla" i dubbla citattecken skulle
    tolkas som radbrytning + "abla". Därför tolkas inga escape-tecken: citattecken runt värdet tas
    bort, [a, b] blir en lista och rena heltal blir int. Allt annat lämnas exakt som det står."""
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
    """Delar kroppen i avsnitten '## Uppgift', '## Officiell lösning', '## Analys', '## Verifiering'."""
    delar, aktuell = {}, None
    for rad in kropp.split("\n"):
        m = re.match(r"^## (Uppgift|Officiell lösning|Analys|Verifiering)\s*$", rad)
        if m:
            aktuell = m[1]
            delar[aktuell] = []
        elif aktuell:
            delar[aktuell].append(rad)
    return {k: "\n".join(v).strip("\n") for k, v in delar.items()}


def normalisera(t):
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    return re.sub(r"\s+", " ", t).strip()


def likhetsnorm(t):
    # Figurbeskrivningar och anmärkningar är skrivna vid konverteringen, inte källtext: tas bort.
    t = "\n".join(r for r in t.split("\n") if not r.lstrip().startswith("> **["))
    t = normalisera(t)
    t = re.sub(r"\\[,;:! ]|\\quad|\\qquad|\*\*|\*|>", "", t)
    return re.sub(r"\s+", "", t).lower()


def deluppgifter(text):
    """Bokstäver som inleder en rad i uppgiftstexten, och poäng som står i den delens text."""
    delar, aktuell = [], None
    for rad in text.split("\n"):
        m = DEL_RE.match(rad)
        if m:
            aktuell = {"del": m[1], "poang": None, "rad": rad.strip()[:70]}
            delar.append(aktuell)
        if aktuell is not None:
            p = POANG_RE.findall(rad)
            if p:
                aktuell["poang"] = (aktuell["poang"] or 0) + sum(int(x) for x in p)
    return delar


def figurer(text):
    return len(re.findall(r"\[(?:Handritad(?:e)? |)(?:[Ff]igur|figurer|markering|småskisser)", text))


# ---------- A: uppgiftsfilerna ----------

def tolka_poang(v):
    """5 -> (5, None); '5 (2, 3)' -> (5, [2, 3]); '5 (a: 2, b: 3)' -> (5, [2, 3]); '– (seminarieuppgift)' -> (None, None)."""
    if isinstance(v, int):
        return v, None
    m = re.match(r"^(\d+) \(([^)]*)\)$", str(v))
    if m:
        return int(m[1]), [int(x) for x in re.findall(r"(\d+)", m[2])]
    return None, None


def las_uppgiftsfiler():
    poster = {}
    for p in sorted((K / "uppgifter").glob("*.md")):
        fm, kropp = frontmatter_och_kropp(las(p))
        avs = avsnitt(kropp)
        assert fm["id"] == p.stem, f"{p.name}: id {fm['id']} matchar inte filnamnet"
        uppg = avs.get("Uppgift", "")
        los = avs.get("Officiell lösning", "")
        d = deluppgifter(uppg)
        poster[fm["id"]] = {
            "id": fm["id"],
            "tillfalle": re.sub(r"_u\d+$", "", fm["id"]),
            "nr": int(fm["uppgift"]),
            "kalltyp": fm["kalltyp"],
            "poang_raw": fm["poang"],
            "poang": tolka_poang(fm["poang"])[0],
            "poang_delar_fm": tolka_poang(fm["poang"])[1],
            "deluppgifter": d,
            "figurer_uppgift": figurer(uppg),
            "figurer_losning": figurer(los),
            "fragekalla": fm["fragekalla"],
            "losningskalla": fm["losningskalla"],
            "losning_saknas": str(fm["losningskalla"]).strip().startswith("saknas") or los.strip() in ("", "saknas"),
            "verifiering": fm["verifiering"],
            "svar_officiellt": fm["svar_officiellt"],
            "svar_omraknat": fm["svar_omraknat"],
            "AV": sorted({int(x) for x in AV_RE.findall(kropp)}),
            "anm_vid_konvertering": kropp.count("[Anm. vid konvertering]"),
            "osaker": kropp.count("OSÄKER"),
            "avsnitt": sorted(avs),
            "uppgiftstext": uppg,
        }
    return poster


# ---------- B: rubriker i de konverterade källfilerna ----------

KALLOR_B = {
    "M0068M_2026-05-29": [TO / "M0068M_maj_26.md", TO / "2026-05-29 M0055M.md"],
    "M0068M_2026-08-27": [TO / "M0068M_tenta.md", TO / "M0055M.md"],
    "M0068M_2026-10-20": [TO / "M0068M_tenta-1.md", TO / "M0055M_okt_26.md"],
    "M0055M_2024-01-09": [TO / "tenta240109_losn.md"],
    "M0055M_2024-03-14": [TO / "tenta240314_svar.md"],
    "M0055M_2024-05-28": [TO / "tenta240528_losn.md"],
    "M0055M_2024-08-29": [TO / "tenta240829_losn.md"],
    "M0055M_2024-10-23": [TO / "tenta241023_svar.md"],
    "M0055M_2025-01-14": [TO / "tenta250114_losn.md"],
    "M0055M_2025-03-13": [TO / "tenta250313_svar.md"],
    "M0055M_2025-05-28": [TO / "tenta250528_losn.md"],
    "M0055M_2025-08-28": [TO / "tenta250828_losn.md"],
    "M0055M_2025-10-21": [TO / "tenta251021_svar.md"],
    "M0055M_2026-01-13": [TO / "M0055M 260113.md"],
    "M0055M_2026-03-12": [TO / "tenta260312_losn.md"],
    "M0068M_seminarie_PS1": [OO / "PS1.md"],
    "M0068M_seminarie_PS2": [OO / "PS2.md"],
    "M0068M_seminarie_PS3a": [OO / "PS3a.md"],
    "M0068M_seminarie_PS3b": [OO / "PS3b.md"],
    "M0068M_seminarie_PS4": [OO / "PS4.md"],
    "M0068M_seminarie_PS5": [OO / "PS5.md"],
}


def uppgiftsregion(text):
    """Raderna från första 'Uppgift'-rubriken fram till lösnings-/svarsdelen."""
    rader, ut, startad = text.split("\n"), [], False
    for rad in rader:
        if STOPP_RE.match(rad):
            if startad:
                break
            continue
        if RUBRIK_RE.match(rad):
            startad = True
        if startad:
            ut.append(rad)
    return "\n".join(ut)


def rubriker(region):
    return [(int(m[1]), int(m[2]) if m[2] else None) for r in region.split("\n") if (m := RUBRIK_RE.match(r))]


# ---------- C: _INDEX.md ----------

def index_poang():
    ut = {}
    for rad in las(K / "_INDEX.md").split("\n"):
        m = re.match(r"^\| (\d{4}-\d{2}-\d{2}) \| `[^`]+` \| [^|]* \| ([\d-]*) \|", rad)
        if m and m[2]:
            ut[f"M0055M_{m[1]}"] = [int(x) for x in m[2].split("-")]
    return ut


# ---------- D: AI-tentorna ----------

def ai_tentor():
    G = K / "genererade-tentor"
    mot = las(G / "motivering.md")
    ut = {}
    for b in "ABC":
        tenta = las(G / f"tenta_{b}.md")
        los = las(G / f"losning_{b}.md")
        uppg, aktuell = {}, None
        for rad in tenta.split("\n"):
            m = re.match(r"^### Uppgift (\d+)(?: \((\d+)p\))?\s*$", rad)
            if m:
                aktuell = int(m[1])
                uppg[aktuell] = {"rubrikpoang": int(m[2]) if m[2] else None, "text": []}
            elif aktuell:
                uppg[aktuell]["text"].append(rad)
        for nr, u in uppg.items():
            text = "\n".join(u["text"]).strip()
            d = deluppgifter(text)
            u["deluppgifter"] = d
            u["poang"] = u["rubrikpoang"] if u["rubrikpoang"] else sum(x["poang"] or 0 for x in d)
            u["figurer"] = figurer(text)
            u["text"] = text
        losrubriker = [int(m[1]) for r in los.split("\n") if (m := re.match(r"^## Uppgift (\d+)\s*$", r))]
        snab = los.split("## Snabbsvar", 1)[1].split("***", 1)[0]
        snabbsvar = [m[1] for r in snab.split("\n") if (m := re.match(r"^\| (\d[a-z]?) \|", r))]
        sek = mot.split(f"## Tenta {b}", 1)[1].split("\n## ", 1)[0]
        motrader = [int(m[1]) for r in sek.split("\n") if (m := re.match(r"^\| (\d) \|", r))]
        ut[b] = {"uppgifter": uppg, "losrubriker": losrubriker, "snabbsvar": snabbsvar, "motivering_rader": motrader}
    return ut


def main():
    UT.mkdir(parents=True, exist_ok=True)
    A = las_uppgiftsfiler()
    per_tillfalle = defaultdict(list)
    for u in A.values():
        per_tillfalle[u["tillfalle"]].append(u)

    fel = []
    # B
    B = {}
    for tf, filer in KALLOR_B.items():
        B[tf] = []
        for f in filer:
            region = uppgiftsregion(las(f))
            rub = rubriker(region)
            B[tf].append({"fil": f.relative_to(K).as_posix(), "rubriker": rub, "region": region})
            nrA = sorted(u["nr"] for u in per_tillfalle[tf])
            nrB = [n for n, _ in rub]
            if nrA != nrB:
                fel.append(f"B {tf} {f.name}: uppgiftsfiler {nrA} men rubriker {nrB}")
    if set(KALLOR_B) != set(per_tillfalle):
        fel.append(f"A/B tillfällen skiljer: {sorted(set(KALLOR_B) ^ set(per_tillfalle))}")

    # Ordagrant: finns uppgiftstexten i källfilens uppgiftsregion?
    ordagrant = {}
    for u in A.values():
        regioner = [normalisera(x["region"]) for x in B[u["tillfalle"]]]
        t = normalisera(u["uppgiftstext"])
        ordagrant[u["id"]] = [t in r for r in regioner]

    # C
    C = index_poang()
    for tf, seq in C.items():
        seqA = [u["poang"] for u in sorted(per_tillfalle[tf], key=lambda x: x["nr"])]
        if seqA != seq:
            fel.append(f"C {tf}: _INDEX {seq} men uppgiftsfiler {seqA}")

    # Poäng i rubrik (B) mot frontmatter (A) och mot deluppgifternas summa
    for tf, kopior in B.items():
        for kopia in kopior:
            for nr, p in kopia["rubriker"]:
                u = next((x for x in per_tillfalle[tf] if x["nr"] == nr), None)
                if u and p is not None and isinstance(u["poang"], int) and p != u["poang"]:
                    fel.append(f"poäng {u['id']}: rubrik {p} men frontmatter {u['poang']} ({kopia['fil']})")
    for u in A.values():
        dp = [d["poang"] for d in u["deluppgifter"]]
        if u["poang_delar_fm"] is not None and dp != u["poang_delar_fm"]:
            fel.append(f"delpoäng {u['id']}: frontmatter {u['poang_delar_fm']} men i texten {dp}")
        if u["poang"] is None and u["kalltyp"] != "seminarie":
            fel.append(f"poäng {u['id']}: kan inte tolka {u['poang_raw']!r}")
        if u["deluppgifter"] and all(p is not None for p in dp) and isinstance(u["poang"], int) and sum(dp) != u["poang"]:
            fel.append(f"delpoäng {u['id']}: {dp} summerar inte till {u['poang']}")
        bokst = [d["del"] for d in u["deluppgifter"]]
        if bokst and bokst != [chr(ord('a') + i) for i in range(len(bokst))]:
            fel.append(f"delbokstäver {u['id']}: {bokst}")

    # D
    D = ai_tentor()
    for b, t in D.items():
        nr = sorted(t["uppgifter"])
        if nr != [1, 2, 3, 4, 5, 6]:
            fel.append(f"AI {b}: uppgifter {nr}")
        if t["losrubriker"] != nr:
            fel.append(f"AI {b}: lösningsrubriker {t['losrubriker']}")
        if t["motivering_rader"] != nr:
            fel.append(f"AI {b}: motiveringsrader {t['motivering_rader']}")
        summa = sum(u["poang"] for u in t["uppgifter"].values())
        if summa != 30:
            fel.append(f"AI {b}: totalpoäng {summa}")

    # Likhet mellan alla uppgifter (inkl. AI)
    texter = {k: likhetsnorm(u["uppgiftstext"]) for k, u in A.items()}
    for b, t in D.items():
        for nr, u in t["uppgifter"].items():
            texter[f"AI_{b}_u{nr}"] = likhetsnorm(u["text"])
    ids = sorted(texter)
    lika = []
    for i, a in enumerate(ids):
        for b2 in ids[i + 1:]:
            sm = difflib.SequenceMatcher(None, texter[a], texter[b2], autojunk=False)
            if sm.real_quick_ratio() < 0.5 or sm.quick_ratio() < 0.5:
                continue
            r = sm.ratio()
            if r >= 0.5:
                lika.append((round(r, 3), a, b2))
    lika.sort(reverse=True)

    for u in A.values():
        del u["uppgiftstext"]
    for kopior in B.values():
        for k in kopior:
            del k["region"]
    for t in D.values():
        for u in t["uppgifter"].values():
            u["textlangd"] = len(u.pop("text"))

    res = {"A": A, "B": B, "C": C, "D": D, "ordagrant": ordagrant, "likhet": lika, "fel": fel}
    (UT / "inventering.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"A: {len(A)} uppgiftsfiler, {len(per_tillfalle)} tillfällen")
    print("A per kalltyp:", Counter(u["kalltyp"] for u in A.values()))
    print(f"D: {sum(len(t['uppgifter']) for t in D.values())} AI-uppgifter")
    print(f"Ordagrant-kontroll: {sum(all(v) for v in ordagrant.values())}/{len(ordagrant)} finns i alla kopior")
    for k, v in ordagrant.items():
        if not all(v):
            print("  EJ ORDAGRANT:", k, v)
    print(f"Likhet >= 0.5: {len(lika)} par")
    for r, a, b2 in lika[:40]:
        print(f"  {r:.3f}  {a}  ~  {b2}")
    print(f"FEL/FLAGGOR ({len(fel)}):")
    for f in fel:
        print("  ", f)


if __name__ == "__main__":
    sys.exit(main())
