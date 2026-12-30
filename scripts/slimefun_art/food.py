import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); import slimefun_vector as V
"""Original vector icons for the Gastronomicon foods: vessels + toppings + a dish table coloured by the real recipes."""
import re
from math import cos, sin, pi

P, R, C, HL, G, OUT = V.P, V.R, V.C, V.HL, V.G, V.OUT
THEME = V.T("#e0ad3a", "#fff3b0", "#8f6a1c", "#ffcf3a")


# ---------------------------------------------------------------- paint: gradients are derived from the fill name
def K(c): return f"url(#k{c[1:]})"      # diagonal gloss
def Y(c): return f"url(#v{c[1:]})"      # top to bottom
def X(c): return f"url(#h{c[1:]})"      # cylinder
def B(c): return f"url(#b{c[1:]})"      # ball


def _grad(kind, h):
    c, i = "#" + h, kind + h
    if kind == "h":
        return V.lg(i, [(0, V.dk(c, .3)), (.3, V.lt(c, .4)), (.6, c), (1, V.dk(c, .4))], 0, 0, 1, 0)
    if kind in "kv":
        return V.lg(i, [(0, V.lt(c, .4)), (.5, c), (1, V.dk(c, .32))], 0, 0, int(kind == "k"), 1)
    stops = ([(0, V.lt(c, .55), 1), (.5, c, 1), (1, V.dk(c, .38), 1)] if kind == "b" else [(0, V.lt(c, .4), .95), (.5, c, .5), (1, c, 0)])
    s = "".join(f'<stop offset="{o}" stop-color="{k}" stop-opacity="{a}"/>' for o, k, a in stops)
    return f'<radialGradient id="{i}" {"cx=%s cy=%s r=%s" % (chr(34) + ".35" + chr(34), chr(34) + ".3" + chr(34), chr(34) + ".8" + chr(34)) if kind == "b" else ""}>{s}</radialGradient>'


def finish(body, perfect):
    if perfect:  # shrink a little so the star does not cover the dish
        body = G(body, "translate(7 6) scale(.95)")
        body += halo(20, 20, 20, "#ffcf3a") + P("M20 3 Q22.5 17.5 37 20 Q22.5 22.5 20 37 Q17.5 22.5 3 20 Q17.5 17.5 20 3 Z", "url(#g)", 2.5) + '<circle cx="18" cy="18" r="2.5" fill="#fff"/>'
    used = sorted(set(re.findall(r"url\(#([kvhbo])([0-9a-f]{6})\)", body)))
    return V.doc("<defs>" + "".join(_grad(*u) for u in used) + "</defs>" + body, THEME)


# ---------------------------------------------------------------- primitives
def E(x, y, rx, ry, f, sw=3, r=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}"' + (f' stroke="{OUT}" stroke-width="{sw}"' if sw else "") + (f' transform="rotate({r} {x} {y})"' if r else "") + "/>"


def L(d, c, w, o=2):
    """Outlined tube: noodles, sticks, straws."""
    return HL(d, 1, w + 2 * o, OUT) + HL(d, 1, w, c)


def shine(x, y, rx, ry, r=0, o=.5): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" opacity="{o}" transform="rotate({r} {x} {y})"/>'
def halo(x, y, r, c): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#o{c[1:]})"/>'
def at(b, x, y, s=1, r=0): return G(b, f"translate({x} {y}) rotate({r}) scale({s})")
def dots(pts, c, r=2.5, sw=0): return "".join(E(x, y, r, r, c, sw) for x, y in pts)


# ---------------------------------------------------------------- toppings, centred on 0,0 and about 24 wide
def chunk(c): return P("M-12 -4 L-3 -11 L10 -8 L13 4 L3 11 L-10 8 Z", K(c), 2.5) + HL("M-8 -4 L-2 -8 L7 -6", .55, 2.5)
def cube(c): return P("M0 -12 L12 -6 V6 L0 12 L-12 6 V-6 Z", V.dk(c, .18), 2.5) + P("M0 -12 L12 -6 L0 0 L-12 -6 Z", V.lt(c, .35), 1.5) + P("M-12 -6 L0 0 V12 L-12 6 Z", c, 1.5)
def balls(c, r=5.5): return "".join(C(x, y, r, B(c), 2) for x, y in ((-6, -3), (6, -4), (0, 6)))
def floret(c, stem): return P("M-4 0 H4 L6 13 H-6 Z", stem, 2.5) + "".join(C(x, y, 7, B(c), 2.5) for x, y in ((-8, -1), (8, -1), (0, -7))) + E(0, 0, 8, 4, c, 0)
def grains(c): return "".join(E(x, y, 5.5, 3.4, K(c), 1.8, r) for x, y, r in ((-8, -5, 25), (5, -7, -30), (-4, 4, -15), (9, 3, 40), (1, 11, 5)))
def citrus(c): return C(0, 0, 13, c, 2.5) + C(0, 0, 9.5, V.lt(c, .75), 0) + "".join(at(f'<path d="M0 -1.5 L3.4 -8 Q0 -10 -3.4 -8 Z" fill="{c}"/>', 0, 0, 1, k * 60) for k in range(6))
def fruit(c, leaf=True): return C(0, 1, 12, B(c), 2.5) + (P("M0 -9 C2 -18 12 -18 14 -15 C11 -8 5 -7 0 -9 Z", "#4ade80", 2) if leaf else "") + shine(-4, -3, 3, 4, 30)
def leaf(c): return P("M-12 9 C-13 -7 0 -13 13 -11 C13 4 4 13 -12 9 Z", K(c), 2.5) + HL("M-10 8 L7 -6", .7, 2, V.dk(c, .45))
def berry(c): return "".join(C(x, y, 4.6, B(c), 1.6) for x, y in ((-7, -5), (0, -7), (7, -5), (-4, 1), (4, 1), (0, 7))) + P("M0 -8 L-8 -13 L0 -11 L7 -14 Z", "#4ade80", 1.6)


def shrimp(c="#ff8a65"):
    return P("M8 6 L17 2 L16 9 L19 14 L9 13 Z", "#e5484d", 2) + L("M7 9 C-6 13 -13 2 -8 -5 C-4 -11 5 -11 9 -6", c, 9, 2.2) + HL("M-12 -1 L-5 1 M-7 -9 L-3 -3 M-6 11 L-3 5 M3 -12 L2 -6", .75, 1.8, "#fff")


def cherries(c): return HL("M-6 4 C-5 -6 0 -12 7 -14 M8 5 C9 -4 8 -10 7 -14", 1, 2.5, "#3f7d2a") + C(-7, 6, 7.5, B(c), 2.5) + C(8, 8, 7.5, B(c), 2.5) + shine(-9, 4, 2, 2) + shine(6, 6, 2, 2)
def wedge(c, rind): return at(P("M-16 -8 Q0 1 16 -8 C17 17 -17 17 -16 -8 Z", rind, 2.5) + P("M-13 -5 Q0 2 13 -5 C12 11 -12 11 -13 -5 Z", K(c), 1) + dots([(-6, 0), (0, 2), (6, 0)], "#fff3c4", 1.5), 0, 0, 1, -28)
def mushroom(c="#d9b38c"): return P("M-13 1 C-13 -14 13 -14 13 1 C13 5 5 4 5 4 V10 Q0 13 -5 10 V4 C-5 4 -13 5 -13 1 Z", K(c), 2.5) + HL("M-7 -1 Q0 -7 7 -1", .6, 2, "#7a5230")


