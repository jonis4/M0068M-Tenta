"""Mutationstest av verktyg/validera.py: varje mutation ska ge minst ett FEL. Kör: py verktyg/test_validera.py"""
import json, os, shutil, subprocess, sys
from pathlib import Path
import tempfile
ROT = Path(__file__).resolve().parent.parent; SP = Path(tempfile.mkdtemp())
def kor(db):
    env = dict(os.environ, DATABAS=str(db), PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, str(ROT/"verktyg/validera.py"), "--delvis"], env=env, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, [l for l in r.stdout.splitlines() if "FEL:" in l]
U4 = "uppgifter/M0068M_2026-05-29_u4.json"; PS = "uppgifter/M0068M_seminarie_PS4_u5.json"; AI = "uppgifter/AI_A_u5.json"; M55="uppgifter/M0055M_2024-03-14_u2.json"
def m(fil, f):
    def g(db):
        p = db/fil; r = json.loads(p.read_text(encoding="utf-8")); f(r); p.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
    return g
mut = {
 "ändrad siffra i uppgiftstexten": m(U4, lambda r: r["uppgift"].__setitem__("text_md", r["uppgift"]["text_md"].replace("13", "14", 1))),
 "ändrad siffra i lösningen": m(U4, lambda r: r["losning"].__setitem__("text_md", r["losning"]["text_md"].replace("262", "162"))),
 "deluppgiftstext ändrad": m(U4, lambda r: r["uppgift"]["deluppgifter"][0].__setitem__("text_md", "Beräkna volymen av $D$. (2 p)")),
 "delpoäng fel": m(U4, lambda r: r["uppgift"]["deluppgifter"][1].__setitem__("poang", 3)),
 "officiellt svar ej ordagrant": m(U4, lambda r: r["svar"][1].__setitem__("officiellt_md", r"$\frac{162\pi}{5}$")),
 "avviker utan AV": m(U4, lambda r: r["svar"][1].__setitem__("avvikelser", [])),
 "okänt knep": m(U4, lambda r: r["klassificering"]["knep"].append("pahittat-knep")),
 "okänt kapitel": m(U4, lambda r: r["klassificering"]["kapitel"].append({"id": "99.9", "roll": "ocksa", "delar": [], "motivering": "påhittat kapitel"})),
 "två huvudkapitel": m(U4, lambda r: r["klassificering"]["kapitel"][1].__setitem__("roll", "huvud")),
 "inget huvudkapitel": m(U4, lambda r: r["klassificering"]["kapitel"][0].__setitem__("roll", "ocksa")),
 "deluppgift utan kapitel": m(PS, lambda r: r["klassificering"].__setitem__("kapitel", [{"id": "16.4", "roll": "huvud", "delar": ["a"], "motivering": "bara (a)"}])),
 "kapitel för del som inte finns": m(PS, lambda r: r["klassificering"]["kapitel"][1].__setitem__("delar", ["d"])),
 "kurs.json-kapitel saknas för Strömberg": m(U4, lambda r: r["klassificering"].__setitem__("kapitel_kursverktyget", None)),
 "saknad figur": m(U4, lambda r: r["figurer"].pop()),
 "tillagd figur utan källsida": m("uppgifter/M0068M_seminarie_PS1_u2.json", lambda r: r["figurer"][0]["kalla"].__setitem__("sidor", None)),
 "figurrad utan figur (ankare blir null)": m(U4, lambda r: r["figurer"][0].__setitem__("ankare", None)),
 "svar saknas för del": m(PS, lambda r: r["svar"].pop()),
 "kopia inte synlig": m(PS, lambda r: r.__setitem__("anmarkningar", [a for a in r["anmarkningar"] if a["typ"] != "kopia"])),
 "AI-motivering ej ordagrann": m(AI, lambda r: r["ai"].__setitem__("knep_md", r["ai"]["knep_md"] + " x")),
 "styrtecken (\\f från \\frac)": m(M55, lambda r: r.__setitem__("titel", "Kritiska punkter \frac")),
 "okänd svarsform": m(M55, lambda r: r["svar"][0]["svarsform"].append("okand")),
 "att_gora stämmer inte": m(M55, lambda r: r.__setitem__("att_gora", [] if r["att_gora"] else ["svarighet"])),  # databasen är komplett sedan fas 5, så mutationen påstår att något återstår
 "kort ej ur kurs.json": m(U4, lambda r: r.__setitem__("kort", "Volym och massa (trippelintegral)")),
 "kopia pekar inte tillbaka": m("uppgifter/M0055M_2025-05-28_u6.json", lambda r: r["kopia"].__setitem__("kopierad_till", [])),
 "AV-anmärkning borttagen": m(U4, lambda r: r.__setitem__("anmarkningar", [a for a in r["anmarkningar"] if a["avvikelse"] != "AV-1"])),
 "M0072M-text ändrad": m("uppgifter/M0072M_2026-05-29_u6.json", lambda r: r["uppgift"].__setitem__("text_md", r["uppgift"]["text_md"].replace("tredimensionella", "tvådimensionella"))),
 "tillfälle: fel totalpoäng": m("tillfallen/M0055M_2024-01-09.json", lambda r: r.__setitem__("totalpoang", 31)),
}
kod, f = kor(ROT/"databas")
print("Orörd databas:", "OK (0 fel)" if kod == 0 else f"FEL {f}")
alla = True
for namn, fn in mut.items():
    db = SP/"mutdb"; shutil.rmtree(db, ignore_errors=True); shutil.copytree(ROT/"databas", db); fn(db)
    kod, f = kor(db)
    ok = kod == 1 and f
    alla &= bool(ok)
    print(f"{'FÅNGAD ' if ok else 'MISSAD!'} {namn}: {f[0].strip()[:110] if f else ''}")
shutil.rmtree(SP/"mutdb", ignore_errors=True)
print("ALLA MUTATIONER FÅNGADE" if alla else "MINST EN MUTATION MISSADES")
