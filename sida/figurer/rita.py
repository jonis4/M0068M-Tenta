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
# Thomas tentor (S9, omgång 1). Gemensamma hjälpare.
PI = np.pi


def pil(ax, p, q, color=LINJE, lw=0.9, ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch(tuple(p), tuple(q), arrowstyle="-|>,head_length=5,head_width=2.5", color=color,
                                 lw=lw, linestyle=ls, shrinkA=0, shrinkB=0, connectionstyle=f"arc3,rad={rad}"))


def linje(ax, pts, color=LINJE, lw=0.9, ls="-"):
    p = np.array(pts)
    ax.plot(p[:, 0], p[:, 1], color=color, lw=lw, ls=ls)


def yta(ax, pts, alpha=0.45):
    ax.add_patch(Polygon(np.array(pts), closed=True, facecolor=FYLL, edgecolor="none", alpha=alpha))


def punkt(ax, p, ms=4, color=LINJE):
    ax.plot(p[0], p[1], "o", color=color, ms=ms)


def ram(ax, x0, x1, y0, y1):
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)


def P3(x, y, z):
    """Vy som i originalens rymdskisser: z uppåt, y åt höger, x snett nedåt vänster."""
    x, y, z = np.broadcast_arrays(x, y, z)
    a, e = np.radians(28), np.radians(20)   # ortografisk: cirklar i vågräta plan blir liggande ellipser
    return np.stack([-np.sin(a) * x + np.cos(a) * y,
                     -np.sin(e) * (np.cos(a) * x + np.sin(a) * y) + np.cos(e) * z], axis=-1)


def axlar3(ax, x, y, z, neg=0.0):
    for slut, namn, dx, dy in (((x, 0, 0), "x", 0.12, -0.05), ((0, y, 0), "y", 0.1, -0.18), ((0, 0, z), "z", 0.12, -0.1)):
        start = P3(*(-neg * np.sign(np.array(slut))))
        e = P3(*slut)
        pil(ax, start, e)
        var(ax, e[0] + dx, e[1] + dy, namn)


def cirkel3(r, z, t0=0, t1=2 * PI, n=200):
    t = np.linspace(t0, t1, n)
    return P3(r * np.cos(t), r * np.sin(t), z + 0 * t)


# --- Tenta 29 maj 2026, uppgift 1: K: x^2 + 4y^2 <= 4, x >= 0 ----------------------------------
def halvellips(ax):
    t = np.linspace(-PI / 2, PI / 2, 200)
    return np.column_stack([2 * np.cos(t), np.sin(t)])


def streck_u1(ax):
    for y in (1, -1):
        linje(ax, [(-0.07, y), (0.07, y)])
    linje(ax, [(2, -0.07), (2, 0.07)])
    ord_(ax, -0.14, 1, "1", ha="right", va="center")
    ord_(ax, -0.14, -1, "−1", ha="right", va="center")
    ord_(ax, 2.08, -0.12, "2", ha="left", va="top")


@figur("M0068M_2026-05-29_u1", "l1")
def u1_omrade():
    fig, ax = ny(3.2, 2.9)
    b = halvellips(ax)
    yta(ax, b)
    linje(ax, b, KURVA, 1.8); linje(ax, [(0, -1), (0, 1)], KURVA, 1.8)
    axlar(ax, -0.4, 3.0, -1.45, 1.6); streck_u1(ax)
    pil(ax, (1.75, 1.3), (0.85, 0.35), rad=0.4); var(ax, 1.85, 1.3, "K", va="center")
    ram(ax, -0.5, 3.1, -1.5, 1.65)
    return fig


@figur("M0068M_2026-05-29_u1", "l2")
def u1_rand():
    fig, ax = ny(4.6, 2.9)
    linje(ax, halvellips(ax), KURVA, 1.8)
    linje(ax, [(0, -1), (0, 1)], LINJE, 2.2)
    axlar(ax, -0.9, 3.0, -1.45, 1.6); streck_u1(ax)
    pil(ax, (1.95, 1.2), (1.45, 0.72), KURVA); var(ax, 2.05, 1.22, "γ₁", color=KURVA, va="center")
    pil(ax, (-0.75, 0.2), (-0.04, 0.45)); var(ax, -0.8, 0.12, "γ₂", ha="right", va="center")
    ord_(ax, 2.7, 0.85, "∂K = γ₁ ∪ γ₂", va="center")
    ram(ax, -1.2, 4.3, -1.5, 1.65)
    return fig


@figur("M0068M_2026-05-29_u1", "l3")
def u1_punkter():
    fig, ax = ny(3.2, 2.9)
    b = halvellips(ax)
    yta(ax, b)
    linje(ax, b, KURVA, 1.6); linje(ax, [(0, -1), (0, 1)], KURVA, 1.6)
    axlar(ax, -0.5, 3.0, -1.45, 1.6); streck_u1(ax)
    linje(ax, [(1, -0.06), (1, 0.06)]); ord_(ax, 1, -0.12, "1", ha="center", va="top")
    for p in [(0, 1), (0, -1), (0, 0), (0.25, 0), (2, 0)]:
        punkt(ax, p, 5.5)
    pil(ax, (1.75, 1.3), (1.0, 0.45), rad=0.4); var(ax, 1.85, 1.3, "K", va="center")
    ram(ax, -0.55, 3.1, -1.5, 1.65)
    return fig


# --- uppgift 3: Y: z = x^2 + 4y^2 (ritad till z = 8), gamma, P = (2,0,4), n, v, w -----------------
@figur("M0068M_2026-05-29_u3", "l1")
def u3_skal():
    # Skålen och riktningarna räknade ur ekvationerna, z hopträngd (faktor 0,55). Vektorerna är kortade till
    # samma längd (bara riktningen visas). OBS: originalets skiss ritar n åt motsatt håll mot (-4,0,1).
    fig, ax = ny(4.6, 4.4)
    k = 0.55

    def Q(x, y, z):
        return P3(x, y, k * np.asarray(z))

    t = np.linspace(0, 2 * PI, 400)
    for z, lw in ((8, 1.4), (4, 0.7), (1.5, 0.6)):
        linje(ax, Q(np.sqrt(z) * np.cos(t), np.sqrt(z) / 2 * np.sin(t), z + 0 * t), KURVA, lw)
    # konturen: för varje z den punkt som ligger längst åt vänster och höger i bilden
    zs = np.linspace(0, 8, 120)
    for val in (np.argmin, np.argmax):
        kant = []
        for z in zs:
            p = Q(np.sqrt(z) * np.cos(t), np.sqrt(z) / 2 * np.sin(t), z + 0 * t)
            kant.append(p[val(p[:, 0])])
        linje(ax, kant, KURVA, 1.4)
    axlar3(ax, 4.6, 3.8, 6.4)
    linje(ax, [Q(2, -0.0, 0) + (-0.08, 0.05), Q(2, 0, 0) + (0.08, -0.05)]); ord_(ax, *(Q(2, 0, 0) + (-0.12, 0.08)), "2", ha="right")
    tt = np.linspace(0.82, 1.18, 60)
    linje(ax, Q(2 * tt * np.cos(PI * tt), tt * np.sin(PI * tt), 4 * tt ** 2), LINJE, 1.8)
    p = np.array([2.0, 0.0, 4.0])
    o = Q(*p)
    for v, namn, langd, dx, dy, col in (((-4, 0, 1), "n", 1.5, 0.08, 0.06, LINJE), ((-2, PI, -8), "v", 1.9, 0.1, -0.12, LINJE),
                                        ((-PI, -34, -4 * PI), "w", 1.9, -0.28, -0.05, KURVA)):
        d = Q(*(p + np.array(v))) - o
        e = o + d / np.linalg.norm(d) * langd
        pil(ax, o, e, col, 1.3)
        var(ax, e[0] + dx, e[1] + dy, namn, color=col)
        linje(ax, [e + (dx + 0.0, dy + 0.34), e + (dx + 0.17, dy + 0.34)], col, 0.8)
    punkt(ax, o, 5)
    var(ax, o[0] + 0.1, o[1] - 0.34, "P")
    var(ax, *(Q(2 * 1.18 * np.cos(PI * 1.18), 1.18 * np.sin(PI * 1.18), 4 * 1.18 ** 2) + (-0.3, 0.02)), "γ")
    pil(ax, (2.35, 1.0), tuple(Q(0, 1.0, 4) + (0.02, -0.15))); var(ax, 2.45, 0.9, "Y", color=KURVA)
    ax.relim(); ax.autoscale_view()
    ram(ax, -3.3, 4.2, -2.5, 6.9 * 1.0)
    return fig


# --- uppgift 4: klotkalotten D (z >= 2) och skivan E --------------------------------------------
@figur("M0068M_2026-05-29_u4", "l1")
def u4_klot():
    fig, ax = ny(4.2, 4.0)
    R = np.sqrt(13)
    t = np.linspace(0, 2 * PI, 400)
    # sfärens kontur: ellipsen runt de projicerade punkterna
    u, v = np.meshgrid(np.linspace(0, 2 * PI, 241), np.linspace(-PI / 2, PI / 2, 121))
    alla = P3(R * np.cos(v) * np.cos(u), R * np.cos(v) * np.sin(u), R * np.sin(v)).reshape(-1, 2)
    vinklar = np.linspace(0, 2 * PI, 240)
    kontur = np.array([alla[np.argmax(alla @ (np.cos(a), np.sin(a)))] for a in vinklar])
    linje(ax, kontur, LINJE, 0.9)
    linje(ax, cirkel3(R, 0), LINJE, 0.7)
    # kalotten: konturen ovanför z = 2 sluten med snittcirkelns främre halva
    rand = cirkel3(3, 2)
    top = np.array([alla2 for alla2 in kontur if alla2[1] > np.interp(alla2[0], *np.array(sorted(rand.tolist())).T)])
    top = top[np.argsort(top[:, 0])]
    fram = cirkel3(3, 2, -PI / 2 - 0.25, PI / 2 + 0.25)
    fram = fram[np.argsort(-fram[:, 0])]
    fram = fram[(fram[:, 0] <= top[-1, 0]) & (fram[:, 0] >= top[0, 0])]
    yta(ax, np.vstack([top, fram]))
    linje(ax, top, KURVA, 1.6)
    linje(ax, rand, KURVA, 1.3)
    skiva = cirkel3(3, 0)
    yta(ax, skiva); linje(ax, skiva, KURVA, 1.0, "--")
    for i in (np.argmin(rand[:, 0]), np.argmax(rand[:, 0])):
        linje(ax, [rand[i], skiva[i]], KURVA, 0.8, "--")
    axlar3(ax, 6.0, 5.2, 4.9)
    pil(ax, (3.2, 3.9), (1.0, 3.0), rad=0.25); var(ax, 3.3, 3.9, "D", va="center")
    pil(ax, (4.0, 1.95), (3.15, 1.85)); ord_(ax, 4.1, 1.95, "z = 2", va="center")
    var(ax, 1.15, -0.55, "E")
    ram(ax, -4.6, 5.8, -4.0, 5.3)
    return fig


@figur("M0068M_2026-05-29_u4", "l2")
def u4_skiva():
    fig, ax = ny(3.4, 2.8)
    t = np.linspace(0, 2 * PI, 300)
    c = np.column_stack([3 * np.cos(t), 3 * np.sin(t)])
    yta(ax, c); linje(ax, c, KURVA, 1.6)
    axlar(ax, -4.0, 4.6, -3.8, 4.0)
    pil(ax, (3.6, 2.7), (1.6, 1.4), rad=-0.35); var(ax, 3.7, 2.7, "E", va="center")
    linje(ax, [(2.25, -2.0), (3.2, -2.9)]); ord_(ax, 3.25, -3.1, "Radie 3", va="top")
    ram(ax, -4.2, 6.2, -4.0, 4.2)
    return fig


# --- uppgift 5: sektorn D, x^2 + y^2 <= 1, 0 <= y <= x, moturs ------------------------------------
@figur("M0068M_2026-05-29_u5", "l1")
def u5_sektor():
    fig, ax = ny(4.4, 3.0)
    s = 1 / np.sqrt(2)
    t = np.linspace(0, PI / 4, 100)
    bage = np.column_stack([np.cos(t), np.sin(t)])
    yta(ax, np.vstack([(0, 0), bage]))
    linje(ax, np.vstack([(0, 0), bage, (0, 0)]), KURVA, 1.6)
    t2 = np.linspace(PI / 4, PI / 2, 100)
    linje(ax, np.column_stack([np.cos(t2), np.sin(t2)]), TYST, 0.7)
    pil(ax, (0.45, 0), (0.62, 0), KURVA, 1.6)
    a = PI / 8
    pil(ax, (np.cos(a - 0.08), np.sin(a - 0.08)), (np.cos(a + 0.08), np.sin(a + 0.08)), KURVA, 1.6)
    pil(ax, (0.45 * s + 0.1, 0.45 * s + 0.1), (0.45 * s - 0.02, 0.45 * s - 0.02), KURVA, 1.6)
    axlar(ax, -0.12, 1.4, -0.12, 1.25)
    pil(ax, (0.98, 0.85), (0.65, 0.3), rad=0.35); var(ax, 1.01, 0.85, "D", va="center")
    var(ax, 1.05, 0.42, "γ = ∂D", va="center", fontsize=12)
    ram(ax, -0.18, 1.6, -0.18, 1.3)
    return fig


# --- uppgift 6: konen Y: z = sqrt(x^2 + y^2) <= 1, locket L, kroppen K ----------------------------
def kon(ax, r, h, k=1.0, lock=False):
    """Konmantel med spetsen i origo, radie r vid höjden h (ritad på höjden k*h)."""
    kant = cirkel3(r, k * h)
    vi, ho = kant[np.argmin(kant[:, 0])], kant[np.argmax(kant[:, 0])]
    o = P3(0, 0, 0)
    if lock:
        yta(ax, kant, 0.55)
    linje(ax, kant, KURVA, 1.4)
    linje(ax, [vi, o, ho], KURVA, 1.4)
    for f in (0.35, 0.68):
        linje(ax, cirkel3(f * r, k * f * h, -PI / 2 + 0.2, PI / 2 + 0.2), KURVA, 0.6)
    return kant


@figur("M0068M_2026-05-29_u6", "l1")
def u6_kon_och_skiva():
    fig, ax = ny(4.0, 3.8)
    kant = kon(ax, 1, 1, 1.9)
    skiva = cirkel3(1, 0)
    yta(ax, skiva); linje(ax, skiva, TYST, 0.9)
    for i in (np.argmin(kant[:, 0]), np.argmax(kant[:, 0])):
        linje(ax, [kant[i], skiva[i]], TYST, 0.7, "--")
    axlar3(ax, 2.3, 2.1, 2.9)
    ord_(ax, -0.08, 2.0, "1", ha="right", va="bottom")
    pil(ax, (1.6, 2.2), (0.85, 1.75), rad=0.3); var(ax, 1.7, 2.2, "Y", va="center")
    q = np.array([0.5, 1.05]); punkt(ax, q, 4)
    pil(ax, q, q + (0.85, -0.65), LINJE, 1.4); var(ax, 1.42, 0.48, "N̂")
    linje(ax, [(0.35, -0.42), (0.6, -0.85)], TYST); var(ax, 0.62, -1.1, "E")
    ram(ax, -1.9, 2.5, -1.3, 3.1)
    return fig


@figur("M0068M_2026-05-29_u6", "l2")
def u6_normaler():
    fig, ax = ny(3.2, 3.4)
    kon(ax, 1, 1, 1.9, lock=True)
    pil(ax, (-0.35, 1.9), (-0.35, 2.9), LINJE, 1.4); var(ax, -0.2, 2.7, "N̂")
    q = np.array([0.55, 1.1]); punkt(ax, q, 4)
    pil(ax, q, q + (0.85, -0.65), LINJE, 1.4); var(ax, 1.45, 0.52, "N̂")
    ram(ax, -1.4, 1.9, -0.6, 3.1)
    return fig


# --- Tenta 27 aug 2026, uppgift 2: K: x^2 + y^2 <= 9, y <= 0 --------------------------------------
def nedre_halva(r):
    t = np.linspace(PI, 2 * PI, 200)
    return np.column_stack([r * np.cos(t), r * np.sin(t)])


def streck_aug2(ax):
    for x in (-3, 3):
        linje(ax, [(x, -0.14), (x, 0.14)])
    ord_(ax, -3.1, 0.22, "−3", ha="right", va="bottom")
    ord_(ax, 3.1, 0.22, "3", ha="left", va="bottom")
    ord_(ax, 0.15, -3.15, "−3", ha="left", va="top")


@figur("M0068M_2026-08-27_u2", "l1")
def aug2_omrade():
    fig, ax = ny(4.2, 2.6)
    b = nedre_halva(3)
    yta(ax, b); linje(ax, b, KURVA, 1.6); linje(ax, [(-3, 0), (3, 0)], KURVA, 2.2)
    axlar(ax, -3.9, 4.4, -3.8, 1.4); streck_aug2(ax)
    ord_(ax, 3.0, -1.6, "Radie 3", va="center")
    pil(ax, (2.3, -3.0), (1.3, -1.4), rad=-0.2); var(ax, 2.4, -3.1, "K", va="center")
    ram(ax, -4.1, 4.9, -3.9, 1.5)
    return fig


@figur("M0068M_2026-08-27_u2", "l2")
def aug2_rand():
    fig, ax = ny(4.2, 2.8)
    b = nedre_halva(3)
    yta(ax, b, 0.25); linje(ax, b, KURVA, 1.6); linje(ax, [(-3, 0), (3, 0)], LINJE, 2.4)
    axlar(ax, -3.9, 4.4, -3.8, 1.8); streck_aug2(ax)
    pil(ax, (2.2, 1.2), (1.5, 0.08)); var(ax, 2.3, 1.3, "γ₁", va="center")
    pil(ax, (3.2, -2.9), (2.3, -2.0), KURVA); var(ax, 3.3, -3.0, "γ₂", color=KURVA, va="center")
    ram(ax, -4.1, 4.9, -3.9, 1.9)
    return fig


# --- uppgift 3 a: Ω: x >= 1, y >= 1, xy <= 4; b: D: 2 sqrt(x^2+y^2) <= z <= 4 ----------------------
@figur("M0068M_2026-08-27_u3", "l1")
def aug3_omrade():
    fig, ax = ny(3.6, 3.2)
    x = np.linspace(1, 4, 200)
    hyp = np.column_stack([x, 4 / x])
    yta(ax, np.vstack([(1, 1), hyp]))
    xl = np.linspace(0.88, 4.5, 200)
    linje(ax, np.column_stack([xl, 4 / xl]), KURVA, 1.7)
    linje(ax, [(1, 4), (1, 1), (4, 1)], LINJE, 1.2)
    punkt(ax, (1, 4)); punkt(ax, (4, 1))
    axlar(ax, -0.4, 5.4, -0.4, 5.0)
    for v in (1, 2, 3, 4):
        linje(ax, [(v, -0.08), (v, 0.08)]); linje(ax, [(-0.08, v), (0.08, v)])
    for v in (1, 4):
        ord_(ax, v, -0.2, str(v), ha="center", va="top"); ord_(ax, -0.2, v, str(v), ha="right", va="center")
    pil(ax, (2.55, 3.6), (1.55, 2.65), rad=0.25); var(ax, 2.65, 3.65, "xy = 4", va="center")
    pil(ax, (3.9, 2.6), (2.0, 1.5), rad=-0.3); var(ax, 4.0, 2.65, "Ω", va="center")
    ram(ax, -0.6, 5.6, -0.7, 5.1)
    return fig