BIT = {
    "carrot": C(0, 0, 11, K("#f58a1f"), 2.5) + C(0, 0, 5, "#ffb765", 0) + shine(-4, -5, 3, 2, -30),
    "peas": balls("#5cc42e"), "corn": balls("#ffd23a"), "lentils": grains("#c9702a"), "barley": grains("#e9cf94"), "quinoa": balls("#f3e3b5", 3.6), "beans": grains("#c2451e"),
    "beef": chunk("#8a4a2b"), "chicken": chunk("#f0c98a"), "ham": chunk("#f58a94"), "potato": cube("#f2d16b"), "tofu": cube("#fbf6e6"), "feta": cube("#ffffff"), "crouton": cube("#d9953f"), "dough": chunk("#e6bf85"),
    "salmon": chunk("#ff8256") + HL("M-8 1 L9 -3 M-6 6 L9 2", .8, 2, "#ffd3bd"), "drumstick": L("M3 4 L12 13", "#f8eed8", 4.5) + C(14, 11, 3, "#f8eed8", 1.8) + C(11, 15, 3, "#f8eed8", 1.8) + P("M6 7 C-2 13 -15 5 -14 -5 C-13 -15 2 -16 8 -7 C11 -2 10 4 6 7 Z", K("#d58a3a"), 2.5) + shine(-6, -6, 3, 4, 40),
    "fish": P("M-15 0 C-8 -11 5 -10 9 -2 L16 -8 V9 L9 3 C4 11 -8 11 -15 0 Z", K("#5f8fc4"), 2.5) + P("M-12 3 C-6 9 2 8 6 3 Z", "#e6eef6", 0) + C(-8, -2, 1.8, OUT, 0),
    "tuna": chunk("#e9b7a0"),
    "broccoli": floret("#2fa33a", "#a7d977"), "cauliflower": floret("#fbf3dc", "#a7d977"), "mushroom": mushroom(), "shrimp": shrimp(),
    "onion": "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#d9f99d" stroke="{OUT}" stroke-width="5"/><circle cx="{x}" cy="{y}" r="4.5" fill="none" stroke="#3fae3a" stroke-width="2.6"/>' for x, y in ((-6, -2), (6, 3))),
    "celery": L("M-9 5 C-6 -8 6 -8 9 5", "#b5e07a", 6), "basil": leaf("#33a844"), "tea": leaf("#6b9c2f"), "mint": leaf("#4fe3a4"),
    "clam": P("M0 12 L-14 -2 C-12 -14 12 -14 14 -2 Z", K("#e8d3bd"), 2.5) + HL("M0 10 L-8 -7 M0 10 V-10 M0 10 L8 -7", .7, 2, "#8a6248"),
    "crab": P("M-4 12 C-16 6 -14 -12 -2 -13 L1 -4 L6 -12 C16 -6 13 8 4 12 Z", K("#f04a2e"), 2.5) + dots([(-6, 0), (4, 4)], "#ffb09a", 2),
    "enoki": "".join(L(f"M{x} 12 L{x * 1.3:.1f} -5", "#f7ecd2", 2.5, 1.6) + C(round(x * 1.3, 1), -8, 4.2, B("#fff6dd"), 1.8) for x in (-9, 0, 9)),
    "egg": E(0, 0, 12, 10, "#fffdf5", 2.5) + C(0, 0, 5.5, B("#ffb01f"), 0), "asparagus": L("M-13 11 L5 -7", "#7cc144", 6) + P("M2 -9 C4 -16 12 -17 14 -14 C16 -9 12 -4 6 -3 Z", "#4c9a35", 2.2) + HL("M-6 1 L-2 4 M1 -5 L4 -2", .8, 2, "#2f6b24"),
    "bokchoy": P("M-5 2 C-18 -3 -14 -17 0 -14 C14 -17 18 -3 5 2 Z", K("#37a33f"), 2.5) + P("M-6 -1 Q0 -9 6 -1 L7 11 Q0 15 -7 11 Z", K("#f1fbe2"), 2.2),
    "nori": P("M-9 -13 L9 -10 L7 12 L-10 10 Z", K("#1f4a33"), 2.5) + HL("M-5 -8 V6 M2 -7 V7", .3, 1.5),
    "fin": P("M-15 14 C-15 -4 -6 -18 13 -26 C7 -13 9 0 15 14 Z", K("#3fa79a"), 2.5) + HL("M-8 12 C-7 0 -2 -10 5 -17 M1 12 C1 4 3 -4 6 -9", .7, 2.5, "#f28c4a"),
    "tomato": C(0, 0, 12, K("#ef3b2d"), 2.5) + "".join(E(x, y, 3.2, 4, "#ff9a70", 0) for x, y in ((-5, -4), (5, -4), (0, 6))), "cucumber": C(0, 0, 11.5, "#2f9440", 2.5) + C(0, 0, 8, "#d5f3ae", 0) + dots([(-3, -3), (3, -3), (0, 4)], "#86bf5b", 1.5),
    "bacon": P("M-14 -5 Q-7 -11 0 -5 T14 -5 V5 Q7 11 0 5 T-14 5 Z", "#c0392b", 2.5) + HL("M-12 0 Q-6 -5 0 0 T12 0", 1, 3.5, "#ffd2b8"),
    "olive": C(0, 0, 7, B("#4a3560"), 2.5) + C(0, 0, 2.5, OUT, 0), "redonion": HL("M-11 6 A11 11 0 0 1 11 6", 1, 7, OUT) + HL("M-11 6 A11 11 0 0 1 11 6", 1, 3.5, "#c86bd0"),
    "fiddle": L("M11 13 C14 -4 6 -13 -3 -11 C-12 -9 -11 4 -3 4 C3 4 3 -4 -2 -3", "#6fbf3a", 4.5, 2), "butter": P("M-12 -2 L-2 -8 L12 -3 V4 L2 10 L-12 4 Z", K("#ffe15a"), 2.5) + HL("M-9 -1 L2 3 L10 -2", .7, 2),
    "turnip": P("M0 14 C-4 9 -13 7 -13 -2 C-13 -13 13 -13 13 -2 C13 7 4 9 0 14 Z", "#fdf3f8", 2.5) + P("M-13 -2 C-13 -13 13 -13 13 -2 Q0 4 -13 -2 Z", "#b04fc0", 0) + P("M0 -9 L-7 -18 L0 -14 L7 -18 Z", "#4ade80", 2),
    "cilantro": floret("#37a33f", "#6fbf3a"), "roe": balls("#ff7a1f", 6), "sprout": C(0, 0, 9, B("#6dbb3a"), 2.5) + HL("M0 8 C-7 2 -5 -5 0 -8 C5 -5 7 2 0 8", .7, 1.8, "#2f6b24"),
    # fruits and sweets
    "apple": fruit("#e5342b"), "peach": fruit("#ffa268") + HL("M1 -8 C6 -2 5 6 2 12", .7, 2, "#d65a3a"), "lychee": fruit("#f2607a"), "cantaloupe": wedge("#ff9440", "#d9c98a"), "honeydew": wedge("#d3f59a", "#5fae3c"),
    "blueberry": "".join(C(x, y, 7.5, B("#3f5fd6"), 2.2) + E(x, y - 2, 2.6, 2, "#1c2a70", 0) for x, y in ((-7, 3), (7, 4), (0, -7))), "cherry": cherries("#d81e3a"), "cranberry": cherries("#a80f2c") + P("M7 -14 C-2 -20 -10 -16 -11 -12 C-4 -8 2 -10 7 -14 Z", "#4ade80", 2), "cowberry": "".join(C(x, y, 6.5, B("#ff3d3d"), 2) for x, y in ((-8, 4), (7, 6), (0, -4))) + P("M0 -9 C-6 -18 6 -19 12 -15 C10 -9 5 -7 0 -9 Z", "#1f8a3c", 2),
    "raspberry": berry("#e83272"), "strawberry": P("M0 14 C-10 8 -14 -1 -11 -7 C-7 -12 7 -12 11 -7 C14 -1 10 8 0 14 Z", K("#f0283c"), 2.5) + P("M0 -7 L-9 -12 L-2 -12 L0 -17 L3 -12 L10 -12 Z", "#4ade80", 1.8) + dots([(-5, -2), (4, -2), (0, 4), (-3, 8), (6, 3)], "#ffe28a", 1.4),
    "orange": citrus("#ff931f"), "lemon": citrus("#ffdc2e"), "banana": P("M-13 -9 C-9 5 2 9 13 4 L14 8 C4 18 -14 14 -17 -7 Z", K("#ffdb3b"), 2.5),
    "pineapple": P("M0 -8 L-9 -18 L-3 -15 L0 -22 L3 -15 L9 -18 Z", "#38b24a", 2) + E(0, 3, 10, 12, K("#ffc02e"), 2.5) + HL("M-8 -2 L4 13 M-3 -7 L9 6 M8 -2 L-4 13 M3 -7 L-9 6", .7, 1.6, "#a8660f"),
    "coconut": C(0, 0, 13, "#7a4a26", 2.5) + C(0, 0, 9.5, "#fffdf6", 0) + E(1, 2, 6, 5, "#dcebf0", 0), "chorus": P("M-4 -12 L5 -13 L12 -5 L11 6 L3 13 L-8 10 L-13 1 L-11 -8 Z", K("#a86cc0"), 2.5) + dots([(-5, -4), (4, -6), (5, 4), (-4, 5)], "#f0d6ff", 2.2),
    "choc": P("M-11 -9 L9 -13 L13 7 L-7 12 Z", K("#6b3a1e"), 2.5) + HL("M-1 -11 L3 10 M-9 1 L11 -3", .8, 2, "#2e160a"), "caramel": cube("#e08a24"), "vanilla": "".join(at(E(0, -8, 4.5, 7, "#fff8d6", 2), 0, 0, 1, k * 72) for k in range(5)) + C(0, 0, 4, "#ffc42e", 1.5),
    "peanut": P("M-11 9 C-17 2 -9 -3 -4 -4 C-2 -13 10 -16 13 -8 C15 0 7 2 4 4 C3 11 -5 15 -11 9 Z", K("#d9a257"), 2.5) + HL("M-9 5 L-3 1 M2 -4 L8 -9", .7, 2, "#8a5a22"), "redbean": grains("#8e1f2b"),
    "raisin": E(0, 0, 7, 5.5, K("#4b2447"), 2, 20), "cocoa": E(0, 0, 6, 5, K("#3b1d10"), 2), "cran": C(0, 0, 6.5, B("#d3173b"), 2), "shred": L("M-7 4 L7 -4", "#ff8f1f", 4, 1.8),
}
SLOTS = {1: [(64, 45, 1.7)], 2: [(43, 48, 1.4), (84, 50, 1.4)], 3: [(64, 40, 1.25), (38, 51, 1.25), (89, 52, 1.25)], 4: [(50, 40, 1.15), (83, 42, 1.15), (34, 54, 1.15), (72, 58, 1.15)], 5: [(44, 40, 1.05), (76, 38, 1.05), (29, 54, 1.05), (60, 58, 1.05), (93, 53, 1.05)]}


def scatter(names, dx=0, dy=0, k=1):
    names = names.split()
    return "".join(at(BIT[n], x + dx, y + dy, round(s * k, 2), (i * 47) % 40 - 20 if n not in ("fin", "crab", "enoki", "turnip", "mushroom") else 0) for i, (n, (x, y, s)) in enumerate(zip(names, SLOTS[len(names)])))


# ---------------------------------------------------------------- vessels
def bowl(c, broth, tops="", band=None, under="", over=""):
    b = P("M44 104 H84 L88 114 H40 Z", K(V.dk(c, .2))) + P("M9 52 C11 88 34 108 64 108 C94 108 117 88 119 52 Z", K(c))
    if band: b += f'<path d="M14 71 C36 86 92 86 114 71 L110 81 C90 95 38 95 18 81 Z" fill="{band}"/>'
    b += E(64, 52, 55, 21, V.lt(c, .3)) + E(64, 53, 47, 16, broth, 2) + HL("M24 55 Q34 66 58 67", .45, 2.5) + under + (scatter(tops) if tops else "") + over
    return b + HL("M20 76 C26 90 36 98 46 101", .5, 3)


def bread_bowl(broth, tops):
    b = P("M8 56 C4 92 30 112 64 112 C98 112 124 92 120 56 Z", K("#c9812f")) + HL("M28 88 L38 78 M52 98 L60 86 M78 98 L84 86 M100 86 L104 76", .8, 4, "#f3cd8a")
    return b + E(64, 54, 56, 23, "#f0c37a") + E(64, 54, 45, 16, broth, 2) + scatter(tops)


