# Ritar uppgifternas figurer som SVG ur databasens rekonstruktioner (figurer[].rekonstruktion i dist/uppgiftsbank.json).
# Varje figur har en egen funktion nedan, skriven för hand ur rekonstruktionen och jämförd med PDF-sidan.
# Linjer och text ritas i en platshållarfärg som byts mot currentColor, fyllningar mot CSS-variabler,
# så att figuren följer sidans tema (ljust/mörkt).
#
#   py sida/figurer/rita.py          skriver sida/figurer/svg/<uppgift>__<figur>.svg och sida/figurer/figurer.js
#
# Kräver matplotlib och numpy. Källmaterialet ändras inte.
import json, re, io, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch

sys.stdout.reconfigure(encoding="utf-8")
ROT = Path(__file__).resolve().parent
UT = ROT / "svg"
plt.rcParams.update({"svg.fonttype": "none", "font.family": "sans-serif", "font.size": 11,
                     "svg.hashsalt": "tentasida"})

# Platshållarfärger (byts i SVG-texten)
LINJE = "#010203"   # -> currentColor (axlar, kanter, text)
FYLL = "#0a0b0c"    # -> var(--fig-fyll) (fyllda områden och kroppar)
KURVA = "#0d0e0f"   # -> var(--fig-linje) (figurens huvudkurva, i originalen oftast blå)
TYST = "#050607"    # -> var(--tyst)
BYTEN = {LINJE: "currentColor", FYLL: "var(--fig-fyll)", KURVA: "var(--fig-linje)", TYST: "var(--tyst)"}
MORK = "#1f1f1f"    # fast mörk färg: linjer ovanpå en färgskala (byts inte)

FIGURER = {}


def figur(uid, fid):
    def reg(f):
        FIGURER[uid + "/" + fid] = f
        return f
    return reg


def ny(b=4.2, h=3.2):
    fig = plt.figure(figsize=(b, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set_aspect("equal")
    return fig, ax


def var(ax, x, y, s, **kw):
    """Matematisk beteckning (x, y, E, γ): kursiv serif; blir KaTeX_Math i sidan."""
    kw.setdefault("color", LINJE); kw.setdefault("fontsize", 13)
    return ax.text(x, y, s, family="serif", style="italic", **kw)


def ord_(ax, x, y, s, **kw):
    """Vanlig text: sidans typsnitt."""
    kw.setdefault("color", LINJE); kw.setdefault("fontsize", 10)
    return ax.text(x, y, s, **kw)


def axlar(ax, x0, x1, y0, y1, xn="x", yn="y"):
    """Koordinataxlar med pilspetsar och namn vid spetsen."""
    stil = dict(arrowstyle="-|>,head_length=6,head_width=3", color=LINJE, lw=0.9, shrinkA=0, shrinkB=0)
    ax.add_patch(FancyArrowPatch((x0, 0), (x1, 0), **stil))
    ax.add_patch(FancyArrowPatch((0, y0), (0, y1), **stil))
    var(ax, x1, -0.04 * (y1 - y0), xn, ha="right", va="top")
    var(ax, -0.03 * (x1 - x0), y1, yn, ha="right", va="top")


# ---------------------------------------------------------------------------------------------
@figur("M0055M_2024-01-09_u2", "u1")
def ellips():
    # E: x^2 - 2xy + 2y^2 = 5 (exakt ur texten; når x = ±√10 ≈ 3,16 och y = ±√5 ≈ 2,24). Axlarna förlängda så att
    # hela ellipsen syns (rekonstruktionens utsnitt -3..3,2 är uppmätt i en skiss som inte är skalenlig).
    # Etiketten E inne i ellipsen med en pil mot dess övre högra del, som i originalet. Inga skalstreck.
    fig, ax = ny(4.0, 2.9)
    t = np.linspace(0, 2 * np.pi, 400)
    q = np.cos(t) ** 2 - 2 * np.cos(t) * np.sin(t) + 2 * np.sin(t) ** 2
    r = np.sqrt(5 / q)
    ax.plot(r * np.cos(t), r * np.sin(t), color=KURVA, lw=1.8)
    axlar(ax, -3.6, 3.9, -2.7, 2.8)
    ax.add_patch(FancyArrowPatch((1.25, 0.95), (2.45, 1.95), arrowstyle="-|>,head_length=5,head_width=2.5", color=KURVA, lw=0.9))
    var(ax, 0.9, 0.55, "E", color=KURVA)
    ax.set_xlim(-3.7, 4.0); ax.set_ylim(-2.8, 2.9)
    return fig


@figur("M0055M_2024-01-09_u5", "u1")
def tetraeder_i_kub():
    # Enhetskub som trådmodell, U = tetraedern (0,0,0), (0,0,1), (1,0,1), (0,1,1) (exakt ur texten).
    # Vyn som i PDF:en: z lodrätt, x snett nedåt höger, y snett uppåt höger (uppmätt på sidan, s. 4).
    # Kanten (0,0,0)-(0,1,1) ligger inne i den blå ytan och är tunn, som i originalet.
    P = lambda p: (np.array([0.92, -0.26]) * p[0] + np.array([0.62, 0.39]) * p[1] + np.array([0, 1.0]) * p[2])
    fig, ax = ny(3.2, 2.7)
    hörn = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    for a in hörn:
        for b in hörn:
            if a < b and sum(abs(i - j) for i, j in zip(a, b)) == 1:
                pa, pb = P(a), P(b)
                ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color=LINJE, lw=0.7)
    T = [(0, 0, 0), (0, 0, 1), (1, 0, 1), (0, 1, 1)]
    for i in range(4):
        sida = [P(T[j]) for j in range(4) if j != i]
        ax.add_patch(Polygon(sida, closed=True, facecolor=FYLL, edgecolor="none", alpha=0.45))
    for a, b in [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]:
        pa, pb = P(T[a]), P(T[b])
        ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color=LINJE, lw=1.2)
    pa, pb = P(T[0]), P(T[3])
    ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color=LINJE, lw=0.5)
    for p in T:
        q = P(p); ax.plot(q[0], q[1], "o", color=LINJE, ms=2.5)
    ax.set_xlim(-0.1, 1.65); ax.set_ylim(-0.4, 1.5)
    return fig