@figur("M0068M_2026-08-27_u3", "l2")
def aug3_kon():
    fig, ax = ny(5.2, 3.8)
    kant = kon(ax, 2, 4, 1.0, lock=True)
    skiva = cirkel3(2, 0)
    yta(ax, skiva); linje(ax, skiva, TYST, 0.9)
    for i in (np.argmin(kant[:, 0]), np.argmax(kant[:, 0])):
        linje(ax, [kant[i], skiva[i]], TYST, 0.7, "--")
    axlar3(ax, 4.4, 4.2, 5.6)
    ord_(ax, -0.12, 4.05, "4", ha="right", va="bottom")
    var(ax, 2.45, 3.1, "D")
    linje(ax, [(0.6, -0.55), (1.0, -1.45)], TYST); var(ax, 1.05, -1.8, "E")
    c = np.array([8.3, 1.4])
    t = np.linspace(0, 2 * PI, 300)
    s = c + 1.6 * np.column_stack([np.cos(t), np.sin(t)])
    yta(ax, s); linje(ax, s, KURVA, 1.5)
    pil(ax, c - (2.4, 0), c + (2.7, 0)); pil(ax, c - (0, 2.3), c + (0, 2.5))
    var(ax, c[0] + 2.7, c[1] - 0.45, "x"); var(ax, c[0] - 0.4, c[1] + 2.2, "y")
    pil(ax, c + (1.9, 1.6), c + (0.9, 0.7), rad=-0.3); var(ax, c[0] + 2.0, c[1] + 1.55, "E")
    ord_(ax, c[0] + 0.7, c[1] - 1.9, "Radie 2", va="top")
    ram(ax, -3.2, 11.4, -2.6, 5.9)
    return fig


# --- uppgift 4: beroendeträdet för T och de polära koordinaterna -----------------------------------
@figur("M0068M_2026-08-27_u4", "l1")
def aug4_trad():
    fig, ax = ny(4.8, 2.7)
    var(ax, 2.0, 3.6, "T", ha="center")
    linje(ax, [(2.0, 3.45), (2.0, 3.05)]); linje(ax, [(1.0, 2.45), (1.0, 3.05), (3.0, 3.05), (3.0, 2.45)])
    for x, n in ((1.0, "x"), (3.0, "y")):
        var(ax, x, 2.05, n, ha="center")
        linje(ax, [(x, 1.9), (x, 1.5)]); linje(ax, [(x - 0.55, 0.9), (x - 0.55, 1.5), (x + 0.55, 1.5), (x + 0.55, 0.9)])
        var(ax, x - 0.55, 0.45, "r", ha="center"); var(ax, x + 0.55, 0.45, "θ", ha="center")
    o = np.array([5.0, 1.1])
    pil(ax, o - (0.4, 0), o + (3.0, 0)); pil(ax, o - (0, 0.4), o + (0, 2.3))
    var(ax, o[0] + 3.05, o[1] - 0.35, "x"); var(ax, o[0] - 0.35, o[1] + 2.0, "y")
    q = o + (2.1, 0.9)
    linje(ax, [o, q], KURVA, 1.6); punkt(ax, q, 5)
    var(ax, o[0] + 0.85, o[1] + 0.68, "r")
    t = np.linspace(0, np.arctan(0.9 / 2.1), 40)
    linje(ax, o + 1.15 * np.column_stack([np.cos(t), np.sin(t)]), LINJE, 0.8)
    var(ax, o[0] + 1.28, o[1] + 0.12, "θ")
    ram(ax, 0.1, 8.4, 0.3, 4.0)
    return fig


# --- uppgift 5: D, γ (moturs) och σ (åt vänster) --------------------------------------------------
@figur("M0068M_2026-08-27_u5", "l1")
def aug5_green():
    fig, ax = ny(4.2, 2.5)
    b = nedre_halva(2)
    yta(ax, b, 0.3); linje(ax, b, KURVA, 1.6); linje(ax, [(-2, 0), (2, 0)], LINJE, 1.8)
    axlar(ax, -2.9, 3.4, -2.6, 1.2)
    for a in (1.22 * PI, 1.78 * PI):
        pil(ax, (2 * np.cos(a - 0.06), 2 * np.sin(a - 0.06)), (2 * np.cos(a + 0.06), 2 * np.sin(a + 0.06)), KURVA, 1.6)
    for x in (1.15, -0.85):
        pil(ax, (x + 0.15, 0), (x - 0.15, 0), LINJE, 1.8)
    for x in (-2, 2):
        punkt(ax, (x, 0), 4)
    ord_(ax, -2.1, 0.14, "−2", ha="right", va="bottom"); ord_(ax, 2.1, 0.14, "2", ha="left", va="bottom")
    var(ax, 1.0, 0.18, "σ", ha="center")
    var(ax, 0.55, -1.0, "D", ha="center")
    var(ax, 1.55, -1.95, "γ", color=KURVA)
    ram(ax, -3.0, 3.6, -2.7, 1.3)
    return fig


# --- uppgift 6: helikoiden x = r cos θ, y = r sin θ, z = θ, 0 < r < 2, 0 < θ < π --------------------
@figur("M0068M_2026-08-27_u6", "l1")
def aug6_helikoid():
    fig, ax = ny(4.0, 3.8)
    th = np.linspace(0, PI, 200)
    ytter = P3(2 * np.cos(th), 2 * np.sin(th), th)
    for a, b in zip(np.linspace(0, PI, 25)[:-1], np.linspace(0, PI, 25)[1:]):
        yta(ax, [P3(0, 0, a), P3(2 * np.cos(a), 2 * np.sin(a), a), P3(2 * np.cos(b), 2 * np.sin(b), b), P3(0, 0, b)], 0.4)
    for a in np.linspace(0, PI, 13):
        linje(ax, [P3(0, 0, a), P3(2 * np.cos(a), 2 * np.sin(a), a)], KURVA, 0.7)
    linje(ax, P3(np.cos(th), np.sin(th), th), KURVA, 0.6)
    linje(ax, ytter, KURVA, 1.7)
    axlar3(ax, 4.0, 3.6, 4.4, neg=0)
    a2 = P3(2, 0, 0); punkt(ax, a2, 3); ord_(ax, a2[0] - 0.12, a2[1] + 0.02, "2", ha="right", va="bottom")
    var(ax, -0.15, PI - 0.1, "π", ha="right")
    ram(ax, -2.8, 4.0, -2.0, 4.7)
    return fig


@figur("M0068M_2026-08-27_u6", "l2")
def aug6_tredje():
    fig, ax = ny(2.6, 1.9)
    for y, s in ((2.0, "sin θ"), (1.3, "−cos θ"), (0.6, "r")):
        var(ax, 1.0, y, s, ha="center", va="center")
    for x, d in ((0.3, 0.12), (1.7, -0.12)):
        linje(ax, [(x + d, 2.4), (x, 2.4), (x, 0.2), (x + d, 0.2)])
    t = np.linspace(0, 2 * PI, 200)
    linje(ax, np.column_stack([1.0 + 0.3 * np.cos(t), 0.6 + 0.28 * np.sin(t)]), KURVA, 1.2, "--")
    pil(ax, (2.15, 0.1), (1.34, 0.52), KURVA); ord_(ax, 2.22, 0.08, "> 0", color=KURVA, va="center")
    ram(ax, 0.1, 2.9, -0.1, 2.6)
    return fig


# ---------------------------------------------------------------------------------------------
# M0055M 2024 (S9)
# M0055M 2024 (S9, grupp A). Hjälpare med prefix a_.
from matplotlib.patches import Ellipse as a_Ellipse

a_ROD = "#d0392b"     # fast röd (originalets röda linjer), läsbar i båda temana


def a_proj(az, el):
    a, e = np.radians(az), np.radians(el)
    def P(x, y, z):
        x, y, z = np.broadcast_arrays(x, y, z)
        return np.stack([-np.sin(a) * x + np.cos(a) * y,
                         -np.sin(e) * (np.cos(a) * x + np.sin(a) * y) + np.cos(e) * z], axis=-1)
    return P


def a_axlar3(ax, P, x, y, z, namn=("x", "y", "z"), d=0.12):
    o = P(0, 0, 0)
    for slut, n in (((x, 0, 0), namn[0]), ((0, y, 0), namn[1]), ((0, 0, z), namn[2])):
        e = P(*slut)
        pil(ax, o, e)
        r = (e - o) / np.linalg.norm(e - o)
        q = e + d * 1.6 * r + d * np.array([0.6, -0.2])
        var(ax, q[0], q[1], n, ha="center", va="center", fontsize=12)


def a_txt(ax, x, y, s, fs=11, ha="center", va="center", **kw):
    return var(ax, x, y, s, fontsize=fs, ha=ha, va=va, **kw)


def a_tal(ax, x, y, s, fs=10, ha="center", va="center", **kw):
    return ord_(ax, x, y, s, fontsize=fs, ha=ha, va=va, **kw)


def a_axlar(ax, o, x0, x1, y0, y1, xn="x", yn="y"):
    """Axlar med origo i punkten o (för figurer med flera koordinatsystem)."""
    ox, oy = o
    pil(ax, (ox + x0, oy), (ox + x1, oy))
    pil(ax, (ox, oy + y0), (ox, oy + y1))
    a_txt(ax, ox + x1, oy - 0.2, xn, 12, "right", "top")
    a_txt(ax, ox - 0.14, oy + y1, yn, 12, "right", "top")


def a_fyll(ax, pts, alpha=0.45, o=(0, 0)):
    yta(ax, np.array(pts, float) + o, alpha)


def a_poly(ax, pts, color=KURVA, lw=1.5, o=(0, 0), stang=True, ls="-"):
    p = np.array(pts, float) + o
    if stang:
        p = np.vstack([p, p[:1]])
    linje(ax, p, color, lw, ls)


# ============================ Tenta 9 jan 2024 =============================================
@figur("M0055M_2024-01-09_u2", "l1")
def a_j_u2():
    fig, ax = ny(4.4, 3.2)
    t = np.linspace(0, 2 * np.pi, 400)
    r = np.sqrt(5 / (np.cos(t) ** 2 - 2 * np.cos(t) * np.sin(t) + 2 * np.sin(t) ** 2))
    linje(ax, np.column_stack([r * np.cos(t), r * np.sin(t)]), KURVA, 1.7)
    axlar(ax, -3.9, 4.6, -3.0, 3.1)
    x = np.array([1.2, 4.1]); linje(ax, np.column_stack([x, 2 * x - 5]), KURVA, 1.3)
    punkt(ax, (3, 1), 5)
    a_tal(ax, 3.2, 0.9, "(3, 1)", ha="left", va="top")
    linje(ax, [(1.55, 2.15), (2.2, 2.75)], TYST); a_txt(ax, 2.4, 2.9, "E", 13)
    a_tal(ax, 4.0, 3.35, "tangentlinje", ha="left")
    ram(ax, -4.1, 6.0, -3.2, 3.7)
    return fig


def a_triangel(ax, o=(0, 0), hörn=True):
    T = [(0, 1), (1, 0), (2, 2)]
    a_fyll(ax, T, o=o); a_poly(ax, T, o=o)
    if hörn:
        for p in T:
            punkt(ax, np.add(p, o), 4)


@figur("M0055M_2024-01-09_u4", "u1")
def a_j_u4u():
    fig, ax = ny(3.6, 3.2)
    a_triangel(ax)
    axlar(ax, -0.35, 2.7, -0.3, 2.45)
    a_tal(ax, -0.1, 1, "(0, 1)", 11, "right")
    a_tal(ax, 1, -0.1, "(1, 0)", 11, va="top")
    a_tal(ax, 2.05, 2.06, "(2, 2)", 11, "left", "bottom")
    a_txt(ax, 1.05, 1.05, "T", 13)
    ram(ax, -0.75, 2.8, -0.45, 2.55)
    return fig


@figur("M0055M_2024-01-09_u4", "l1")
def a_j_u4l1():
    fig, ax = ny(6.0, 3.0)
    a_triangel(ax)
    axlar(ax, -0.45, 2.9, -0.35, 2.6)
    a_tal(ax, -0.1, 1.05, "(0, 1)", ha="right", va="bottom")
    a_tal(ax, 1.08, -0.1, "(1, 0)", va="top", ha="left")
    a_tal(ax, 2.08, 2.05, "(2, 2)", ha="left", va="bottom")
    a_tal(ax, 0.55, 2.3, "y = x/2 + 1", va="bottom"); pil(ax, (0.75, 2.22), (1.05, 1.58))
    a_tal(ax, 2.25, 1.05, "y = 2x − 2", ha="left"); pil(ax, (2.2, 1.05), (1.6, 1.15))
    a_tal(ax, 0.3, -0.45, "x + y = 1", va="top"); pil(ax, (0.3, -0.42), (0.52, 0.42), rad=-0.25)
    a_txt(ax, -0.45, 0.35, "T", 13); pil(ax, (-0.32, 0.4), (0.55, 0.85), rad=-0.2)
    o = np.array([4.6, 0])
    a_triangel(ax, o)
    linje(ax, [o + (1, 0), o + (1, 1.5)], KURVA, 1.1)
    a_tal(ax, o[0] - 0.1, 1.05, "(0, 1)", ha="right", va="bottom")
    a_tal(ax, o[0] + 1.12, 0, "(1, 0)", ha="left")
    a_tal(ax, o[0] + 2.08, 2.05, "(2, 2)", ha="left", va="bottom")
    a_tal(ax, o[0] + 1, -0.45, "x = 1", va="top"); linje(ax, [o + (1, -0.12), o + (1, -0.42)], TYST)
    a_txt(ax, o[0] + 0.1, -0.1, "T₁", 12); pil(ax, o + (0.25, 0.02), o + (0.72, 0.85), rad=-0.3)
    a_txt(ax, o[0] + 2.4, 1.15, "T₂", 12); pil(ax, o + (2.25, 1.2), o + (1.42, 1.25), rad=0.25)
    ram(ax, -0.95, 7.3, -0.8, 2.65)
    return fig


@figur("M0055M_2024-01-09_u4", "l2")
def a_j_u4l2():
    fig, ax = ny(5.8, 3.2)
    a_triangel(ax, hörn=True)
    axlar(ax, -0.35, 2.7, -0.3, 2.6)
    a_tal(ax, -0.1, 1, "(0, 1)", ha="right")
    a_tal(ax, 1, -0.12, "(1, 0)", va="top")
    a_tal(ax, 2.08, 2.05, "(2, 2)", ha="left", va="bottom")
    a_txt(ax, 2.5, 1.55, "T", 13); linje(ax, [(2.35, 1.5), (1.65, 1.45)], TYST)
    pil(ax, (3.0, 2.6), (4.0, 2.6), KURVA, 1.3, rad=-0.4)
    o = np.array([5.8, 0]); k = 0.75
    T = [(-1, 1 * k), (1, 1 * k), (0, 4 * k)]
    a_fyll(ax, T, o=o); a_poly(ax, T, o=o)
    for p in T:
        punkt(ax, np.add(p, o), 4)
    a_axlar(ax, o, -1.5, 2.0, -0.3, 3.55, "u", "v")
    a_tal(ax, o[0] - 1, k - 0.14, "(−1, 1)", va="top")
    a_tal(ax, o[0] + 1, k - 0.14, "(1, 1)", va="top")
    a_tal(ax, o[0] + 0.12, 4 * k + 0.05, "(0, 4)", ha="left", va="bottom")
    a_txt(ax, o[0] + 1.3, 2.2, "T′", 13); linje(ax, [o + (1.15, 2.15), o + (0.4, 1.9)], TYST)
    ram(ax, -0.9, 8.0, -0.5, 3.65)
    return fig


@figur("M0055M_2024-01-09_u5", "l1")
def a_j_u5l1():
    fig, ax = ny(2.6, 2.2)
    P = a_proj(40, 22)
    dx, dy, dz = 1.0, 1.0, 1.1
    for yta_ in ([(dx, 0, 0), (dx, dy, 0), (dx, dy, dz), (dx, 0, dz)],
                 [(0, dy, 0), (dx, dy, 0), (dx, dy, dz), (0, dy, dz)],
                 [(0, 0, dz), (dx, 0, dz), (dx, dy, dz), (0, dy, dz)]):
        q = [P(*p) for p in yta_]
        yta(ax, q, 0.55); a_poly(ax, q, KURVA, 1.4)
    a_txt(ax, *(P(0, dy, dz) + (0.4, 0.4)), "dV", 13); pil(ax, P(0, dy, dz) + (0.22, 0.34), P(0.35, 0.65, dz), rad=0.3)
    a_txt(ax, *(P(0, dy, dz / 2) + (0.28, 0)), "dz", 13)
    a_txt(ax, *(P(dx, dy / 2, 0) + (0.22, -0.3)), "dy", 13)
    a_txt(ax, *(P(dx / 2, 0, 0) + (-0.25, -0.38)), "dx", 13)
    ax.relim(); ax.autoscale_view()
    ram(ax, -1.45, 1.75, -0.95, 1.75)
    return fig


@figur("M0055M_2024-01-09_u5", "l2")
def a_j_u5l2():
    fig, ax = ny(3.6, 3.0)
    T = [(0, 0), (1, 0), (0, 1)]
    a_fyll(ax, T); a_poly(ax, T)
    for p in T:
        punkt(ax, p, 4)
    axlar(ax, -0.3, 1.75, -0.3, 1.45)
    a_tal(ax, 0.06, 1.03, "(0, 1)", ha="left", va="bottom")
    a_tal(ax, 1.0, -0.06, "(1, 0)", va="top")
    a_tal(ax, 0.62, 0.62, "x + y = 1", ha="left"); linje(ax, [(0.6, 0.6), (0.52, 0.5)], TYST)
    a_tal(ax, -0.18, 0.5, "x = 0", ha="right")
    a_tal(ax, 0.5, -0.24, "y = 0", va="top")
    ram(ax, -0.75, 1.85, -0.45, 1.55)
    return fig