def pot(c, broth, tops, lidded=False):
    b = L("M14 68 C3 67 3 83 16 84 M114 68 C125 67 125 83 112 84", c, 5) + P("M10 54 V86 C10 104 28 112 64 112 C100 112 118 104 118 86 V54 Z", X(c))
    return b + E(64, 54, 54, 20, V.lt(c, .25)) + E(64, 55, 46, 15, broth, 2) + scatter(tops) + HL("M22 78 V92", .5, 4)


def chopsticks(): return L("M80 44 L108 8", "#c4793a", 4) + L("M90 47 L118 17", "#c4793a", 4)
def spoon(c="#c98f52"): return L("M88 46 L114 14", c, 6) + E(84, 50, 11, 7, K(c), 2.5, -45)
def noodles(c, dy=0): return at(L("M22 54 C28 38 44 38 50 52 M34 60 C40 40 62 38 68 56 M56 62 C60 42 82 40 88 54 M76 58 C82 42 98 42 104 52", c, 5, 2.2), 0, dy)
def plate(c="#eef2f7", y=90): return E(64, y + 4, 58, 21, V.dk(c, .35)) + E(64, y, 58, 21, K(c)) + E(64, y, 42, 13, V.dk(c, .1), 0) + HL(f"M14 {y - 2} Q24 {y - 14} 50 {y - 17}", .9, 2.5)
def udon(c, tops): return bowl(c, "#7a3e17", tops, "#f3d9a4", noodles("#fbefcf"), chopsticks())
def porridge(c, body, top, sp): return bowl(c, body, "", None, P("M20 53 C30 34 50 42 64 36 C82 32 100 40 108 53 C98 66 30 66 20 53 Z", K(body), 2), spoon(sp) + top)


# ---------------------------------------------------------------- dishes
def pasta(c, tops, glowing=None):
    b = plate() + (halo(64, 66, 64, glowing) if glowing else "") + P("M16 88 C12 58 34 34 64 32 C96 34 116 58 112 88 C94 104 34 104 16 88 Z", K(V.dk(c, .4)))
    b += L("M24 86 C22 60 44 50 54 74 M36 94 C40 66 74 62 80 92 M64 84 C70 58 98 58 104 84 M28 62 C40 42 58 46 64 62 M58 48 C74 36 92 46 98 62 M44 82 C56 70 70 74 92 94", c, 5.5, 2)
    return b + "".join(at(BIT[n], x, y, k, a) for n, (x, y, k, a) in zip(tops.split(), ((46, 38, 1.05, -10), (68, 28, 1.05, 0), (86, 42, 1.05, 10))))


def ravioli(sauce, top):
    def one(x, y, r): return at(P("M-20 -17 L-13 -20 L-6 -17 L0 -20 L6 -17 L13 -20 L20 -17 L18 -9 L20 0 L18 9 L20 17 L13 20 L6 17 L0 20 L-6 17 L-13 20 L-20 17 L-18 9 L-20 0 L-18 -9 Z", K("#f6d98f"), 2.5) + E(0, 0, 11, 10, B("#fbe9b4"), 0) + HL("M-7 -7 Q0 -13 8 -8", .7, 2.5), x, y, 1, r)
    return plate() + P("M18 86 C22 66 48 74 62 66 C86 62 110 70 110 88 C94 104 34 104 18 86 Z", K(sauce), 2.5) + one(42, 62, -12) + one(86, 60, 14) + one(64, 82, 3) + top


def dumplings(c, extra="", seared=True, dish=None):
    def one(x, y, s=1): return at(P("M-27 12 C-28 -10 -12 -20 0 -20 C12 -20 28 -10 27 12 Q0 20 -27 12 Z", K(c), 3) + (f'<path d="M-24 11 Q0 18 24 11 L23 5 Q0 11 -23 5 Z" fill="#b0672a" opacity=".8"/>' if seared else "") + HL("M-19 -6 L-13 1 M-9 -13 L-6 -5 M3 -15 L2 -7 M14 -11 L10 -4", .75, 2.5, V.dk(c, .4)), x, y, s)
    return plate() + one(40, 60) + one(88, 58) + one(64, 82, 1.1) + (E(104, 88, 17, 10, "#f7f7fb", 2.5) + E(104, 87, 12, 6, dish, 1.5) if dish else "") + extra


def steamer():
    b = R(10, 62, 108, 44, X("#d6a45c"), 8) + HL("M12 77 H116 M12 92 H116", .8, 2.5, "#7a4d1f") + E(64, 62, 54, 20, "#c18a42") + E(64, 62, 46, 15, "#f4e2b8", 2)
    one = P("M-19 11 C-22 -3 -8 -8 0 -17 C8 -8 22 -3 19 11 Q0 19 -19 11 Z", K("#ffe9e2"), 2.8) + E(0, 5, 10, 7, "#ff9d86", 0) + HL("M0 -13 L-8 -1 M0 -13 L8 -1 M0 -13 V-2", .7, 2, "#c98a78")
    return b + at(one, 38, 56, 1.05) + at(one, 90, 56, 1.05) + at(one, 64, 64, 1.15) + at(BIT["onion"], 64, 36, .9)


def bun(fill):
    top = P("M14 96 C8 60 36 34 64 34 C92 34 120 60 114 96 C108 108 20 108 14 96 Z", K("#fbf1de")) + HL("M64 36 L58 56 M64 36 L72 56 M64 36 L44 48 M64 36 L88 48", .7, 3, "#c9ab82")
    cut = P("M44 108 C40 82 56 66 78 68 C104 70 118 86 116 106 C100 114 60 114 44 108 Z", "#fff8ea") + P("M56 102 C54 86 66 78 80 80 C96 81 106 90 104 102 C92 108 68 108 56 102 Z", K(fill), 2)
    return top + cut + HL("M66 88 Q78 82 90 88", .6, 3) + HL("M24 80 C28 62 38 52 50 47", .9, 4)


def donut(base, ice, extra=""):
    b = E(64, 72, 54, 42, K(base)) + P("M12 66 C10 38 38 24 64 24 C92 24 118 40 116 66 C112 82 102 74 96 84 C90 94 80 84 70 90 C60 98 52 86 42 88 C30 90 26 76 20 78 C14 78 12 72 12 66 Z", K(ice), 2.5)
    return b + E(64, 60, 17, 11, V.dk(base, .45)) + f'<path d="M49 64 Q64 76 79 64 Q64 70 49 64 Z" fill="{V.lt(base, .3)}"/>' + HL("M24 58 C28 44 42 34 58 32", .75, 4.5) + extra


def sprinkles(cs): return "".join(at(HL("M-4 0 H4", 1, 4.5, cs[i % len(cs)]), x, y, 1, i * 53) for i, (x, y) in enumerate(((34, 66), (46, 46), (70, 40), (92, 50), (102, 66), (86, 72), (62, 80), (42, 76))))


def muffin(c, wrap, bit, frosting=None):
    b = P("M26 66 H102 L90 114 H38 Z", X(wrap)) + HL("M42 72 L48 110 M56 72 L59 110 M72 72 L69 110 M86 72 L80 110", .55, 3, V.dk(wrap, .5))
    if frosting:
        b += P("M18 70 C12 54 30 50 32 46 C28 34 44 34 48 28 C52 16 64 12 68 10 C72 18 82 22 82 30 C94 32 98 40 96 48 C110 50 116 62 110 70 C96 80 32 80 18 70 Z", K(frosting)) + HL("M32 50 C50 60 80 58 94 48 M46 32 C56 40 72 38 82 30", .6, 3, V.dk(frosting, .3)) + HL("M26 60 Q30 54 38 56", .9, 4)
        return b + at(BIT[bit], 68, 24, 1.15)
    b += P("M16 66 C8 40 36 16 64 16 C92 16 120 40 112 66 C108 78 98 70 90 76 C82 82 74 72 64 76 C54 82 46 72 38 76 C30 78 20 76 16 66 Z", K(c)) + HL("M28 46 C34 34 46 27 58 25", .55, 4.5)
    return b + "".join(at(BIT[bit], x, y, 1.25, r) for x, y, r in ((46, 44, 10), (72, 34, 70), (94, 52, 30), (66, 58, -20), (32, 62, 50)))


def cone(c, bit, chips=None, drizzle=None):
    b = P("M36 66 H92 L64 122 Z", K("#dd9a45")) + HL("M46 70 L74 102 M62 70 L82 90 M82 70 L54 102 M66 70 L46 90", .75, 2.5, "#8a5320")
    b += P("M26 62 C18 28 42 12 64 12 C86 12 110 28 102 62 C106 74 94 76 88 70 C82 80 72 78 68 72 C62 82 50 80 46 71 C38 78 24 74 26 62 Z", K(c))
    if chips: b += "".join(at(P("M-4 3 L0 -5 L5 3 Z", chips, 1.2), x, y, 1.1, i * 60) for i, (x, y) in enumerate(((42, 40), (60, 52), (44, 60), (80, 58), (62, 30), (92, 64))))
    if drizzle: b += HL("M34 36 C36 58 46 58 48 40 C50 62 62 66 64 42 C68 60 78 62 80 40 C84 54 92 54 95 38 C84 10 44 10 34 36 Z", 1, 3, OUT) + f'<path d="M34 36 C36 58 46 58 48 40 C50 62 62 66 64 42 C68 60 78 62 80 40 C84 54 92 54 95 38 C84 10 44 10 34 36 Z" fill="{drizzle}"/>'
    return b + shine(42, 36, 5, 10, 32, .65) + at(BIT[bit], 91, 34, 1.4)


