"""Skriver KAPITEL_JAMFORELSE.md: databasens kapitel för Thomas uppgifter jämförda med kursverktygets kurs.json.
Kör efter importen:  py verktyg/kapitel_jamforelse.py"""
import json
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
rader, skillnader, ej_klara = [], 0, 0
for p in sorted((ROT / "databas" / "uppgifter").glob("M0068M_2026-*.json")):
    r = json.loads(p.read_text(encoding="utf-8"))
    kv = r["klassificering"]["kapitel_kursverktyget"]
    kap = r["klassificering"]["kapitel"]
    if not kap:
        ej_klara += 1
        rader.append(f"| {r['id']} | {', '.join(kv)} | *(inte bedömt ännu)* | | |")
        continue
    db = [c["id"] for c in kap]
    huvud = next(c["id"] for c in kap if c["roll"] == "huvud")
    extra = [c for c in kap if c["id"] not in kv]
    saknas = [k for k in kv if k not in db]
    status = "samma" if not extra and not saknas else "**skiljer**"
    skillnader += status != "samma"
    kommentar = "; ".join([f"+{c['id']}: {c['motivering']}" for c in extra] + [f"−{k}: finns i kurs.json men inte i databasen" for k in saknas])
    rader.append(f"| {r['id']} | {', '.join(kv)} | {', '.join(db)} (huvud {huvud}) | {status} | {kommentar} |")
ut = ["# Kapitel: databasen jämförd med kursverktyget", "",
      "Genererad av `verktyg/kapitel_jamforelse.py`. `kurs.json` läses men ändras aldrig. Jonatan avgör varje skillnad (plan.md fas 4c).", "",
      f"Thomas uppgifter: {len(rader)}. Bedömda: {len(rader) - ej_klara}. Med skillnad: {skillnader}.", "",
      "| Uppgift | kurs.json | Databasen | | Skillnad och motivering |", "|---|---|---|---|---|"] + rader
(ROT / "KAPITEL_JAMFORELSE.md").write_text("\n".join(ut) + "\n", encoding="utf-8")
print(f"{len(rader)} uppgifter, {skillnader} med skillnad, {ej_klara} ej bedömda")