@figur("M0055M_2024-01-09_u5", "l3")
def a_j_u5l3():
    fig, ax = ny(6.2, 3.3)
    # Skiss 1: yz-planet för fixt x (ritad med x = 0,3). Vågrät axel y, lodrät z.
    x = 0.3; s = 1.7
    A, B, C = np.array((0, x * s)), np.array(((1 - x) * s, 1 * s)), np.array((0, 1 * s))
    a_fyll(ax, [A, B, C]); a_poly(ax, [A, B, C])
    a_axlar(ax, (0, 0), -0.35, 2.35, -0.35, 2.3, "y", "z")
    linje(ax, [A - (0.28, 0.28), B + (0.45, 0.45)], KURVA, 1.3)
    linje(ax, [(-0.25, s), (2.25, s)], KURVA, 1.3)
    linje(ax, [(B[0], -0.1), (B[0], s)], TYST, 0.8, "--")
    punkt(ax, A, 4.5); punkt(ax, B, 4.5)
    a_tal(ax, 0.1, A[1] - 0.06, "(0, x)", ha="left", va="top")
    a_tal(ax, B[0] + 0.12, s - 0.08, "(1−x, 1)", ha="left", va="top")
    a_tal(ax, 1.68, 2.3, "z = y + x", ha="left")
    a_tal(ax, 2.35, s, "z = 1", ha="left")
    a_tal(ax, B[0], -0.2, "y = 1−x", va="top")
    a_tal(ax, 2.05, -0.45, "y = 1", va="top")
    # Skiss 2: xy-planet för fixt z (ritad med z = 0,7).
    o = np.array([4.6, 0]); z = 0.7
    T = [(0, 0), (z * s, 0), (0, z * s)]
    a_fyll(ax, T, o=o); a_poly(ax, T, o=o)
    a_axlar(ax, o, -0.35, 2.4, -0.35, 2.3, "x", "y")
    linje(ax, [o + (-0.2, z * s + 0.2), o + (z * s + 0.35, -0.35)], KURVA, 1.3)
    linje(ax, [o + (-0.15, s + 0.15), o + (s + 0.25, -0.25)], KURVA, 1.1, "--")
    punkt(ax, o + (0, z * s), 4.5); punkt(ax, o + (z * s, 0), 4.5)
    a_tal(ax, o[0] - 0.12, z * s - 0.05, "(0, z)", ha="right", va="top")
    a_tal(ax, o[0] + z * s - 0.08, -0.12, "(z, 0)", va="top", ha="right")
    a_tal(ax, o[0] + 0.55, 1.75, "x + y = 1", ha="left")
    a_tal(ax, o[0] + z * s + 0.1, -0.55, "x + y = z", va="top")
    ram(ax, -0.5, 8.0, -0.85, 2.55)
    return fig


def a_kurva_j6():
    t = np.linspace(0, 1, 300)
    return np.column_stack([3 * t * (2 * t - 1) + (t - 1) ** 2, t * (2 * t - 1) + 2 * (t - 1) ** 2])


@figur("M0055M_2024-01-09_u6", "u1")
def a_j_u6u():
    fig, ax = ny(3.8, 2.8)
    c = a_kurva_j6()
    linje(ax, c, KURVA, 1.7)
    punkt(ax, c[0], 5, KURVA); punkt(ax, c[-1], 5, KURVA)
    axlar(ax, 0, 3.6, 0, 2.6)
    a_txt(ax, 1.0, 1.4, "C", 13, color=KURVA)
    pil(ax, (1.1, 1.27), tuple(c[int(0.62 * 299)]), KURVA)
    ram(ax, -0.3, 3.7, -0.1, 2.65)
    return fig


@figur("M0055M_2024-01-09_u6", "l1")
def a_j_u6l():
    fig, ax = ny(3.8, 2.8)
    c = a_kurva_j6()
    linje(ax, c, KURVA, 1.7)
    for k in (55, 240):   # riktning: från t = 0 (1, 2) till t = 1 (3, 1)
        pil(ax, c[k - 6], c[k + 6], KURVA, 1.6)
    punkt(ax, c[0], 5); punkt(ax, c[-1], 5)
    axlar(ax, -0.35, 3.8, -0.3, 2.6)
    a_tal(ax, 1.05, 2.08, "(1, 2)", ha="left", va="bottom")
    a_tal(ax, 3.1, 1.0, "(3, 1)", ha="left")
    a_txt(ax, 2.25, 1.75, "C", 13); linje(ax, [(2.12, 1.66), (1.6, 1.25)], TYST) if False else None
    linje(ax, [(2.14, 1.66), (1.75, 1.3)], TYST) if False else None
    linje(ax, [(2.2, 1.6), (2.05, 0.75)], TYST)
    ram(ax, -0.45, 3.95, -0.4, 2.65)
    return fig


a_P7 = a_proj(-22, 17)


def a_parab_rand(P, n=200):
    """Silhuetten för z = 9 - x^2 - y^2 (z hoptryckt till halva höjden)."""
    t = np.linspace(0, 2 * np.pi, 361)
    vä, hö = [], []
    for r in np.linspace(0, 3, n):
        p = P(r * np.cos(t), r * np.sin(t), (9 - r * r) * 0.45 + 0 * t)
        vä.append(p[np.argmin(p[:, 0])]); hö.append(p[np.argmax(p[:, 0])])
    return np.array(vä[::-1] + hö)


@figur("M0055M_2024-01-09_u7", "l1")
def a_j_u7l1():
    fig, ax = ny(5.6, 3.8)
    P = a_P7; k = 0.45
    t = np.linspace(0, 2 * np.pi, 300)
    sil = a_parab_rand(P)
    bas = P(3 * np.cos(t), 3 * np.sin(t), 0 * t)
    nb = bas[bas[:, 1] <= 0]; nb = nb[np.argsort(-nb[:, 0])]
    yta(ax, np.vstack([sil, nb]), 0.35)
    linje(ax, sil, KURVA, 1.6); linje(ax, bas, KURVA, 1.2)
    for z in (2.2, 4.4, 6.6):
        r = np.sqrt(9 - z)
        a = np.radians(np.linspace(-22 - 90, -22 + 90, 120))
        linje(ax, P(r * np.cos(a), r * np.sin(a), z * k + 0 * a), KURVA, 0.6)
    # utåtriktade normaler (2x, 2y, 1), normerade
    for r, th in ((0.0, 0), (1.5, -100), (1.5, 80), (2.6, -105), (2.6, 68), (2.4, -20)):
        a = np.radians(th)
        p = np.array([r * np.cos(a), r * np.sin(a), 9 - r * r])
        n = np.array([2 * p[0], 2 * p[1], 1.0]); n /= np.linalg.norm(n)
        q0 = P(p[0], p[1], p[2] * k); q1 = P(p[0] + 1.3 * n[0], p[1] + 1.3 * n[1], p[2] * k + 1.3 * n[2])
        pil(ax, q0, q1, KURVA, 1.6)
    pil(ax, P(0, 0, 9 * k + 1.35), P(0, 0, 7.0)); a_txt(ax, -0.3, 6.6, "z", 12)
    pil(ax, P(3, 0, 0), P(5.6, 0, 0)); a_txt(ax, *(P(6.0, 0, 0)), "x", 12)
    linje(ax, [(4.4, 2.6), tuple(P(*(0, 2.3, (9 - 5.29) * k)))], TYST)
    a_tal(ax, 4.5, 2.6, "Y: z = 9 − x² − y², z ≥ 0", ha="left")
    q = P(0, 2.6 * np.sin(np.radians(68)), (9 - 6.76) * k)
    linje(ax, [(4.4, 0.9), (q[0] + 0.55, q[1] + 0.3)], TYST)
    a_tal(ax, 4.5, 0.9, "N̂  (N̂ · k̂ > 0)", ha="left")
    ram(ax, -4.2, 10.0, -2.7, 7.1)
    return fig


@figur("M0055M_2024-01-09_u7", "l2")
def a_j_u7l2():
    fig, ax = ny(5.0, 3.6)
    P = a_proj(-22, 20); k = 0.45
    t = np.linspace(0, 2 * np.pi, 300)
    linje(ax, a_parab_rand(P), KURVA, 1.1, "--")
    bas = P(3 * np.cos(t), 3 * np.sin(t), 0 * t)
    yta(ax, bas, 0.55); linje(ax, bas, KURVA, 1.6)
    pil(ax, P(0, 0, 0), P(0, 0, -2.6), KURVA, 2.0)
    linje(ax, [(4.0, 1.4), tuple(P(0, 2.2, 0))], TYST)
    a_tal(ax, 4.1, 1.45, "B: z = 0, x² + y² ≤ 9", ha="left")
    a_tal(ax, 0.3, -2.5, "N̂ = (0, 0, −1),   dS = dx dy", ha="left")
    ram(ax, -3.6, 8.6, -3.0, 4.6)
    return fig


# ============================ Tenta 14 mars 2024 ===========================================
@figur("M0055M_2024-03-14_u5", "u1")
def a_m_u5():
    fig, ax = ny(4.4, 3.3)
    P = a_proj(34, 24)
    t = np.linspace(0, 2 * np.pi, 400)
    bas = P(np.cos(t), np.sin(t), 0 * t)
    u = np.linspace(0, np.pi, 200)
    kupol = np.column_stack([np.cos(u), np.sin(u)])          # sfärens silhuett är en halvcirkel (radie a)
    nedre = bas[bas[:, 1] <= 0]; nedre = nedre[np.argsort(nedre[:, 0])]
    yta(ax, np.vstack([kupol, nedre]), 0.6)
    linje(ax, np.vstack([kupol, nedre]), KURVA, 1.4)
    linje(ax, bas, LINJE, 0.8)
    for slut, n, d in (((1.55, 0, 0), "x", (-0.08, -0.1)), ((0, 1.5, 0), "y", (0.1, -0.08)), ((0, 0, 1.45), "z", (0.1, 0))):
        e = P(*slut)
        linje(ax, [P(*(-np.array(slut) / np.linalg.norm(slut) * (1 if n != "z" else 0))), P(0, 0, 0)], LINJE, 0.6)
        pil(ax, P(0, 0, 0), e); a_txt(ax, e[0] + d[0], e[1] + d[1], n, 13)
    ram(ax, -1.45, 1.55, -0.85, 1.5)
    return fig


@figur("M0055M_2024-03-14_u6", "u1")
def a_m_u6():
    fig, ax = ny(4.4, 2.8)
    t = np.linspace(0, 2 * np.pi, 400)
    linje(ax, np.column_stack([1 + 2 * np.cos(t), np.sin(t)]), KURVA, 1.7)
    axlar(ax, -1.5, 3.55, -1.2, 2.2)
    a_txt(ax, 1.6, 0.35, "C", 13, color=KURVA)
    pil(ax, (1.75, 0.45), (1 + 2 * np.cos(0.95), np.sin(0.95)), KURVA)
    ram(ax, -1.65, 3.7, -1.3, 2.3)
    return fig


@figur("M0055M_2024-03-14_u7", "u1")
def a_m_u7():
    fig, ax = ny(3.8, 4.4)
    P = a_proj(158, 14)
    r = lambda s, t: P(s + t, s * t, s - t)
    g = np.linspace(-1, 1, 17)
    for i in range(16):
        for j in range(16):
            s0, s1, t0, t1 = g[i], g[i + 1], g[j], g[j + 1]
            ljus = 0.10 + 0.28 * (1 - (j - i + 15) / 30)
            yta(ax, [r(s0, t0), r(s1, t0), r(s1, t1), r(s0, t1)], ljus)
    v = np.linspace(-1, 1, 100)
    for a in g:
        linje(ax, r(a + 0 * v, v), LINJE, 0.35); linje(ax, r(v, a + 0 * v), LINJE, 0.35)
    linje(ax, r(v, 0 * v), KURVA, 2.0)           # t = 0: (s, 0, s), blå i originalet
    linje(ax, r(0 * v, v), a_ROD, 2.0)           # s = 0: (t, 0, -t), röd i originalet
    o = P(0, 0, 0)
    for slut, n, d, c, lw in (((0, 0, 1.6), "z", (0.14, 0), LINJE, 1.6), ((0, 1.5, 0), "y", (-0.12, -0.1), LINJE, 1.6),
                              ((1.5, 0, 0), "x", (-0.12, 0.1), TYST, 1.3)):
        e = P(*slut); pil(ax, o, e, c, lw); a_txt(ax, e[0] + d[0], e[1] + d[1], n, 14, color=c)
    ax.relim(); ax.autoscale_view()
    alla = r(*np.meshgrid(g, g)).reshape(-1, 2)
    ram(ax, min(alla[:, 0].min(), -1.8) - 0.1, alla[:, 0].max() + 0.1, alla[:, 1].min() - 0.1, alla[:, 1].max() + 0.1)
    return fig


# ============================ Tenta 28 maj 2024 ============================================
@figur("M0055M_2024-05-28_u2", "l1")
def a_maj_u2():
    fig, ax = ny(2.4, 2.4)
    a_tal(ax, 1, 3.55, "Variabelträd", 11)
    a_txt(ax, 1, 3.0, "f", 14)
    linje(ax, [(0, 2.35), (0, 2.65), (2, 2.65), (2, 2.35)], KURVA, 1.3)
    linje(ax, [(1, 2.8), (1, 2.35)], KURVA, 1.3)
    for x, n in ((0, "x"), (1, "u"), (2, "v")):
        a_txt(ax, x, 2.0, n, 13)
    for x in (1, 2):
        linje(ax, [(x, 1.7), (x, 1.25)], KURVA, 1.3); a_txt(ax, x, 0.9, "x", 13)
    ram(ax, -0.5, 2.5, 0.6, 3.8)
    return fig


@figur("M0055M_2024-05-28_u4", "u1")
def a_maj_u4u():
    fig, ax = ny(7.2, 3.2)
    # vänster: enheten 3 gånger större än till höger, som i originalet (två skilda koordinatsystem)
    k = 3.0
    T = [(0, 0), (k, 0), (0, k)]
    ax.add_patch(Polygon(T, closed=True, facecolor=a_ROD, edgecolor="none", alpha=0.22))
    a_poly(ax, T, LINJE, 1.0)
    for p in T:
        punkt(ax, p, 4)
    a_axlar(ax, (0, 0), -0.5, 3.6, -0.5, 3.6)
    a_tal(ax, 0.15, k, "B = (0, 1)", ha="left", va="bottom")
    a_tal(ax, k - 0.15, -0.15, "A = (1, 0)", ha="right", va="top")
    o = np.array([6.0, 0])
    T2 = [(0, 0), (4, 1), (2, 3)]
    a_fyll(ax, T2, 0.7, o); a_poly(ax, T2, LINJE, 1.0, o)
    for p in T2:
        punkt(ax, np.add(p, o), 4)
    a_axlar(ax, o, -0.5, 4.6, -0.5, 3.6)
    a_tal(ax, o[0] + 2, 3.15, "B = (2, 3)", va="bottom")
    a_tal(ax, o[0] + 4.15, 1, "A = (4, 1)", ha="left")
    ram(ax, -0.7, 12.0, -0.7, 3.8)
    return fig


@figur("M0055M_2024-05-28_u4", "l1")
def a_maj_u4l1():
    fig, ax = ny(3.8, 3.0)
    T = [(0, 0), (1, 0), (0, 1)]
    a_fyll(ax, T); a_poly(ax, T)
    for p in T:
        punkt(ax, p, 4)
    axlar(ax, -0.2, 1.85, -0.2, 1.45)
    linje(ax, [(0, 0), (0.85, 0.85)], KURVA, 1.1, "--")
    a_tal(ax, 0.9, 0.9, "y = x", ha="left", va="bottom")
    a_tal(ax, 0.06, 1.03, "B = (0, 1)", ha="left", va="bottom")
    a_tal(ax, 1.0, -0.06, "A = (1, 0)", va="top")
    a_tal(ax, -0.08, -0.08, "O", ha="right", va="top")
    a_tal(ax, 1.05, 0.45, "x + y = 1", ha="left"); linje(ax, [(1.02, 0.43), (0.74, 0.28)], TYST)
    a_txt(ax, 1.05, 0.2, "T", 13); linje(ax, [(0.98, 0.19), (0.45, 0.2)], TYST)
    ram(ax, -0.35, 1.95, -0.3, 1.55)
    return fig


@figur("M0055M_2024-05-28_u4", "l2")
def a_maj_u4l2():
    fig, ax = ny(7.0, 3.3)
    T = [(0, 0), (4, 1), (2, 3)]
    a_fyll(ax, T); a_poly(ax, T)
    for p in T:
        punkt(ax, p, 4)
    a_axlar(ax, (0, 0), -0.5, 4.9, -0.4, 3.7)
    a_tal(ax, 2.1, 3.05, "B = (2, 3)", ha="left", va="bottom")
    a_tal(ax, 4.1, 1.05, "A = (4, 1)", ha="left", va="bottom")
    a_tal(ax, -0.15, -0.12, "O", ha="right", va="top")
    a_txt(ax, 3.6, 2.5, "T", 14); linje(ax, [(3.45, 2.45), (2.5, 1.7)], TYST)
    pil(ax, (7.0, 2.9), (5.4, 2.9), KURVA, 1.3, rad=0.4); a_txt(ax, 6.2, 3.65, "L", 14)
    o = np.array([8.2, 0]); k = 2.4
    T2 = [(0, 0), (k, 0), (0, k)]
    a_fyll(ax, T2, 0.45, o); a_poly(ax, T2, KURVA, 1.5, o)
    punkt(ax, o + (k, 0), 4); punkt(ax, o + (0, k), 4)
    a_axlar(ax, o, -0.4, 3.4, -0.4, 3.4, "u", "v")
    pil(ax, o, o + (k * 0.55, 0), LINJE, 2.0); pil(ax, o, o + (0, k * 0.55), LINJE, 2.0)
    a_txt(ax, o[0] + 0.75, -0.35, "ē₁", 13); a_txt(ax, o[0] - 0.4, 0.75, "ē₂", 13)
    a_tal(ax, o[0] + 0.15, k + 0.05, "(0, 1)", ha="left", va="bottom")
    a_tal(ax, o[0] + k, -0.18, "(1, 0)", va="top")
    a_tal(ax, o[0] + 1.45, 1.35, "u + v = 1", ha="left")
    a_txt(ax, o[0] + 2.4, 2.5, "T′", 14); linje(ax, [o + (2.2, 2.4), o + (0.55, 1.2)], TYST)
    ram(ax, -0.8, 12.2, -0.75, 4.0)
    return fig


