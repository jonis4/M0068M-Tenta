"""Fas 6, steg 3b: jämför svar[].maskinlasbart med verifieringsskriptens SPARADE utdata (verifiering/utdata/).

Talen läses ur utdatan på samma sätt som i fas 4 (verktyg/fas4/jamfor.py: tal_i). Nytt här:
  - utdatan läses från filerna som kor_skript.py sparade, så jämförelsen gäller exakt den körningen
  - för varje löv som saknas ges automatiska ledtrådar: närmaste tal i utdatan (relativt fel) och,
    för vektorer, om utdatan har en parallell vektor (multipel)
  - varje löv som saknas MÅSTE ha en förklaring i verktyg/fas6/forklaringar.json; en förklaring som
    inte längre motsvarar ett saknat löv är också ett fel (inaktuell)
Löv som inte kan jämföras automatiskt (inget maskinläsbart svar, ja/nej, fria variabler som inte
återfinns) listas; de läses i steg 6 (andra granskningen av varje svar).

Kör:  py verktyg/fas6/jamfor6.py      skriver verktyg/fas6/ut/jamfor6.txt, felkod 1 om något är oförklarat
"""
import json, re, sys
from pathlib import Path
import sympy as sp
from sympy.logic.boolalg import Boolean

ROT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROT / "verktyg" / "fas4"))
import jamfor as J  # noqa: E402  (tal_i, lov, SYMB, TOL)

DB = ROT / "databas"
UTD = ROT / "verifiering" / "utdata"
FORKL = ROT / "verktyg" / "fas6" / "forklaringar.json"


def utdata(r):
    """Utdatan som kor_skript.py sparade för postens skript (AI-skripten heter ai_<namn>.txt)."""
    filer = set()
    if r["verifiering"]["skript"]:
        p = Path(r["verifiering"]["skript"])
        filer.add(f"ai_{p.stem}" if p.parent.name == "ai" else p.stem)
    if r["kategori"] == "ai-genererad":
        filer.add(f"ai_kontroll_{r['id'][3]}")
    return "\n".join((UTD / f"{f}.txt").read_text(encoding="utf-8") for f in sorted(filer))


VEKTOR = re.compile(r"[\(\[]([^()\[\]]*(?:,[^()\[\]]*)+)[\)\]]")


def vektorer(text):
    ut = []
    for m in VEKTOR.finditer(text):
        try:
            v = [complex(sp.N(sp.sympify(x.strip(), locals={"E": sp.E, "pi": sp.pi}), 30)).real for x in m[1].split(",")]
            ut.append(v)
        except Exception:
            pass
    return ut


def parallell(a, b):
    if len(a) != len(b) or not any(abs(x) > 1e-12 for x in b):
        return None
    i = max(range(len(b)), key=lambda k: abs(b[k]))
    if abs(a[i]) < 1e-12:
        return None
    k = b[i] / a[i]
    return k if all(abs(b[j] - k * a[j]) <= 1e-6 * max(1, abs(b[j])) for j in range(len(a))) else None


def jamfor(uid):
    r = json.loads((DB / "uppgifter" / f"{uid}.json").read_text(encoding="utf-8"))
    text = utdata(r)
    J.SYMB.clear()
    tal = J.tal_i(text)
    vek = vektorer(text)
    ut = []
    for s in r["svar"]:
        d = s["del"] or "-"
        if s["maskinlasbart"] is None:
            ut.append((uid, d, "HAND", "inget maskinläsbart svar", ""))
            continue
        v = sp.sympify(s["maskinlasbart"], locals={"E": sp.E})
        hela = list(v) if isinstance(v, (sp.Tuple, list, tuple)) else [v]
        hela_tal = None
        try:
            hela_tal = [complex(sp.N(x, 30)).real for x in hela]
        except Exception:
            pass
        for x in J.lov(hela):
            if isinstance(x, sp.Equality):
                x = x.lhs - x.rhs
            if getattr(x, "free_symbols", None):
                namn = {str(a): a for a in x.free_symbols}
                hit = False
                for c in J.SYMB:
                    try:
                        c2 = c.lhs - c.rhs if isinstance(c, sp.Equality) else c
                        c2 = c2.subs({a: namn[str(a)] for a in c2.free_symbols if str(a) in namn})
                        if c2.free_symbols <= x.free_symbols and (sp.simplify(x - c2) == 0 or (sp.simplify(x + c2) == 0 and str(s["maskinlasbart"]).startswith("Eq"))):
                            hit = True
                            break
                    except Exception:
                        pass
                ut.append((uid, d, "OK" if hit else "HAND", str(x), "symboliskt lika med utdatan" if hit else "fria variabler"))
                continue
            if isinstance(x, (bool, Boolean)):
                ut.append((uid, d, "HAND", str(x), "ja/nej"))
                continue
            val = complex(sp.N(x, 30)).real
            if any(abs(val - t) <= J.TOL * max(1.0, abs(val)) for t in tal):
                ut.append((uid, d, "OK", str(x), f"= {val:.10g}"))
                continue
            led = []
            nara = min(tal, key=lambda t: abs(t - val), default=None)
            if nara is not None:
                led.append(f"närmaste tal i utdatan {nara:.10g} (relativt fel {abs(nara - val) / max(1e-300, abs(val)):.1e})")
            if hela_tal and len(hela_tal) > 1:
                for w in vek:
                    k = parallell(hela_tal, w)
                    if k is not None:
                        led.append(f"utdatan har den parallella vektorn {w} = {k:.6g} × svaret")
                        break
            ut.append((uid, d, "SAKNAS", str(x), f"= {val:.10g}; " + "; ".join(led)))
    return ut


if __name__ == "__main__":
    ids = sorted(p.stem for p in (DB / "uppgifter").glob("*.json") if not p.stem.startswith("M0072M_"))
    rader = [x for uid in ids for x in jamfor(uid)]
    forkl = json.loads(FORKL.read_text(encoding="utf-8"))["poster"] if FORKL.is_file() else []
    nyckel = {(f["id"], f["del"], f["lov"]): f for f in forkl}
    saknas = [(u, d, l) for u, d, st, l, _ in rader if st == "SAKNAS"]
    oforklarade = [k for k in saknas if k not in nyckel]
    inaktuella = [k for k in nyckel if k not in set(saknas)]
    n = {st: sum(1 for x in rader if x[2] == st) for st in ("OK", "SAKNAS", "HAND")}
    rapport = [f"{u:32} {d:2} {st:6} {l}  {info}" + (f"\n{'':42}FÖRKLARING: {nyckel[(u, d, l)]['forklaring']}" if (u, d, l) in nyckel else "")
               for u, d, st, l, info in rader]
    sammanf = [f"{len(ids)} uppgifter, {sum(n.values())} löv: {n['OK']} hittade i utdatan, {n['SAKNAS']} saknas "
               f"({len(saknas) - len(oforklarade)} förklarade, {len(oforklarade)} oförklarade), {n['HAND']} kan inte jämföras automatiskt (läses i steg 6).",
               f"Inaktuella förklaringar: {len(inaktuella)}"]
    (ROT / "verktyg" / "fas6" / "ut" / "jamfor6.txt").write_text("\n".join(rapport + [""] + sammanf) + "\n", encoding="utf-8")
    for u, d, st, l, info in rader:
        if st == "SAKNAS" and (u, d, l) not in nyckel:
            print(f"OFÖRKLARAT {u} {d} {l} {info}")
    for k in inaktuella:
        print(f"INAKTUELL förklaring {k}")
    print("\n".join(sammanf))
    sys.exit(1 if oforklarade or inaktuella else 0)
