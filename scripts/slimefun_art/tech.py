"""Original vector icons for Slimefun machines, network parts, liquids and assorted items.

draw() returns {slimefun id: SVG document}. Symbols are centred on 0,0 (about +-30) and placed on shared bodies.
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); import slimefun_vector as V
import math, re
from slimefun_vector import P, R, C, HL, G, OUT, glow, rivet, lt, dk

CYAN, VIOLET, GOLD, RED, GREEN, ORANGE, STEEL = "#22d3ee", "#a855f7", "#f5b82e", "#ef4444", "#4ade80", "#fb923c", "#aab4c4"


# ---------------------------------------------------------------- paint and small tools
def K(c): return f"url(#k{c[1:]})"      # diagonal gradient of any colour
def H(c): return f"url(#h{c[1:]})"      # cylinder gradient
def O(c): return f"url(#r{c[1:]})"      # ball gradient


def theme(c, acc=CYAN): return V.T(c, lt(c, .5), dk(c, .5), acc)


DARK = "#3d3766"


def svg(body, c=DARK, acc=CYAN):
    """Close a document and add only the gradients that the body asks for."""
    d = ""
    for kind, h in sorted(set(re.findall(r"url\(#([khr])([0-9a-f]{6})\)", body))):
        c1 = "#" + h
        if kind == "k": d += V.lg("k" + h, [(0, lt(c1, .5)), (.45, c1), (1, dk(c1, .42))])
        if kind == "h": d += V.lg("h" + h, [(0, dk(c1, .4)), (.28, lt(c1, .55)), (.6, c1), (1, dk(c1, .5))], 0, 0, 1, 0)
        if kind == "r": d += (f'<radialGradient id="r{h}" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="{lt(c1, .6)}"/>'
                              f'<stop offset=".5" stop-color="{c1}"/><stop offset="1" stop-color="{dk(c1, .5)}"/></radialGradient>')
    return V.doc(f"<defs>{d}</defs>{body}", theme(c, acc))


def at(b, x, y, s=1, r=0): return G(b, f"translate({x} {y}) rotate({r}) scale({s})")
def E(x, y, rx, ry, f, sw=3): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{OUT}" stroke-width="{sw}"/>'
def dot(x, y, r, c, o=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{o}"/>'
def S(d, c, w=5, x=""): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {x}/>'
def L(d, c, w=6): return S(d, OUT, w + 5) + S(d, c, w)      # outlined line
def pt(a, r): return round(r * math.cos(math.radians(a)), 1), round(r * math.sin(math.radians(a)), 1)
def poly(ps): return "M" + " L".join(f"{x} {y}" for x, y in ps) + " Z"
def hexa(r, a=30): return poly([pt(a + k * 60, r) for k in range(6)])


def arc(r, a0, a1):
    (x, y), (u, v) = pt(a0, r), pt(a1, r)
    return f"M{x} {y} A{r} {r} 0 {int(a1 - a0 > 180)} 1 {u} {v}"


def waves(a, c, rs=(12, 22, 32), w=5, half=42): return "".join(L(arc(r, a - half, a + half), c, w) for r in rs)


def pips(n, x, y, step=12, r=4.5, c=GOLD, cols=6):
    rows = [min(cols, n - k) for k in range(0, n, cols)]
    return "".join(C(x + (i - (m - 1) / 2) * step, y + j * step, r, K(c), 2) for j, m in enumerate(rows) for i in range(m))


# ---------------------------------------------------------------- symbols
def gear(c, r=18, n=8, hole=.38):
    ps = [pt(k * 360 / n + o, r * f) for k in range(n) for o, f in ((-15, .74), (-10, 1), (10, 1), (15, .74))]
    return P(poly(ps), K(c), 2.5) + C(0, 0, r * hole, "#151028", 2.5)


def arrow(c, r=0, s=1): return at(P("M0 26 L-22 2 H-9 V-26 H9 V2 H22 Z", K(c), 3), 0, 0, s, r)      # points down
def atom(c, core=GOLD, r=30): return "".join(f'<ellipse rx="{r}" ry="{r * .38}" fill="none" stroke="{c}" stroke-width="4.5" transform="rotate({a})"/>' for a in (0, 60, 120)) + C(0, 0, r * .27, O(core), 2)
def grid3(c, s=13, g=3, lit=(0, 1, 2, 4, 7)): return "".join(R((k % 3 - 1) * (s + g) - s / 2, (k // 3 - 1) * (s + g) - s / 2, s, s, K(c) if k in lit else "#2a2348", 2, 2) for k in range(9))
def cube(c, r=16): return P(hexa(r), K(c), 2.5) + f'<path d="M0 0 V{r} M0 0 L{-r * .87:.1f} {-r / 2} M0 0 L{r * .87:.1f} {-r / 2}" stroke="{OUT}" stroke-width="2" fill="none"/>' + P(poly([(0, 0), pt(210, r), pt(270, r), pt(330, r)]), lt(c, .55), 2)
def infinity(c, w=8, s=1): return at(L("M0 0 C-11 -17 -30 -15 -30 0 C-30 15 -11 17 0 0 C11 -17 30 -15 30 0 C30 15 11 17 0 0 Z", c, w), 0, 0, s)
def drop(c, s=1): return at(P("M0 -27 C12 -9 19 0 19 8 C19 18 10 25 0 25 C-10 25 -19 18 -19 8 C-19 0 -12 -9 0 -27 Z", K(c), 3) + E(-7, 8, 3, 6, "#fff", 0), 0, 0, s)
def flame(s=1): return at(P("M0 -30 C12 -14 21 -6 19 8 C17 21 7 27 0 27 C-9 27 -19 20 -17 8 C-16 -2 -9 -5 -7 -14 C-2 -10 0 -18 0 -30 Z", K("#f97316")) + P("M0 -2 C7 6 10 11 6 18 C3 22 -3 22 -6 18 C-10 11 -4 6 0 -2 Z", "#fde68a", 0), 0, 0, s)
def star(c, s=1): return at(P("M0 -28 L8 -9 L28 -8 L12 4 L18 24 L0 12 L-18 24 L-12 4 L-28 -8 L-8 -9 Z", K(c), 3), 0, 0, s)
def spark(c, s=1): return at(P("M0 -28 L6 -6 L28 0 L6 6 L0 28 L-6 6 L-28 0 L-6 -6 Z", c, 2), 0, 0, s)


def trefoil(c, r=24):
    b = ""
    for a in (30, 150, 270):
        (x, y), (u, v), (p, q), (m, n) = pt(a - 30, r), pt(a + 30, r), pt(a + 30, r * .34), pt(a - 30, r * .34)
        b += P(f"M{x} {y} A{r} {r} 0 0 1 {u} {v} L{p} {q} A{r * .34:.1f} {r * .34:.1f} 0 0 0 {m} {n} Z", c, 2)
    return b + C(0, 0, r * .2, c, 2)


def slime(s=1): return at(R(-17, -17, 34, 34, K("#6fd65a"), 6) + R(-9, -7, 5, 8, OUT, 1, 0) + R(5, -7, 5, 8, OUT, 1, 0) + S("M-5 8 H6", OUT, 3) + HL("M-12 -12 H6", .7, 3), 0, 0, s)
def clipboard(c): return R(-21, -24, 42, 52, "#f1ead6", 4) + R(-10, -30, 20, 11, K(c), 3, 2.5) + "".join(R(-15, y, 7, 7, K(c), 1, 1.5) + S(f"M-3 {y + 3.5} H14", "#5b5478", 4) for y in (-13, 0, 13))
def sheet(): return P("M-26 -24 H16 L27 -13 V26 H-26 Z", K("#3b82f6")) + P("M16 -24 V-13 H27 Z", "#bfdbfe", 2) + S("M-18 -12 H6 M-18 0 H18 M-18 12 H18 M-10 -18 V20 M4 -18 V20", "#dbeafe", 2.5, 'opacity=".75"')
def pen(c): return at(R(-6, -34, 12, 42, K(c), 3) + P("M-6 8 H6 L0 24 Z", "#f1e2c0", 2.5) + dot(0, 19, 3, OUT) + R(-6, -34, 12, 8, K(GOLD), 2, 2), 0, 0, 1, 35)
def stick(c, chips="#17122a", n=4, w=104, h=50):
    b = R(-w / 2, -h / 2, w, h, K(c), 4) + R(-w / 2 + 5, h / 2 - 11, w - 10, 11, K(GOLD), 1, 2) + S(" ".join(f"M{x} {h / 2 - 10} v8" for x in range(int(-w / 2) + 11, int(w / 2) - 6, 7)), OUT, 1.6)
    cw = (w - 12) / n
    return b + "".join(R(round(-w / 2 + 8 + k * cw, 1), -h / 2 + 8, round(cw - 4, 1), h - 27, chips, 2, 2) + HL(f"M{-w / 2 + 11 + k * cw:.1f} {-h / 2 + 12} h{cw - 11:.1f}", .4, 2) for k in range(n))


# ---------------------------------------------------------------- MultiverseNets family: dark casing, bright accents
def casing(sym, acc=CYAN, extra="", s=1):
    b = R(11, 12, 106, 100, "url(#m)", 11) + HL("M20 18 H100", .45)
    b += S("M17 36 V26 Q17 18 25 18 H34 M94 18 H103 Q111 18 111 26 V36 M111 88 V98 Q111 106 103 106 H94 M34 106 H25 Q17 106 17 98 V88", acc, 4)
    b += R(23, 24, 82, 76, "url(#sc)", 7) + glow(64, 62, 44) + at(sym, 64, 62, s)
    return svg(b + extra, DARK, acc)


def console(sym, acc=CYAN):
    b = P("M20 82 H108 L121 112 H7 Z", "url(#mv)") + R(14, 8, 100, 76, "url(#m)", 9) + R(22, 16, 84, 60, "url(#sc)", 5) + glow(64, 46, 40)
    b += "".join(R(round(26 + k * 13 - j * 2.5 + (j * .9 * k), 1), 88 + j * 11, 9, 7, acc if (k + j) % 4 == 0 else "#8b82b8", 1.5, 1.5) for j in range(2) for k in range(6))
    return svg(b + at(sym, 64, 46) + HL("M22 12 H90", .45), DARK, acc)


def cell(c, inner, marks=0):
    """Storage cartridge: tier colour on caps and window."""
    b = R(46, 5, 36, 12, K(GOLD), 3) + R(22, 13, 84, 103, "url(#m)", 13) + R(22, 24, 84, 10, K(c), 0, 2.5) + HL("M30 19 H88", .5)
    b += R(33, 40, 62, 48 if marks else 64, "url(#sc)", 7) + glow(64, 64 if marks else 72, 36) + at(inner, 64, 64 if marks else 72)
    if marks: b += pips(marks, 64, 102 if marks <= 3 else 96, 13 if marks <= 3 else 12, 5.5 if marks <= 3 else 4.8, cols=3)
    return svg(b, DARK, c)


def table(top, c=DARK, acc=CYAN):
    b = P("M12 66 L26 50 H102 L116 66 Z", K(lt(c, .2))) + R(12, 66, 104, 16, "url(#mv)", 2) + R(18, 82, 16, 32, "url(#mh)", 2) + R(94, 82, 16, 32, "url(#mh)", 2)
    return svg(b + S("M20 74 H108", acc, 4) + P("M34 82 H94 V90 H34 Z", dk(c, .5), 2) + glow(64, 34, 34) + top, c, acc)


def io(c, out, fast):
    """Port: a tray (the network) and an arrow going in or out."""
    a = 180 if out else 0
    tray = L("M-30 4 V28 H30 V4", "#d6d0f5", 7)
    arr = at(arrow(c, a, .72), -14, -7) + at(arrow(c, a, .72), 14, -7) if fast else at(arrow(c, a, .95), 0, -8)
    return casing(tray + arr, c)


def cable():
    b = ""
    for w, c in ((38, OUT), (31, "#57508a"), (22, "#1a1530"), (10, CYAN), (4, "#e0fbff")): b += S("M10 64 H118 M64 10 V118", c, w, 'stroke-linecap="butt"')
    for x, y, w, h in ((6, 42, 12, 44), (110, 42, 12, 44), (42, 6, 44, 12), (42, 110, 44, 12)): b += R(x, y, w, h, "url(#m)", 3)
    return svg(b + at(P(hexa(28), K(DARK)) + C(0, 0, 15, O(CYAN)) + dot(-5, -5, 4, "#fff", .9), 64, 64))


def router():
    b = L("M30 72 L20 26 M98 72 L108 26", "#6a62a0", 7) + C(20, 24, 7, O(VIOLET)) + C(108, 24, 7, O(VIOLET)) + at(waves(270, CYAN, (14, 26, 38)), 64, 62) + C(64, 58, 7, O(CYAN))
    return svg(b + R(12, 72, 104, 36, "url(#m)", 8) + HL("M20 77 H100", .5) + R(20, 84, 88, 14, "url(#sc)", 4, 2) + "".join(C(32 + k * 16, 91, 4, c, 1.5) for k, c in enumerate((GREEN, CYAN, CYAN, VIOLET, VIOLET))))


def tower():
    b = L("M64 38 L38 104 M64 38 L90 104 M54 64 H74 M47 82 H81 M54 64 L81 82 M74 64 L47 82", "#8f86c4", 5) + R(26, 100, 76, 13, "url(#m)", 4)
    return svg(b + at(waves(0, VIOLET, (19, 29, 39)) + waves(180, VIOLET, (19, 29, 39)), 64, 36) + C(64, 36, 10, O("#d946ef")), DARK, VIOLET)


def dish(c): return P("M-42 -12 C-38 34 38 34 42 -12 Z", K(c)) + E(0, -12, 42, 11, dk(c, .35)) + E(0, -9, 32, 6, c, 0) + L("M0 -6 V-32", "#d6dbe6", 4) + C(0, -34, 7, O(ORANGE), 2.5)


def receiver():
    b = R(30, 102, 68, 12, "url(#m)", 4) + R(56, 80, 16, 26, "url(#mh)", 2) + P("M14 58 C18 96 110 96 114 58 Z", "url(#m)") + E(64, 58, 50, 12, "#1a1530") + S("M28 62 Q64 72 100 62", CYAN, 3)
    return svg(b + at(waves(270, CYAN, (44, 58), 5, 36), 64, 66) + at(arrow(CYAN, 0, .85), 64, 40))


def pump():
    b = R(20, 100, 88, 14, "url(#mv)", 4) + R(34, 44, 44, 58, "url(#mh)", 6) + R(40, 54, 32, 38, "url(#sc)", 5, 2.5) + P("M42 72 Q49 66 56 72 T70 72 V88 Q70 90 68 90 H44 Q42 90 42 88 Z", K("#38a3f5"), 0)
    b += R(28, 34, 56, 13, "url(#m)", 4) + L("M56 34 V20 M36 16 H76", CYAN, 6) + L("M80 60 H102 V74", "#8f86c4", 11) + at(drop("#38a3f5", .5), 102, 94)
    return svg(b)


def handheld():
    b = R(30, 40, 68, 78, "url(#m)", 11) + R(38, 48, 52, 42, "url(#sc)", 4) + "".join(R(42 + k % 3 * 16, 52 + k // 3 * 18, 12, 14, K(c), 2, 2) for k, c in enumerate((CYAN, VIOLET, GOLD, VIOLET, GREEN, CYAN)))
    b += C(50, 104, 6, K(CYAN), 2) + R(64, 100, 24, 8, K(VIOLET), 3, 2) + C(64, 36, 6, O("#d946ef"), 2.5)
    return svg(b + at(waves(270, CYAN, (14, 25), 5, 48), 64, 36))


def monitor():
    b = R(54, 86, 20, 18, "url(#mh)") + R(34, 101, 60, 12, "url(#m)", 4) + R(8, 14, 112, 76, "url(#m)", 9) + R(16, 22, 96, 60, "url(#sc)", 5) + glow(64, 50, 40)
    return svg(b + S("M22 66 H106", "#4a4378", 2) + S("M22 54 H42 L50 34 L62 72 L72 44 L78 54 H106", GREEN, 5.5) + HL("M18 18 H96", .45), DARK, GREEN)


def probe():
    b = at(R(-9, 22, 18, 50, "url(#mh)", 6) + R(-12, 18, 24, 11, K(GOLD), 3), 50, 50, 1, -45)
    return svg(b + C(50, 50, 38, "url(#m)") + C(50, 50, 28, "url(#sc)", 2.5) + glow(50, 50, 28) + S("M27 52 H38 L44 36 L54 66 L60 50 H73", CYAN, 5) + HL("M22 42 C26 28 36 20 50 18", .7, 3))


def status_light():
    b = R(34, 100, 60, 13, "url(#m)", 4) + R(38, 8, 52, 94, "url(#m)", 14)
    return svg(b + glow(64, 34, 34) + C(64, 34, 18, O("#22c55e")) + dot(58, 28, 5, "#fff", .8) + C(64, 76, 18, O("#dc2626")) + dot(58, 70, 4, "#fff", .5), DARK, GREEN)


def barrel(c, sym, hoop="#6a5d88", acc=CYAN):
    b = P("M28 14 H100 C114 44 114 84 100 114 H28 C14 84 14 44 28 14 Z", H(c)) + S("M46 16 C40 46 40 82 46 112 M64 16 V112 M82 16 C88 46 88 82 82 112", OUT, 2, 'opacity=".5"')
    for y, w in ((24, 40), (92, 40)): b += P(f"M{64 - w - 4} {y} H{64 + w + 4} V{y + 11} H{64 - w - 4} Z", H(hoop))
    return svg(b + at(sym, 64, 64), c, acc)


def coil():
    b = R(54, 8, 20, 112, H("#9aa3b8"), 5) + "".join(L(f"M36 {y + 6} L92 {y - 6}", "#e0803a", 8) + HL(f"M44 {y + 3} L66 {y - 2}", .6, 2.5) for y in range(34, 100, 13))
    return svg(b + R(34, 8, 60, 14, "url(#m)", 4) + R(34, 106, 60, 14, "url(#m)", 4) + S("M44 15 H84 M44 113 H84", CYAN, 4))


def wafer():
    b = C(64, 62, 52, K("#5b6fb8")) + '<clipPath id="wf"><circle cx="64" cy="62" r="45"/></clipPath><g clip-path="url(#wf)">'
    cs = ("#6ee7f5", "#8b7bf0", "#c084fc", "#60a5fa", "#f0abfc")
    b += "".join(R(18 + x * 16, 16 + y * 16, 14, 14, cs[(x + y * 2) % 5], 1, 1.5) for x in range(6) for y in range(6))
    return svg(b + '<path d="M10 80 L80 0 H112 L22 116 Z" fill="#fff" opacity=".25"/></g>' + P("M56 118 L64 106 L72 118 Z", "#8b8b8b", 0), "#5b6fb8")


def matrix():
    b = ""
    for k, c in enumerate((VIOLET, "#6366f1", CYAN)):
        y = 86 - k * 25
        b += P(f"M12 {y} V{y + 9} L64 {y + 33} L116 {y + 9} V{y} L64 {y + 24} Z", K(dk(c, .4))) + P(f"M64 {y - 24} L116 {y} L64 {y + 24} L12 {y} Z", K(c)) + S(f"M38 {y - 12} L90 {y + 12} M90 {y - 12} L38 {y + 12}", OUT, 2, 'opacity=".6"')
    return svg(b)


def processor():
    b = "".join(S(f"M{v} 8 V120 M8 {v} H120", OUT, 9) + S(f"M{v} 9 V119 M9 {v} H119", "url(#g)", 5) for v in (34, 54, 74, 94)) + R(18, 18, 92, 92, "url(#m)", 8) + R(28, 28, 72, 72, "url(#sc)", 5) + glow(64, 64, 40)
    net = [(-22, -18), (-22, 18), (0, -26), (0, 0), (0, 26), (22, -10), (22, 14)]
    b += at(S("M-22 -18 L0 -26 L22 -10 L0 0 Z M-22 18 L0 0 L22 14 L0 26 Z M-22 -18 L-22 18", VIOLET, 3.5) + "".join(C(x, y, 6, O(CYAN), 2) for x, y in net), 64, 64)
    return svg(b)


def circuit():
    b = R(10, 20, 108, 88, "url(#m)", 6) + S("M22 34 H46 L58 46 M22 94 H40 L54 78 M106 34 H90 L76 48 M106 94 H94 L78 80 M22 64 H46 M82 64 H106", CYAN, 4.5)
    b += "".join(C(x, y, 6, K(GOLD), 2) for x in (22, 106) for y in (34, 64, 94)) + R(44, 44, 40, 40, "#17122a", 5) + R(52, 52, 24, 24, K(VIOLET), 3, 2)
    return svg(b + HL("M18 25 H100", .5))


def cache(c, n):
    b = "".join(R(v, 12, 9, 104, K(GOLD), 1, 2) + R(12, v, 104, 9, K(GOLD), 1, 2) for v in (30, 50, 70, 90)) + R(20, 20, 88, 88, K(c), 8) + R(32, 32, 64, 64, "url(#sc)", 5) + HL("M28 26 H92", .7, 3)
    return svg(b + "".join(R(64 + (k - (n - 1) / 2) * 18 - 6, 42, 12, 44, K(GOLD), 3, 2.5) for k in range(n)), c, c)


def wrench():
    b = P("M-10 -14 C-30 -22 -30 -50 -13 -60 V-38 L0 -29 L13 -38 V-60 C30 -50 30 -22 10 -14 V50 C10 64 -10 64 -10 50 Z", H("#8f97b8")) + R(-5, -2, 10, 46, "url(#sc)", 4, 2) + S("M0 6 V34", CYAN, 4) + HL("M-20 -28 C-22 -38 -20 -46 -17 -50", .7, 3)
    return svg(at(b, 62, 64, 1, 45) + at(gear(VIOLET, 18), 98, 98))


def rake():
    b = V.handle(-16, 66) + "".join(L(f"M0 -16 L{x} -46 L{x * 1.05} -60", CYAN if x % 28 else VIOLET, 4.5) for x in (-42, -28, -14, 0, 14, 28, 42))
    return svg(at(b + L("M-30 -38 Q0 -44 30 -38", "#8f86c4", 5) + R(-8, -22, 16, 14, "url(#g)", 3), 57, 71, .86, 45))


def slot(up=None):
    b = at(stick("#22a06b", n=3, w=62, h=36), 0, 6 if up is None else 12) + R(-35, 20, 70, 13, K("#6a62a0"), 3)
    if up is None: return b + "".join(R(-33, y, 66, 9, "#0a0712", 3, 2.5) + S(f"M-27 {y + 4.5} H27", ORANGE, 2.5) for y in (-30, -17)) + R(-37, 4, 7, 22, K(GOLD), 2, 2) + R(30, 4, 7, 22, K(GOLD), 2, 2)
    return b + at(arrow(ORANGE if up else CYAN, 180 if up else 0, .62), 0, -19)


def chick():
    return (P("M-17 26 C-27 2 -20 -25 0 -25 C20 -25 27 2 17 26 Z", "#fff7e0") + P("M-9 -23 C-11 -35 -2 -34 0 -28 C3 -36 12 -33 9 -23 Z", K(RED), 2.5) + P("M-9 -2 H9 L0 9 Z", K(ORANGE), 2.5)
            + dot(-9, -9, 4, OUT) + dot(9, -9, 4, OUT) + P("M-4 9 H4 V17 H-4 Z", RED, 1.5) + at(arrow(CYAN, 90, .45), -31, 14) + at(arrow(VIOLET, 270, .45), 31, 14))


def mini_chest(): return R(-28, -8, 56, 30, K("#b0743a"), 3) + P("M-28 -8 V-14 Q-28 -24 -18 -24 H18 Q28 -24 28 -14 V-8 Z", K("#c98a4a")) + R(-6, -14, 12, 14, K(GOLD), 2, 2.5)
def swirl(c): return S("M2 0 C-4 -8 10 -14 14 -2 C18 14 -8 20 -16 4 C-24 -16 2 -32 20 -20 C36 -8 32 18 14 26", c, 6) + "".join(at(cube(k, 8), x, y) for x, y, k in ((-27, -20, GOLD), (-25, 22, GREEN), (30, 27, RED)))
def gauge(): return S(arc(27, 180, 262), GREEN, 9, 'stroke-linecap="butt"') + S(arc(27, 262, 312), GOLD, 9, 'stroke-linecap="butt"') + S(arc(27, 312, 360), RED, 9, 'stroke-linecap="butt"') + L("M0 2 L15 -14", "#fff", 4) + C(0, 2, 6, K(STEEL), 2) + R(-24, 16, 48, 12, K(RED), 3, 2.5) + R(-16, 20, 32, 4, "#fff", 1, 0)
def sliders(): return "".join(L(f"M-30 {y} H30", "#6a62a0", 4) + S(f"M-30 {y} H{x}", c, 5) + C(x, y, 8, K(c), 2.5) for y, x, c in ((-22, 12, GREEN), (0, -10, CYAN), (22, 20, ORANGE)))
def shelf(): return "".join(R(-26 + k * 18, 20 - 13 * j, 15, 12, K((CYAN, VIOLET, GOLD)[k]), 2, 2) for k, m in enumerate((2, 3, 3)) for j in range(m)) + S("M-31 -13 H33", RED, 5, 'stroke-dasharray="9 7"')
def maw(): return P("M-26 -8 C-26 -30 26 -30 26 -8 V14 C26 32 -26 32 -26 14 Z", K("#6fd65a")) + P("M-19 0 H19 C19 26 -19 26 -19 0 Z", "#3b0d1c", 2.5) + P("M-17 1 L-11 9 L-5 1 Z M-4 1 L2 9 L8 1 Z M8 1 L13 8 L17 1 Z", "#fff", 1.5) + dot(-10, -11, 4, OUT) + dot(10, -11, 4, OUT)


def mvn():
    item_rows = R(-36, -26, 60, 9, "#efeaff", 4, 2) + dot(31, -21, 5, CYAN) + "".join(R(-36 + k % 4 * 19, -11 + k // 4 * 19, 15, 15, K(c), 2, 2) for k, c in enumerate((GOLD, CYAN, RED, GREEN, VIOLET, ORANGE, "#60a5fa", "#e5e7eb")))
    plus = P("M-5 -14 H5 V-5 H14 V5 H5 V14 H-5 V5 H-14 V-5 H-5 Z", K(GOLD), 2.5)
    auto = lambda c: at(grid3(c), -7, -5) + at(gear(GOLD, 19), 20, 18)
    ask = lambda c: at(clipboard(c), -10, 0) + at(gear(GOLD, 19), 20, 16)
    stock = lambda: at(shelf(), -4, 0) + at(gear(GOLD, 15), 25, 20)
    encode = lambda: at(sheet(), -4, 2) + at(pen(ORANGE), 14, -8)
    sf = at(slime(.95), 100, 28)
    hub = S(" ".join(f"M0 0 L{x} {y}" for x, y in (pt(a, 29) for a in range(-90, 270, 60))), CYAN, 5) + "".join(C(*pt(a, 29), 7, O(VIOLET), 2.5) for a in range(-90, 270, 60)) + P(hexa(17), K(CYAN)) + C(0, 0, 7, "#fff", 2)
    A = {
        "LOGIC_PROCESSOR": processor(), "NETWORK_CIRCUIT": circuit(), "SILICON_WAFER": wafer(), "STORAGE_MATRIX": matrix(), "TRANSFER_COIL": coil(),
        "QUANTUM_CORE": svg(glow(64, 64, 60) + at(C(0, 0, 27, O("#7c3aed")) + atom(CYAN, "#f0abfc", 55) + dot(-9, -10, 6, "#fff", .8), 64, 64), DARK, VIOLET),
        "CABLE": cable(), "CONTROLLER": casing(hub), "MONITOR": monitor(), "PROBE": probe(), "ROUTER": router(), "STATUS_LIGHT": status_light(),
        "TERMINAL": console(item_rows), "WIRELESS_TERMINAL": handheld(), "REQUEST_TERMINAL": console(at(clipboard(ORANGE), -14, 1, .92) + at(plus, 24, 0, 1.15), ORANGE),
        "CRAFTER": casing(auto(CYAN)), "SF_CRAFTER": casing(auto(VIOLET), VIOLET, sf), "REQUEST_CRAFTER": casing(ask(ORANGE), ORANGE), "SF_REQUEST_CRAFTER": casing(ask(VIOLET), VIOLET, sf),
        "STOCK_CRAFTER": casing(stock()), "SF_STOCK_CRAFTER": casing(stock(), VIOLET, sf), "ENCODER": casing(encode()), "SF_ENCODER": casing(encode(), VIOLET, sf),
        "CRAFTING_GRID": casing(at(grid3(CYAN, 12, 2, range(9)), -14, 0) + L("M12 0 H20", "#fff", 4) + at(cube(GOLD, 12), 29, 0)),
        "BLUEPRINT": svg(at(sheet(), 64, 62, 1.9) + at(cube("#e0f2fe", 13), 62, 74, 1.4), "#3b82f6"),
        "LIQUID_PUMP": pump(), "FLUID_CELL": cell("#38a3f5", R(-28, -29, 56, 58, "#0b1f3f", 5, 0) + P("M-28 -8 Q-14 -18 0 -8 T28 -8 V24 Q28 29 23 29 H-23 Q-28 29 -28 24 Z", K("#2f8cf0"), 0) + at(drop("#8fd6ff", .72), 0, 4)),
        "CHICKEN_SORTER": casing(chick(), GOLD), "CONTAINER_CONNECTOR": casing(at(mini_chest(), 0, 10, .95) + L("M0 -14 V-30 M-22 -30 H22", CYAN, 6) + C(-24, -30, 6, O(CYAN), 2) + C(24, -30, 6, O(CYAN), 2)),
        "GREEDY_CELL": cell("#6fd65a", maw()), "INFINITY_BARREL": barrel("#4c4480", infinity(CYAN, 10, 1.15), GOLD),
        "QUANTUM_WORKBENCH": table(at(atom(CYAN, "#f0abfc", 29), 64, 34), DARK, VIOLET),
        "GRABBER": io("#34c46a", 0, 0), "GRABBER_HT": io(CYAN, 0, 1), "PUSHER": io(ORANGE, 1, 0), "PUSHER_HT": io(RED, 1, 1),
        "PURGER": casing(flame(1.12) + at(cube(STEEL, 12), 0, 14) + L("M-26 -26 L-14 -14 M-14 -26 L-26 -14", RED, 4), "#f97316"), "LIMITER": casing(gauge(), RED), "QUOTA_MANAGER": casing(sliders(), GREEN),
        "VACUUM": casing(swirl(CYAN)), "RECEIVER": receiver(), "TRANSMITTER": tower(),
        "DRAM_BAY": casing(slot(), ORANGE, s=1.08), "MODULE_LOADER": casing(slot(0), s=1.08), "MODULE_UNLOADER": casing(slot(1), ORANGE, s=1.08),
        "CACHE_DRAM": svg(at(stick("#22a06b"), 64, 64, 1.05, -20), "#22a06b"),
        "FLUID_DRAM": svg(at(stick("#2563eb", "#0b1f3f", 3) + "".join(at(drop("#67d4ff", .5), x, -5) for x in (-31, 0, 31)), 64, 64, 1.05, -20), "#2563eb"),
        "CACHE_QUANTUM": svg(glow(64, 64, 60) + at(stick("#7c3aed", n=4), 64, 64, 1.05, -20) + at(star("#fde68a", 1.05), 64, 60), "#7c3aed", VIOLET),
        "CACHE_L1": cache("#d9773f", 1), "CACHE_L2": cache("#5676d8", 2), "CACHE_L3": cache("#4fd8dc", 3), "CONFIGURATOR": wrench(), "RAKE": rake(),
    }
    for n, c in enumerate(("#b0623f", "#f08a24", "#f2cf2e", "#7ed321", "#22c8e6", "#b14cf5"), 1):
        A[f"CELL_T{n}"] = cell(c, P(hexa(13 + n * 1.6), K(c)) + P(hexa(6 + n), lt(c, .6), 1.5) + HL("M-10 -6 L0 -12", .8), n)
    return {"MVN_MVN_" + k: v for k, v in A.items()}


# ---------------------------------------------------------------- plants for sacks and cans
def apple(c="#e23b3b"): return at(V.m_fruit(theme(c), 0).replace("url(#gem)", O(c)), -28, -28, .44)
def beet(): return L("M0 -8 C-4 -18 -12 -22 -16 -28 M0 -8 V-28 M0 -8 C4 -18 12 -22 16 -28", "#e0457b", 3) + "".join(E(x, -25, 7, 7, K("#3fae4a"), 2) for x in (-15, 15, 0)) + P("M0 -12 C20 -14 24 4 12 14 C6 19 3 22 0 31 C-3 22 -6 19 -12 14 C-24 4 -20 -14 0 -12 Z", O("#a3174f")) + HL("M-12 0 C-11 -5 -7 -7 -3 -7", .6, 3)
def carrot(): return at(P("M-3 -14 C-14 -34 -18 -20 -8 -12 Z M3 -14 C14 -34 18 -20 8 -12 Z M-5 -12 C-6 -38 6 -38 5 -12 Z", K("#3fae4a"), 2.5) + P("M-13 -8 C-13 -18 13 -18 13 -8 C11 10 5 24 0 32 C-5 24 -11 10 -13 -8 Z", K("#f5841f")) + S("M-10 -2 H-1 M9 6 H1 M-6 13 H0", "#b4540c", 2.5), 0, 0, 1, 28)
def cocoa(): return at(P("M0 -28 C20 -22 22 16 0 28 C-22 16 -20 -22 0 -28 Z", O("#a4571e")) + S("M0 -26 C8 -10 8 12 0 26 M0 -26 C-9 -10 -9 12 0 26", "#4f2608", 2.5), -8, -2, 1, 18) + "".join(at(E(0, 0, 9, 6.5, O("#6b3513"), 2.5) + S("M-5 0 H5", "#2e1405", 2), x, y, 1, r) for x, y, r in ((17, 10, -30), (13, 24, 15)))
def kelp(): return "".join(at(P("M0 30 C-14 22 6 14 -6 4 C-16 -6 6 -12 -4 -30 C14 -24 16 -12 7 -4 C18 6 14 24 0 30 Z", K("#3d5a22")) + S("M1 24 C6 12 0 0 3 -18", "#8aa84a", 2.5), x, y, s, r) for x, y, s, r in ((-14, 2, .85, -10), (12, 0, 1, 8)))
def melon(): return at(P("M-30 -10 H30 C28 34 -28 34 -30 -10 Z", K("#2f9e3f")) + P("M-24 -10 H24 C22 24 -22 24 -24 -10 Z", "#e9f7c8", 0) + P("M-20 -10 H20 C18 18 -18 18 -20 -10 Z", K("#f0433f"), 0) + S("M-30 -10 H30", OUT, 3) + "".join(E(x, y, 2, 3.2, OUT, 0) for x, y in ((-11, -3), (0, -3), (11, -3), (-5, 5), (6, 5))), 0, -5)
def potato(): return P("M-24 8 C-28 -12 -8 -24 8 -20 C26 -18 30 2 20 14 C8 26 -20 26 -24 8 Z", O("#d0a052")) + "".join(E(x, y, 3.5, 2.2, "#7c541c", 0) for x, y in ((-10, -4), (6, -9), (13, 4), (-3, 10), (-15, 9))) + HL("M-17 -4 C-13 -11 -7 -14 0 -15", .6, 3)
def seagrass(): return "".join(P(f"M{x - 5} 28 C{x - 8} 6 {x + b - 8} -4 {x + b} {t} C{x + b + 4} -2 {x + 6} 8 {x + 5} 28 Z", K(c), 2.5) for x, b, t, c in ((-14, -13, -16, "#1f9e77"), (14, 14, -18, "#1f9e77"), (-5, -4, -30, "#35c98f"), (6, 7, -27, "#2ab884")))
def seeds(): return "".join(at(P("M0 -12 C9 -4 8 10 0 12 C-8 10 -9 -4 0 -12 Z", K(c), 2.5) + HL("M-3 -2 V5", .6, 2), x, y, 1.05, r) for x, y, r, c in ((-17, -12, -30, "#b8c94a"), (6, -17, 20, "#8fb53a"), (22, 4, 50, "#c9b04a"), (-5, 7, -10, "#a3c244"), (-20, 18, 40, "#8fb53a"), (13, 22, -20, "#b8c94a")))
def berries(): return P("M2 -10 C-22 -14 -28 -28 -28 -28 C-8 -34 4 -26 2 -10 Z", K("#3fae4a"), 2.5) + L("M0 -8 C4 -18 10 -22 16 -26", "#5b7a2a", 3) + "".join(C(x, y, 12, O("#d81e3f"), 2.5) + dot(x - 4, y - 4, 3, "#fff", .75) for x, y in ((-13, 4), (13, 2), (0, 18)))
def wheat():
    ear = L("M0 32 V-8", "#d9a92e", 3) + "".join(at(P("M0 -8 C6 -3 5 6 0 8 C-5 6 -6 -3 0 -8 Z", K("#f2c43a"), 2), x, y, 1.1, r) for y in (4, -6, -16) for x, r in ((-6, -28), (6, 28))) + at(P("M0 -9 C6 -3 5 6 0 8 C-5 6 -6 -3 0 -9 Z", K("#f2c43a"), 2), 0, -25)
    return at(ear, -11, 1, .92, -16) + at(ear, 11, 1, .92, 16) + at(ear, 0, 0) + R(-12, 14, 24, 7, K("#a8703a"), 2, 2)


PLANTS = {"APPLE": (apple, "#f7c9b8"), "BEETROOT": (beet, "#f3c6da"), "CARROT": (carrot, "#d3ecc0"), "COCOA": (cocoa, "#f3deb8"), "KELP": (kelp, "#d9e6b8"), "MELON": (melon, "#c9ecc4"),
          "POTATO": (potato, "#f7e6b8"), "SEAGRASS": (seagrass, "#c2ecec"), "SEEDS": (seeds, "#efe3c8"), "SWEET_BERRIES": (berries, "#f8cfd4"), "WHEAT": (wheat, "#fbe9a8")}


def sack(plant, tint):
    b = P("M36 32 L24 10 L45 17 L64 7 L83 17 L104 10 L92 32 Z", K("#b98a52")) + P("M34 34 C10 56 8 102 22 114 H106 C120 102 118 56 94 34 Z", K("#c79a60"))
    b += S("M22 60 C18 76 18 92 24 106 M106 60 C110 76 110 92 104 106", "#7a5528", 2.5, 'opacity=".7"') + R(32, 27, 64, 11, K("#3fae4a"), 5)
    return svg(b + E(64, 76, 37, 34, tint, 2.5) + at(plant, 64, 76, 1.03), "#c79a60")


def can(plant="", tint=""):
    b = P("M24 22 V104 C24 118 104 118 104 104 V22 Z", H("#b8c2cf")) + E(64, 22, 40, 11, K("#d5dce6"))
    if plant: return svg(b + E(64, 22, 31, 7, "#9aa5b5", 2) + P("M24 36 C24 48 104 48 104 36 V96 C104 109 24 109 24 96 Z", tint, 2.5) + S("M25 39 C26 50 102 50 103 39 M25 95 C28 106 100 106 103 95", "#3fae4a", 4) + at(plant, 64, 74, .95), "#b8c2cf")
    ribs = "".join(S(f"M25 {y} C26 {y + 12} 102 {y + 12} 103 {y}", OUT, 2.5, 'opacity=".5"') for y in (46, 58, 70, 82))
    return svg(b + E(64, 22, 32, 7, "#39424f", 2) + ribs + at(E(0, 0, 32, 10, K("#d5dce6")) + E(0, 0, 21, 5, "none", 1.5), 96, 25, .66, 62) + HL("M36 42 V102", .7, 4), "#b8c2cf")


# ---------------------------------------------------------------- gases, rockets, tanks
def bonds(d): return S(d, OUT, 7) + S(d, "#8b95a5", 3)
def molecule(link, atoms): return bonds(link) + "".join(C(x, y, r, O(c), 2) for x, y, r, c in atoms)


WHITE, NBLUE, OXY, CARB = "#eef2f7", "#3b6cf0", "#e03131", "#3f4450"
GASES = {
    "AMMONIA": ("#b5cc2e", "M0 -3 L-15 10 M0 -3 L15 10 M0 -3 V-17", [(-15, 11, 6, WHITE), (15, 11, 6, WHITE), (0, -17, 6, WHITE), (0, -1, 10, NBLUE)]),
    "ARGON": ("#a34df0", "", [(0, 0, 12, "#c084fc")]), "HELIUM": ("#f7a072", "", [(0, 0, 8, "#fbbf24")]),
    "CARBON_DIOXIDE": ("#77808f", "M-15 0 H15", [(-15, 0, 8, OXY), (15, 0, 8, OXY), (0, 0, 9, CARB)]),
    "HYDROCARBONS": ("#5a3a22", hexa(15), [(*pt(30 + k * 60, 15), 5.5, CARB) for k in range(6)]),
    "HYDROGEN": ("#d92d2d", "M-9 0 H9", [(-9, 0, 9, WHITE), (9, 0, 9, WHITE)]),
    "METHANE": ("#1f9d55", "M-13 -13 L13 13 M13 -13 L-13 13", [(x, y, 5.5, WHITE) for x in (-13, 13) for y in (-13, 13)] + [(0, 0, 10, CARB)]),
    "NITROGEN": ("#2544a8", "M-10 0 H10", [(-10, 0, 10, NBLUE), (10, 0, 10, NBLUE)]),
    "OXYGEN": ("#dfe9f5", "M-10 0 H10", [(-10, 0, 10, OXY), (10, 0, 10, OXY)]),
    "WATER": ("#1fa8e0", "M0 -4 L-14 9 M0 -4 L14 9", [(-14, 9, 7, WHITE), (14, 9, 7, WHITE), (0, -5, 11, OXY)]),
}


def canister(c, link, atoms):
    b = R(58, 14, 12, 18, H(GOLD), 2) + R(44, 6, 40, 10, K("#c0392b"), 5) + L("M72 24 H92", "#b8c2cf", 6)
    b += P("M34 56 C34 24 94 24 94 56 V106 C94 118 34 118 34 106 Z", H(c)) + S("M35 54 C40 60 88 60 93 54", dk(c, .5), 3) + HL("M44 44 C46 38 50 35 55 34", .8, 4)
    ring = {"ARGON": 18, "HELIUM": 17}
    shells = "".join(S(arc(r, 0, 359.9), "#6b7280", 2) + "".join(C(*pt(a, r), 3, O(NBLUE), 1.5) for a in e) for r, e in ([(18, range(0, 360, 45))] if c == "#a34df0" else [(16, (30, 210))] if c == "#f7a072" else []))
    return svg(b + R(37, 63, 54, 46, "#f8f5ea", 5, 2.5) + at(shells + (molecule(link, atoms) if link else "".join(C(x, y, r, O(k), 2) for x, y, r, k in atoms)), 64, 86, 1.05), c)


def rocket(c, boosters=0, n=0, ion=False):
    w = 17 + 2 * boosters
    b = glow(64, 112, 18)
    if ion:
        for s in (-1, 1): b += G(R(24, 48, 32, 26, K("#2450b8"), 2) + S("M35 50 V72 M46 50 V72 M25 61 H55", "#9cc4ff", 2) + R(16, 57, 9, 8, K(STEEL), 1, 2), f"translate(64 0) scale({s} 1)")
        b += P("M50 98 H78 L70 124 H58 Z", K("#38d6ff"), 2) + S("M54 104 H74 M57 112 H71", "#fff", 3)
    else: b += at(flame(.62 + .06 * boosters), 64, 107, 1, 180)
    for k in range(boosters):
        for s in (-1, 1):
            x = 64 + s * (w + 10 + k * 15)
            b += at(flame(.4), x, 108 - k * 4, 1, 180) + R(x - 8, 56 + k * 12, 16, 42 - k * 10, H(lt(c, .1)), 3) + P(f"M{x - 8} {57 + k * 12} Q{x - 6} {42 + k * 12} {x} {38 + k * 12} Q{x + 6} {42 + k * 12} {x + 8} {57 + k * 12} Z", K(STEEL))
    if not boosters and not ion: b += P("M48 70 L24 104 L48 96 Z", K(c)) + P("M80 70 L104 104 L80 96 Z", K(c))
    b += P(f"M{64 - w} 98 V44 C{64 - w} 24 {64 - 6} 10 64 4 C{64 + 6} 10 {64 + w} 24 {64 + w} 44 V98 Z", H("#e8edf5" if not ion else "#5b4aa8"))
    b += P(f"M{64 - w + 1} 36 C{64 - w + 3} 22 58 10 64 4 C70 10 {64 + w - 3} 22 {64 + w - 1} 36 Z", K(c)) + C(64, 52, 9, K("#2aa8e0")) + dot(61, 49, 2.5, "#fff", .9) + R(64 - w, 88, 2 * w, 10, K("#4a5264"), 1)
    return svg(at(b + (pips(n, 64, 74, 11, 4.5) if n else S("M52 70 H76 M52 79 H76", CYAN, 4)), 3, 1, .95), c, "#38d6ff" if ion else ORANGE)


def fuel_tank(two):
    c = "#c2412d" if not two else "#3f5f8f"
    def one(x, w): return P(f"M{x} 34 C{x} 14 {x + w} 14 {x + w} 34 V98 C{x + w} 118 {x} 118 {x} 98 Z", H(c)) + HL(f"M{x + 9} 34 V96", .5, 4)
    if not two: return svg(R(54, 6, 20, 16, H(STEEL), 3) + one(30, 68) + R(27, 38, 74, 9, H(STEEL), 2) + R(27, 88, 74, 9, H(STEEL), 2) + at(flame(.68), 64, 67), c)
    return svg(L("M35 22 V11 H93 V22", STEEL, 7) + one(10, 50) + one(68, 50) + R(7, 34, 114, 11, H(GOLD), 2) + R(7, 90, 114, 11, H(GOLD), 2) + C(64, 67, 23, "#1a2233") + at(flame(.66), 64, 67), c)


# ---------------------------------------------------------------- chests, bags, buckets, nodes
def chest(c, lock, band, extra=""):
    b = R(12, 52, 104, 58, "url(#mv)", 5) + P("M12 52 V38 Q12 18 32 18 H96 Q116 18 116 38 V52 Z", "url(#m)") + HL("M22 28 Q26 24 34 24 H92", .7, 3)
    for x in (24, 90): b += R(x, 18, 14, 92, K(band), 2, 2.5)
    return svg(b + R(12, 48, 104, 8, dk(c, .55), 0, 2.5) + extra + at(lock, 64, 56), c)


def lock(c): return R(-13, -14, 26, 30, K(c), 5) + C(0, -2, 4.5, OUT, 0) + R(-2, -1, 4, 11, OUT, 1, 0)


def backpack(size):
    c = ("#b5763a", "#8f5a2c", "#5f7a3a")[size]
    b = L("M50 26 C50 8 78 8 78 26", dk(c, .3), 6) + P("M26 52 C26 14 102 14 102 52 V104 C102 112 98 116 90 116 H38 C30 116 26 112 26 104 Z", K(c)) + P("M26 50 C26 14 102 14 102 50 V60 Q64 72 26 60 Z", K(lt(c, .18))) + R(56, 56, 16, 18, K(GOLD), 3)
    if size: b += R(38, 80, 52, 28, K(lt(c, .12)), 6) + S("M42 89 H86", dk(c, .5), 3) + R(60, 86, 8, 9, K(GOLD), 1, 2)
    if size == 2: b = R(6, 64, 24, 42, K(dk(c, .15)), 6) + R(98, 64, 24, 42, K(dk(c, .15)), 6) + b + R(18, 6, 92, 22, H("#c0392b"), 11) + C(24, 17, 6, "#f3d9c0", 2.5) + R(38, 5, 9, 25, K(GOLD), 2, 2) + R(81, 5, 9, 25, K(GOLD), 2, 2)
    b += HL("M34 46 C38 34 46 28 56 26", .5, 3) if size < 2 else ""
    return svg(at(b, 18, 30, .72) if size == 0 else at(b, 7, 13, .89) if size == 1 else b, c)


def bucket(c, sym):
    b = S("M20 40 C20 0 108 0 108 40", OUT, 10) + S("M20 40 C20 0 108 0 108 40", STEEL, 5) + P("M16 40 L28 108 C36 118 92 118 100 108 L112 40 Z", H("#b4bdca")) + E(64, 40, 48, 14, K("#dde3ec")) + E(64, 41, 40, 9.5, c, 2)
    return svg(b + S("M34 40 Q48 35 62 38", lt(c, .6), 3) + P("M78 47 C80 70 80 72 85 73 C91 73 90 64 92 45 Z", c, 2.5) + at(sym, 56, 82), "#b4bdca")


def node(c, sym, stubs):
    b = "".join(at(R(-11, -60, 22, 22, H("#8b95a5"), 2) + R(-15, -62, 30, 9, K(STEEL), 3), 64, 62, 1, a) for a in stubs)
    return svg(at(b + C(64, 62, 45, K("#9aa5b5")) + C(64, 62, 35, K(c)) + C(64, 62, 28, "#1b2233", 2.5) + HL("M30 44 C36 32 48 24 60 22", .8, 4) + at(sym, 64, 62), 4, 5, .94), c, c)


# ---------------------------------------------------------------- minerals
ROCKS = ("M14 86 L22 50 L48 26 L84 22 L108 46 L116 82 L94 108 L40 110 Z", "M12 72 L28 38 L62 18 L98 34 L116 66 L104 100 L66 112 L26 104 Z", "M18 94 L12 58 L38 32 L70 30 L96 18 L114 56 L108 96 L72 112 Z")


def ore(c, k, kind):
    rock = "#8a8d96"
    b = P(ROCKS[k], K(rock)) + S(("M48 26 L56 58 L22 50 M56 58 L40 110 M56 58 L108 46", "M62 18 L58 52 L28 38 M58 52 L104 100 M58 52 L26 104", "M70 30 L62 66 L12 58 M62 66 L114 56 M62 66 L72 112")[k], "#4a4d58", 2.5)
    for n, (x, y, s, r) in enumerate((((38, 72, 1.1, 0), (74, 42, 1, 40), (80, 82, 1.3, 15), (52, 94, .7, 60)), ((44, 48, 1.1, 10), (84, 54, 1.2, 70), (46, 84, 1, 30), (76, 92, .9, 0)), ((34, 62, 1, 20), (80, 46, 1.2, 0), (50, 92, 1, 50), (90, 82, 1, 30)))[k]):
        g = {"nug": P("M-14 2 C-14 -10 -4 -13 4 -11 C15 -9 16 6 8 11 C-2 15 -13 12 -14 2 Z", O(c), 2.5) + dot(-4, -4, 3, "#fff", .8), "gem": P("M0 -16 L12 -5 L7 13 L-7 13 L-12 -5 Z", K(c), 2.5) + S("M-12 -5 H12 M0 -16 V13", OUT, 1.5, 'opacity=".5"'),
             "cube": R(-11, -11, 22, 22, K(c), 2, 2.5) + HL("M-7 -7 H6", .8), "vein": P("M-20 6 L-8 -8 L2 0 L18 -10 L20 0 L4 12 L-6 4 L-16 14 Z", K(c), 2.5) + HL("M-14 4 L-7 -3", .8)}[kind]
        b += at(g, x, y, s, r)
    return svg(b, rock)


def spire(x, y, h, w, r, c): return at(P(f"M{-w} 0 V{-h + w * 1.3} L{-w * .2:.1f} {-h} L{w} {-h + w} V0 Z", K(c)) + P(f"M{-w * .2:.1f} {-h} L{w} {-h + w} V0 H{w * .25} V{-h + w * 1.6} Z", dk(c, .3), 1.5) + HL(f"M{-w * .55:.1f} {-h + w * 1.8} V-8", .75, 3), x, y, 1, r)
def cluster(c, spec, base): return svg("".join(spire(*s, c) for s in spec) + P("M20 112 C22 96 40 92 64 94 C90 92 106 98 108 112 Z", K(base)), c)


def shard(d, facets, c, shine): return svg(P(d, K(c)) + S(facets, OUT, 2.2, 'opacity=".6"') + P(shine, "#fff", 0, 'opacity=".5"') + at(spark("#fff", .35), 100, 24), c)


# ---------------------------------------------------------------- one-off machines
def block(c, sym, acc=CYAN, extra="", under=""):
    b = under + R(14, 20, 100, 92, "url(#m)", 8) + HL("M22 26 H96", .6) + R(25, 31, 78, 70, "url(#sc)", 6) + glow(64, 66, 40) + at(sym, 64, 66)
    return svg(b + "".join(rivet(x, y, 3.2) for x in (20, 108) for y in (26, 106)) + extra, c, acc)


def rtg(two):
    c, g = ("#6b7a4a", "#a3e635") if not two else ("#7a4a5f", "#fb923c")
    b = "".join(R(6, y, 116, 9, K(STEEL), 3, 2.5) for y in ((34, 52, 70, 88) if not two else (26, 40, 54, 68, 82, 94))) + R(28, 14, 72, 96, "url(#mh)", 12) + R(36, 5, 56, 13, K("#4a5264"), 4) + C(64, 58, 31, "#17140f") + glow(64, 58, 38) + at(trefoil(g, 27), 64, 58)
    return svg(b + pips(1 + two, 64, 100, 15, 5.5), c, g)


def exp_collector():
    orb = lambda x, y, r: C(x, y, r, O("#9be22d"), 2.5) + dot(x - r * .3, y - r * .35, r * .25, "#fff", .9)
    b = P("M14 44 H114 L84 74 H44 Z", "url(#m)") + E(64, 44, 50, 11, "#182210") + R(36, 72, 56, 40, "url(#mh)", 6) + R(44, 80, 40, 24, "url(#sc)", 4, 2.5) + orb(56, 93, 7) + orb(71, 91, 8)
    return svg(orb(64, 32, 15) + orb(34, 20, 9) + orb(94, 18, 10) + b.replace("#182210", "#26360f") + orb(48, 42, 7) + orb(80, 43, 6), "#4f6f7a", "#9be22d")


def coolant(hot):
    c = "#e8502a" if hot else "#35bdf0"
    snow = S("M0 -24 V24 M-21 -12 L21 12 M-21 12 L21 -12 M-7 -22 L0 -15 L7 -22 M-7 22 L0 15 L7 22", "#fff", 5)
    heat = "".join(S(f"M{x} 22 C{x - 12} 10 {x + 12} -2 {x} -12 C{x - 5} -17 {x - 2} -21 {x + 2} -24", "#fff3b0", 6) for x in (-15, 1, 17))
    return svg(R(32, 6, 64, 18, H(STEEL), 5) + R(28, 22, 72, 80, H(c), 4) + R(24, 98, 80, 17, H(STEEL), 5) + glow(64, 62, 42) + at(heat if hot else snow, 64, 62) + HL("M38 30 V92", .6, 4), c, "#fbbf24" if hot else "#7dd3fc")


def skull():
    b = P("M22 58 C20 6 108 6 106 58 C106 74 100 80 92 84 V104 C92 112 36 112 36 104 V84 C28 80 22 74 22 58 Z", O("#e6dcc4")) + E(46, 60, 13, 14, "#3a0610") + E(82, 60, 13, 14, "#3a0610") + dot(46, 62, 5, RED) + dot(82, 62, 5, RED) + P("M64 72 L57 86 H71 Z", "#3a0610", 0) + S("M50 94 V108 M64 94 V110 M78 94 V108", OUT, 3)
    return svg(b + P("M24 46 C26 6 102 6 104 46 C100 54 96 48 94 40 C92 34 88 36 87 46 C86 54 78 54 77 44 C76 32 68 34 67 42 C66 48 60 48 59 40 C57 30 52 34 51 44 C50 72 40 70 40 48 C39 34 33 40 32 48 C30 54 25 52 24 46 Z", K("#b3122a"), 2.5) + HL("M40 26 C46 20 54 17 64 17", .6, 4), "#e6dcc4", RED)


def cloud():
    b = P("M32 84 C4 84 6 50 32 50 C32 18 76 12 84 40 C112 36 122 84 92 84 Z", K("#8fdcf5")) + HL("M40 44 C44 32 56 28 66 32", .9, 4)
    link = S("M-4 -8 H-16 C-28 -8 -28 8 -16 8 H-4 M4 -8 H16 C28 -8 28 8 16 8 H4 M-10 0 H10", OUT, 12) + S("M-4 -8 H-16 C-28 -8 -28 8 -16 8 H-4 M4 -8 H16 C28 -8 28 8 16 8 H4 M-10 0 H10", VIOLET, 6)
    return svg(b + at(link, 62, 62) + L("M40 92 V106 M62 92 V114 M84 92 V106", CYAN, 5) + "".join(C(x, y, 6, O(VIOLET), 2) for x, y in ((40, 108), (62, 114), (84, 108))), "#8fdcf5")


def sprinkler():
    w = "#3aa9f5"
    b = "".join(L(d, w, 5) for d in ("M54 38 C44 16 24 18 14 40", "M74 38 C84 16 104 18 114 40", "M58 34 C54 14 42 8 34 12", "M70 34 C74 14 86 8 94 12")) + "".join(at(drop(w, .36), x, y) for x, y in ((12, 56), (28, 44), (100, 44), (116, 56), (64, 16)))
    return svg(b + R(38, 36, 52, 16, K(GOLD), 6) + R(56, 50, 16, 46, H(STEEL), 2) + R(46, 68, 36, 10, K("#3f9d58"), 3) + P("M30 112 L40 94 H88 L98 112 Z", K("#3f9d58")), "#3f9d58")


def bundle():
    d = "#4fd8dc"
    blade = lambda c: P("M-7 34 V-36 L0 -50 L7 -36 V34 Z", K(c)) + HL("M-3 -34 V28", .8, 2.5)
    b = at(blade("#e6ecf5"), 62, 62, 1, 48) + at(blade(GOLD), 66, 62, 1, -48) + at(V.m_chest(theme(d, GOLD), 0).replace("url(#m)", K(d)), 30, 31, .53)
    for y, v in ((6, 26), (106, 98)): b += R(8, y, 112, 15, K("#c0392b"), 4) + "".join(at(P("M-8 -5 H8 L0 6 Z", K(GOLD), 2.5), x, v + (4 if y < 50 else 0), 1, 0 if y < 50 else 180) for x in (24, 104))
    return svg(b, STEEL)


def hatch():
    b = R(10, 10, 108, 104, "url(#m)", 10) + C(64, 62, 43, K("#7d8798")) + C(64, 62, 33, K("#2f9e57")) + "".join(C(64 + x, 62 + y, 3.6, K(GOLD), 1.5) for x, y in (pt(a, 38) for a in range(0, 360, 45)))
    return svg(b + at(L("M0 -20 V20 M-17 -10 L17 10 M-17 10 L17 -10", "#e2e8f0", 5) + S(arc(20, 0, 359.9), OUT, 11) + S(arc(20, 0, 359.9), "#e2e8f0", 6) + C(0, 0, 7, K(RED), 2.5), 64, 62) + "".join(rivet(x, y, 3.5) for x in (19, 109) for y in (19, 105)), "#5a6274", GREEN)


def portal():
    b = R(12, 10, 104, 104, "url(#m)", 10) + R(25, 23, 78, 78, "#120a33", 6) + C(64, 62, 30, O("#4c1d95"), 0) + "".join(dot(x, y, r, "#fff") for x, y, r in ((36, 34, 2.5), (90, 32, 2), (94, 88, 2.5), (34, 90, 2), (62, 30, 2), (68, 94, 2)))
    return svg(b + at(arrow(CYAN, 270, .85), 58, 48) + at(arrow(ORANGE, 90, .85), 70, 78) + HL("M20 16 H100", .6), "#6d7690")


def telescope():
    b = P("M44 114 L58 70 H70 L84 114 Z", H("#8b95a5")) + S("M54 92 H74", OUT, 3) + R(32, 108, 64, 9, K("#4a5264"), 3)
    return svg(b + at(dish("#dfe6f0"), 58, 52, 1.05, 35) + at(spark("#fde68a", .42), 110, 18) + dot(114, 48, 2.5, "#fff"), "#8b95a5")


def dish_front():
    b = C(64, 62, 52, K("#c8d1de")) + C(64, 62, 43, K("#93a0b3"), 2) + "".join(S(arc(r, 0, 359.9), OUT, 1.8, 'opacity=".45" transform="translate(64 62)"') for r in (15, 29)) + S(" ".join(f"M64 62 L{64 + x} {62 + y}" for x, y in (pt(a, 43) for a in range(0, 360, 45))), OUT, 1.8, 'opacity=".45"')
    return svg(b + L("M30 88 L64 56 L98 88 M64 56 V18", "#e8edf5", 4) + C(64, 57, 11, O("#e0803a")) + HL("M22 46 C28 30 40 20 54 17", .9, 4), "#c8d1de")


def rf_receiver():
    b = P("M42 8 H86 L74 36 H54 Z", K("#e0803a")) + E(64, 9, 22, 5, "#4a2008", 2.5) + R(34, 34, 60, 74, H("#7fb8e6"), 7) + R(28, 102, 72, 13, K("#4a5264"), 4) + R(29, 36, 70, 9, K(GOLD), 2)
    return svg(b + R(40, 54, 48, 38, "url(#sc)", 5) + S("M45 73 Q50 53 55.5 73 T66 73 T76.5 73 T85 73", CYAN, 4) + S("M20 62 V86 M14 68 L26 80 M26 68 L14 80 M108 62 V86 M102 68 L114 80 M114 68 L102 80", "#e0f6ff", 3), "#7fb8e6")


def eight_ball():
    ring = lambda y, r: S(f"M{64 - r} {y} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0", OUT, 6)
    return svg(C(64, 62, 53, O("#2b2b36")) + C(64, 58, 27, "#f8fafc", 2) + ring(49, 7.5) + ring(66, 9.5) + E(36, 28, 13, 7, "#fff", 0).replace("/>", ' opacity=".6" transform="rotate(-38 36 28)"/>'), "#2b2b36")


def record():
    b = C(64, 62, 53, K("#2b2350")) + "".join(S(arc(r, a, a + 250), c, 3.5, 'transform="translate(64 62)"') for r, a, c in ((45, 0, CYAN), (37, 90, VIOLET), (29, 200, CYAN)))
    return svg(b + C(64, 62, 19, O("#f59e3a")) + at(S("M-30 8 C-20 18 22 4 30 -8", OUT, 8) + S("M-30 8 C-20 18 22 4 30 -8", "#fde68a", 4), 64, 62) + dot(58, 55, 4, "#fff", .8), "#2b2350")


def misc():
    const = S("M-24 14 L-10 -10 L6 2 L22 -18 M6 2 L14 20", "#9cc4ff", 3)
    stars = const + "".join(at(spark("#fde68a", s), x, y) for x, y, s in ((-24, 14, .3), (-10, -10, .38), (6, 2, .3), (22, -18, .42), (14, 20, .28)))
    cheese = P("M10 74 L86 30 C104 36 116 52 118 74 Z", K("#dcdcb0")) + P("M10 74 H118 V106 H10 Z", K("#c9c98e")) + "".join(E(x, y, a, d, "#8f8f5c", 2.5) for x, y, a, d in ((36, 90, 9, 8), (70, 96, 6, 5), (94, 86, 10, 9), (80, 54, 10, 6), (54, 64, 6, 4)))
    fan = "".join(P("M0 -8 C-20 -20 -22 -46 -4 -56 C14 -54 18 -28 8 -4 Z", K("#a9b4c4"), 3, f'transform="translate(64 62) rotate({a})"') + HL("M-8 -24 C-12 -36 -9 -46 -3 -50", .8, 3).replace("/>", f' transform="translate(64 62) rotate({a})"/>') for a in range(0, 360, 72))
    apu = "".join(S(f"M{v} 10 V118 M10 {v} H118", OUT, 9) + S(f"M{v} 11 V117 M11 {v} H117", "url(#g)", 5) for v in (30, 47, 64, 81, 98)) + R(19, 19, 90, 90, K("#1f6f54"), 7) + R(28, 28, 72, 72, "url(#g)", 5) + "".join(R(x, y, 28, 28, K(c), 3, 2.5) for x, y, c in ((34, 34, RED), (66, 34, "#3b6cf0"), (34, 66, GOLD), (66, 66, "#4fd8dc"))) + C(64, 64, 9, "#fff", 2.5)
    loop = L(arc(29, 200, 330), CYAN, 6) + L(arc(29, 20, 150), CYAN, 6) + "".join(at(P("M-9 -7 H9 L0 9 Z", K(CYAN), 2.5), *pt(a, 29), 1, r) for a, r in ((335, -10), (155, 170)))
    claw = L("M0 -34 V-18 M-20 -2 C-20 -20 20 -20 20 -2 M-20 -2 L-10 10 M20 -2 L10 10", GOLD, 6) + at(gear(STEEL, 15), 0, 20) + at(cube(ORANGE, 8), -26, 26) + at(cube(CYAN, 8), 26, 26)
    heart = P("M0 26 C-40 0 -28 -28 -10 -24 C-4 -23 0 -17 0 -13 C0 -17 4 -23 10 -24 C28 -28 40 0 0 26 Z", K(RED)) + S("M-26 0 H-10 L-4 -12 L5 12 L10 0 H26", "#fff", 4.5)
    tanks = "".join(P(f"M{x} 40 C{x} 24 {x + 20} 24 {x + 20} 40 V100 H{x} Z", H("#dfe9f5")) for x in (4, 104))
    pid = "".join(C(x, 32, 11, K(c), 2.5) + S(f"M0 -2 V-9", OUT, 3, f'transform="translate({x} 32) rotate({a})"') for x, c, a in ((-26, RED, -40), (0, GREEN, 20), (26, "#60a5fa", 70)))
    curve = R(-40, -34, 80, 48, "url(#sc)", 4, 2.5) + S("M-34 -14 H34", "#8b82b8", 2.5, 'stroke-dasharray="5 5"') + S("M-34 8 C-24 8 -22 -30 -10 -26 C-2 -24 -2 -6 8 -10 C16 -14 22 -14 34 -14", ORANGE, 5)
    drawers = "".join(R(24 + x * 42, 24 + y * 28, 38, 24, K("#6fb7c9"), 3, 2.5) + R(37 + x * 42, 33 + y * 28, 12, 6, K(GOLD), 2, 2) for x in range(2) for y in range(3))
    card = R(16, 8, 96, 106, K("#2f7f6a"), 9) + R(26, 18, 76, 76, "url(#sc)", 5) + "".join(R(x, 98, 8, 14, K(GOLD), 1, 2) for x in range(28, 96, 13))
    mini_barrel = P("M-20 -26 H20 C28 -10 28 10 20 26 H-20 C-28 10 -28 -10 -20 -26 Z", H("#a86b35")) + R(-26, -18, 52, 7, H(STEEL), 1, 2) + R(-26, 11, 52, 7, H(STEEL), 1, 2) + S("M-8 -10 V10 M8 -10 V10", OUT, 2)
    trash = R(28, 38, 72, 76, "url(#mh)", 7) + "".join(S(f"M{x} 50 V102", OUT, 5, 'opacity=".55"') for x in (46, 64, 82)) + at(R(-46, -8, 92, 14, "url(#mv)", 5) + R(-14, -19, 28, 12, "url(#mv)", 4), 64, 28, 1, -9)
    pearl = C(64, 62, 50, O("#2563eb")) + S("M30 76 C24 44 58 24 82 40 C102 56 86 88 62 80 C46 72 54 52 68 58", "#a5d8ff", 6) + E(64, 64, 8, 14, "#0b1540", 2) + E(42, 32, 12, 7, "#fff", 0).replace("/>", ' opacity=".7" transform="rotate(-35 42 32)"/>')
    core = at(gear(GOLD, 56, 10, .62), 64, 62) + glow(64, 62, 40) + at(arrow("#4ade80", 180, 1.05), 64, 62)
    deck = R(12, 8, 104, 66, "url(#m)", 8) + R(20, 16, 88, 50, "url(#sc)", 5) + at(stars, 64, 42, .95) + P("M18 74 H110 L122 112 H6 Z", "url(#mv)") + C(34, 93, 9, K(GOLD), 2.5) + S("M34 93 L39 87", OUT, 3) + R(52, 84, 24, 7, K(RED), 2, 2) + R(52, 96, 24, 7, K(GREEN), 2, 2) + L("M96 100 V86", STEEL, 4) + C(96, 84, 6, O(RED), 2)
    gold_apple = glow(64, 62, 60) + V.m_fruit(theme("#f0b429"), 0).replace("url(#gem)", O("#f0b429")) + at(infinity("#d946ef", 9, 1.05), 64, 78)
    up = at(arrow(GREEN, 180, .7), 90, 74)
    return {
        "RTG_1": rtg(0), "RTG_2": rtg(1), "EXP_COLLECTOR": exp_collector(), "REACTOR_COOLANT_CELL": coolant(0), "HEATED_COOLANT": coolant(1),
        "BACKPACK_SMALL": backpack(0), "BACKPACK_MEDIUM": backpack(1), "BACKPACK_LARGE": backpack(2),
        "FUEL_BUCKET": bucket("#f0a81c", flame(.72)), "OIL_BUCKET": bucket("#1c1a22", drop("#2f2c3a", .8)),
        "CARGO_CONNECTOR_NODE": node("#3f9d8f", L("M-14 0 H14 M0 -14 V14", STEEL, 5) + "".join(C(x, y, 6, O(GREEN), 2) for x, y in ((-15, 0), (15, 0), (0, -15), (0, 15))) + C(0, 0, 7, K(GOLD), 2), (0, 90, 180, 270)),
        "CARGO_INPUT_NODE": node("#2f7be0", arrow("#7cc4ff", 0, .82), (0,)), "CARGO_OUTPUT_NODE": node("#e07a1f", arrow("#ffb35c", 180, .82), (0,)),
        "CARGO_OUTPUT_NODE_2": node("#c026d3", at(arrow("#f59ef5", 180, .56), -11, 2) + at(arrow("#f59ef5", 180, .56), 11, 2), (0, 90, 270)),
        "LEAD_LINED_CHEST": chest("#59607c", at(C(0, 0, 21, "#f5c518") + trefoil(OUT, 15), 0, 6), "#3b4058"), "TIN_CAN": can(), "TRASH_CAN": svg(trash, "#7d8798"),
        "BLOCK_CHEST_DIAMOND": chest("#3fc9cf", lock("#e8fdff"), "#1f8f98"), "BLOCK_CHEST_GOLD": chest("#eab02a", lock("#fff3b0"), "#a8701a"), "BLOCK_CHEST_IRON": chest("#c3cad4", lock("#7d8798"), "#7d8798"),
        "BLOCK_CHEST_NETWORK": chest("#4c4480", C(0, 0, 17, "#17122a") + C(0, 0, 9, O(CYAN), 2), "#2a2450", S("M38 84 H90 M64 72 V84 M50 84 V96 M78 84 V96", CYAN, 4) + "".join(C(x, y, 5, O(VIOLET), 2) for x, y in ((42, 84), (86, 84), (50, 98), (78, 98)))),
        "BLOCK_CELL_BASIC": svg(R(14, 14, 100, 100, "url(#m)", 7) + drawers + HL("M20 18 H100", .6), "#39748a"), "UPGRADE_BARREL": svg(card + at(mini_barrel, 54, 56, 1.05) + up, "#2f7f6a"),
        "IMPROVEMENT_CORE": svg(core, GOLD, GREEN), "BLOOD_INFUSED_SKULL": skull(),
        "ROCKET_TIER_ONE": rocket("#dc3535", 0, 1), "ROCKET_TIER_TWO": rocket("#f08a24", 1, 2), "ROCKET_TIER_THREE": rocket("#2f6fe0", 2, 3), "ION_ROCKET": rocket("#a855f7", ion=True),
        "LIFE_SUPPORT_MODULE": block("#b8c2cf", heart, RED, under=tanks), "MOON_CHEESE": svg(cheese, "#c9c98e"), "ADVANCED_PROCESSING_UNIT": svg(apu, "#1f6f54"),
        "FAN_BLADE": svg(fan + C(64, 62, 14, K("#5a6274")) + C(64, 62, 5, K(GOLD), 2), STEEL), "FUEL_TANK": fuel_tank(0), "FUEL_TANK_2": fuel_tank(1),
        "OXYGEN_REGENERATOR": block("#e2e8f0", loop + C(-6, 2, 10, O("#e03131"), 2.5) + C(9, 2, 10, O("#e03131"), 2.5), CYAN), "TECHNOLOGICAL_SALVAGER": block("#b07a2a", claw, ORANGE),
        "NTW_CLOUD_LINK": cloud(), "WATER_SPRINKLER": sprinkler(), "COMPRESSED_RANDOM_EQUIPMENT": bundle(), "INFINITY_APPLE": svg(gold_apple, "#f0b429", "#fde68a"), "BLUE_ENDER_PEARL": svg(pearl, "#2563eb"),
        "REACTOR_HATCH": hatch(), "SPACE_INTERFACE": portal(), "MAGIC_8_BALL": eight_ball(),
        "CORONALIS_DATA_CELL": svg(P("M26 10 H86 L104 28 V116 H26 Z", "url(#m)") + R(35, 34, 60, 52, "url(#sc)", 5) + at(stars, 65, 60, .95) + "".join(R(x, 96, 8, 19, K(GOLD), 1, 2) for x in range(36, 92, 13)) + S("M38 20 H74", GOLD, 5), "#35508f", GOLD),
        "CORONALIS_CONTROL_CONSOLE": svg(deck, "#4a5f96", GOLD), "CORONALIS_PID_CONTROLLER": svg(R(10, 12, 108, 100, "url(#m)", 9) + at(curve + pid, 64, 58, 1.1) + HL("M18 17 H100", .5), "#4a5f96", ORANGE),
        "CORONALIS_RECORD_DISCOVERED": record(), "CORONALIS_RADIO_TELESCOPE": telescope(), "CORONALIS_ANTENNA_DISH": dish_front(), "CORONALIS_RECEIVER": rf_receiver(),
        "MATERIAL_ANGELITE": cluster("#8fb8f0", ((34, 100, 52, 11, -24), (94, 100, 46, 11, 26), (64, 102, 88, 15, 0)), "#6b7280"),
        "MATERIAL_PROUSTITE": cluster("#d8203a", ((36, 102, 46, 8, -34), (50, 102, 78, 10, -12), (92, 102, 48, 8, 32), (74, 102, 88, 11, 8)), "#4a3a40"),
        "MATERIAL_SHORTITE": cluster("#e6d24a", ((40, 102, 62, 17, -14), (86, 102, 74, 19, 12)), "#7a7048"),
        "MATERIAL_QUARTZGEM": svg(at(P("M-26 -34 L0 -60 L26 -34 V34 L0 58 L-26 34 Z", K("#e4f1fb")) + S("M-26 -34 L-9 -26 L9 -26 L26 -34 M-9 -26 V38 M9 -26 V38 M-26 34 L-9 38 L9 38 L26 34 M-9 -26 L0 -60 L9 -26 M-9 38 L0 58 L9 38", "#6b8aa8", 2.2) + P("M-22 -28 L-12 -23 V32 L-22 30 Z", "#fff", 0, 'opacity=".8"'), 64, 62, .95, 18) + at(spark("#fff", .42), 106, 24), "#e4f1fb"),
        "MATERIAL_ANTIMONY_CHUNK": shard("M20 108 L34 60 L58 40 L104 8 L96 52 L74 84 L48 100 Z", "M34 60 L60 66 L104 8 M60 66 L20 108 M60 66 L74 84 M58 40 L60 66", "#b9c3d6", "M38 60 L60 43 L92 20 L60 60 Z"),
        "MATERIAL_RHENIUM_CHUNK": shard("M16 82 L28 40 L56 14 L76 34 L108 42 L114 78 L84 112 L44 108 Z", "M28 40 L58 52 L76 34 M58 52 L50 80 L16 82 M50 80 L84 112 M50 80 L86 70 L58 52 M86 70 L108 42 M86 70 L114 78", "#5f7f9f", "M30 42 L55 19 L70 35 L58 48 Z"),
        "MATERIAL_BASTNAESITE_CHUNK": svg(P(ROCKS[1], K("#a8562a")) + "".join(at(P(hexa(r, 0), K("#e8954a"), 2.5) + P(hexa(r * .55, 0), "#f7c58a", 1.5), x, y) for x, y, r in ((46, 50, 19), (84, 58, 16), (56, 88, 15), (88, 90, 11))), "#a8562a"),
        "CHUNK_CHROMITE": svg("".join(at(P("M0 -30 L26 -4 L0 30 L-26 -4 Z", K("#3f4654")) + P("M0 -30 L26 -4 L4 4 Z", "#7f8ba0", 1.5) + P("M4 4 L0 30 L-26 -4 Z", "#232833", 1.5) + HL("M-19 -4 L-1 -23", .8, 3), x, y, s) for x, y, s in ((36, 74, 1.1), (90, 76, 1.1), (64, 46, 1.25), (64, 88, .85))) + at(spark("#a7f3d0", .35), 104, 24), "#3f4654"),
    }


ORES = {"ALUMINUM": ("#f1f3f5", 0, "vein"), "COBALT": ("#2454e0", 1, "gem"), "COPPER": ("#e0703a", 2, "nug"), "GOLD": ("#fbc02d", 0, "nug"), "IRON": ("#dba27e", 1, "nug"), "LEAD": ("#4a4474", 2, "cube"),
        "MAGNESIUM": ("#f3a6bd", 1, "vein"), "NICKEL": ("#c8c06a", 0, "cube"), "SILVER": ("#c9dcff", 2, "gem"), "TIN": ("#8fd0c4", 1, "cube"), "ZINC": ("#6d9ec4", 2, "vein")}


def draw() -> dict[str, str]:
    out = {**mvn(), **misc()}
    for k, (f, tint) in PLANTS.items():
        out[k + "_FERTILIZER"], out[k + "_ORGANIC_FOOD"] = sack(f(), tint), can(f(), tint)
    out.update({"ATMOSPHERIC_GAS_" + k: canister(*v) for k, v in GASES.items()})
    out.update({k + "_ORE_CHUNK": ore(*v) for k, v in ORES.items()})
    return out