def a_sfarer():
    """Två sfärer med radie 1, centrum (0,0,0) och (0,0,1), sedda från sidan något ovanifrån."""
    fig, ax = ny(3.2, 3.9)
    el = np.radians(8)
    h = np.cos(el)
    for z in (0, 1):
        ax.add_patch(a_Ellipse((0, z * h), 2, 2, facecolor=TYST, edgecolor="none", alpha=0.22))
        ax.add_patch(a_Ellipse((0, z * h), 2, 2, facecolor="none", edgecolor=TYST, lw=0.8))
    a = np.arcsin(0.5)
    u = np.linspace(a, np.pi - a, 100)
    ovre = np.column_stack([np.cos(u), np.sin(u)])                       # från sfären i origo
    nedre = np.column_stack([np.cos(u[::-1]), h - np.sin(u[::-1])])      # från sfären i (0,0,1)
    lins = np.vstack([ovre, nedre])
    ax.add_patch(Polygon(lins, closed=True, facecolor=KURVA, edgecolor="none", alpha=0.55))
    r = np.sqrt(3) / 2
    ax.add_patch(a_Ellipse((0, h / 2), 2 * r, 2 * r * np.sin(el), facecolor="none", edgecolor=a_ROD, lw=2.0))
    ram(ax, -1.08, 1.08, -1.08, h + 1.08)
    return fig


@figur("M0055M_2024-05-28_u5", "u1")
def a_maj_u5():
    return a_sfarer()


@figur("M0055M_2024-10-23_u7", "u1")
def a_okt_u7():
    return a_sfarer()


def a_kupol(x, y):
    return 2 - x * x - 2 * y * y


@figur("M0055M_2024-05-28_u7", "u1")
def a_maj_u7():
    fig, ax = ny(4.4, 3.8)
    az, el = -66, 17
    P = a_proj(az, el)
    d = np.array([np.cos(np.radians(el)) * np.cos(np.radians(az)), np.cos(np.radians(el)) * np.sin(np.radians(az)), np.sin(np.radians(el))])
    # parametrisering: x = r cos t, y = r sin t / sqrt(2)... randen ges av z = x^2: 2x^2 + 2y^2 = 2, dvs x^2 + y^2 <= 1.
    def pt(r, t):
        x, y = r * np.cos(t), r * np.sin(t)
        return np.array([x, y, a_kupol(x, y)])
    R, T = np.linspace(0, 1, 19), np.linspace(0, 2 * np.pi, 49)
    rutor = []
    for i in range(18):
        for j in range(48):
            q = [pt(R[i], T[j]), pt(R[i + 1], T[j]), pt(R[i + 1], T[j + 1]), pt(R[i], T[j + 1])]
            m = sum(q) / 4
            n = np.array([2 * m[0], 4 * m[1], 1.0]); n /= np.linalg.norm(n)
            rutor.append((m @ d, q, float(n @ d)))
    rutor.sort(key=lambda r: r[0])
    for _, q, c in rutor:
        s = [P(*p) for p in q]
        yta(ax, s, 0.30 + 0.35 * max(0, 1 - abs(c)))
    rand = np.array([P(*pt(1, t)) for t in np.linspace(0, 2 * np.pi, 300)])
    linje(ax, rand, KURVA, 1.6)
    # silhuett
    sil = []
    for t in np.linspace(0, 2 * np.pi, 721):
        for r in np.linspace(0, 1, 101):
            x, y = r * np.cos(t), r * np.sin(t)
            if (2 * x * d[0] + 4 * y * d[1] + d[2]) < 0:
                sil.append(P(x, y, a_kupol(x, y))); break
    if sil:
        sil = np.array(sil)
        br = np.where(np.linalg.norm(np.diff(sil, axis=0), axis=1) > 0.15)[0] + 1
        for del_ in np.split(sil, br):
            if len(del_) > 1:
                linje(ax, del_, KURVA, 1.2)
    normaler = [(0, 0)] + [(0.42, t) for t in np.linspace(0, 2 * np.pi, 7)[:-1]] + \
               [(0.74, t) for t in np.linspace(0.3, 2 * np.pi + 0.3, 12)[:-1]] + \
               [(1.0, t) for t in np.linspace(0.05, 2 * np.pi + 0.05, 17)[:-1]]
    for r, t in normaler:
        p = pt(r, t)
        n = np.array([2 * p[0], 4 * p[1], 1.0]); n /= np.linalg.norm(n)
        bak = n @ d < -0.05
        pil(ax, P(*p), P(*(p + 0.38 * n)), a_ROD, 0.7 if bak else 1.2)
    ax.relim(); ax.autoscale_view()
    ram(ax, -1.75, 1.75, -0.2 + rand[:, 1].min(), P(0, 0, 2.55)[1])
    return fig


@figur("M0055M_2024-05-28_u7", "l1")
def a_maj_u7l1():
    fig, ax = ny(3.2, 2.3)
    a_tal(ax, -0.2, 1.3, "(±)", 15)
    for y, s in ((2.0, "2x"), (1.3, "4y"), (0.6, "1")):
        a_txt(ax, 1.1, y, s, 15)
    for x, d in ((0.45, 0.14), (1.75, -0.14)):
        linje(ax, [(x + d, 2.4), (x, 2.4), (x, 0.2), (x + d, 0.2)])
    t = np.linspace(0, 2 * np.pi, 200)
    linje(ax, np.column_stack([1.1 + 0.3 * np.cos(t), 0.6 + 0.3 * np.sin(t)]), KURVA, 1.3, "--")
    pil(ax, (2.0, 0.05), (1.46, 0.45), KURVA)
    a_tal(ax, 2.07, 0.0, "positiv!", 12, "left", color=KURVA)
    ram(ax, -0.6, 3.1, -0.2, 2.5)
    return fig


# ============================ Tenta 29 aug 2024 ============================================
@figur("M0055M_2024-08-29_u5", "l1")
def a_aug_u5():
    fig, ax = ny(4.4, 2.8)
    x = np.linspace(-1, 1, 200)
    D = np.column_stack([x, x * x])
    yta(ax, D); linje(ax, D, KURVA, 1.7)
    xx = np.linspace(-1.25, 1.25, 200); linje(ax, np.column_stack([xx, xx * xx]), KURVA, 1.7)
    axlar(ax, -1.7, 1.9, -0.3, 1.9)
    linje(ax, [(-1.45, 1), (1.45, 1)], KURVA, 1.3)
    punkt(ax, (-1, 1), 4.5); punkt(ax, (1, 1), 4.5)
    a_tal(ax, -1.07, 1.06, "(−1, 1)", ha="right", va="bottom")
    a_tal(ax, 1.12, 0.94, "(1, 1)", ha="left", va="top")
    a_tal(ax, 1.3, 1.55, "y = x²", ha="left")
    a_tal(ax, 1.5, 1.0, "y = 1", ha="left")
    a_txt(ax, -0.4, 0.62, "D", 13)
    ram(ax, -1.95, 2.1, -0.4, 2.0)
    return fig


def a_parabel(ax):
    x = np.linspace(0, 2, 300)
    linje(ax, np.column_stack([x, 2 * x - x * x]), KURVA, 1.7)


@figur("M0055M_2024-08-29_u6", "u1")
def a_aug_u6u():
    fig, ax = ny(4.0, 2.5)
    a_parabel(ax)
    axlar(ax, -0.5, 2.5, -0.3, 1.5)
    punkt(ax, (0, 0), 5); punkt(ax, (2, 0), 5)
    a_txt(ax, 1.0, 0.22, "C", 13, color=KURVA)
    pil(ax, (0.9, 0.33), (0.42, 2 * 0.42 - 0.42 ** 2), KURVA)
    ram(ax, -0.6, 2.6, -0.35, 1.55)
    return fig


@figur("M0055M_2024-08-29_u6", "l1")
def a_aug_u6l():
    fig, ax = ny(4.0, 2.5)
    a_parabel(ax)
    f = lambda x: 2 * x - x * x
    for a in (0.5, 1.55):
        pil(ax, (a - 0.05, f(a - 0.05)), (a + 0.05, f(a + 0.05)), KURVA, 1.7)
    axlar(ax, -0.4, 2.6, -0.35, 1.5)
    punkt(ax, (0, 0), 5); punkt(ax, (2, 0), 5)
    a_tal(ax, -0.06, -0.06, "(0, 0)", ha="right", va="top")
    a_tal(ax, 2.0, -0.12, "(2, 0)", va="top")
    a_txt(ax, 1.75, 1.15, "C", 13); linje(ax, [(1.67, 1.08), (1.35, 0.9)], TYST)
    ram(ax, -0.6, 2.7, -0.45, 1.55)
    return fig


a_PT = a_proj(-33, 18)


def a_tetraeder(ax, P, sida, streck=True):
    V = [P(0, 0, 0), P(1, 0, 0), P(0, 2, 0), P(0, 0, 2)]
    for tri in sida:
        yta(ax, [V[i] for i in tri], 0.5)
    for i, j in ((1, 2), (1, 3), (2, 3), (0, 1), (0, 3), (0, 2)):
        linje(ax, [V[i], V[j]], LINJE, 1.1 if (i, j) != (0, 2) or not streck else 0.6, "-" if (i, j) != (0, 2) else "--")
    return V


@figur("M0055M_2024-08-29_u7", "u1")
def a_aug_u7u():
    fig, ax = ny(3.6, 3.4)
    P = a_PT
    V = a_tetraeder(ax, P, [(1, 2, 3), (0, 1, 3)])
    for v in V:
        punkt(ax, v, 3.5)
    for i, slut, n, d in ((1, (2.1, 0, 0), "x", (-0.13, -0.02)), (2, (0, 2.7, 0), "y", (0.02, -0.17)), (3, (0, 0, 2.55), "z", (-0.13, -0.02))):
        e = P(*slut); pil(ax, V[i], e); a_txt(ax, e[0] + d[0], e[1] + d[1], n, 13)
    ax.relim(); ax.autoscale_view()
    ram(ax, -0.4, 2.6, -0.95, 2.55)
    return fig


@figur("M0055M_2024-08-29_u7", "l1")
def a_aug_u7l():
    fig, ax = ny(6.2, 3.4)
    P = a_PT
    V = a_tetraeder(ax, P, [(1, 2, 3)])
    for v in V[1:]:
        punkt(ax, v, 3.5)
    for i, slut, n in ((1, (2.3, 0, 0), "x"), (2, (0, 3.0, 0), "y"), (3, (0, 0, 2.7), "z")):
        e = P(*slut); pil(ax, V[i], e); a_txt(ax, e[0] + 0.14, e[1], n, 12)
    a_tal(ax, V[3][0] - 0.1, V[3][1] + 0.08, "(0, 0, 2)", ha="right", va="bottom")
    a_tal(ax, V[2][0] + 0.05, V[2][1] - 0.14, "(0, 2, 0)", va="top", ha="left")
    a_tal(ax, V[1][0] - 0.1, V[1][1] - 0.08, "(1, 0, 0)", ha="right", va="top")
    c = np.array([1, 2, 2]) / 3 if False else np.array([1 / 3, 2 / 3, 2 / 3])
    n = np.array([2, 1, 1]) / np.sqrt(6)
    pil(ax, P(*c), P(*(c + 0.9 * n)), KURVA, 1.8)
    q = P(*(c + 0.9 * n)); a_txt(ax, q[0] + 0.05, q[1] + 0.24, "N̂", 13)
    a_txt(ax, 2.3, 1.55, "Y", 14); pil(ax, (2.15, 1.55), tuple(P(0.2, 0.55, 1.05)), rad=0.25)
    o = np.array([4.6, -0.2]); k = 0.95
    T = [(0, 0), (1 * k, 0), (0, 2 * k)]
    a_fyll(ax, T, 0.45, o); a_poly(ax, T, KURVA, 1.5, o)
    a_axlar(ax, o, -0.3, 2.2, -0.3, 2.6)
    punkt(ax, o + (k, 0), 4); punkt(ax, o + (0, 2 * k), 4)
    a_tal(ax, o[0] - 0.12, o[1] + 2 * k, "(0, 2)", ha="right")
    a_tal(ax, o[0] + k, o[1] - 0.14, "(1, 0)", va="top")
    a_tal(ax, o[0] + 0.62, o[1] + 1.05, "2x + y = 2", ha="left")
    a_txt(ax, o[0] - 0.45, o[1] + 0.8, "Y′", 13); pil(ax, o + (-0.32, 0.8), o + (0.25, 0.6))
    ram(ax, -1.1, 7.3, -1.1, 2.9)
    return fig


# ---------------------------------------------------------------------------------------------
# M0055M 2025 (S9)
# --- M0055M 2025 (grupp B) -----------------------------------------------------------------------
def b_curve(ax, x, y, color=KURVA, lw=1.6, ls="-"):
    ax.plot(x, y, color=color, lw=lw, ls=ls)


def b_hull(pts):
    p = sorted(set(map(tuple, np.round(np.asarray(pts), 5))))
    def halv(seq):
        h = []
        for q in seq:
            while len(h) >= 2 and ((h[-1][0]-h[-2][0])*(q[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(q[0]-h[-2][0])) <= 0:
                h.pop()
            h.append(q)
        return h[:-1]
    return np.array(halv(p) + halv(p[::-1]))


def b_sluten(ax, pts, color=KURVA, lw=1.3, ls="-"):
    p = np.vstack([pts, pts[:1]])
    ax.plot(p[:, 0], p[:, 1], color=color, lw=lw, ls=ls)


def b_front(x, y, z):
    """Sant där punkten på en sfär runt origo är vänd mot betraktaren (samma vy som P3)."""
    a, e = np.radians(28), np.radians(20)
    return np.cos(e)*np.cos(a)*x + np.cos(e)*np.sin(a)*y + np.sin(e)*z >= 0


def b_delad(ax, x, y, z, color=KURVA, lw=1.3):
    """Kurva på en sfär: heldragen framtill, streckad baktill."""
    f = b_front(x, y, z)
    q = P3(x, y, z)
    for val, ls, w in ((f, "-", lw), (~f, "--", lw * 0.7)):
        r = np.where(val[:, None], q, np.nan)
        ax.plot(r[:, 0], r[:, 1], color=color, lw=w, ls=ls)


def b_axlar_xy(ax, x0, x1, y0, y1):
    axlar(ax, x0, x1, y0, y1)


# Tenta 14 jan 2025 ------------------------------------------------------------------------------
@figur("M0055M_2025-01-14_u1", "l1")
def b_normal_tangent():
    # Skiss utan mått; riktningarna efter lösningens tal n = (1, 4), v = (-4, 1), bågen går nedåt åt höger.
    fig, ax = ny(3.6, 2.4)
    x = np.linspace(-2.6, 1.9, 200)
    b_curve(ax, x, -0.25 * x - 0.13 * x ** 2)
    n = np.array([1, 4]) / np.sqrt(17); v = np.array([-4, 1]) / np.sqrt(17)
    pil(ax, (0, 0), 1.4 * n, KURVA, 1.2); pil(ax, (0, 0), 1.6 * v, KURVA, 1.2)
    linje(ax, [0.28 * n, 0.28 * n + 0.28 * v, 0.28 * v], LINJE, 0.8)
    punkt(ax, (0, 0), 5)
    var(ax, 1.4 * n[0] + 0.1, 1.4 * n[1] - 0.1, "n̄")
    var(ax, -1.35, -0.1, "v̄")
    var(ax, -0.1, -0.5, "P")
    var(ax, 2.0, -1.0, "C", color=KURVA)
    ram(ax, -2.8, 2.4, -1.15, 1.7)
    return fig


def b_drake(ax, stil):
    h = [(0, 0), (1, 1), (0, 3), (-1, 1)]
    yta(ax, h, stil)
    linje(ax, h + h[:1], KURVA, 1.6)
    axlar(ax, -1.7, 1.75, -0.55, 3.5)
    for p in h:
        punkt(ax, p, 4)


@figur("M0055M_2025-01-14_u4", "u1")
def b_drake_uppgift():
    fig, ax = ny(3.2, 3.4)
    b_drake(ax, 0.6)
    linje(ax, [(0, 0), (0, 3)], KURVA, 1.6)
    var(ax, 0.1, 3.0, "B", va="center"); var(ax, 1.1, 1.0, "A", va="center")
    var(ax, -1.1, 1.0, "C", ha="right", va="center"); var(ax, 0.22, 1.3, "U", va="center")
    ram(ax, -1.8, 1.9, -0.65, 3.6)
    return fig


@figur("M0055M_2025-01-14_u4", "l1")
def b_drake_delad():
    fig, ax = ny(4.4, 3.6)
    b_drake(ax, 0.35)
    linje(ax, [(0, 0), (0, 3)], KURVA, 1.0)
    var(ax, 0.1, 3.05, "B", va="center"); var(ax, 1.08, 0.82, "A", va="center")
    var(ax, -1.12, 1.0, "C", ha="right", va="center"); var(ax, -0.12, -0.28, "O", ha="right")
    pil(ax, (1.45, 2.1), (0.3, 1.45), rad=0.2); var(ax, 1.52, 2.1, "U₁", va="center")
    pil(ax, (-1.45, 2.25), (-0.35, 1.45), rad=-0.2); var(ax, -1.52, 2.25, "U₂", ha="right", va="center")
    pil(ax, (1.0, 3.1), (0.45, 2.15), rad=0.15); ord_(ax, 1.0, 3.2, "y = 3 − 2x", va="center")
    pil(ax, (0.75, -0.55), (0.55, 0.47), rad=0.1); ord_(ax, 0.55, -0.75, "y = x", va="center")
    ram(ax, -2.3, 2.3, -0.95, 3.6)
    return fig


@figur("M0055M_2025-01-14_u5", "u1")
def b_kropp_paraboloider():
    # x^2 + 3y^2 <= z <= 8 - x^2 - y^2; C: x = 2cos t, y = √2 sin t, z = 4cos²t + 6 sin²t. Inga axlar (som originalet).
    fig, ax = ny(2.6, 3.6)
    a, e = np.radians(52), np.radians(16)
    def Q(x, y, z):
        x, y, z = np.broadcast_arrays(x, y, z)
        return np.stack([-np.sin(a)*x + np.cos(a)*y, -np.sin(e)*(np.cos(a)*x + np.sin(a)*y) + np.cos(e)*z], axis=-1)
    r, t = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 2*np.pi, 240))
    x, y = 2*r*np.cos(t), np.sqrt(2)*r*np.sin(t)
    ned, upp = Q(x, y, x**2 + 3*y**2).reshape(-1, 2), Q(x, y, 8 - x**2 - y**2).reshape(-1, 2)
    h = b_hull(np.vstack([ned, upp]))
    yta(ax, h, 0.6); b_sluten(ax, h, KURVA, 1.5)
    s = np.linspace(0, 2*np.pi, 500)
    xc, yc = 2*np.cos(s), np.sqrt(2)*np.sin(s)
    c = Q(xc, yc, xc**2 + 3*yc**2)
    # synlig del: utåtnormalen till den övre ytan (2x, 2y, 1) pekar mot betraktaren
    syn = np.cos(e)*np.cos(a)*2*xc + np.cos(e)*np.sin(a)*2*yc + np.sin(e) >= 0
    for val, ls, lw in ((syn, (0, (4, 2)), 2.0), (~syn, (0, (2, 3)), 0.8)):
        d = np.where(val[:, None], c, np.nan)
        ax.plot(d[:, 0], d[:, 1], color=LINJE, lw=lw, ls=ls)
    alla = np.vstack([ned, upp])
    ram(ax, alla[:, 0].min()-0.2, alla[:, 0].max()+0.2, alla[:, 1].min()-0.2, alla[:, 1].max()+0.2)
    return fig