def shaved(syrup, bit=None):
    d = "M22 66 C18 52 34 50 36 40 C38 28 52 28 56 16 C62 8 72 14 76 24 C90 26 92 38 96 44 C108 48 110 60 106 66 Z"
    b = P("M28 66 H100 L88 108 H40 Z", K("#5aa9ea")) + f'<path d="M31 76 H97 L94 86 H34 Z" fill="#fff" opacity=".85"/>' + P(d, K("#e6f6ff"))
    if syrup: b += P("M36 42 C40 28 52 28 56 16 C62 8 72 14 76 24 C90 26 92 38 96 44 C92 58 86 46 80 50 C76 64 68 54 62 52 C56 66 48 54 44 54 C40 56 36 50 36 42 Z", syrup, 2)
    b += dots([(34, 58), (54, 62), (76, 60), (96, 58), (64, 36), (52, 42), (82, 38)], "#fff", 3) + L("M22 64 H106", "#cfeaff", 4)
    return b + (at(BIT[bit], 94, 30, 1.45) if bit else P("M88 14 L100 20 V33 L88 39 L76 33 V20 Z", K("#a9e2ff"), 2.5) + HL("M76 20 L88 26 L100 20 M88 26 V38", .8, 2))


def tea(c, bit=None):
    b = L("M70 40 L82 4", "#f0567a", 8) + P("M30 36 H98 L88 114 H40 Z", "#dff3fb") + f'<path d="M33 48 H95 L87 112 H41 Z" fill="{Y(c)}"/>' + "".join(C(x, y, 6, B("#3a2018"), 1.5) for x, y in ((48, 104), (61, 105), (74, 104), (54, 93), (67, 94), (80, 93), (48, 82), (74, 82)))
    b += P("M28 38 C32 16 96 16 100 38 Z", "#eefaff", 3, 'fill-opacity=".6"') + R(24, 34, 80, 8, "#ffffff", 4, 2.5) + HL("M42 52 L47 92", .75, 5)
    return b + (at(BIT[bit], 100, 60, 1.7) if bit else "")


def beer():
    b = L("M88 48 H104 Q114 48 114 60 V82 Q114 94 104 94 H88", "#dff3fb", 8, 2.5) + R(22, 34, 68, 80, "#e8f7fb", 8) + R(29, 44, 54, 62, X("#f5a81c"), 5, 1.5) + dots([(42, 90), (56, 78), (70, 94), (62, 62), (44, 68)], "#fff0b8", 3)
    return b + P("M18 42 C10 28 24 18 34 22 C38 8 58 8 62 18 C74 10 88 16 86 26 C100 28 100 44 90 46 C84 54 76 46 72 52 C66 64 56 58 54 50 C44 54 26 54 18 42 Z", K("#fffaf0")) + HL("M38 56 V98", .6, 5)


def wine():
    b = P("M76 30 H92 V48 C106 54 108 62 108 70 V110 Q92 116 72 110 V60 Z", X("#24523a")) + R(74, 14, 20, 20, X("#a01f3a"), 3) + R(80, 70, 29, 26, "#f6e9cc", 1, 2) + C(95, 83, 7, B("#8c1c3c"), 1.5)
    b += L("M42 78 V108", "#e6f4fa", 5) + E(42, 111, 23, 5.5, "#e6f4fa", 2.5) + P("M16 32 H68 C72 62 62 82 42 82 C22 82 12 62 16 32 Z", "#e6f4fa") + f'<path d="M18 48 H66 C67 64 58 78 42 78 C26 78 17 64 18 48 Z" fill="{K("#a3163c")}"/>' + E(42, 48, 24, 4, "#d6446a", 0)
    return b + HL("M23 40 C22 56 26 66 32 71", .8, 3.5)


def sake():
    b = P("M44 18 H72 C70 34 66 38 74 48 C92 58 94 72 92 84 C92 106 86 112 58 112 C30 112 24 106 24 84 C22 72 26 58 42 48 C50 38 46 34 44 18 Z", K("#eef4fb")) + E(58, 18, 15, 5, "#c7d6ea") + HL("M25 80 Q58 92 91 80 M27 90 Q58 102 90 90", 1, 4, "#3a68c8")
    return b + at(BIT["barley"], 58, 64, 1.1) + P("M78 88 H120 C120 104 112 113 99 113 C86 113 78 104 78 88 Z", K("#eef4fb")) + E(99, 88, 21, 6.5, "#fffbe8", 2.5) + HL("M34 78 C32 66 38 58 46 53", .9, 4)


def bottle(kind):
    if kind == "rum":        # squat round jug with a sail-red label
        b = R(54, 8, 20, 16, "url(#wd)", 3) + P("M54 22 H74 V38 C98 44 108 60 108 80 C108 104 96 114 64 114 C32 114 20 104 20 80 C20 60 30 44 54 38 Z", K("#a3501a")) + P("M26 66 H102 V94 H26 Z", "#f4e0b4", 2.5) + P("M44 82 H84 L78 91 H50 Z", "#7a4424", 2) + L("M63 81 V69", "#7a4424", 2, 1) + P("M66 69 L80 79 H66 Z M60 70 V79 H49 Z", "#d8433a", 1.8)
    elif kind == "vodka":    # tall clear bottle, blue label and a potato
        b = R(53, 6, 22, 16, X("#3d6fe0"), 3) + P("M54 20 H74 V38 C88 42 92 48 92 58 V110 Q64 118 36 110 V58 C36 48 40 42 54 38 Z", X("#d3ecfa")) + R(38, 60, 52, 36, X("#3d6fe0"), 2, 2.5) + E(64, 78, 15, 11, K("#e0b765"), 2.5, -18) + dots([(58, 76), (68, 80), (66, 73)], "#8a6426", 1.7)
    else:                    # square whiskey decanter with a tumbler
        b = P("M32 12 L44 6 L56 12 L52 26 H36 Z", K("#e8f6fb")) + R(35, 24, 18, 14, "#dff1f7", 2) + R(10, 36, 68, 76, "#e2f3f8", 8) + R(16, 54, 56, 52, X("#c96a14"), 4, 1.5) + R(26, 66, 36, 26, "#1f1a2b", 2, 2) + at(BIT["barley"], 44, 78, 1)
        b += P("M76 70 H122 L117 114 H81 Z", "#e6f5fa") + f'<path d="M79 90 H119 L116 111 H82 Z" fill="{K("#e0831c")}"/>' + at(cube("#dff4ff"), 98, 88, 1.05)
        return b + HL("M20 48 V98 M84 78 L87 104", .7, 4)
    return b + HL("M45 52 Q38 58 " + ("30 62" if kind == "rum" else "42 104"), .75, 4)


def meat(kind):
    g = "#9c3a16"
    b = plate()
    if kind == "steak":
        b += P("M16 72 C12 44 44 34 70 40 C102 36 118 56 108 78 C98 98 72 88 54 94 C34 98 18 90 16 72 Z", K("#7a3218")) + L("M62 44 V62 L44 78 M62 62 L82 58", "#f6ead2", 5) + HL("M28 58 L40 80 M80 72 L88 86 M94 52 L102 74 M44 48 L50 58", .9, 4.5, "#34140a")
    elif kind == "mutton":
        for x in (30, 58, 86): b += L(f"M{x + 6} 56 L{x + 14} 20", "#f8eed8", 7) + P(f"M{x - 16} 76 C{x - 18} 52 {x + 8} 44 {x + 18} 56 C{x + 28} 74 {x + 14} 94 {x} 94 C{x - 12} 94 {x - 16} 88 {x - 16} 76 Z", K(g)) + E(x + 1, 74, 9, 11, "#d98262", 0, 15)
    elif kind == "pork":
        b += at("".join(L(f"M{x} -27 V27", "#f8eed8", 8) for x in (-34, -12, 10, 32)) + P("M-46 -14 Q-34 -22 -23 -15 Q-12 -22 -1 -15 Q10 -22 21 -15 Q34 -22 45 -14 V14 Q34 22 21 15 Q10 22 -1 15 Q-12 22 -23 15 Q-34 22 -46 14 Z", K("#b8441c")) + HL("M-23 -12 V12 M-1 -12 V12 M21 -12 V12", .8, 3.5, "#56190a") + HL("M-38 -11 L-30 -13 M-16 -12 L-8 -13 M6 -12 L14 -13", .7, 4), 64, 64, 1.05, -10)
    else:
        b += L("M88 84 L112 56", "#f8eed8", 7) + C(110, 52, 5, "#f8eed8", 2) + C(116, 58, 5, "#f8eed8", 2) + P("M14 78 C10 50 36 32 60 38 C84 40 100 62 96 82 C88 100 24 102 14 78 Z", K("#c0561c")) + P("M56 88 C48 66 66 54 82 62 C94 68 96 84 88 90 C76 98 62 98 56 88 Z", K("#d56a24"), 2.5) + HL("M30 70 Q28 56 42 48", .7, 5) + f'<path d="M40 44 C48 60 58 46 64 58 C70 48 78 52 80 46 C66 34 50 36 40 44 Z" fill="#7a1f0c"/>'
    return b + (HL("M26 66 Q28 54 42 50", .5, 4) if kind == "steak" else "") + at(BIT["basil"], 24, 94, .8)


def turkey():
    b = plate("#d9dee8") + "".join(at(BIT["sprout"], x, y, 1.05) for x, y in ((18, 84), (110, 84), (30, 97), (98, 97))) + P("M20 78 C14 42 42 24 66 26 C94 26 114 48 108 78 C98 98 30 98 20 78 Z", K("#c4712a"))
    for x, s in ((34, 1), (94, -1)): b += G(L("M0 0 L-16 -30", "#f8eed8", 7) + C(-20, -32, 5, "#f8eed8", 2) + C(-13, -36, 5, "#f8eed8", 2) + P("M-12 -18 C2 -26 24 -4 18 16 C10 28 -10 22 -14 6 Z", K("#dd8a36")), f"translate({x} 66) scale({s} 1)")
    return b + HL("M50 40 Q64 32 80 40", .7, 5) + E(64, 92, 17, 8, "#fbeec2", 2.5) + HL("M54 90 Q64 84 74 91", .9, 2.5)


