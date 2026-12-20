"""Fas 4: visar allt som behövs för att berika en uppgift (läser bara, skriver inget).

Kör:  py verktyg/fas4/visa.py <uppgifts-id eller tillfälles-id> [--skript]
      --skript kör också verifieringsskriptet och visar utskriften.
"""
import json, subprocess, sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
DB = ROT / "databas"


def ladda(p):
    return json.loads(p.read_text(encoding="utf-8"))


def visa(uid, skript):
    r = ladda(DB / "uppgifter" / f"{uid}.json")
    u = r["uppgift"]
    print("=" * 100)
    print(f"{uid}   poäng {r['poang']}   kategori {r['kategori']}   att_gora {r['att_gora']}")
    print(f"titel: {r['titel']!r}   kort: {r['kort']!r}")
    if u["deluppgifter"]:
        print("--- ingress:\n" + (u["ingress_md"] or ""))
        for d in u["deluppgifter"]:
            print(f"--- del {d['del']} ({d['poang']} p):\n{d['text_md']}")
        if u["avslutning_md"]:
            print("--- avslutning:\n" + u["avslutning_md"])
    else:
        print("--- uppgift:\n" + u["text_md"])
    print("--- lösning (" + str(r["losning"]["form"]) + ", " + str(r["losning"]["kallor"]) + "):\n" + (r["losning"]["text_md"] or "(ingen)"))
    for f in r["figurer"]:
        print(f"--- figur {f['id']} ({f['plats']}, del {f['del']}, {f['kalla']}, status {f['status']}):\n  ankare: {f['ankare'][:200]}\n  beskrivning: {f['beskrivning_md']}")
    fa = r["forra_analysen"]
    print("--- förra analysen:", json.dumps(fa, ensure_ascii=False))
    k = r["klassificering"]
    print("--- klassificering: typer", k["uppgiftstyper"], "moment", k["kursplanmoment"], "knep", k["knep"],
          "kapitel_kursverktyget", k["kapitel_kursverktyget"], "kapitel", [(c["id"], c["roll"]) for c in k["kapitel"]])
    print("--- bok:", json.dumps(r["bok"], ensure_ascii=False))
    print("--- analys:\n" + (r["analys_md"] or ""))
    print("--- verifiering:", r["verifiering"]["metod_md"])
    if r["kopia"] or r.get("kopierad_till"):
        print("--- kopia:", r["kopia"], r.get("kopierad_till"))
    if r["anmarkningar"] or r["osakert"]:
        print("--- anmärkningar:", json.dumps(r["anmarkningar"], ensure_ascii=False), "osäkert:", json.dumps(r["osakert"], ensure_ascii=False))
    if r["ai"]:
        print("--- ai:", json.dumps(r["ai"], ensure_ascii=False)[:1500])
    if skript and r["verifiering"]["skript"]:
        p = ROT / r["verifiering"]["skript"]
        try:
            ut = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, encoding="utf-8",
                                timeout=300, cwd=p.parent, env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
            print("--- skriptets utskrift:\n" + ut.stdout[-4000:] + (("\nSTDERR: " + ut.stderr[-1500:]) if ut.returncode else ""))
        except subprocess.TimeoutExpired:
            print("--- skriptet tog över 300 s")


if __name__ == "__main__":
    skript = "--skript" in sys.argv
    for a in [a for a in sys.argv[1:] if not a.startswith("--")]:
        if (DB / "tillfallen" / f"{a}.json").is_file():
            ids = sorted(p.stem for p in (DB / "uppgifter").glob(f"{a}_u*.json"))
            ids.sort(key=lambda s: int(s.rsplit("_u", 1)[1]))
        else:
            ids = [a]
        for uid in ids:
            visa(uid, skript)