@figur("M0055M_2025-01-14_u5", "l1")
def b_snitt_och_ellips():
    fig, ax = ny(6.0, 2.8)
    x = np.linspace(-2.6, 2.6, 200)
    b_curve(ax, x, x**2, lw=1.4); b_curve(ax, x, 8 - x**2, lw=1.4)
    s = np.linspace(-2, 2, 100)
    b_curve(ax, s, 4 + 1.6*(1 - (s/2)**2), lw=1.0, ls="--")
    pil(ax, (-3.2, 0), (3.6, 0)); pil(ax, (0, -1.3), (0, 9.4))
    var(ax, 3.55, -0.75, "x"); var(ax, -0.55, 8.9, "z")
    punkt(ax, (-2, 4)); punkt(ax, (2, 4))
    pil(ax, (1.55, 8.1), (0.95, 5.3), rad=0.15); var(ax, 1.6, 8.3, "C")
    ord_(ax, 2.95, 6.4, "z = x² + 3x²", va="center")
    ord_(ax, 2.95, 2.0, "z = 8 − x² − y²", va="center")
    # xy-planet, samma ram flyttad åt höger
    cx, cy, k = 10.0, 4.0, 1.5
    t = np.linspace(0, 2*np.pi, 300)
    b_curve(ax, cx + k*2*np.cos(t), cy + k*np.sqrt(2)*np.sin(t), lw=1.4)
    pil(ax, (cx - 3.8, cy), (cx + 4.2, cy)); pil(ax, (cx, cy - 3.4), (cx, cy + 4.4))
    var(ax, cx + 4.15, cy - 0.75, "x"); var(ax, cx - 0.5, cy + 4.0, "y")
    punkt(ax, (cx + 2*k, cy)); punkt(ax, (cx, cy + np.sqrt(2)*k))
    ord_(ax, cx + 0.2, cy + np.sqrt(2)*k + 0.35, "(0, √2)")
    ord_(ax, cx + 2*k - 0.1, cy - 0.45, "(2, 0)", ha="right", va="top")
    pil(ax, (cx + 2.4, cy + 2.9), (cx + 1.55, cy + 1.45)); var(ax, cx + 2.45, cy + 2.9, "C")
    pil(ax, (cx + 2.3, cy - 2.7), (cx + 1.6, cy - 1.35)); ord_(ax, cx + 1.3, cy - 3.3, "x² + 2y² = 4")
    ram(ax, -3.4, 15.0, -1.5, 9.6)
    return fig


@figur("M0055M_2025-01-14_u7", "u1")
def b_kalott():
    fig, ax = ny(3.2, 3.2)
    t = np.linspace(0, 2*np.pi, 500)
    R = np.column_stack([np.cos(t), np.sin(t)])
    yta(ax, R, 0.18); b_sluten(ax, R, TYST, 1.1)
    r = np.sqrt(3)/2
    cirk = P3(r*np.cos(t), r*np.sin(t), 0.5 + 0*t)
    s, u = np.meshgrid(np.linspace(0, np.pi/3, 80), t)
    xx, yy, zz = np.sin(s)*np.cos(u), np.sin(s)*np.sin(u), np.cos(s)
    k = b_hull(P3(xx, yy, zz).reshape(-1, 2))
    yta(ax, k, 0.95); b_sluten(ax, k, KURVA, 1.4)
    f = b_front(r*np.cos(t), r*np.sin(t), 0.5)
    for val, ls, lw in ((f, "--", 1.2), (~f, ":", 0.8)):
        d = np.where(val[:, None], cirk, np.nan)
        ax.plot(d[:, 0], d[:, 1], color=LINJE, lw=lw, ls=ls)
    ram(ax, -1.08, 1.08, -1.08, 1.08)
    return fig


@figur("M0055M_2025-01-14_u7", "l1")
def b_tecken_z():
    fig, ax = ny(3.6, 2.4)
    for y, s in ((2.0, "x"), (1.3, "y"), (0.6, "z")):
        var(ax, 0.7, y, s, ha="center", va="center")
    for x, d in ((0.2, 0.14), (1.2, -0.14)):
        linje(ax, [(x + d, 2.4), (x, 2.4), (x, 0.2), (x + d, 0.2)])
    t = np.linspace(0, 2*np.pi, 200)
    b_curve(ax, 0.7 + 0.28*np.cos(t), 0.6 + 0.28*np.sin(t), lw=1.1, ls="--")
    ord_(ax, 1.55, 1.3, "sin s", va="center", fontsize=12)
    linje(ax, [(1.55, 1.05), (1.6, 0.92), (1.85, 0.92), (1.92, 0.8), (1.99, 0.92), (2.24, 0.92), (2.29, 1.05)], KURVA, 1.0)
    ord_(ax, 1.92, 0.6, "≥ 0", ha="center", va="top", color=KURVA)
    pil(ax, (0.7, -0.35), (0.7, 0.3), KURVA)
    ord_(ax, 0.1, -0.45, "Skall vara > 0", va="top", color=KURVA)
    ram(ax, -0.1, 3.0, -0.8, 2.6)
    return fig


@figur("M0055M_2025-01-14_u7", "l2")
def b_skiva_B():
    fig, ax = ny(3.6, 2.6)
    t = np.linspace(0, 2*np.pi, 300)
    e = np.column_stack([2*np.cos(t), 0.55*np.sin(t)])
    yta(ax, e, 0.7); b_sluten(ax, e, KURVA, 1.5)
    s = np.linspace(0, np.pi, 100)
    b_curve(ax, 1.5*np.cos(s), 0.35 + 1.15*np.sin(s), lw=1.0, ls="--")
    pil(ax, (0, 0), (0, -1.3), KURVA, 1.4); punkt(ax, (0, 0), 3.5)
    linje(ax, [(1.55, 0.45), (2.2, 1.0)]); var(ax, 2.25, 1.0, "B")
    ord_(ax, 0, -1.45, "N̂ = (0, 0, −1)", ha="center", va="top")
    ram(ax, -2.3, 2.7, -1.9, 1.7)
    return fig


# Tenta 13 mars 2025 -----------------------------------------------------------------------------
@figur("M0055M_2025-03-13_u4", "u1")
def b_omrade_hyperbel():
    # U: 4/(x+1) <= y <= 7 - 2x, skärning i (-1/2, 8) och (3, 1). Inga axlar (som originalet).
    fig, ax = ny(3.8, 3.0)
    x = np.linspace(-0.5, 3, 300)
    yta(ax, np.vstack([np.column_stack([x, 4/(x+1)]), [(-0.5, 8)]]), 0.8)
    b_curve(ax, x, 4/(x+1), LINJE, 1.4); b_curve(ax, x, 7 - 2*x, LINJE, 1.4)
    for a, b in ((-0.575, -0.5), (3, 4.0)):
        s = np.linspace(a, b, 60)
        b_curve(ax, s, 4/(s+1), LINJE, 1.0, "--")
    for a, b in ((-1.1, -0.5), (3, 3.6)):
        s = np.linspace(a, b, 2)
        b_curve(ax, s, 7 - 2*s, LINJE, 1.0, "--")
    punkt(ax, (-0.5, 8), 4); punkt(ax, (3, 1), 4)
    var(ax, 1.05, 3.3, "U", ha="center")
    ax.set_aspect("auto")
    ram(ax, -1.3, 4.2, 0.1, 9.7)
    return fig


@figur("M0055M_2025-03-13_u5", "u1")
def b_tvarsnitt():
    # z = 2,5 (originalet visar ett z mellan 2 och 3): x = z, y = z, x + y = z streckade.
    fig, ax = ny(3.8, 3.4)
    z = 2.5
    d = [(z - 1, 1), (z, 1), (z, z), (1, z), (1, z - 1)]
    yta(ax, d, 0.85); linje(ax, d + d[:1], KURVA, 2.0)
    for v in (1, 3):
        linje(ax, [(v, 0.5), (v, 3.5)]); linje(ax, [(0.5, v), (3.5, v)])
        ord_(ax, v, 0.42, f"x = {v}", ha="center", va="top")
        ord_(ax, 3.6, v, f"y = {v}", va="center")
    linje(ax, [(z, 0.5), (z, 3.5)], LINJE, 0.9, "--")
    linje(ax, [(0.5, z), (3.5, z)], LINJE, 0.9, "--")
    linje(ax, [(0.0, z), (z, 0.0)], LINJE, 0.9, "--")   # x + y = z
    var(ax, 1.78, 1.75, "D(z)", ha="center", va="center")
    ram(ax, -0.1, 4.3, 0.05, 3.65)
    return fig


def b_triangel(ax, h):
    linje(ax, h + h[:1], LINJE, 1.4)
    for p in h:
        punkt(ax, p, 4)


@figur("M0055M_2025-03-13_u6", "u1")
def b_triangel_kurva():
    fig, ax = ny(3.4, 3.0)
    axlar(ax, -1.25, 1.3, -1.25, 1.3)
    b_triangel(ax, [(-1, 0), (0, -1), (1, 1)])
    var(ax, -1.06, 0.07, "A", ha="right"); var(ax, 0.08, -1.04, "B", va="center"); var(ax, 1.07, 1.0, "P", va="center")
    ram(ax, -1.35, 1.4, -1.35, 1.4)
    return fig


# Tenta 28 maj 2025 ------------------------------------------------------------------------------
@figur("M0055M_2025-05-28_u4", "u1")
def b_triangel_T():
    fig, ax = ny(3.4, 3.0)
    h = [(1, 0), (0, 1), (-1, -1)]
    yta(ax, h, 0.85)
    axlar(ax, -1.25, 1.35, -1.25, 1.3)
    b_triangel(ax, h)
    var(ax, 1.03, 0.09, "A"); var(ax, 0.08, 1.0, "B"); var(ax, -0.93, -1.08, "C", va="top")
    ram(ax, -1.4, 1.45, -1.4, 1.4)
    return fig


@figur("M0055M_2025-05-28_u4", "l1")
def b_triangel_delad():
    fig, ax = ny(4.6, 3.6)
    h = [(1, 0), (0, 1), (-1, -1)]
    yta(ax, h, 0.35)
    linje(ax, h + h[:1], KURVA, 1.6)
    linje(ax, [(0, 1.25), (0, -1.05)], KURVA, 1.0, "--")
    for p in h:
        punkt(ax, p, 4)
    var(ax, -0.05, 1.12, "B", ha="right"); var(ax, 1.02, -0.2, "A"); var(ax, -1.14, -1.18, "C")
    pil(ax, (-1.35, 0.15), (-0.2, -0.05), rad=-0.15); var(ax, -1.42, 0.15, "T₁", ha="right", va="center")
    pil(ax, (1.0, 1.15), (0.2, 0.4), rad=0.15); var(ax, 1.05, 1.15, "T₂", va="center")
    pil(ax, (-1.15, 0.85), (-0.45, 0.1), rad=0.1); ord_(ax, -1.2, 0.9, "y = 2x + 1", ha="right", va="center")
    pil(ax, (1.25, 0.6), (0.6, 0.4)); ord_(ax, 1.3, 0.6, "x + y = 1", va="center")
    pil(ax, (0.75, -0.8), (0.4, -0.3), rad=0.15); ord_(ax, 0.55, -0.95, "y = (x − 1)/2", va="center")
    ord_(ax, 0, -1.18, "x = 0", ha="center", va="top")
    ram(ax, -2.4, 2.3, -1.45, 1.4)
    return fig


@figur("M0055M_2025-05-28_u5", "u1")
def b_talt():
    # Tvärsnitten ur figuren: liksidiga trianglar, basen är kordan i skivan x^2 + y^2 <= a^2 (a = 1).
    fig, ax = ny(4.2, 3.4)
    t = np.linspace(0, 2*np.pi, 300)
    bas = P3(np.cos(t), np.sin(t), 0*t)
    b_sluten(ax, bas, LINJE, 1.1)
    def tri(x):
        w = np.sqrt(max(1 - x*x, 0))
        return P3(np.array([x, x, x]), np.array([-w, 0, w]), np.array([0, np.sqrt(3)*w, 0]))
    for k, x in enumerate(np.linspace(-0.96, 0.96, 17)):   # bakifrån och fram, varje skiva täcker dem bakom
        T = tri(x)
        ax.add_patch(Polygon(T, closed=True, facecolor=FYLL, edgecolor=KURVA, lw=1.0, zorder=3 + k * 0.1))
    for slut, namn, d in (((1.75, 0, 0), "x", (-0.02, 0.1)), ((0, 1.6, 0), "y", (0.0, 0.08)), ((0, 0, 2.3), "z", (-0.17, -0.12))):
        fran = {"x": P3(np.cos(0), 0, 0), "y": P3(0, 1, 0), "z": P3(0, 0, np.sqrt(3))}[namn]
        e = P3(*slut)
        pil(ax, fran, e); ax.patches[-1].set_zorder(6); var(ax, e[0] + d[0], e[1] + d[1], namn)
    ram(ax, -1.45, 1.75, -0.95, 2.3)
    return fig


@figur("M0055M_2025-05-28_u5", "l1")
def b_liksidig():
    fig, ax = ny(3.4, 2.8)
    h = np.sqrt(3)
    linje(ax, [(-1, 0), (0, h), (1, 0), (-1, 0)], KURVA, 1.6)
    linje(ax, [(0, h), (0, 0)], KURVA, 1.0, "--")
    linje(ax, [(0, 0.16), (0.16, 0.16), (0.16, 0)], LINJE, 0.8)
    var(ax, -0.62, 0.95, "L", ha="right"); var(ax, 0.62, 0.95, "L")
    var(ax, 0.1, 0.7, "h")
    for a, b in ((-1, 0), (0, 1)):
        ax.add_patch(FancyArrowPatch((a, -0.22), (b, -0.22), arrowstyle="<|-|>,head_length=4,head_width=2", color=KURVA, lw=0.9, shrinkA=0, shrinkB=0))
        ord_(ax, (a + b)/2, -0.38, "L/2", ha="center", va="top")
    ram(ax, -1.3, 1.3, -0.75, 1.95)
    return fig


@figur("M0055M_2025-05-28_u5", "l2")
def b_snitt_talt():
    # a = 1. Etiketten (0, √3a/2) vid toppen är originalets (stämmer inte: sidan 2a ger höjden √3 a, så ritad).
    fig, ax = ny(7.0, 3.2)
    h = np.sqrt(3)
    x0 = 0.6; w = np.sqrt(1 - x0*x0)
    T = [(-w, 0), (0, h*w), (w, 0)]
    yta(ax, T, 0.8)
    linje(ax, [(-1, 0), (0, h), (1, 0)], KURVA, 1.6); linje(ax, T + T[:1], KURVA, 1.3)
    pil(ax, (-1.55, 0), (1.75, 0)); pil(ax, (0, -0.25), (0, 2.25))
    var(ax, 1.7, -0.2, "y"); var(ax, -0.14, 2.15, "z")
    for p in ((0, h), (0, h*w), (-1, 0), (1, 0)):
        punkt(ax, p, 4)
    ord_(ax, 0.12, h + 0.02, "(0, √3a/2)", va="center")
    pil(ax, (0.95, 1.15), (0.3, 0.75), rad=0.2); var(ax, 1.0, 1.15, "T(x)", va="center")
    var(ax, -1.02, -0.15, "−a", ha="right", va="top"); var(ax, 1.02, -0.15, "a", va="top")
    for px, tx, s, ha in ((-w, -0.85, "(−√(a²−x²), 0)", "center"), (w, 0.85, "(√(a²−x²), 0)", "center")):
        punkt(ax, (px, 0), 3)
        linje(ax, [(px, -0.05), (tx, -0.5)], TYST, 0.7)
        ord_(ax, tx, -0.55, s, ha=ha, va="top", fontsize=9)
    c = np.array([4.3, 0.75]); R = 1.2
    t = np.linspace(0, 2*np.pi, 300)
    b_curve(ax, c[0] + R*np.cos(t), c[1] + R*np.sin(t), lw=1.4)
    pil(ax, c - (1.55, 0), c + (1.75, 0)); pil(ax, c - (0, 1.45), c + (0, 1.65))
    var(ax, c[0] + 1.72, c[1] - 0.2, "x"); var(ax, c[0] - 0.16, c[1] + 1.55, "y")
    top, bot = c + R*np.array([x0, w]), c + R*np.array([x0, -w])
    linje(ax, [top, bot], KURVA, 3.0); punkt(ax, top, 4); punkt(ax, bot, 4)
    ord_(ax, top[0] + 0.1, top[1] + 0.12, "(x, √(a²−x²))", fontsize=9)
    ord_(ax, bot[0] + 0.1, bot[1] - 0.12, "(x, −√(a²−x²))", va="top", fontsize=9)
    pil(ax, (6.0, 0.25), (top[0] + 0.05, 0.45), rad=-0.15); var(ax, 6.05, 0.25, "T(x)", va="center")
    pil(ax, (6.0, 1.3), (c[0] + R*0.97, c[1] + R*0.25)); ord_(ax, 6.05, 1.3, "x² + y² = a²", va="center", fontsize=9)
    ram(ax, -1.75, 7.1, -0.95, 2.45)
    return fig


@figur("M0055M_2025-05-28_u6", "u1")
def b_kurva_C():
    fig, ax = ny(3.4, 3.0)
    t = np.linspace(0, 1, 300)
    b_curve(ax, t**2 - 3*t + 3, 2*t**2 - t + 1, LINJE, 1.6)
    axlar(ax, -0.25, 3.5, -0.25, 3.0)
    punkt(ax, (1, 2), 4); punkt(ax, (3, 1), 4)
    ram(ax, -0.35, 3.65, -0.35, 3.15)
    return fig


@figur("M0055M_2025-05-28_u7", "u1")
def b_halvsfar():
    fig, ax = ny(3.8, 2.9)
    u, v = np.meshgrid(np.linspace(0, 2*np.pi, 241), np.linspace(0, np.pi/2, 80))
    h = b_hull(P3(np.cos(v)*np.cos(u), np.cos(v)*np.sin(u), np.sin(v)).reshape(-1, 2))
    yta(ax, h, 0.7); b_sluten(ax, h, KURVA, 1.4)
    t = np.linspace(0, 2*np.pi, 500)
    f = b_front(np.cos(t), np.sin(t), 0)
    c = P3(np.cos(t), np.sin(t), 0*t)
    for val, ls, lw in ((f, "-", 1.4), (~f, "--", 0.8)):
        d = np.where(val[:, None], c, np.nan)
        ax.plot(d[:, 0], d[:, 1], color=LINJE, lw=lw, ls=ls)
    for p, slut, namn, d in (((1, 0, 0), (1.55, 0, 0), "x", (-0.02, 0.1)), ((0, 1, 0), (0, 1.45, 0), "y", (-0.02, -0.17)), ((0, 0, 1), (0, 0, 1.4), "z", (0.07, -0.1))):
        a0, a1 = P3(*p), P3(*slut)
        linje(ax, [P3(*(-np.array(p))) if namn != "z" else P3(0, 0, 0), a0], LINJE, 0.6)
        pil(ax, a0, a1); var(ax, a1[0] + d[0], a1[1] + d[1], namn)
    ram(ax, -1.35, 1.55, -0.75, 1.45)
    return fig