def tempura(core, n, tail=True, gold="#eda93c"):
    out = ""
    for x, r in ((38, -16), (64, 0), (90, 16))[:n] if n == 3 else ((46, -12), (82, 12)):
        out += at((P("M-3 -30 L-15 -46 L-3 -42 L2 -50 L6 -42 L15 -45 L5 -30 Z", K("#ee3f36"), 2.5) if tail else "") + P("M-10 -32 C-16 -26 -10 -20 -15 -12 C-20 -2 -12 4 -17 14 C-18 28 -8 34 0 34 C10 34 18 26 15 14 C11 6 19 0 14 -10 C10 -18 15 -26 9 -32 Z", K(gold)) + dots([(-5, -14), (6, -4), (-7, 8), (4, 18), (0, -24)], V.lt(gold, .6), 3), x, 64, 1, r)
    return out


def fish_chips():
    b = "".join(at(R(-5, -30, 10, 54, X("#ffd24a"), 1, 2.5), x, y, 1, r) for x, y, r in ((60, 44, -8), (76, 38, 4), (92, 40, 14), (106, 50, 24), (70, 54, -4), (88, 54, 8)))
    b += P("M10 50 C8 32 34 18 50 26 L66 18 L64 34 C70 50 62 76 40 80 C20 80 12 66 10 50 Z", K("#dd9130")) + dots([(26, 46), (40, 38), (34, 58), (50, 52)], "#ffd994", 3.5)
    b += P("M10 66 L118 66 L104 112 H24 Z", K("#f4f0e4")) + "".join(P(f"M{x} 67.5 h12 L{64 + (x + 12 - 64) * .8:.0f} 110.5 h-10 Z", "#d8433a", 0) for x in (24, 58, 92)) + P("M10 66 L118 66 L104 112 H24 Z", "none")
    return b + at(BIT["lemon"], 20, 94, 1.1)


def salad(c, green, tops):
    b = "".join(P(f"M{x} 60 C{x - 22} 44 {x - 12} 20 {x + 2} 22 C{x + 18} 16 {x + 26} 40 {x + 12} 60 Z", K(green if i % 2 else V.lt(green, .25)), 2.5) + HL(f"M{x + 3} 56 V34", .55, 2.5) for i, x in enumerate((26, 92, 46, 72)))
    return b + P("M8 58 C10 92 36 112 64 112 C92 112 118 92 120 58 Z", K(c)) + HL("M20 76 C26 92 38 102 50 105", .55, 3.5) + scatter(tops, 0, 2, 1.05) + P("M6 56 Q64 78 122 56 L120 66 Q64 88 8 66 Z", V.lt(c, .3), 2.5)


def sandwich(layers, crust="#c98238", side=None):
    b, y = P("M14 88 H114 V100 Q114 110 104 110 H24 Q14 110 14 100 Z", Y("#f0c98c")) + P("M14 100 V102 Q14 110 24 110 H104 Q114 110 114 102 V100 Z", crust, 0), 90
    for kind, c in layers.items():
        if kind.startswith("wave"): b += P(f"M8 {y - 10} H120 C122 {y + 6} 108 {y + 6} 102 {y - 2} C96 {y + 8} 84 {y + 8} 78 {y - 1} C72 {y + 8} 58 {y + 8} 52 {y - 1} C46 {y + 8} 32 {y + 8} 28 {y - 1} C20 {y + 8} 6 {y + 6} 8 {y - 10} Z", K(c), 2.5)
        elif kind.startswith("lump"): b += P(f"M12 {y} C6 {y - 14} 22 {y - 20} 32 {y - 15} C42 {y - 22} 54 {y - 20} 64 {y - 15} C76 {y - 22} 90 {y - 20} 98 {y - 15} C114 {y - 20} 122 {y - 8} 116 {y} Z", K(c), 2.5) + dots([(28, y - 8), (50, y - 9), (74, y - 7), (98, y - 8)], V.lt(c, .6), 3)
        elif kind == "yolk": b += P(f"M10 {y - 9} H118 V{y} H10 Z", "#fffdf4", 2.5) + P(f"M44 {y - 12} H92 C94 {y + 2} 84 {y} 82 {y + 12} C78 {y + 20} 70 {y + 14} 70 {y + 4} C62 {y + 4} 42 {y + 2} 44 {y - 12} Z", K("#ffb01f"), 2.5)
        else: b += R(9, y - 9, 110, 10, K(c), 5, 2.5) + HL(f"M18 {y - 6} H52", .5, 2)
        y -= 12 if kind.startswith("lump") else 9
    return b + G(P("M12 0 C8 -20 24 -34 64 -34 C104 -34 120 -20 116 0 Q116 4 110 4 H18 Q12 4 12 0 Z", K(crust)) + P("M13 -2 H115 Q116 4 110 4 H18 Q12 4 13 -2 Z", "#f7dcab", 2) + HL("M26 -18 C36 -27 50 -28 62 -28", .6, 4), f"translate(0 {y})") + (at(BIT[side], 98, 95, 1.5) if side else "")


SLICE = "M-34 -10 C-50 -28 -26 -40 0 -40 C26 -40 50 -28 34 -10 V34 Q34 42 26 42 H-26 Q-34 42 -34 34 Z"


def slice_(x, y, spread, r=0, s=1):
    b = P(SLICE, K("#bd7830"), 3.2) + G(P(SLICE, K("#f6d59c"), 0), "scale(.86)")
    return at(b + (P("M-24 -10 C-32 -24 -14 -28 0 -26 C16 -32 32 -22 24 -8 C28 6 22 16 26 26 C16 34 8 26 0 32 C-10 34 -20 34 -24 26 C-20 14 -28 4 -24 -10 Z", K(spread), 2.2) + HL("M-15 -14 Q-6 -20 4 -18", .75, 4) if spread else ""), x, y, s, r)


def sushi(pieces):
    """Two cut pieces: (outer, ring, centre bits)."""
    outer, ring, bits, extra = pieces
    def one(x, y): return P(f"M{x - 29} {y} V{y + 28} C{x - 29} {y + 48} {x + 29} {y + 48} {x + 29} {y + 28} V{y} Z", X(outer)) + E(x, y, 29, 21, V.lt(outer, .15)) + E(x, y, 23, 16, ring, 1.5) + at(bits, x, y)
    return one(84, 40) + one(42, 62) + extra


def dango(c, extra):
    return L("M20 116 L106 16", "#d2a05e", 5) + "".join(C(x, y, 21, B(c)) + shine(x - 8, y - 9, 6, 4, -35, .7) + at(extra, x, y) for x, y in ((38, 92), (63, 63), (88, 34)))


def curry(naan):
    b = bowl("#c98a4b", "#f0761e", "chicken tomato chicken chicken", None, HL("M26 54 C34 64 48 66 62 62 M70 44 C84 40 96 46 100 54", 1, 4, "#ffe9c4"), at(BIT["cilantro"], 64, 42, .95))
    return P("M52 62 C44 22 76 2 104 8 C126 16 126 48 112 66 Z", K("#edc27c")) + "".join(E(x, y, 6, 4, "#a8642a", 0, 20) for x, y in ((82, 24), (102, 22), (110, 40))) + b if naan else b


def mash(c, bit, bowlc): return bowl(bowlc, c, "", None, P("M18 54 C18 38 32 40 38 30 C44 18 58 24 66 16 C78 12 86 24 92 30 C102 34 112 42 110 54 C96 68 32 68 18 54 Z", K(c), 2.5) + HL("M34 48 C44 38 58 46 66 34 M72 54 C82 48 92 52 98 44", .7, 3, V.dk(c, .3)), at(BIT[bit], 68, 28, 1.45))


def pastry(kind):
    if kind == "cheesecake":
        b = P("M10 56 L84 30 C104 34 118 46 118 58 V92 L10 100 Z", K("#fff0c4")) + P("M10 90 L118 82 V96 L10 108 Z", K("#b8742f"), 2.5) + P("M10 56 L84 30 C104 34 118 46 118 58 L118 64 C108 74 104 60 94 66 C86 80 78 62 66 68 C58 82 48 64 40 70 C30 78 22 62 10 66 Z", K("#ee3148"), 2.5)
        return b + at(BIT["strawberry"], 82, 32, 1.6) + HL("M24 54 L52 44", .7, 4)
    tart = kind == "tart"
    f, crust = ("#ffdf3d", "#e3a551") if tart else ("#9a5cc2", "#d08f45")
    b = ((P("M8 58 L20 88 Q64 112 108 88 L120 58 Z", X(crust)) + HL("M22 72 L28 88 M42 80 L45 96 M64 82 V99 M86 80 L83 96 M106 72 L100 88", .6, 3.5, V.dk(crust, .45))) if tart else (P("M10 60 L26 104 Q64 116 102 104 L118 60 Z", X("#b9c2d0")) + HL("M24 74 L32 100", .7, 4))) + E(64, 56, 57, 24, K(crust)) + E(64, 55, 47, 17, K(f), 2.5)
    if tart: return b + HL("M22 52 Q34 42 54 40", .8, 3.5) + at(BIT["lemon"], 46, 52, 1.2) + at(BIT["lemon"], 82, 54, 1.2) + P("M52 44 C48 34 58 36 62 26 C70 32 78 36 74 46 C68 52 58 52 52 44 Z", "#fffdf2", 2.5)
    for d in ("M24 46 L82 72", "M44 40 L104 62", "M104 46 L46 72", "M84 40 L24 62"): b += L(d, "#eebd72", 6, 1.8)
    return b + at(BIT["chorus"], 64, 34, 1.35)


def taiyaki():
    b = P("M8 66 C14 38 42 28 66 34 C76 38 84 46 90 54 L118 32 C122 46 116 58 110 66 C118 76 122 90 116 102 L90 82 C78 98 58 104 42 100 C24 96 12 84 8 66 Z", K("#d98b35"))
    b += HL("M38 44 C48 56 48 80 38 92", .85, 3.5, "#8a4a14") + "".join(HL(f"M{x} {y} q9 7 0 15", .8, 3.2, "#8a4a14") for x, y in ((54, 48), (54, 66), (68, 48), (68, 66), (80, 57))) + HL("M98 60 L110 48 M100 68 H110 M98 76 L110 88", .8, 3, "#8a4a14")
    return b + C(25, 60, 5, "#fff3d6", 2) + C(25, 60, 2, OUT, 0) + P("M6 72 C16 70 22 76 20 84 C14 84 8 80 6 72 Z", "#8e1f2b", 2) + HL("M22 46 C32 38 44 36 58 38", .65, 4)