@figur("M0055M_2024-10-23_u3", "u1")
def nivakurvor_f():
    # f = (3x+4y)/(x^2+y^2+25) (exakt ur texten); utsnitt ungefär -10..10 (uppmätt), inga axlar.
    # Fylld konturplot blå (lägst) -> röd (högst), färgskala -0,4..0,4, prickar i (3,4) och (-3,-4).
    # Linjerna och prickarna är mörka i båda temana, eftersom de ligger på färgskalan.
    fig = plt.figure(figsize=(4.2, 3.5))
    ax = fig.add_axes([0.02, 0.03, 0.74, 0.94]); ax.set_axis_off(); ax.set_aspect("equal")
    x = np.linspace(-10, 10, 240); X, Y = np.meshgrid(x, x)
    F = (3 * X + 4 * Y) / (X ** 2 + Y ** 2 + 25)
    cf = ax.contourf(X, Y, F, levels=np.linspace(-0.5, 0.5, 41), cmap="jet")
    cf.set_rasterized(True)   # fyllningen som bild: SVG:n blir liten, linjerna förblir vektor
    ax.contour(X, Y, F, levels=np.linspace(-0.5, 0.5, 41), colors=MORK, linewidths=0.45)
    ax.plot([3, -3], [4, -4], "o", color=MORK, ms=3.5)
    cax = fig.add_axes([0.80, 0.1, 0.04, 0.8])
    cb = fig.colorbar(cf, cax=cax, ticks=np.round(np.arange(-0.4, 0.41, 0.1), 1))
    cb.solids.set_rasterized(True)
    cb.outline.set_edgecolor(LINJE); cb.outline.set_linewidth(0.5)
    cax.tick_params(colors=LINJE, labelsize=8, width=0.5)
    return fig