@figur("M0055M_2025-05-28_u7", "l1")
def b_slutning():
    # Tre skisser: Y (normaler utåt) ∪ B (normal nedåt) = ∂H.
    fig, ax = ny(6.6, 2.4)
    t = np.linspace(0, np.pi, 200)
    def dom(cx): return np.column_stack([cx + np.cos(t), np.sin(t)])
    def ell(cx, a0=0, a1=2*np.pi):
        s = np.linspace(a0, a1, 200); return np.column_stack([cx + np.cos(s), 0.28*np.sin(s)])
    def normaler(cx):
        for v in (25, 90, 155):
            d = np.array([np.cos(np.radians(v)), np.sin(np.radians(v))])
            pil(ax, (cx, 0) + d, (cx, 0) + 1.45*d, KURVA, 1.0)
    for cx in (0, 7.0):
        y = np.vstack([dom(cx), ell(cx, np.pi, 2*np.pi)])
        yta(ax, y, 0.75); linje(ax, dom(cx), KURVA, 1.5); linje(ax, ell(cx, np.pi, 2*np.pi), KURVA, 1.5)
        linje(ax, ell(cx, 0, np.pi), KURVA, 0.8, "--")
        normaler(cx)
    var(ax, 1.4, 0.75, "N̂"); var(ax, 0, -0.55, "Y", ha="center", va="top")
    linje(ax, dom(3.5), KURVA, 0.9, "--")
    e = ell(3.5); yta(ax, e, 0.75); linje(ax, e, KURVA, 1.5)
    pil(ax, (3.5, 0), (3.5, -0.85), KURVA, 1.2)
    var(ax, 3.68, -0.85, "N̂"); var(ax, 2.6, -0.55, "B", ha="right", va="top")
    pil(ax, (7.0, -0.28), (7.0, -0.85), KURVA, 1.0)
    ord_(ax, 1.75, 0.2, "∪", ha="center", fontsize=16); ord_(ax, 5.25, 0.2, "=", ha="center", fontsize=16)
    pil(ax, (8.75, 0.1), (8.02, 0.1)); ord_(ax, 8.8, 0.1, "∂H", va="center", fontsize=12)
    ram(ax, -1.45, 9.5, -1.05, 1.55)
    return fig


# Tenta 28 aug 2025 ------------------------------------------------------------------------------
@figur("M0055M_2025-08-28_u2", "l1")
def b_rektangel():
    fig, ax = ny(3.8, 2.8)
    r = [(0, 0), (3, 0), (3, 2), (0, 2)]
    yta(ax, r, 0.55); linje(ax, [(3, -0.15), (3, 2.15)], LINJE, 1.4); linje(ax, [(-0.15, 2), (3.15, 2)], LINJE, 1.4)
    axlar(ax, -0.4, 3.9, -0.45, 2.7)
    ord_(ax, 3.25, 2.0, "y = 2", va="center")
    pil(ax, (3.6, 1.0), (2.4, 1.0)); var(ax, 3.65, 1.0, "R", va="center")
    ord_(ax, 3.0, -0.28, "x = 3", ha="center", va="top")
    ram(ax, -0.55, 4.3, -0.65, 2.85)
    return fig


@figur("M0055M_2025-08-28_u2", "l2")
def b_rand():
    fig, ax = ny(4.4, 2.8)
    linje(ax, [(0, 0), (3, 0), (3, 2), (0, 2), (0, 0)], KURVA, 1.6)
    for a, b in (((1.35, 0), (1.65, 0)), ((3, 0.85), (3, 1.15)), ((1.65, 2), (1.35, 2)), ((0, 1.15), (0, 0.85))):
        pil(ax, a, b, KURVA, 1.6)
    ord_(ax, 1.5, -0.2, "C₁: y = 0", ha="center", va="top")
    ord_(ax, 3.18, 1.0, "C₂ = x = 3", va="center")
    ord_(ax, 1.5, 2.2, "C₃: y = 2", ha="center")
    pil(ax, (-0.55, 1.0), (-0.08, 1.0))
    ord_(ax, -0.65, 1.1, "C₄:", ha="right", va="bottom"); ord_(ax, -0.65, 0.95, "x = 0", ha="right", va="top")
    ram(ax, -1.5, 4.6, -0.65, 2.65)
    return fig


@figur("M0055M_2025-08-28_u4", "l1")
def b_omrade_under_linjen():
    fig, ax = ny(3.6, 3.0)
    yta(ax, [(0, 0), (1, 0), (1, 1)], 0.7)
    linje(ax, [(-0.12, -0.12), (1.3, 1.3)], KURVA, 1.6)
    linje(ax, [(1, -0.12), (1, 1.2)], LINJE, 0.9); linje(ax, [(-0.12, 1), (1.3, 1)], LINJE, 0.9)
    axlar(ax, -0.3, 1.55, -0.3, 1.5)
    ord_(ax, 1.3, 1.33, "y = x"); ord_(ax, 1.36, 1.0, "y = 1", va="center")
    var(ax, 0.72, 0.32, "T", ha="center")
    ord_(ax, 1.0, -0.18, "x = 1", ha="center", va="top")
    ram(ax, -0.4, 1.85, -0.45, 1.6)
    return fig


@figur("M0055M_2025-08-28_u6", "l1")
def b_enhetscirkel():
    fig, ax = ny(5.0, 3.0)
    t = np.linspace(0, 2*np.pi, 300)
    c = np.column_stack([np.cos(t), np.sin(t)])
    yta(ax, c, 0.6); b_sluten(ax, c, KURVA, 1.6)
    axlar(ax, -1.45, 1.6, -1.35, 1.45)
    linje(ax, [(0.72, 0.72), (1.25, 1.05)]); ord_(ax, 1.3, 1.08, "C: x² + y² = 1", va="center")
    linje(ax, [(0.35, -0.4), (1.25, -0.95)]); ord_(ax, 1.3, -0.98, "D: x² + y² ≤ 1", va="center")
    ram(ax, -1.55, 3.0, -1.45, 1.55)
    return fig


@figur("M0055M_2025-08-28_u7", "u1")
def b_tetraeder_kub():
    fig, ax = ny(3.6, 3.4)
    def Q(p):
        x, y, z = p
        return np.array([0.92*x + 0.62*y, -0.26*x + 0.39*y + z])
    hörn = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    for a in hörn:
        for b in hörn:
            if a < b and sum(abs(i - j) for i, j in zip(a, b)) == 1:
                linje(ax, [Q(a), Q(b)], LINJE, 0.8)
    T = [Q(p) for p in ((0, 0, 0), (0, 0, 1), (1, 0, 1), (0, 1, 1))]
    yta(ax, b_hull(T), 0.85)
    for i, j in ((0, 1), (0, 2), (1, 2), (1, 3), (2, 3)):
        linje(ax, [T[i], T[j]], LINJE, 1.3)
    linje(ax, [T[0], T[3]], LINJE, 0.5)
    for q in T:
        punkt(ax, q, 3)
    ram(ax, -0.1, 1.65, -0.4, 1.5)
    return fig


@figur("M0055M_2025-08-28_u7", "l1")
def b_tvarsnitt_T():
    fig, ax = ny(4.4, 3.0)
    z = 0.62
    yta(ax, [(0, 0), (z, 0), (0, z)], 0.8)
    linje(ax, [(-0.08, z + 0.08), (z + 0.08, -0.08)], KURVA, 1.6)
    linje(ax, [(-0.08, 1.08), (1.08, -0.08)], LINJE, 0.9, "--")
    axlar(ax, -0.2, 1.45, -0.2, 1.35)
    pil(ax, (-0.3, 0.55), (0.14, 0.2), rad=-0.2); var(ax, -0.32, 0.6, "T(z)", ha="right", va="center")
    pil(ax, (0.62, 0.85), (0.32, 0.7)); ord_(ax, 0.65, 0.86, "x + y = 1", va="center")
    pil(ax, (0.8, 0.48), (0.38, 0.26), rad=0.15); ord_(ax, 0.83, 0.49, "x + y = z", va="center")
    ram(ax, -0.75, 1.6, -0.3, 1.45)
    return fig


# Tenta 21 okt 2025 ------------------------------------------------------------------------------
@figur("M0055M_2025-10-21_u6", "u1")
def b_parabel_C():
    fig, ax = ny(3.8, 3.6)
    t = np.linspace(-2, 3, 400)
    x, y = t**2 - 3, 2*t + 1
    b_curve(ax, x, y, KURVA, 1.6)
    axlar(ax, -4.0, 7.6, -3.9, 9.6)
    for s in (-1.55, -0.8, 0.0, 0.8, 1.75, 3.0):
        p = np.array([s*s - 3, 2*s + 1]); d = np.array([2*s, 2.0]); d /= np.linalg.norm(d)
        pil(ax, p, p + 1.9*d, LINJE, 1.1)
    punkt(ax, (1, -3), 4.5, KURVA); punkt(ax, (6, 7), 4.5, KURVA)
    ram(ax, -4.3, 8.4, -4.1, 9.8)
    return fig


@figur("M0055M_2025-10-21_u7", "u1")
def b_sadelskiva():
    # x = u - v²/2, y = v + u²/2, z = uv, u² + v² <= 1. Inga axlar (som originalet).
    fig, ax = ny(4.8, 3.0)
    a, e = np.radians(165), np.radians(9)
    def Q(r, t):
        u, v = r*np.cos(t), r*np.sin(t)
        x, y, z = u - v*v/2, v + u*u/2, u*v
        return np.stack([-np.sin(a)*x + np.cos(a)*y, -np.sin(e)*(np.cos(a)*x + np.sin(a)*y) + np.cos(e)*z], axis=-1)
    R, T = np.linspace(0, 1, 9), np.linspace(0, 2*np.pi, 73)
    for i in range(len(R) - 1):
        for j in range(len(T) - 1):
            yta(ax, [Q(R[i], T[j]), Q(R[i+1], T[j]), Q(R[i+1], T[j+1]), Q(R[i], T[j+1])], 0.45)
    for r in (0.5,):
        p = Q(r, np.linspace(0, 2*np.pi, 300)); linje(ax, p, KURVA, 0.45)
    for t in np.linspace(0, 2*np.pi, 13)[:-1]:
        p = Q(np.linspace(0, 1, 60), t); linje(ax, p, KURVA, 0.45)
    p = Q(1.0, np.linspace(0, 2*np.pi, 400)); linje(ax, p, KURVA, 2.0)
    q = Q(*np.meshgrid(R, T)).reshape(-1, 2)
    ram(ax, q[:, 0].min()-0.12, q[:, 0].max()+0.12, q[:, 1].min()-0.12, q[:, 1].max()+0.12)
    return fig


# ---------------------------------------------------------------------------------------------
# M0055M 2026 (S9)
# ---------------------------------------------------------------------------------------------
# Grupp C: M0055M 2026.

def c_triangel(ax, pts, dots=True):
    yta(ax, pts, 0.8)
    linje(ax, list(pts) + [pts[0]], KURVA, 1.3)
    if dots:
        for p in pts:
            punkt(ax, p, 4)


@figur("M0055M_2026-01-13_u4", "u1")
def c_omrade_t():
    # T: |x| <= y <= (x+4)/3, hörn (0,0), (-1,1), (2,2) (exakt ur olikheten).
    fig, ax = ny(3.6, 2.7)
    c_triangel(ax, [(0, 0), (-1, 1), (2, 2)])
    axlar(ax, -1.45, 2.4, -0.3, 2.4)
    var(ax, 0.32, 0.95, "T")
    ram(ax, -1.55, 2.5, -0.35, 2.5)
    return fig


@figur("M0055M_2026-01-13_u5", "u1")
def c_skivor():
    # U: 0 <= y <= sqrt(x), x <= z <= 1 i enhetskuben, skivad i x-led. Vyn uppmätt i PDF:en:
    # x snett uppåt höger, y snett uppåt vänster, z lodrätt, origo närmast betraktaren.
    def Q(x, y, z):
        return np.array([0.89 * x - 1.54 * y, 0.77 * x + 0.45 * y + 1.55 * z])
    fig, ax = ny(3.6, 3.6)
    fram, bak = [], []
    horn = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    for a in horn:
        for b in horn:
            if a < b and sum(abs(i - j) for i, j in zip(a, b)) == 1:
                dold = (a[0] == 1 and b[0] == 1 and (a[1] == b[1] == 1 or a[2] == b[2] == 0)) or \
                       (a[1] == 1 and b[1] == 1 and a[2] == b[2] == 0)
                (bak if dold else fram).append((a, b))
    for a, b in bak:
        linje(ax, [Q(*a), Q(*b)], LINJE, 0.7)

    def sida(pts):
        ax.add_patch(Polygon(np.array([Q(*p) for p in pts]), closed=True, facecolor=FYLL, edgecolor=KURVA, lw=0.6))

    n = 20
    for k in range(n - 1, -1, -1):
        x0, x1 = k / n, (k + 1) / n
        xm = (x0 + x1) / 2
        h, z0 = np.sqrt(xm), xm
        sida([(x0, 0, 1), (x1, 0, 1), (x1, h, 1), (x0, h, 1)])          # ovansida
        sida([(x0, 0, z0), (x1, 0, z0), (x1, 0, 1), (x0, 0, 1)])        # sidan y = 0
        sida([(x0, 0, z0), (x0, h, z0), (x0, h, 1), (x0, 0, 1)])        # framsidan av skivan
    t = np.linspace(0, 1, 100)
    linje(ax, [Q(s * s, s, 1) for s in t], LINJE, 1.0)
    linje(ax, [Q(s * s, s, s * s) for s in t], LINJE, 1.0)
    for a, b in fram:
        if not (a[1] == b[1] == 0 and a[2] == b[2] == 1):
            linje(ax, [Q(*a), Q(*b)], LINJE, 0.6)
    pil(ax, Q(1, 0, 0), Q(1.22, 0, 0)); pil(ax, Q(0, 1, 0), Q(0, 1.2, 0)); pil(ax, Q(0, 0, 0), Q(0, 0, 1.18))
    var(ax, *(Q(1.22, 0, 0) + (0.08, -0.05)), "x")
    var(ax, *(Q(0, 1.2, 0) + (-0.14, -0.12)), "y")
    ram(ax, -2.15, 1.35, -0.1, 2.85)
    return fig


@figur("M0055M_2026-01-13_u6", "u1")
def c_romb():
    fig, ax = ny(3.6, 3.4)
    P = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    linje(ax, P + [P[0]], KURVA, 1.4)
    axlar(ax, -1.3, 1.75, -1.25, 1.7)
    for p in P:
        punkt(ax, p, 4)
    var(ax, 1.02, -0.07, "A", va="top")
    var(ax, 0.09, 1.04, "B", va="bottom")
    var(ax, -1.04, -0.07, "D", ha="right", va="top")
    var(ax, 0.09, -1.04, "E", va="top")
    ram(ax, -1.45, 1.85, -1.35, 1.8)
    return fig


@figur("M0055M_2026-01-13_u7", "u1")
def c_kon():
    # Y: z = sqrt(x^2+y^2), 0 <= z <= 2, z-axeln upp genom öppningen.
    fig, ax = ny(3.8, 3.0)
    kant = cirkel3(2, 2)
    o = P3(0, 0, 0)
    c = (kant[:, 1].max() + kant[:, 1].min()) / 2
    hx, hy = kant[:, 0].max(), (kant[:, 1].max() - kant[:, 1].min()) / 2
    th0 = np.arcsin(-hy / c)                     # tangeringspunkterna från spetsen
    th = np.linspace(np.pi - th0, 2 * np.pi + th0, 200)
    fram = np.column_stack([hx * np.cos(th), c + hy * np.sin(th)])
    yta(ax, kant, 0.45)                          # öppningen (insidan, ljusare)
    yta(ax, np.vstack([o, fram]), 1.0)           # manteln mot betraktaren
    linje(ax, kant, KURVA, 1.4)
    linje(ax, [fram[0], o, fram[-1]], KURVA, 1.4)
    pil(ax, o, P3(0, 0, 2.55), LINJE, 1.2)
    var(ax, *(P3(0, 0, 2.3) + (-0.16, -0.05)), "z", ha="right")
    ram(ax, -2.3, 2.3, -0.25, 3.0)
    return fig


c_T = [(-2, 1), (2, 1), (-2, 5)]


@figur("M0055M_2026-03-12_u3", "u1")
def c_triangel_t():
    fig, ax = ny(3.2, 3.6)
    c_triangel(ax, c_T)
    axlar(ax, -2.5, 2.6, -0.5, 5.6)
    var(ax, -0.95, 2.1, "T", ha="center")
    ram(ax, -2.6, 2.75, -0.6, 5.7)
    return fig


@figur("M0055M_2026-03-12_u3", "l1")
def c_triangel_rand():
    fig, ax = ny(4.4, 3.9)
    c_triangel(ax, c_T)
    axlar(ax, -3.2, 3.4, -0.6, 5.9)
    for x in (-2, -1, 1, 2):
        linje(ax, [(x, -0.09), (x, 0.09)])
    for y in range(1, 6):
        linje(ax, [(-0.08, y), (0.08, y)])
    punkt(ax, (-1, 2), 4)
    ord_(ax, -2.12, 5.12, "(−2, 5)", ha="right", va="bottom")
    ord_(ax, -2.15, 0.95, "(−2, 1)", ha="right", va="top")
    ord_(ax, 2.15, 1.1, "(2, 1)", va="bottom")
    ord_(ax, -1.05, 2.15, "(−1, 2)", ha="center", va="bottom")
    var(ax, 0.6, 0.45, "C₁", ha="center", fontsize=12)
    pil(ax, (0.85, 3.1), (0.25, 2.8)); var(ax, 0.95, 3.15, "C₂: y = 3 − x", va="center", fontsize=12)
    var(ax, -3.1, 3.7, "C₃", ha="center", fontsize=12); pil(ax, (-2.95, 3.5), (-2.07, 3.0))
    var(ax, -0.95, 3.0, "T", ha="center")
    ram(ax, -3.4, 4.3, -0.7, 6.0)
    return fig