def misc(kind):
    if kind == "candy_apple":
        b = L("M64 44 V11", "#e6c288", 8) + P("M64 38 C36 24 14 44 18 72 C22 98 44 112 64 106 C84 112 106 98 110 72 C114 44 92 24 64 38 Z", B("#e01b2c")) + P("M22 88 C34 82 42 96 54 90 C66 84 76 98 88 90 C96 86 102 88 106 88 C98 110 78 112 64 108 C48 114 28 106 22 88 Z", K("#e8941e"), 2.5)
        return b + shine(40, 58, 9, 16, 25, .7) + HL("M88 46 Q100 56 98 70", .5, 4)
    if kind == "popped":
        pop = lambda x, y, s=1: at("".join(C(a, b, 8, B("#fff6dc"), 2.2) for a, b in ((-7, 0), (7, 0), (0, -8), (0, 5))) + dots([(0, 0)], "#d98a3a", 3), x, y, s)
        b = "".join(pop(x, y) for x, y in ((64, 22), (42, 32), (86, 32), (30, 46), (54, 44), (76, 44), (100, 46))) + P("M18 52 H110 L98 114 H30 Z", "#fdf6ea")
        b += "".join(P(f"M{x} 53.5 H{x + 15} L{64 + (x + 15 - 64) * .76:.0f} 112.5 H{64 + (x - 64) * .76:.0f} Z", "#b4532a", 0) for x in (20, 56, 92)) + P("M18 52 H110 L98 114 H30 Z", "none") + pop(112, 106, .75)
        return b + HL("M40 60 L45 104", .7, 4)
    if kind == "truffle":
        ball = lambda x, y, s: at(C(0, 0, 25, B("#5b2f1a")) + HL("M-16 -10 C-6 0 2 -16 14 -8 M-20 4 C-8 14 4 -2 20 6", 1, 4, "#e9b98a") + shine(-10, -15, 6, 3.5, -30, .7), x, y, s)
        wrap = P("M-30 0 L-22 8 L-15 0 L-8 9 L0 1 L8 9 L15 0 L22 8 L30 0 L21 24 H-21 Z", X("#e0ad3a"))
        return ball(64, 40, 1.05) + ball(36, 76, 1) + at(wrap, 36, 88) + ball(92, 76, 1) + at(wrap, 92, 88)
    if kind == "carrot":
        b = halo(60, 70, 62, "#b04cff") + P("M84 38 C72 24 74 8 84 6 C90 14 92 20 92 30 C96 16 106 8 116 12 C118 24 110 32 100 38 C110 34 120 38 122 46 C114 56 100 54 90 46 Z", K("#4fc65a"))
        b += P("M12 116 C18 82 38 50 64 36 C78 30 98 46 94 62 C82 90 46 110 12 116 Z", K("#ffc928")) + HL("M58 46 L72 58 M44 64 L56 74 M72 76 L82 82 M34 84 L44 92", .85, 4, "#a8690a") + HL("M36 78 C46 60 56 50 66 45", .8, 5)
        return b + sparkles("#e6b8ff", ((22, 60), (106, 82), (60, 110)))
    if kind == "melon":
        b = halo(64, 66, 64, "#b04cff") + P("M8 44 L120 44 C120 86 96 112 64 112 C32 112 8 86 8 44 Z", K("#e8b423")) + P("M16 44 H112 C110 78 92 102 64 102 C36 102 18 78 16 44 Z", "#fff3b0", 1.5) + P("M22 44 H106 C104 74 88 94 64 94 C40 94 24 74 22 44 Z", K("#ff4a4a"), 0) + HL("M9.5 44 H118.5", 1, 3, OUT)
        return b + "".join(E(x, y, 4, 6, "url(#g)", 1.8, r) for x, y, r in ((42, 58, 15), (64, 56, 0), (86, 58, -15), (54, 76, 10), (75, 76, -10))) + HL("M30 52 Q34 70 44 80", .55, 4) + sparkles("#e6b8ff", ((104, 24), (112, 100), (18, 100)))
    if kind == "onigiri":
        return P("M64 14 C76 14 82 24 90 40 L112 82 C120 100 112 110 98 110 H30 C16 110 8 100 16 82 L38 40 C46 24 52 14 64 14 Z", K("#f8f8f4")) + P("M44 72 H84 V110 H44 Z", K("#1f4a33"), 2.5) + HL("M42 44 C50 28 56 22 66 22", .95, 4) + "".join(E(x, y, 4.5, 2.6, "#d9dcd4", 0, r) for x, y, r in ((62, 40, 20), (74, 56, -30), (46, 62, 40), (32, 90, 10), (98, 92, -20), (60, 58, -10), (90, 74, 30)))
    if kind == "omelette":
        return plate() + P("M10 78 C18 44 48 34 70 38 C96 38 112 58 118 78 C104 96 26 98 10 78 Z", K("#ffd036")) + L("M28 76 L42 52 L52 78 L66 50 L76 78 L90 54 L98 74", "#e22a22", 6, 1.6) + HL("M22 66 C30 54 40 48 48 46", .8, 4) + at(BIT["basil"], 104, 92, .85)
    if kind == "curry_rice":
        return plate() + P("M54 88 C50 62 72 54 86 58 C108 60 114 76 112 90 C98 104 66 102 54 88 Z", K("#a35a16")) + P("M14 86 C12 56 32 42 48 46 C66 48 70 72 64 90 C50 100 24 98 14 86 Z", K("#fbfaf2")) + "".join(E(x, y, 4, 2.2, "#cfd2c6", 0, r) for x, y, r in ((30, 62, 20), (44, 56, -20), (36, 78, 40), (52, 74, 0), (24, 80, -30))) + at(BIT["carrot"], 80, 68, 1) + at(BIT["potato"], 100, 78, 1) + at(BIT["beef"], 80, 88, 1)
    if kind == "fried_rice":
        b = plate() + P("M12 86 C16 54 42 36 66 38 C92 38 112 58 116 86 C96 102 30 102 12 86 Z", K("#f3d38a")) + "".join(E(x, y, 4.5, 2.6, "#fff4cf", 0, r) for x, y, r in ((36, 58, 20), (52, 52, -30), (30, 78, 40), (58, 90, 0), (84, 92, 30), (100, 82, -20), (90, 54, 20)))
        return b + "".join(at(BIT[n], x, y, s) for n, x, y, s in (("shrimp", 66, 44, 1.5), ("peas", 34, 70, .9), ("carrot", 56, 74, .75), ("corn", 78, 74, .9), ("shrimp", 96, 74, 1.2), ("onion", 48, 90, .75)))
    if kind == "takeout":
        b = chopsticks() + at(L("M26 50 C28 28 48 26 52 46 M42 50 C48 24 70 22 74 46 M64 50 C70 28 94 28 100 50", "#dd9a45", 6), 0, 0) + at(BIT["broccoli"], 38, 32, 1.25) + at(BIT["mushroom"], 88, 40, 1.05) + at(BIT["carrot"], 64, 34, 1.05)
        return b + P("M14 50 H114 L98 114 H30 Z", K("#f6f3ec")) + P("M14 50 L40 60 H88 L114 50", "none", 2.5) + C(64, 86, 16, "#e0362c", 2.5) + HL("M54 86 Q59 78 64 86 T74 86", 1, 3.5, "#ffe08a") + HL("M28 62 L38 104", .8, 4)
    if kind == "casserole":
        b = L("M16 70 H7 V81 H18 M112 70 H121 V81 H110", "#3f7fd0", 5) + P("M12 60 H116 L108 104 Q64 114 20 104 Z", K("#3f7fd0")) + E(64, 58, 54, 22, "#86b6ee") + P("M18 56 C22 38 44 44 62 36 C84 34 106 42 110 58 C98 74 30 74 18 56 Z", K("#e8b75a"), 2.5)
        return b + scatter("mushroom tuna peas tuna peas", 0, 5, .95) + HL("M24 78 L29 98", .6, 4)
    if kind == "salmon":
        b = L("M92 62 L115 39", "#4a4358", 9) + E(56, 84, 52, 29, "#3c3650") + E(56, 80, 45, 23, "#1a1526", 2) + P("M16 78 C20 54 52 46 78 54 C100 60 102 78 84 88 C60 100 22 98 16 78 Z", K("#ff7f50")) + HL("M32 68 Q42 78 36 90 M50 60 Q62 74 54 92 M70 58 Q82 72 74 88", .9, 4, "#ffd3bd") + HL("M24 72 C32 60 46 57 58 56", .6, 3.5)
        return b + at(BIT["lemon"], 88, 88, 1.25) + at(BIT["basil"], 60, 50, .95)
    if kind == "beans_toast":
        return plate() + slice_(44, 54, None, -10, .92) + P("M42 88 C38 66 62 54 84 58 C108 60 118 76 112 92 C98 106 56 106 42 88 Z", K("#d9541e")) + "".join(E(x, y, 9, 6.5, K("#c98a4a"), 2.2, r) for x, y, r in ((62, 72, 20), (84, 68, -20), (100, 80, 30), (72, 90, -10), (92, 94, 15), (54, 88, 40)))
    if kind == "avocado":
        return slice_(64, 68, "#8fce4c", -4, 1.2) + at(P("M-6 -20 C6 -26 14 -4 14 8 C14 20 2 24 -6 20 C-18 14 -16 -14 -6 -20 Z", K("#b9e36a"), 2.5) + C(0, 7, 7.5, B("#8a5428"), 2.2), 72, 70, 1.15, 20) + dots([(40, 56), (46, 88), (52, 66)], "#e5342b", 3)
    if kind == "marmalade":
        return slice_(76, 54, None, 10, .95) + slice_(50, 70, "#ff9a1f", -8, 1) + HL("M40 64 Q48 70 44 78 M58 58 Q64 66 58 74", .9, 3.5, "#d65f08") + at(BIT["orange"], 100, 96, 1.35)
    if kind == "pbj":
        return slice_(82, 52, "#7c2a8c", 12, .95) + slice_(46, 72, "#c98a3f", -10, 1) + HL("M32 72 Q42 64 50 72 T64 70 M34 86 Q44 80 54 88", .8, 3, "#8a5420") + at(BIT["peanut"], 100, 100, 1.2)
    if kind == "v7":
        b = L("M80 60 L92 16", "#a7d86a", 9) + "".join(at(BIT["basil"], x, y, .95, r) for x, y, r in ((88, 20, -40), (102, 22, 20))) + P("M28 32 H94 L86 114 H36 Z", "#e6f5fa") + f'<path d="M31 46 H91 L84 111 H38 Z" fill="{Y("#e23a22")}"/>' + E(61, 46, 30, 5, "#ff8a5c", 0) + dots([(52, 72), (70, 88), (62, 60), (48, 96)], "#ffb48a", 2.5)
        return b + HL("M39 52 L44 100", .75, 5) + at(BIT["tomato"], 30, 40, 1.3) + at(BIT["carrot"], 98, 100, 1.3)


