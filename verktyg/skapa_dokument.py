"""Fas 2 – bygger databas/dokument.json: ett register över alla källdokument.

Typ, ursprung och kopior är hämtade ur kallmaterial/INVENTERING.md (förra projektets fas 0, godkänd).
Sidantal räknas med PyMuPDF. sha256 räknas på filerna i kallmaterial/.
Kör:  py verktyg/skapa_dokument.py
"""

import hashlib
import json
from pathlib import Path

import pymupdf

ROT = Path(__file__).resolve().parent.parent
K = ROT / "kallmaterial"

PS4S = "Övningar/PS4; sammanfattning, uppgifter och svar [2-on-1 Adobe]"
PS5S = "Övningar/PS5; sammanfattning, uppgifter och svar [2-on-1]"

# (id, fil utan ändelse, typ, ursprung, kopia_av, beskrivning)
DOK = [
    ("M0068M_maj_26", "tentor/M0068M_maj_26", "tenta+losningar", "klassrum", None, "M0068M 2026-05-29: uppgifter (s. 1–2) och Strömbergs handskrivna lösningar (s. 3–15)."),
    ("2026-05-29_M0055M", "tentor/2026-05-29 M0055M", "tenta", "LTU-arkiv", "M0068M_maj_26", "Digital version av 2026-05-29 (sidhuvud M0055M). Samma uppgifter som M0068M_maj_26; har dessutom M0072M-alternativet till uppgift 6 (s. 2)."),
    ("M0068M_tenta", "tentor/M0068M_tenta", "tenta", "klassrum", None, "M0068M 2026-08-27: uppgifterna."),
    ("M0055M", "tentor/M0055M", "tenta", "LTU-arkiv", "M0068M_tenta", "2026-08-27 från LTU-arkivet, med försättsblad (kurskoder, jourhavande lärare, betygsgränser)."),
    ("scan_strom_2026-09-16-10-53-54", "tentor/scan_strom_2026-09-16-10-53-54", "losningar", "klassrum", None, "Handskrivna lösningar till M0068M 2026-08-27."),
    ("M0068M_tenta-1", "tentor/M0068M_tenta-1", "tenta", "klassrum", None, "M0068M 2026-10-20: uppgifterna."),
    ("M0055M_okt_26", "tentor/M0055M_okt_26", "tenta", "LTU-arkiv", "M0068M_tenta-1", "2026-10-20 från LTU-arkivet, med försättsblad."),
    ("M0068M_tentamen_2026-10-20_losningsforslag", "tentor/M0068M_tentamen_2026-10-20_losningsforslag", "losningar", "klassrum", None, "Maskinskrivet lösningsförslag till M0068M 2026-10-20 (troligen Fabricius)."),
    ("M0055M_260113", "tentor/M0055M 260113", "tenta", "LTU-arkiv", None, "M0055M 2026-01-13. Ingen lösning finns."),
    ("tenta240109_losn", "tentor/tenta240109_losn", "tenta+losningar", "klassrum", None, "M0055M 2024-01-09 med handskrivet lösningsförslag."),
    ("tenta240314_svar", "tentor/tenta240314_svar", "tenta+losningar", "klassrum", None, "M0055M 2024-03-14 med korta svar (endast svar)."),
    ("tenta240528_losn", "tentor/tenta240528_losn", "tenta+losningar", "klassrum", None, "M0055M 2024-05-28 med handskrivet lösningsförslag."),
    ("tenta240829_losn", "tentor/tenta240829_losn", "tenta+losningar", "klassrum", None, "M0055M 2024-08-29 med handskrivet lösningsförslag."),
    ("tenta241023_svar", "tentor/tenta241023_svar", "tenta+losningar", "klassrum", None, "M0055M 2024-10-23 med svar och lösningsskisser."),
    ("tenta250114_losn", "tentor/tenta250114_losn", "tenta+losningar", "klassrum", None, "M0055M 2025-01-14 med handskrivet lösningsförslag."),
    ("tenta250313_svar", "tentor/tenta250313_svar", "tenta+losningar", "klassrum", None, "M0055M 2025-03-13 med svar och lösningsskisser."),
    ("tenta250528_losn", "tentor/tenta250528_losn", "tenta+losningar", "klassrum", None, "M0055M 2025-05-28 med handskrivet lösningsförslag."),
    ("tenta250828_losn", "tentor/tenta250828_losn", "tenta+losningar", "klassrum", None, "M0055M 2025-08-28 med handskrivet lösningsförslag (klassrummet listar datumet som 2025-08-20)."),
    ("tenta251021_svar", "tentor/tenta251021_svar", "tenta+losningar", "klassrum", None, "M0055M 2025-10-21 med svar och lösningsskisser."),
    ("tenta260312_losn", "tentor/tenta260312_losn", "tenta+losningar", "klassrum", None, "M0055M 2026-03-12 med handskrivet lösningsförslag."),
    ("PS1", "Övningar/PS1", "seminarium", "klassrum", None, "Problemseminarium 1: uppgifter."),
    ("PS1_svar", "Övningar/PS1_svar", "seminarium-svar", "klassrum", None, "Problemseminarium 1: lösningsförslag."),
    ("PS2", "Övningar/PS2", "seminarium", "klassrum", None, "Problemseminarium 2: uppgifter."),
    ("PS2_svar", "Övningar/PS2_svar", "seminarium-svar", "klassrum", None, "Problemseminarium 2: lösningsförslag."),
    ("PS3a", "Övningar/PS3a", "seminarium", "klassrum", None, "Problemseminarium 3a: uppgifter."),
    ("PS3a_svar", "Övningar/PS3a_svar", "seminarium-svar", "klassrum", None, "Problemseminarium 3a: lösningsförslag."),
    ("PS3b", "Övningar/PS3b", "seminarium", "klassrum", None, "Problemseminarium 3b: uppgifter."),
    ("PS3b_svar", "Övningar/PS3b_svar", "seminarium-svar", "klassrum", None, "Problemseminarium 3b: lösningsförslag."),
    ("PS4", "Övningar/PS4", "seminarium", "klassrum", None, "Problemseminarium 4: uppgifter."),
    ("PS4_sammanfattning", PS4S, "seminarium-sammanfattning", "klassrum", None, "Problemseminarium 4: sammanfattning, uppgifter och lösningsförslag (2 sidor per ark; sidor anges som 'ark N V/H')."),
    ("PS5", "Övningar/PS5", "seminarium", "klassrum", None, "Problemseminarium 5: uppgifter."),
    ("PS5_sammanfattning", PS5S, "seminarium-sammanfattning", "klassrum", None, "Problemseminarium 5: sammanfattning, uppgifter och lösningsförslag (2 sidor per ark)."),
]
AI = [
    ("tenta_A", "tenta_A", "ai-tenta", "Övningstenta A (huvudprognos, följer okt 2026 plats för plats)."),
    ("tenta_B", "tenta_B", "ai-tenta", "Övningstenta B (följer maj 2026)."),
    ("tenta_C", "tenta_C", "ai-tenta", "Övningstenta C (följer aug 2026)."),
    ("losning_A", "losning_A", "ai-losning", "Lösningsförslag till övningstenta A."),
    ("losning_B", "losning_B", "ai-losning", "Lösningsförslag till övningstenta B."),
    ("losning_C", "losning_C", "ai-losning", "Lösningsförslag till övningstenta C."),
    ("motivering", "motivering", "ai-motivering", "Motivering till de tre AI-tentorna: principer, mall och belägg per uppgift, täckning, osäkerheter, ändringslogg."),
]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    poster = []
    for id_, stam, typ, urspr, kopia, besk in DOK:
        pdf = K / (stam + ".pdf")
        md = K / (stam.replace("tentor/", "tentor optimerade/").replace("Övningar/", "Övningar optimerade/") + ".md")
        assert pdf.is_file() and md.is_file(), stam
        with pymupdf.open(pdf) as d:
            sidor = d.page_count
        poster.append({"id": id_, "fil": pdf.relative_to(K).as_posix(), "sha256": sha(pdf), "typ": typ, "ursprung": urspr,
                       "sidor": sidor, "konverterad": md.relative_to(K).as_posix(), "konverterad_sha256": sha(md),
                       "beskrivning": besk, "kopia_av": kopia})
    G = K / "genererade-tentor"
    for id_, stam, typ, besk in AI:
        md, pdf = G / (stam + ".md"), G / (stam + ".pdf")
        assert md.is_file() and pdf.is_file(), stam
        poster.append({"id": id_, "fil": md.relative_to(K).as_posix(), "sha256": sha(md), "typ": typ, "ursprung": "genererad",
                       "sidor": None, "konverterad": None, "konverterad_sha256": None,
                       "beskrivning": besk + f" Källan är .md-filen; {pdf.name} är en utskrift av den.", "kopia_av": None})
    for b in "ABC":
        p = G / "verifiering" / f"kontroll_{b}.py"
        poster.append({"id": f"kontroll_{b}", "fil": p.relative_to(K).as_posix(), "sha256": sha(p), "typ": "ai-kontrollskript",
                       "ursprung": "genererad", "sidor": None, "konverterad": None, "konverterad_sha256": None,
                       "beskrivning": f"Självständigt kontrollskript för övningstenta {b} (sympy/scipy).", "kopia_av": None})
    p = K / "Boken.md"
    poster.append({"id": "Boken", "fil": "Boken.md", "sha256": sha(p), "typ": "bok", "ursprung": "bok", "sidor": None,
                   "konverterad": None, "konverterad_sha256": None,
                   "beskrivning": "R. A. Adams & C. Essex, Calculus: A Complete Course, 10:e uppl. (Pearson 2021), som .md. Saknar original-pdf.", "kopia_av": None})
    ids = [x["id"] for x in poster]
    assert len(ids) == len(set(ids))
    obj = {"schemaversion": 1, "beskrivning": "Register över alla källdokument i kallmaterial/. Typ, ursprung och kopior enligt kallmaterial/INVENTERING.md.", "poster": poster}
    (ROT / "databas" / "dokument.json").write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"databas/dokument.json: {len(poster)} dokument")


if __name__ == "__main__":
    main()