@figur("M0055M_2026-03-12_u3", "l2")
def c_randfunktioner():
    # g1(x) = 2 - x, g2(x) = 4 - x^2 (-2..2), g3(y) = 5 - y: bara formen, som i originalet.
    fig, ax = ny(4.8, 1.4)
    linje(ax, [(0, 1.6), (2, 0.4)], KURVA, 1.6)
    for p in [(0, 1.6), (2, 0.4)]:
        punkt(ax, p, 4)
    t = np.linspace(-1, 1, 100)
    linje(ax, np.column_stack([4 + t, 0.4 + 1.2 * (1 - t ** 2)]), KURVA, 1.6)
    for p in [(3, 0.4), (4, 1.6), (5, 0.4)]:
        punkt(ax, p, 4)
    linje(ax, [(6, 1.6), (8, 0.4)], KURVA, 1.6)
    for p in [(6, 1.6), (8, 0.4)]:
        punkt(ax, p, 4)
    ram(ax, -0.3, 8.3, -0.7, 1.85)
    return fig


@figur("M0055M_2026-03-12_u4", "l1")
def c_omrade_d():
    fig, ax = ny(4.6, 2.3)
    ax.set_aspect(2.0)
    x = np.linspace(0, 4, 300)
    y = np.sqrt(x) / 2
    yta(ax, np.vstack([np.column_stack([x, y]), (0, 1)]), 0.8)
    x2 = np.linspace(0, 4.6, 300)
    linje(ax, np.column_stack([x2, np.sqrt(x2) / 2]), KURVA, 1.6)
    linje(ax, [(0, 1), (4.6, 1)], KURVA, 1.2)
    axlar(ax, -0.4, 5.3, -0.18, 1.6)
    for v in (1, 2, 3, 4):
        linje(ax, [(v, -0.035), (v, 0.035)])
    linje(ax, [(-0.07, 1), (0.07, 1)])
    ord_(ax, 1, -0.07, "1", ha="center", va="top"); ord_(ax, 4, -0.07, "4", ha="center", va="top")
    ord_(ax, -0.15, 1, "1", ha="right", va="center")
    punkt(ax, (4, 1), 5)
    ord_(ax, 4.05, 0.82, "(4, 1)", va="top")
    pil(ax, (1.7, 1.38), (1.0, 0.82), rad=0.2); var(ax, 1.78, 1.4, "D", va="center")
    var(ax, 4.5, 1.28, "y = √x / 2", ha="center", va="bottom", fontsize=12)
    var(ax, 5.0, 1.0, "y = 1", va="center", fontsize=12)
    ram(ax, -0.6, 5.9, -0.25, 1.65)
    return fig


def c_kurva(t):
    return np.column_stack([4 * t ** 3 + 3 * t ** 2 - 3 * t, -4 * t ** 3 + t ** 2 + 3 * t])


def c_kurvbild():
    fig, ax = ny(4.4, 3.0)
    linje(ax, c_kurva(np.linspace(-1, 1, 600)), KURVA, 1.6)
    axlar(ax, -1.0, 4.6, -1.05, 3.0)
    for p in [(2, 2), (4, 0)]:
        punkt(ax, p, 4.5, KURVA)
    ram(ax, -1.1, 4.85, -1.15, 3.1)
    return fig, ax


@figur("M0055M_2026-03-12_u6", "u1")
def c_kurva_c():
    return c_kurvbild()[0]


@figur("M0055M_2026-03-12_u6", "l1")
def c_kurva_c_pilar():
    fig, ax = c_kurvbild()
    for t in (-0.62, 0.3, 0.9):
        a, b = c_kurva(np.array([t - 0.012, t + 0.012]))
        pil(ax, a, b, KURVA, 1.6)
    ord_(ax, 2.12, 2.1, "(2, 2)", va="bottom")
    ord_(ax, 4.0, -0.18, "(4, 0)", ha="center", va="top")
    return fig


@figur("M0055M_2026-03-12_u7", "u1")
def c_talt():
    # Y: (s cos t, s sin t, 3 e^(-s)), 0 <= s <= 1. Inga axlar eller etiketter, som i originalet.
    fig, ax = ny(3.4, 3.2)
    def Q(s, t):
        return P3(s * np.cos(t), s * np.sin(t), 3 * np.exp(-s))
    t = np.linspace(0, 2 * np.pi, 721)
    hoger, vanster = [], []
    for s in np.linspace(0, 1, 120):
        p = Q(s, t)
        hoger.append(p[np.argmax(p[:, 0])]); vanster.append(p[np.argmin(p[:, 0])])
    bas = Q(1.0, t)
    a = np.radians(28)
    fram = Q(1.0, np.linspace(a - np.pi / 2, a + np.pi / 2, 200))
    fram = fram[np.argsort(-fram[:, 0])]
    yta(ax, np.vstack([vanster[::-1], hoger, fram]), 1.0)
    yta(ax, bas, 0.45)
    linje(ax, hoger, KURVA, 1.4); linje(ax, vanster, KURVA, 1.4)
    linje(ax, bas, LINJE, 0.9, "--")
    ram(ax, -1.2, 1.2, 0.55, 2.95)
    return fig


@figur("M0055M_2026-03-12_u7", "l1")
def c_tecken():
    fig, ax = ny(3.6, 2.0)
    t = np.linspace(0, 2 * np.pi, 200)
    var(ax, 0.35, 1.3, "±", ha="center", va="center", fontsize=16)
    linje(ax, np.column_stack([0.35 + 0.26 * np.cos(t), 1.32 + 0.28 * np.sin(t)]), KURVA, 1.2, "--")
    for y, s in ((2.0, "3s e⁻ˢ cos t"), (1.3, "3s e⁻ˢ sin t"), (0.6, "s")):
        var(ax, 2.0, y, s, ha="center", va="center")
    for x, d in ((0.85, 0.12), (3.15, -0.12)):
        linje(ax, [(x + d, 2.4), (x, 2.4), (x, 0.2), (x + d, 0.2)])
    linje(ax, np.column_stack([2.0 + 0.27 * np.cos(t), 0.6 + 0.27 * np.sin(t)]), KURVA, 1.2, "--")
    pil(ax, (2.3, 0.5), (3.35, 0.05), KURVA); ord_(ax, 3.45, 0.02, "≥ 0", color=KURVA, va="center")
    ram(ax, 0.0, 4.0, -0.2, 2.6)
    return fig


# ---------------------------------------------------------------------------------------------
# Seminarier PS1, PS2, PS3a (S9)
# ---------------------------------------------------------------------------------------------
# Seminarierna PS1, PS2, PS3a (S9, grupp D). Figurerna står i uppgiftstexterna.
def d_pil(ax, p, q, color=LINJE, lw=0.9, stil="-|>,head_length=5,head_width=2.5"):
    ax.add_patch(FancyArrowPatch(tuple(p), tuple(q), arrowstyle=stil, color=color, lw=lw, shrinkA=0, shrinkB=0))


def d_omrade(ax, pts, lw=1.4, kant=True):
    p = np.array(pts)
    ax.add_patch(Polygon(p, closed=True, facecolor=FYLL, edgecolor="none", alpha=0.6))
    if kant:
        q = np.vstack([p, p[:1]]); ax.plot(q[:, 0], q[:, 1], color=KURVA, lw=lw)


def d_prickar(ax, pts, ms=3.5):
    for x, y in pts:
        ax.plot(x, y, "o", color=LINJE, ms=ms)


@figur("M0068M_seminarie_PS1_u1", "u1")
def d_slinga():
    # x = t^3 - 4t, y = t^2 (exakt), ritad för -2,5..2,5; tangentvektorer 0,22·r'(t) som i originalet. Inga axlar.
    fig, ax = ny(5.0, 3.1)
    r = lambda t: np.array([t ** 3 - 4 * t, t ** 2])
    t = np.linspace(-2.5, 2.5, 500)
    ax.plot(t ** 3 - 4 * t, t ** 2, color=KURVA, lw=1.6)
    for s in np.arange(-2.5, 2.01, 0.5):
        p = r(s); v = np.array([3 * s ** 2 - 4, 2 * s])
        d_pil(ax, p, p + 0.22 * v, stil="->,head_length=6,head_width=3")
        d_prickar(ax, [p], 2.5)
    e = r(2.5); v = np.array([3 * 2.5 ** 2 - 4, 5.0]); v = v / np.linalg.norm(v)
    ax.plot([e[0], e[0] + 0.4 * v[0]], [e[1], e[1] + 0.4 * v[1]], color=LINJE, lw=0.9)
    d_prickar(ax, [(0, 4), (3, 1)], 3.5)
    var(ax, 3.3, 1.0, "P = (3, 1)", va="center", fontsize=12)
    ax.set_xlim(-6.0, 6.4); ax.set_ylim(-0.3, 6.7)
    return fig


@figur("M0068M_seminarie_PS1_u2", "u1")
def d_ellips():
    # (2x-1)^2 + 6y^2 = 3 (exakt); axlar utan skalstreck.
    fig, ax = ny(3.6, 3.2)
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(0.5 + np.sqrt(3) / 2 * np.cos(t), np.sin(t) / np.sqrt(2), color=KURVA, lw=1.6)
    axlar(ax, -0.8, 1.65, -1.05, 1.35)
    ax.set_xlim(-0.9, 1.75); ax.set_ylim(-1.1, 1.4)
    return fig


@figur("M0068M_seminarie_PS1_u5", "u1")
def d_sfar_sadel():
    # Sfären x^2+y^2+z^2 = 2, sadelytan z = x^2 - y^2 (ritad ut till radien 1,5) och skärningskurvan C (exakt).
    # Ortografisk vy något ovanifrån, x nästan vågrätt så att sadelns höga flikar syns åt sidorna. Inga axlar.
    a, e = np.radians(20), np.radians(18)
    hog = np.array([np.cos(a), np.sin(a), 0.0])
    mot = np.array([np.sin(a) * np.cos(e), -np.cos(a) * np.cos(e), np.sin(e)])
    upp = np.cross(mot, hog)
    P = lambda x, y, z: np.stack([x * hog[0] + y * hog[1], x * upp[0] + y * upp[1] + z * upp[2]], axis=-1)
    fig, ax = ny(4.2, 3.6)
    t = np.linspace(0, 2 * np.pi, 300)
    cirkel = np.sqrt(2) * np.column_stack([np.cos(t), np.sin(t)])
    ax.add_patch(Polygon(cirkel, closed=True, facecolor=FYLL, edgecolor="none", alpha=0.75))
    ax.plot(cirkel[:, 0], cirkel[:, 1], color=KURVA, lw=1.1)
    # sadelytan ut till radien 1,8, men kapad vid |z| = 1,6 så att flikarna sticker ut åt sidorna som i originalet
    R = lambda th: np.minimum(1.8, np.sqrt(1.6 / np.maximum(np.abs(np.cos(2 * th)), 1e-9)))
    S = lambda f, th: P(f * R(th) * np.cos(th), f * R(th) * np.sin(th), (f * R(th)) ** 2 * np.cos(2 * th))
    th = np.linspace(0, 2 * np.pi, 73)
    for r0, r1 in zip(np.linspace(0, 1, 7)[:-1], np.linspace(0, 1, 7)[1:]):
        for u0, u1 in zip(th[:-1], th[1:]):
            q = [S(r0, u0), S(r1, u0), S(r1, u1), S(r0, u1)]
            ax.add_patch(Polygon(q, closed=True, facecolor=TYST, edgecolor="none", alpha=0.2))
    kant = S(1, t)
    ax.plot(kant[:, 0], kant[:, 1], color=TYST, lw=1.0)
    c = np.cos(2 * t)
    r = np.sqrt(4 / (np.sqrt(1 + 8 * c ** 2) + 1))
    xyz = np.array([r * np.cos(t), r * np.sin(t), r ** 2 * c])
    q = P(*xyz)
    fram = xyz.T @ mot >= 0
    for mask, ls, lw in ((fram, "-", 2.4), (~fram, "--", 1.4)):
        m = np.where(mask[:, None], q, np.nan)
        ax.plot(m[:, 0], m[:, 1], color=LINJE, lw=lw, ls=ls)
    ax.set_xlim(-1.75, 1.75); ax.set_ylim(-2.1, 2.2)
    ax.relim(); ax.autoscale(); ax.margins(0.02)
    return fig


@figur("M0068M_seminarie_PS2_u5", "u1")
def d_nivakurvor():
    # f = (x^2+y) e^{-x^2-4y^2} (exakt) över [-2,5; 2,5] x [-1; 1], fylld konturplot med färgskala och fyra
    # markerade punkter. Linjer och prickar mörka i båda temana eftersom de ligger på färgskalan.
    fig = plt.figure(figsize=(4.4, 3.4))
    ax = fig.add_axes([0.1, 0.09, 0.72, 0.87])
    x = np.linspace(-2.5, 2.5, 300); y = np.linspace(-1, 1, 240)
    X, Y = np.meshgrid(x, y)
    F = (X ** 2 + Y) * np.exp(-X ** 2 - 4 * Y ** 2)
    niv = np.linspace(-0.22, 0.40, 32)
    cf = ax.contourf(X, Y, F, levels=niv, cmap="jet")
    cf.set_rasterized(True)
    ax.contour(X, Y, F, levels=niv, colors=MORK, linewidths=0.4, linestyles="solid")
    a, b = np.sqrt(7 / 8), 1 / np.sqrt(8)
    ax.plot([0, -a, a, 0], [b, 0.125, 0.125, -b], "o", color=MORK, ms=3.5)
    ax.set_xticks(np.arange(-2.5, 2.6, 0.5)); ax.set_yticks(np.arange(-1, 1.1, 0.2).round(1))
    ax.tick_params(colors=LINJE, labelsize=7, width=0.5, length=2)
    for s in ax.spines.values():
        s.set_color(LINJE); s.set_linewidth(0.5)
    cax = fig.add_axes([0.86, 0.09, 0.035, 0.87])
    cb = fig.colorbar(cf, cax=cax, ticks=[-0.2, -0.1, 0, 0.1, 0.2, 0.3])
    cb.solids.set_rasterized(True)
    cb.outline.set_edgecolor(LINJE); cb.outline.set_linewidth(0.5)
    cax.tick_params(colors=LINJE, labelsize=7, width=0.5, length=2)
    return fig


@figur("M0068M_seminarie_PS2_u9", "u1")
def d_parabelomrade():
    fig, ax = ny(4.4, 2.6)
    x = np.linspace(-1, 1, 200)
    d_omrade(ax, np.column_stack([x, x ** 2]), kant=False)
    xx = np.linspace(-1.2, 1.2, 300)
    ax.plot(xx, xx ** 2, color=KURVA, lw=1.6)
    ax.plot([-1.2, 1.2], [1, 1], color=KURVA, lw=1.6)
    axlar(ax, -1.2, 1.2, -0.17, 1.6)
    d_prickar(ax, [(-1, 1), (1, 1)])
    var(ax, 1.25, 1.47, "y = x²", va="center", fontsize=12)
    var(ax, 1.25, 1.0, "y = 1", va="center", fontsize=12)
    var(ax, 0.42, 0.6, "U", ha="center")
    ax.set_xlim(-1.3, 1.75); ax.set_ylim(-0.22, 1.66)
    return fig


@figur("M0068M_seminarie_PS2_u11", "u1")
def d_descartes():
    # Slingan av x^3 - 3xy + y^3 = 0 i första kvadranten (exakt), den lodräta tangenten x = 2^(2/3) streckad.
    fig, ax = ny(3.6, 3.2)
    s = np.linspace(0, np.pi / 2, 400)
    n = np.cos(s) ** 3 + np.sin(s) ** 3
    ax.plot(3 * np.sin(s) * np.cos(s) ** 2 / n, 3 * np.sin(s) ** 2 * np.cos(s) / n, color=KURVA, lw=1.6)
    axlar(ax, -0.15, 2.15, -0.15, 2.3)
    m = 2 ** (2 / 3)
    ax.plot([m, m], [-0.15, 2.2], color=LINJE, lw=0.9, ls="--")
    var(ax, 0.16, 2.02, "x³ − 3xy + y³ = 0", va="center", fontsize=11)
    d_pil(ax, (0.82, 1.88), (0.97, 1.6))
    ax.set_xlim(-0.25, 2.25); ax.set_ylim(-0.25, 2.35)
    return fig


@figur("M0068M_seminarie_PS3a_u1", "u1")
def d_parabel_linje():
    fig, ax = ny(3.2, 3.4)
    x = np.linspace(-1, 2, 250)
    d_omrade(ax, np.column_stack([x, x ** 2]))
    d_prickar(ax, [(-1, 1), (2, 4)])
    axlar(ax, -1.2, 3.1, -0.2, 4.25)
    var(ax, 0.4, 1.65, "U")
    ax.set_xlim(-1.3, 3.2); ax.set_ylim(-0.3, 4.35)
    return fig


@figur("M0068M_seminarie_PS3a_u2", "u1")
def d_hyperbel_linje():
    # 4/(x+1) <= y <= 7-2x; inga axlar. Kurvorna förlängda streckade utanför området. Skalorna olika, som i originalet.
    fig = plt.figure(figsize=(4.0, 3.2))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off()
    x = np.linspace(-0.5, 3, 300)
    topp = np.column_stack([x, 4 / (x + 1)])
    d_omrade(ax, topp)
    for f, v, h in ((lambda x: 4 / (x + 1), -0.56, 3.5), (lambda x: 7 - 2 * x, -0.85, 3.4)):
        for a, b in ((v, -0.5), (3, h)):
            t = np.linspace(a, b, 40); ax.plot(t, f(t), color=LINJE, lw=0.9, ls="--")
    d_prickar(ax, [(-0.5, 8), (3, 1)], 3)
    var(ax, 0.85, 3.9, "U", ha="center")
    ax.set_xlim(-1.0, 3.65); ax.set_ylim(-0.1, 9.4)
    return fig


@figur("M0068M_seminarie_PS3a_u3", "u1")
def d_triangel_u3():
    fig, ax = ny(3.6, 3.2)
    d_omrade(ax, [(-1, 0), (0, 0), (1, 2)])
    axlar(ax, -1.5, 1.55, -0.5, 2.5)
    d_prickar(ax, [(-1, 0), (0, 0), (1, 2)])
    var(ax, 1.0, 2.12, "(1, 2)", ha="center", va="bottom", fontsize=12)
    var(ax, -1.0, -0.12, "(−1, 0)", ha="center", va="top", fontsize=12)
    var(ax, -0.2, 1.3, "T", ha="right", va="center")
    d_pil(ax, (-0.13, 1.3), (0.4, 1.1))
    ax.set_xlim(-1.6, 1.65); ax.set_ylim(-0.55, 2.55)
    return fig


@figur("M0068M_seminarie_PS3a_u7", "u1")
def d_romb():
    fig, ax = ny(3.8, 3.4)
    d_omrade(ax, [(1, 0), (0, 1), (-1, 0), (0, -1)])
    axlar(ax, -1.5, 1.6, -1.45, 1.6)
    d_prickar(ax, [(1, 0), (0, 1), (-1, 0), (0, -1)], 3)
    kw = dict(fontsize=11)
    var(ax, 0.09, 1.04, "(0, 1)", va="bottom", **kw)
    var(ax, 1.04, -0.1, "(1, 0)", va="top", **kw)
    var(ax, -1.04, -0.1, "(−1, 0)", ha="right", va="top", **kw)
    var(ax, 0.09, -1.04, "(0, −1)", va="top", **kw)
    var(ax, 0.35, 0.25, "Q", ha="center")
    ax.set_xlim(-1.75, 1.75); ax.set_ylim(-1.5, 1.65)
    return fig