def tempura_broccoli():
    f = "#efb04a"
    one = P("M-7 0 H7 L9 24 Q0 28 -9 24 Z", K("#a7d977"), 2.8) + "".join(C(x, y, 13, B(c), 2.8) for x, y, c in ((-15, -3, f), (15, -3, "#3aa845"), (-1, -15, f), (0, 1, f))) + dots([(-17, -6), (-2, -18), (3, 0), (-8, 4)], "#ffe3a6", 3) + dots([(17, -7), (20, 0)], "#8fe07a", 2.5)
    return plate() + at(one, 38, 52, 1.05, -10) + at(one, 90, 50, 1.05, 10) + at(one, 64, 76, 1.05)


GREEN, STEAM, NORI, RICE = "#8fbf3f", "#e9a94a", "#1f3d30", "#f8f8f2"
SHRIMP_CORE = C(0, 0, 9, K("#f0a93c"), 1.8) + C(0, 0, 5, "#ff9a86", 0)
def mosaic(*cs): return "".join(E(x, y, 7, 5.5, c, 1.6) for c, (x, y) in zip(cs, ((-7, -3), (7, -3), (0, 6))))
def tail(x, y, r): return at(P("M-4 8 L-13 -10 L-2 -5 L3 -14 L6 -4 L15 -7 L5 9 Z", K("#ee3f36"), 2.5), x, y, 1.1, r)


