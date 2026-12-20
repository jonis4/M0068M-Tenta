"""Fas 4: jämför de maskinläsbara svaren (svar[].maskinlasbart) med verifieringsskriptets utskrift.

Varje numeriskt löv i maskinlasbart räknas ut med sympy och letas upp bland alla tal som går att läsa
ur skriptets utskrift (relativ tolerans 1e-6). Löv med fria variabler kan inte jämföras så; de listas
för kontroll för hand. Läser bara, skriver inget.

Kör:  py verktyg/fas4/jamfor.py <uppgifts-id eller tillfälles-id> ...
"""
import json, re, subprocess, sys, os
from pathlib import Path
import sympy as sp
from sympy.logic.boolalg import Boolean

ROT = Path(__file__).resolve().parents[2]
DB = ROT / "databas"
TOL = 1e-6


def lov(x):
    if isinstance(x, (list, tuple)):
        for y in x:
            yield from lov(y)
    else:
        yield x


SYMB = []


def tal_i(text):
    """Alla tal som går att läsa ur utskriften: flyttal i klartext och sympy-uttryck mellan skiljetecken."""
    ut = set()
    for m in re.finditer(r"-?\d+\.\d+(?:e-?\d+)?|-?\d+", text):
        ut.add(float(m[0]))
    kandidater = set()
    for rad in text.splitlines():
        delar = re.split(r"=|~|jfr|:|;|\bmax\b|\bmin\b", rad)
        delar += [y for x in delar for y in re.split(r"\s{2,}", x)]
        delar += [y for x in delar for y in x.split()]
        for del_ in delar:
            del_ = del_.strip()
            kandidater.add(del_)
            # även kommaseparerade delar på yttersta nivån inom [] eller ()
            inre = del_.strip("[]() ")
            niva, start = 0, 0
            for i, c in enumerate(inre + ","):
                if c in "([":
                    niva += 1
                elif c in ")]":
                    niva -= 1
                elif c == "," and niva == 0:
                    kandidater.add(inre[start:i].strip())
                    start = i + 1
    for k in kandidater:
        if not k or len(k) > 400:
            continue
        try:
            v = sp.sympify(k, locals={"E": sp.E, "pi": sp.pi, "e": sp.E})
        except Exception:
            continue
        for x in lov(list(v) if isinstance(v, (sp.Tuple, list, tuple)) else [v]):
            try:
                if getattr(x, "free_symbols", None):
                    SYMB.append(x)
                    continue
                c = complex(sp.N(x, 30))
                if abs(c.imag) < 1e-12:
                    ut.add(c.real)
            except Exception:
                pass
    return ut


def kor(skript):
    p = ROT / skript
    r = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, encoding="utf-8", timeout=600,
                       cwd=p.parent, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    return r.stdout


def jamfor(uid):
    r = json.loads((DB / "uppgifter" / f"{uid}.json").read_text(encoding="utf-8"))
    rader = []
    if not r["svar"]:
        return [(uid, "-", "inga svar ännu")]
    skript = r["verifiering"]["skript"]
    SYMB.clear()
    tal = tal_i(kor(skript)) if skript else set()
    if r["kategori"] == "ai-genererad":
        tal |= tal_i(kor(f"verifiering/ai/kontroll_{uid[3]}.py")) if (ROT / f"verifiering/ai/kontroll_{uid[3]}.py").is_file() else set()
    for s in r["svar"]:
        d = s["del"] or "-"
        if s["maskinlasbart"] is None:
            rader.append((uid, d, "inget maskinläsbart svar (kontrolleras för hand)"))
            continue
        v = sp.sympify(s["maskinlasbart"], locals={"E": sp.E})
        for x in lov(list(v) if isinstance(v, (sp.Tuple, list, tuple)) else [v]):
            if isinstance(x, sp.Equality):
                x = x.lhs - x.rhs
            if getattr(x, "free_symbols", None):
                namn = {str(a): a for a in x.free_symbols}
                hit = False
                for c in SYMB:
                    try:
                        c2 = c.lhs - c.rhs if isinstance(c, sp.Equality) else c
                        c2 = c2.subs({a: namn[str(a)] for a in c2.free_symbols if str(a) in namn})
                        if c2.free_symbols <= x.free_symbols and (sp.simplify(x - c2) == 0 or sp.simplify(x + c2) == 0 and isinstance(s["maskinlasbart"], str) and s["maskinlasbart"].startswith("Eq")):
                            hit = True
                            break
                    except Exception:
                        pass
                rader.append((uid, d, f"{'OK ' if hit else 'SYMB'} {x} ({'symboliskt lika med utskriften' if hit else 'kontrolleras för hand'})"))
                continue
            if isinstance(x, (bool, Boolean)):
                rader.append((uid, d, f"ja/nej: {x} (kontrolleras för hand)"))
                continue
            val = complex(sp.N(x, 30)).real
            ok = any(abs(val - t) <= TOL * max(1.0, abs(val)) for t in tal)
            rader.append((uid, d, f"{'OK ' if ok else 'SAKNAS'} {x} = {val:.10g}"))
    return rader


if __name__ == "__main__":
    ids = []
    for a in sys.argv[1:]:
        if (DB / "tillfallen" / f"{a}.json").is_file():
            m = sorted((p.stem for p in (DB / "uppgifter").glob(f"{a}_u*.json")), key=lambda s: int(s.rsplit("_u", 1)[1]))
            ids += m
        else:
            ids.append(a)
    n_ok = n_fel = n_hand = 0
    for uid in ids:
        for u, d, t in jamfor(uid):
            print(f"{u:32} {d:2} {t}")
            n_ok += t.startswith("OK")
            n_fel += t.startswith("SAKNAS")
            n_hand += "för hand" in t
    print(f"\n{n_ok} löv hittade i skriptens utskrift, {n_fel} saknas, {n_hand} kontrolleras för hand.")