@figur("M0068M_seminarie_PS3a_u8", "u1")
def d_triangel_u8():
    fig, ax = ny(3.8, 3.4)
    d_omrade(ax, [(0, 0), (2, 3), (-1, 2)])
    axlar(ax, -1.5, 2.5, -0.5, 3.5)
    d_prickar(ax, [(0, 0), (2, 3), (-1, 2)])
    var(ax, 2.1, 3.0, "(2, 3)", va="center", fontsize=12)
    var(ax, -1.05, 2.18, "(−1, 2)", ha="center", va="bottom", fontsize=12)
    var(ax, 0.55, 1.7, "T", ha="center")
    ax.set_xlim(-1.65, 2.75); ax.set_ylim(-0.55, 3.55)
    return fig


# ---------------------------------------------------------------------------------------------
# Seminarier PS3b, PS4, PS5 (S9)
# ---------------------------------------------------------------------------------------------
# Seminarierna PS3b, PS4, PS5 (S9, grupp E)
def e_vy(vx, vy, vz=(0.0, 1.0)):
    """Parallellprojektion: bilden av enhetsvektorerna längs x, y, z."""
    M = np.array([vx, vy, vz], dtype=float)
    return lambda *p: np.asarray(np.stack(np.broadcast_arrays(*p), axis=-1), dtype=float) @ M


def e_ortho(az, el):
    a, e = np.radians(az), np.radians(el)
    return e_vy((-np.sin(a), -np.sin(e) * np.cos(a)), (np.cos(a), -np.sin(e) * np.sin(a)), (0.0, np.cos(e)))


def e_pil(ax, p, q, color=LINJE, lw=0.9, ms=(5, 2.5)):
    ax.add_patch(FancyArrowPatch(tuple(p), tuple(q), arrowstyle=f"-|>,head_length={ms[0]},head_width={ms[1]}",
                                 color=color, lw=lw, shrinkA=0, shrinkB=0))


def e_linje(ax, pts, color=LINJE, lw=0.9, ls="-", alpha=1.0):
    p = np.array(pts)
    ax.plot(p[:, 0], p[:, 1], color=color, lw=lw, ls=ls, alpha=alpha)


def e_yta(ax, pts, alpha=0.45):
    ax.add_patch(Polygon(np.array(pts), closed=True, facecolor=FYLL, edgecolor="none", alpha=alpha))


def e_prick(ax, p, ms=3.5):
    ax.plot(p[0], p[1], "o", color=LINJE, ms=ms)


def e_axlar3(ax, P, pos, neg, off=None):
    """Axlar i rummet. pos/neg = längd på den positiva resp. negativa delen för x, y, z."""
    off = off or {"x": (0.1, -0.16), "y": (0.16, -0.04), "z": (-0.14, 0.02)}
    for i, namn in enumerate("xyz"):
        a, b = [0, 0, 0], [0, 0, 0]
        a[i], b[i] = -neg[i], pos[i]
        e = P(*b)
        e_pil(ax, P(*a), e)
        var(ax, e[0] + off[namn][0], e[1] + off[namn][1], namn, ha="center", va="center")


def e_holje(pts):
    """Konvext hölje (monoton kedja), för siluetten av konvexa kroppar."""
    p = sorted(map(tuple, pts))
    def halv(seq):
        h = []
        for q in seq:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (q[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (q[0] - h[-2][0]) <= 0:
                h.pop()
            h.append(q)
        return h[:-1]
    return np.array(halv(p) + halv(p[::-1]))


# --- PS3b 1: U: 0 <= x <= y <= z <= 1 (hörn (0,0,0), (0,0,1), (0,1,1), (1,1,1)); vy som i lösningens figur ----------
@figur("M0068M_seminarie_PS3b_u1", "l1")
def e_u1_tetraeder():
    fig, ax = ny(3.4, 3.2)
    P = e_vy((0.32, -0.45), (1.25, 0.12))
    O, A, B, C = P(0, 0, 0), P(0, 0, 1), P(0, 1, 1), P(1, 1, 1)
    e_axlar3(ax, P, (1.15, 1.3, 1.3), (0.15, 0.2, 0.2))
    for sida in ((O, A, B), (O, A, C), (O, B, C), (A, B, C)):
        e_yta(ax, sida, 0.35)
    for a, b in ((O, A), (A, B), (B, C), (O, C), (A, C)):
        e_linje(ax, [a, b], KURVA, 1.3)
    e_linje(ax, [O, B], KURVA, 0.8, "--")
    for p in (O, A, B, C):
        e_prick(ax, p)
    ax.set_xlim(-0.45, 1.85); ax.set_ylim(-0.75, 1.45)
    return fig


# --- PS3b 2: T med hörn (1,0,0), (0,±1,0), (0,0,1) ------------------------------------------------------------------
@figur("M0068M_seminarie_PS3b_u2", "u1")
def e_u2_tetraeder():
    fig, ax = ny(3.8, 3.2)
    P = e_vy((0.62, -0.52), (1.02, 0.34))
    A, B, C, D = P(1, 0, 0), P(0, 1, 0), P(0, -1, 0), P(0, 0, 1)
    O = P(0, 0, 0)
    for a, b in ((O, A), (C, B), (O, D)):
        e_linje(ax, [a, b], LINJE, 0.6, alpha=0.6)
    for sida in ((A, B, D), (A, C, D), (B, C, D), (A, B, C)):
        e_yta(ax, sida, 0.35)
    for a, b in ((A, B), (A, C), (D, B), (D, C)):
        e_linje(ax, [a, b], KURVA, 1.3)
    e_linje(ax, [C, B], KURVA, 0.8, "--")
    e_linje(ax, [A, D], KURVA, 1.6)
    for i, p, namn, slut in ((0, A, "x", P(1.3, 0, 0)), (1, B, "y", P(0, 1.3, 0)), (2, D, "z", P(0, 0, 1.3))):
        e_pil(ax, p, slut)
    var(ax, P(1.45, 0, 0)[0], P(1.45, 0, 0)[1], "x", ha="center", va="center")
    var(ax, P(0, 1.45, 0)[0], P(0, 1.45, 0)[1], "y", ha="center", va="center")
    var(ax, -0.12, 1.27, "z", ha="center", va="center")
    for p in (A, B, C, D):
        e_prick(ax, p)
    ax.set_xlim(-1.2, 1.65); ax.set_ylim(-0.9, 1.45)
    return fig


# --- PS3b 3: konen 0 <= z <= 1 - sqrt(x^2+y^2) (samma figur i uppgiften och lösningen) ------------------------------
def e_kon():
    fig, ax = ny(3.6, 3.2)
    P = e_ortho(-35, 22)
    t = np.linspace(0, 2 * np.pi, 400)
    bas = P(np.cos(t), np.sin(t), 0 * t)
    topp = P(0, 0, 1)
    e_axlar3(ax, P, (1.55, 1.5, 1.45), (0.7, 1.35, 0.15))
    e_yta(ax, e_holje(np.vstack([bas, topp])), 0.55)
    e_linje(ax, bas, KURVA, 1.2)
    # mantellinjerna: tangenterna från toppen till basellipsen
    v = np.arctan2(bas[:, 1] - topp[1], bas[:, 0] - topp[0])
    for i in (np.argmin(v), np.argmax(v)):
        e_linje(ax, [topp, bas[i]], KURVA, 1.2)
    e_prick(ax, topp)
    ax.set_xlim(-1.6, 1.85); ax.set_ylim(-0.95, 1.5)
    return fig


figur("M0068M_seminarie_PS3b_u3", "u1")(e_kon)
figur("M0068M_seminarie_PS3b_u3", "l1")(e_kon)


# --- PS3b 5: x^2+3y^2 <= z <= 8-x^2-y^2; skärningskurvan C: (2cos t, sqrt2 sin t, 4+2sin^2 t) -----------------------
@figur("M0068M_seminarie_PS3b_u5", "u1")
def e_u5_paraboloider():
    fig, ax = ny(2.4, 3.8)
    P = e_ortho(40, 14)
    s, t = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 2 * np.pi, 241))
    x, y = 2 * s * np.cos(t), np.sqrt(2) * s * np.sin(t)
    pts = np.vstack([P(x, y, x**2 + 3 * y**2).reshape(-1, 2), P(x, y, 8 - x**2 - y**2).reshape(-1, 2)])
    h = e_holje(pts)
    e_yta(ax, h, 0.6)
    e_linje(ax, np.vstack([h, h[:1]]), KURVA, 1.2)
    a = np.radians(40)
    tt = np.linspace(0, 2 * np.pi, 600)
    c = P(2 * np.cos(tt), np.sqrt(2) * np.sin(tt), 4 + 2 * np.sin(tt)**2)
    # främre halvan: normalen till ellipsen x^2/4 + y^2/2 = 1 pekar mot betraktaren
    fram = (np.cos(tt) / 2 * np.cos(a) + np.sin(tt) / np.sqrt(2) * np.sin(a)) > 0
    for mask, lw, al in ((fram, 1.5, 1.0), (~fram, 0.9, 0.5)):
        d = np.where(mask[:, None], c, np.nan)
        ax.plot(d[:, 0], d[:, 1], color=LINJE, lw=lw, ls=(0, (4, 2.5)), alpha=al)
    ax.set_xlim(h[:, 0].min() - 0.2, h[:, 0].max() + 0.2); ax.set_ylim(h[:, 1].min() - 0.2, h[:, 1].max() + 0.2)
    return fig


# --- PS3b 6: skålen x^2/16 + y^2/9 <= 1 + z^2/4, 0 <= z <= 1 (z ritad 2 gånger så hög; inga skalstreck) -------------
@figur("M0068M_seminarie_PS3b_u6", "u1")
def e_u6_skal():
    fig, ax = ny(5.0, 2.9)
    P0 = e_ortho(-10, 17)
    P = lambda x, y, z: P0(x, y, 2.0 * np.asarray(z, dtype=float))
    t = np.linspace(0, 2 * np.pi, 400)
    ring = lambda z: P(4 * np.sqrt(1 + z**2 / 4) * np.cos(t), 3 * np.sqrt(1 + z**2 / 4) * np.sin(t), z + 0 * t)
    botten, kant = ring(0.0), ring(1.0)
    hogt = [ring(z) for z in np.linspace(0, 1, 40)]
    vanster = np.array([r[np.argmin(r[:, 0])] for r in hogt])
    hoger = np.array([r[np.argmax(r[:, 0])] for r in hogt])
    iv, ih = np.argmin(botten[:, 0]), np.argmax(botten[:, 0])
    # nedre bågen av botten
    nedre = botten[botten[:, 1] <= np.interp(botten[:, 0], [botten[iv, 0], botten[ih, 0]], [botten[iv, 1], botten[ih, 1]])]
    nedre = nedre[np.argsort(nedre[:, 0])]
    ovre = kant[kant[:, 1] >= np.interp(kant[:, 0], [vanster[-1, 0], hoger[-1, 0]], [vanster[-1, 1], hoger[-1, 1]])]
    ovre = ovre[np.argsort(-ovre[:, 0])]
    e_axlar3(ax, P0, (6.6, 6.2, 4.4), (5.0, 6.0, 0.0), off={"x": (0.3, -0.45), "y": (0.5, -0.1), "z": (-0.45, 0.0)})
    e_yta(ax, np.vstack([nedre, hoger, ovre, vanster[::-1]]), 0.6)
    e_linje(ax, botten, KURVA, 0.9, alpha=0.8)
    e_linje(ax, kant, KURVA, 1.5)
    e_linje(ax, vanster, KURVA, 1.3); e_linje(ax, hoger, KURVA, 1.3)
    ax.set_xlim(-6.4, 7.0); ax.set_ylim(-2.9, 4.6)
    return fig


# --- PS4 5: x = t^2-3t+3, y = 2t^2-t+1, 0 <= t <= 1 (ingen riktning och inga koordinater, som i originalet) ----------
@figur("M0068M_seminarie_PS4_u5", "u1")
def e_ps4_u5():
    fig, ax = ny(3.4, 3.1)
    t = np.linspace(0, 1, 300)
    e_linje(ax, np.column_stack([t**2 - 3 * t + 3, 2 * t**2 - t + 1]), KURVA, 1.6)
    for p in ((3, 1), (1, 2)):
        e_prick(ax, p, 4)
    axlar(ax, -0.25, 3.3, -0.25, 3.25)
    ax.set_xlim(-0.35, 3.4); ax.set_ylim(-0.4, 3.35)
    return fig


# --- PS4 6: triangeln (0,0), (1,3), (-2,1) ---------------------------------------------------------------------------
@figur("M0068M_seminarie_PS4_u6", "u1")
def e_ps4_u6():
    fig, ax = ny(3.8, 3.2)
    T = [(0, 0), (1, 3), (-2, 1), (0, 0)]
    axlar(ax, -2.0, 2.0, -0.5, 3.5)
    e_linje(ax, T, KURVA, 1.5)
    for p in T[:3]:
        e_prick(ax, p, 4)
    ord_(ax, 1.1, 3.0, "(1, 3)", va="center")
    ord_(ax, -2.1, 1.0, "(−2, 1)", ha="right", va="center")
    e_pil(ax, (1.15, 1.45), (0.5, 1.5), KURVA)
    var(ax, 1.2, 1.4, "C", color=KURVA, va="center")
    ax.set_xlim(-2.9, 2.2); ax.set_ylim(-0.6, 3.6)
    return fig


# --- PS5 4: paraboloiden r(s,t) = (s cos t, s sin t, s^2) som trådmodell med ett ytelement ---------------------------
@figur("M0068M_seminarie_PS5_u4", "u1")
def e_ps5_u4():
    fig, ax = ny(3.0, 3.2)
    P = e_ortho(0, 17)
    S, nT = 2.0, 28
    for s in S * np.sqrt(np.linspace(0, 1, 10))[1:]:
        t = np.linspace(0, 2 * np.pi, 200)
        e_linje(ax, P(s * np.cos(t), s * np.sin(t), s**2 + 0 * t), LINJE, 0.55)
    for t in np.linspace(0, 2 * np.pi, nT, endpoint=False):
        s = np.linspace(0, S, 60)
        e_linje(ax, P(s * np.cos(t), s * np.sin(t), s**2), LINJE, 0.55)
    ringar = S * np.sqrt(np.linspace(0, 1, 10))
    s0, s1, t0, t1 = ringar[3], ringar[4], 2 * np.pi * 3 / nT, 2 * np.pi * 4 / nT
    a, b = np.linspace(s0, s1, 12), np.linspace(t0, t1, 12)
    rand = np.vstack([P(a * np.cos(t0), a * np.sin(t0), a**2), P(s1 * np.cos(b), s1 * np.sin(b), s1**2 + 0 * b),
                      P(a[::-1] * np.cos(t1), a[::-1] * np.sin(t1), a[::-1]**2), P(s0 * np.cos(b[::-1]), s0 * np.sin(b[::-1]), s0**2 + 0 * b)])
    ax.add_patch(Polygon(rand, closed=True, facecolor=KURVA, edgecolor=KURVA, lw=0.8, zorder=3))
    ax.set_xlim(-2.15, 2.15); ax.set_ylim(-0.3, 4.6)
    return fig


# --- PS5 5: sadelytan z = xy över enhetsskivan ------------------------------------------------------------------------
@figur("M0068M_seminarie_PS5_u5", "u1")
def e_ps5_u5():
    fig, ax = ny(4.0, 3.0)
    P = e_ortho(-34, 24)
    rs, ts = np.linspace(0, 1, 9), np.linspace(0, 2 * np.pi, 49)
    X = lambda r, t: P(r * np.cos(t), r * np.sin(t), r**2 * np.cos(t) * np.sin(t))
    for i in range(8):
        for j in range(48):
            r = np.array([rs[i], rs[i + 1], rs[i + 1], rs[i]]); t = np.array([ts[j], ts[j], ts[j + 1], ts[j + 1]])
            e_yta(ax, X(r, t), 0.42)
    u = np.linspace(-1, 1, 80)
    for c in (-0.66, -0.33, 0.0, 0.33, 0.66):      # linjerna x = c och y = c (räta linjer på ytan)
        h = np.sqrt(1 - c * c)
        e_linje(ax, P(c + 0 * u, h * u, c * h * u), KURVA, 0.6, alpha=0.8)
        e_linje(ax, P(h * u, c + 0 * u, c * h * u), KURVA, 0.6, alpha=0.8)
    t = np.linspace(0, 2 * np.pi, 400)
    e_linje(ax, X(1 + 0 * t, t), LINJE, 1.3)
    ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.0, 1.0)
    return fig


# --- PS5 7: sfären x^2+y^2+z^2 = 4 med utåtriktade enhetsnormaler -----------------------------------------------------
@figur("M0068M_seminarie_PS5_u7", "u1")
def e_ps5_u7():
    fig, ax = ny(3.4, 3.4)
    az, el = np.radians(10), np.radians(28)
    P = e_ortho(10, 28)
    d = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])   # mot betraktaren
    R = 2.0
    pkt = lambda lat, lon: np.stack(np.broadcast_arrays(R * np.cos(lat) * np.cos(lon), R * np.cos(lat) * np.sin(lon), R * np.sin(lat)), axis=-1)
    v = np.linspace(0, 2 * np.pi, 300)
    cirk = np.column_stack([R * np.cos(v), R * np.sin(v) * 1.0])
    e_yta(ax, cirk, 0.55); e_linje(ax, cirk, LINJE, 0.9)

    def bage(q, lw):
        fr = (q @ d) >= 0
        k = np.where(fr[:, None], P(q[:, 0], q[:, 1], q[:, 2]), np.nan)
        e_linje(ax, k, LINJE, lw)
    lats = np.radians([-60, -40, -20, 0, 20, 40, 60, 75])
    lons = np.radians(np.arange(0, 360, 22.5))
    for lat in lats:
        bage(pkt(lat, v), 0.45)
    for lon in lons:
        bage(pkt(np.linspace(-np.pi / 2, np.pi / 2, 200), lon), 0.45)
    for lat in np.radians([-60, -40, -20, 0, 20, 40, 60, 75]):
        for lon in lons:
            q = pkt(lat, lon)
            if q @ d < -0.15:
                continue
            a, b = P(*q), P(*(q * 1.17))
            if np.linalg.norm(b - a) > 0.06:
                e_pil(ax, a, b, KURVA, 1.0, (3.5, 1.8))
    ax.set_xlim(-2.45, 2.45); ax.set_ylim(-2.45, 2.45)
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