# ---------------------------------------------------------------- the menu (ids without the GN_ prefix)
MENU = {
    "AVOCADO_TOAST": lambda: misc("avocado"), "BAKED_BEANS_AND_TOAST": lambda: misc("beans_toast"),
    "BANANA_SHAVED_ICE": lambda: shaved("#ffe05a", "banana"), "LEMON_SHAVED_ICE": lambda: shaved("#f6ee3e", "lemon"), "STRAWBERRY_SHAVED_ICE": lambda: shaved("#ff4a62", "strawberry"), "SHAVED_ICE": lambda: shaved(None),
    "BARLEY_PORRIDGE": lambda: porridge("#9a6436", "#dcb673", at(BIT["barley"], 52, 48, 1.4), "#c98f52"), "OATMEAL": lambda: porridge("#4f86c6", "#ecd9b4", at(BIT["blueberry"], 46, 46, 1) + at(BIT["butter"], 68, 52, .9), "#d5dbe6"), "CONGEE": lambda: porridge("#f1efe9", "#fbfaf4", at(BIT["onion"], 46, 48, 1.15) + at(BIT["onion"], 66, 54, .9), "#d8433a"),
    # soups: china bowl whose band and broth follow the recipe
    "BEEF_AND_LENTIL_SOUP": lambda: bowl("#f3ead8", "#b5561f", "lentils beef carrot beef lentils", "#c0392b"), "BEEF_BARLEY_SOUP": lambda: bowl("#e8dcc4", "#8a4f24", "broccoli beef barley beef", "#6b8e3a"),
    "CARROT_SOUP": lambda: bowl("#fbf3e4", "#f98b25", "carrot carrot peas carrot", "#f58a1f"), "CHICKEN_AND_QUINOA_SOUP": lambda: bowl("#2f9c86", "#efc65a", "quinoa chicken quinoa carrot quinoa"),
    "CHICKEN_BARLEY_SOUP": lambda: bowl("#a8713a", "#e0ae48", "chicken barley barley peas", "#f0d9a8"), "CHICKEN_NOODLE_SOUP": lambda: bowl("#f2b630", "#e8a92c", "", "#fff6dc", noodles("#fff0b5"), at(BIT["chicken"], 40, 40, 1.2) + at(BIT["carrot"], 68, 38, 1) + spoon("#d5dbe6")),
    "CHICKEN_NOODLE_SOUP_WITH_BOK_CHOY": lambda: bowl("#e4f3da", "#f0bf3f", "bokchoy chicken bokchoy", "#37a33f", noodles("#fff0b5")), "CHICKEN_SOUP": lambda: bowl("#eef2fa", "#f2c84c", "", "#4a78c8", "", at(BIT["drumstick"], 56, 42, 1.75) + at(BIT["peas"], 94, 52, 1.05) + at(BIT["carrot"], 30, 53, .85)),
    "CREAM_OF_ASPARAGUS_SOUP": lambda: bowl("#5f9a4a", "#dcecab", "asparagus asparagus"), "CREAM_OF_BROCCOLI_SOUP": lambda: bowl("#f0c23c", "#c3e08e", "broccoli broccoli broccoli"), "CREAM_OF_CAULIFLOWER_SOUP": lambda: bowl("#4a78c8", "#f2e6bd", "cauliflower cauliflower cauliflower"), "CREAM_OF_MUSHROOM_SOUP": lambda: bowl("#8a5a3c", "#e6d3b4", "mushroom mushroom mushroom"),
    "GUARDIAN_FIN_SOUP": lambda: bowl("#2f6f7a", "#5cc7b2", "fin carrot peas", "#f28c4a"), "HAM_AND_SPLIT_PEA_SOUP": lambda: bowl("#f7d9dc", GREEN, "ham peas ham ham", "#e0566a"), "SPLIT_PEA_SOUP": lambda: bowl("#f4f1e2", "#7fb52f", "peas carrot peas peas", "#5b9a2a"),
    "LENTIL_SOUP": lambda: bowl("#d8743a", "#a8521c", "lentils carrot lentils basil lentils"), "MISO_SOUP": lambda: bowl("#a82a26", "#d9a866", "tofu nori tofu onion", "#2a1414"), "MUSHROOM_BARLEY_SOUP": lambda: bowl("#efe2cc", "#a97a44", "barley mushroom peas mushroom", "#7a5230"),
    "BROCCOLI_CHOWDER": lambda: bread_bowl("#eef0c8", "broccoli broccoli shrimp"), "CORN_CHOWDER": lambda: bread_bowl("#ffe99a", "corn shrimp corn corn"), "POTATO_CHOWDER": lambda: bread_bowl("#fff3d0", "potato shrimp potato basil"), "SALMON_CHOWDER": lambda: bread_bowl("#ffe0c8", "salmon shrimp salmon basil"),
    "BEEF_STEW": lambda: pot("#5b5470", "#7a3a18", "potato beef carrot beef"), "CLAM_STEW": lambda: pot("#3f7fb0", "#e8cf9a", "clam potato clam clam"), "CRAB_HOTPOT": lambda: pot("#c4452f", "#f0a04a", "enoki egg crab mushroom crab"),
    "BEEF_UDON": lambda: udon("#2b2438", "beef onion beef"), "CHICKEN_UDON": lambda: udon("#b8362c", "chicken onion chicken"), "VEGETABLE_UDON": lambda: udon("#2f7d5a", "broccoli carrot onion"),
    "BUTTER_CHICKEN": lambda: curry(False), "BUTTER_CHICKEN_WITH_NAAN_BREAD": lambda: curry(True), "CURRY_RICE": lambda: misc("curry_rice"), "SHRIMP_FRIED_RICE": lambda: misc("fried_rice"), "RICE_OMELETTE": lambda: misc("omelette"), "RICE_BALL": lambda: misc("onigiri"),
    "CAESAR_SALAD": lambda: salad("#c98f52", "#7cc84a", "crouton bacon crouton bacon"), "FIDDLEHEAD_SALAD": lambda: salad("#eef2f7", "#3aa85a", "fiddle asparagus fiddle fiddle"), "GREEK_SALAD": lambda: salad("#3a78d0", "#8fd05a", "feta tomato cucumber olive feta"),
    "CALIFORNIA_ROLL": lambda: sushi((RICE, NORI, mosaic("#9bd45a", "#ff6b4a", "#d8f5b0"), "".join(dots([(x, y)], "#ff7a1f", 3.4, 1) for x, y in ((18, 74), (30, 86), (46, 90), (62, 84), (104, 58), (92, 68), (24, 96), (54, 100))))),
    "KAPPA_ROLL": lambda: sushi((NORI, RICE, at(BIT["cucumber"], 0, 0, .95), "")),
    "DYNAMITE_ROLL": lambda: sushi((RICE, NORI, SHRIMP_CORE, L("M16 72 Q26 90 34 76 T52 80 T68 72 M78 60 Q94 72 110 50", "#e8301f", 4, 1.4) + tail(98, 24, 30))),
    "TEMPURA_SHRIMP_ROLL": lambda: sushi((NORI, RICE, SHRIMP_CORE, tail(88, 26, 10) + tail(44, 48, -10))),
    "SALMON_ROE_SUSHI_ROLL": lambda: P("M14 58 V88 C14 116 114 116 114 88 V58 Z", X(NORI)) + E(64, 58, 50, 24, RICE) + "".join(C(x, y, 10, B("#ff6a14"), 2.2) + shine(x - 3, y - 4, 3, 2.4, 0, .85) for x, y in ((46, 40), (64, 36), (82, 40), (32, 52), (52, 52), (74, 52), (95, 52), (42, 66), (62, 68), (84, 66))) + HL("M24 78 V92", .4, 4),
    "CANDY_APPLE": lambda: misc("candy_apple"), "POPPED_SORGHUM": lambda: misc("popped"),
    "CARROT_MUFFIN": lambda: muffin("#d98a3c", "#7cc452", "shred"), "CRANBERRY_MUFFIN": lambda: muffin("#eebf72", "#e86a86", "cran"), "DOUBLE_CHOCOLATE_MUFFIN": lambda: muffin("#7a4426", "#c98f52", "cocoa"), "RAISIN_MUFFIN": lambda: muffin("#e3a855", "#f3ead8", "raisin"), "STRAWBERRY_CUPCAKE": lambda: muffin("", "#f3dcae", "strawberry", "#ffa3bd"),
    "CHICKEN_PESTO_PASTA": lambda: pasta("#9ccc4a", "chicken basil chicken"), "SQUID_INK_PASTA": lambda: pasta("#3b3650", "feta basil feta"), "GLOWING_SQUID_INK_PASTA": lambda: pasta("#3fe0cf", "feta basil feta", "#2ff5e0"), "STIR_FRY_NOODLES": lambda: misc("takeout"),
    "CHICKEN_RAVIOLI": lambda: ravioli("#e0402a", at(BIT["basil"], 64, 54, 1.25)), "MUSHROOM_RAVIOLI": lambda: ravioli("#a8713f", at(BIT["mushroom"], 100, 92, 1.3) + at(BIT["mushroom"], 26, 92, 1.05)), "SHRIMP_DUMPLINGS": steamer, "CUSTARD_BUNS": lambda: bun("#ffc928"), "RED_BEAN_BUNS": lambda: bun("#8e1f2b"),
    "DONUT": lambda: donut("#e0a050", "#ff86b6", sprinkles(["#ffffff", "#ffe14a", "#58d0ff", "#7cf08a"])), "GOLDEN_CHOCOLATE_DONUT": lambda: donut("#e8b23a", "#6b3a1e", HL("M24 70 C34 52 40 66 48 44 C56 30 66 56 76 40 C86 34 88 62 104 56", 1, 4.5, "#ffc928") + sprinkles(["#ffe58a"])), "HONEY_DIP_DONUT": lambda: donut("#c9813a", "#f7b53c", HL("M34 72 Q40 82 48 78 M86 74 Q96 74 100 64", .7, 4)),
    "BREAKFAST_SANDWICH": lambda: sandwich({"flat": "#c0392b", "wave": "#f0a08a", "yolk": ""}), "EGG_SALAD_SANDWICH": lambda: sandwich({"wave": "#7cc84a", "lump": "#ffe06a"}, side="egg"), "HAM_SANDWICH": lambda: sandwich({"wave": "#7cc84a", "flat": "#fff6da", "wave2": "#f58a94", "flat2": "#f7a3ab"}), "ROAST_BEEF_SANDWICH": lambda: sandwich({"wave": "#8a3a26", "wave2": "#a8503a", "flat": "#fffdf4", "flat2": "#ffb01f"}, "#8f5526"), "TUNA_SANDWICH": lambda: sandwich({"wave": "#7cc84a", "lump": "#dba58e", "flat": "#fff6da"}, "#a8692f", "fish"),
    "MARMALADE_SANDWICH": lambda: misc("marmalade"), "PBJ_SANDWICH": lambda: misc("pbj"), "STRAWBERRY_CHEESECAKE": lambda: pastry("cheesecake"), "TUNA_CASSEROLE": lambda: misc("casserole"), "V7": lambda: misc("v7"),
    "PEANUT_GLUTINOUS_RICE_BALLS": lambda: dango("#e6bd80", dots([(-8, 6), (6, -4), (4, 10), (12, 4)], "#9a6428", 3.4, 1)), "RED_BEAN_GLUTINOUS_RICE_BALLS": lambda: dango("#fbf3ea", P("M-17 -6 C-10 -20 10 -20 17 -6 C13 4 8 -4 2 2 C-4 10 -10 -2 -17 -6 Z", K("#8e1f2b"), 2)), "SESAME_GLUTINOUS_RICE_BALLS": lambda: dango("#f3f0e6", dots([(-9, 4), (0, -8), (8, -2), (2, 7), (-3, 14), (11, 9), (-13, -3)], "#241d2b", 2.8)),
    # ice creams: scoop colour + the real ingredient on top
    "BLUEBERRY_ICE_CREAM": lambda: cone("#8f9cf0", "blueberry"), "CARAMEL_ICE_CREAM": lambda: cone("#f6dca8", "caramel", None, "#d07a1c"), "CHERRY_ICE_CREAM": lambda: cone("#ff9db0", "cherry", None, "#c2183a"), "CHOCOLATE_ICE_CREAM": lambda: cone("#7a4527", "choc"), "CHORUS_ICE_CREAM": lambda: cone("#c08ae0", "chorus"), "COCONUT_ICE_CREAM": lambda: cone("#fbfbf6", "coconut"),
    "COOKIE_DOUGH_ICE_CREAM": lambda: cone("#f6e6c4", "dough", "#5a2f18"), "COWBERRY_ICE_CREAM": lambda: cone("#f47a70", "cowberry"), "CRANBERRY_ICE_CREAM": lambda: cone("#d8486a", "cranberry"), "GREEN_TEA_ICE_CREAM": lambda: cone("#a9c76a", "tea"), "MINT_CHOCOLATE_ICE_CREAM": lambda: cone("#8ff0cc", "mint", "#4a2412"), "ORANGE_ICE_CREAM": lambda: cone("#ffb05a", "orange"),
    "PEACH_ICE_CREAM": lambda: cone("#ffcfa8", "peach"), "PEANUT_BUTTER_ICE_CREAM": lambda: cone("#d9a86a", "peanut"), "PINEAPPLE_ICE_CREAM": lambda: cone("#ffe873", "pineapple"), "RASPBERRY_ICE_CREAM": lambda: cone("#f2609c", "raspberry"), "RED_BEAN_ICE_CREAM": lambda: cone("#c98a90", "redbean", "#6e1521"), "STRAWBERRY_ICE_CREAM": lambda: cone("#ffb3c6", "strawberry"), "VANILLA_ICE_CREAM": lambda: cone("#fff2c2", "vanilla"),
}
# Dishes whose plain version is not in the work list: only GN_PERFECT_<id> exists.
PERFECT_ONLY = {
    "APPLE_BUBBLE_TEA": lambda: tea("#f0a24a", "apple"), "CANTALOUPE_BUBBLE_TEA": lambda: tea("#ffbe85", "cantaloupe"), "HONEYDEW_MELON_BUBBLE_TEA": lambda: tea("#bfe88a", "honeydew"), "BUBBLE_MILK_TEA": lambda: tea("#c99a6c"),
    "BACON_PIEROGIES": lambda: dumplings("#f7dfa6", at(BIT["bacon"], 64, 42, 1.3, -8) + at(BIT["bacon"], 98, 84, 1.1, 14) + at(BIT["bacon"], 28, 86, 1.1, -14), False), "PIEROGIES": lambda: dumplings("#f7dfa6", at(BIT["butter"], 64, 60, 1.2) + at(BIT["onion"], 26, 86, .8), False),
    "BEEF_POTSTICKERS": lambda: dumplings("#f1dcb8", at(BIT["beef"], 64, 34, 1.2) + at(BIT["onion"], 24, 88, .9), True, "#4a2212"), "CHICKEN_POTSTICKERS": lambda: dumplings("#fbeccb", at(BIT["chicken"], 64, 34, 1.2) + at(BIT["onion"], 24, 88, .9), True, "#c9701c"),
    "BBQ_CHICKEN": lambda: meat("chicken"), "BBQ_MUTTON": lambda: meat("mutton"), "BBQ_PORK": lambda: meat("pork"), "BBQ_STEAK": lambda: meat("steak"), "BEER": beer, "RED_WINE": wine, "RICE_WINE": sake, "RUM": lambda: bottle("rum"), "VODKA": lambda: bottle("vodka"), "WHISKEY": lambda: bottle("whiskey"),
    "CHOCOLATE_TRUFFLE": lambda: misc("truffle"), "CHORUS_PIE": lambda: pastry("pie"), "LEMON_TART": lambda: pastry("tart"), "ENCHANTED_GLISTERING_MELON_SLICE": lambda: misc("melon"), "ENCHANTED_GOLDEN_CARROT": lambda: misc("carrot"), "FISH_AND_CHIPS": fish_chips,
    "FRIED_SHRIMP": lambda: plate() + at(shrimp("#e8963a"), 40, 58, 1.7) + at(shrimp("#e8963a"), 86, 54, 1.7) + at(shrimp("#e8963a"), 62, 82, 1.7), "TEMPURA_SHRIMP": lambda: plate() + tempura("", 3), "TEMPURA_BROCCOLI": tempura_broccoli,
    "MASHED_POTATOES": lambda: mash("#ffe9a0", "butter", "#4a78c8"), "MASHED_TURNIPS": lambda: mash("#f3e6f2", "turnip", "#8a5a9c"), "PAN_SEARED_SALMON": lambda: misc("salmon"), "TAIYAKI": taiyaki, "TURKEY_ROAST": turkey,
}


def sparkles(c, pts): return "".join(at(P("M0 -10 Q1.5 -1.5 10 0 Q1.5 1.5 0 10 Q-1.5 1.5 -10 0 Q-1.5 -1.5 0 -10 Z", c, 1.8), x, y) for x, y in pts)


def draw() -> dict[str, str]:
    out = {}
    for name, dish in MENU.items():
        body = dish()
        out["GN_" + name], out["GN_PERFECT_" + name] = finish(body, False), finish(body, True)
    for name, dish in PERFECT_ONLY.items():
        out["GN_PERFECT_" + name] = finish(dish(), True)
    return out