@figur("M0068M_2026-10-20_u6", "u1")
def ogla():
    # En godtycklig enkel sluten kurva i första kvadranten (bara en illustration). Formen följer originalet
    # (Jonatan 2026-12-20: med bucklorna): en topp till vänster, en svacka och en platå uppe till höger, en
    # utbuktning åt höger och en liten puckel uppåt mitt på undersidan. Punkterna är avlästa ur PDF-sidan
    # (110 dpi, origo ≈ (300, 827) px, 50 px per enhet) och förbundna med en sluten Catmull–Rom-kurva.
    px = [(330, 745), (338, 716), (360, 703), (384, 693), (405, 684), (424, 690), (438, 707), (458, 713), (484, 717),
          (496, 738), (501, 765), (495, 790), (480, 801), (460, 800), (442, 791), (425, 793), (402, 803), (374, 806),
          (346, 801), (332, 782)]
    P = np.array([((x - 300) / 50, (827 - y) / 50) for x, y in px])
    n = len(P)
    kurva = []
    for k in range(n):
        p0, p1, p2, p3 = P[(k - 1) % n], P[k], P[(k + 1) % n], P[(k + 2) % n]
        for s in np.linspace(0, 1, 24, endpoint=False):
            kurva.append(0.5 * (2 * p1 + (-p0 + p2) * s + (2 * p0 - 5 * p1 + 4 * p2 - p3) * s ** 2 + (-p0 + 3 * p1 - 3 * p2 + p3) * s ** 3))
    kurva.append(kurva[0])
    kurva = np.array(kurva)
    fig, ax = ny(4.4, 2.6)
    ax.plot(kurva[:, 0], kurva[:, 1], color=KURVA, lw=1.6)
    axlar(ax, -0.15, 4.6, -0.2, 3.3)
    var(ax, 4.08, 1.4, "γ", va="center", fontsize=12)
    ord_(ax, 4.25, 1.4, ", moturs orientering", va="center")
    ax.set_xlim(-0.3, 6.4); ax.set_ylim(-0.3, 3.4)
    return fig


# ---------------------------------------------------------------------------------------------
def till_svg(fig, nyckel):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.04, dpi=110)
    plt.close(fig)
    s = buf.getvalue()
    s = s[s.index("<svg"):]
    s = re.sub(r"<metadata>.*?</metadata>", "", s, flags=re.S)
    for a, b in BYTEN.items():
        s = s.replace(a, b).replace(a.upper(), b)
    # Typsnitt: beteckningar (kursiv serif) -> KaTeX_Math som sidan redan laddar, övrig text -> sidans typsnitt.
    s = re.sub(r"font-family: '?DejaVu Serif'?[^;\"]*", "font-family: KaTeX_Math, 'Times New Roman', serif", s)
    s = re.sub(r"font-family: '?DejaVu Sans'?[^;\"]*", "font-family: inherit", s)
    s = s.replace("font-style: italic", "font-style: normal")   # KaTeX_Math är redan kursiv
    # Bredd och höjd i pt -> låt CSS bestämma storleken, behåll proportionerna (viewBox finns).
    s = re.sub(r'<svg([^>]*?) width="[^"]*" height="[^"]*"', r'<svg\1', s, count=1)
    # Egna id per figur, så att flera figurer på samma sida inte delar id (clip-path m.m.).
    pre = re.sub(r"[^A-Za-z0-9]", "-", nyckel) + "-"
    s = re.sub(r'id="([^"]+)"', lambda m: 'id="' + pre + m.group(1) + '"', s)
    s = re.sub(r"url\(#([^)]+)\)", lambda m: "url(#" + pre + m.group(1) + ")", s)
    s = re.sub(r'xlink:href="#([^"]+)"', lambda m: 'xlink:href="#' + pre + m.group(1) + '"', s)
    s = re.sub(r"\n\s*", "\n", s)
    return s


def main():
    UT.mkdir(exist_ok=True)
    ut = {}
    for nyckel, f in FIGURER.items():
        s = till_svg(f(), nyckel)
        (UT / (nyckel.replace("/", "__") + ".svg")).write_text(s, encoding="utf-8")
        ut[nyckel] = s
    js = ("// Skapad av figurer/rita.py ur databasens rekonstruktioner. Ändra inte för hand.\n"
          "window.FIGURER = " + json.dumps(ut, ensure_ascii=False) + ";\n")
    (ROT / "figurer.js").write_text(js, encoding="utf-8")
    print(len(ut), "figurer ->", ROT / "figurer.js", f"({len(js) // 1024} kB)")


if __name__ == "__main__":
    main()
