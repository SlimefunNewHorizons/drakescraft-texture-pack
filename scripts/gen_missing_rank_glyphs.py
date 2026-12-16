#!/usr/bin/env python3
"""Generate the 12 missing TAB/Rankup SVG -> 32x32 PNG glyphs and register them in default.json."""
import json, pathlib
from gen_drakes_gui_pack import PixelGrid, hex_rgba, write_png32

TP = pathlib.Path("/home/jack/workspace/drakescraft/drakescraft-texture-pack")
SVG_RANKS = TP / "assets/drakescraft/svg/ranks"
PNG_RANKS = TP / "assets/drakescraft/textures/font/ranks"
SVG_RANKS.mkdir(parents=True, exist_ok=True)
PNG_RANKS.mkdir(parents=True, exist_ok=True)

# 6 missing TAB glyphs (U+E703, U+E707, U+E720..U+E723) + 6 Rankup badge glyphs (U+F128..U+F12D)
GLYPHS = {
    0xE703: ("tab_e703_sword", "#ef4444", "#fca5a5", "SWORD"),
    0xE707: ("tab_e707_star", "#fbbf24", "#fef08a", "STAR"),
    0xE720: ("tab_e720_world", "#38bdf8", "#bae6fd", "GLOBE"),
    0xE721: ("tab_e721_coin", "#f59e0b", "#fde68a", "COIN"),
    0xE722: ("tab_e722_crown", "#fbbf24", "#ffffff", "CROWN"),
    0xE723: ("tab_e723_shield", "#818cf8", "#c7d2fe", "SHIELD"),
    0xF128: ("badge_beerus", "#a855f7", "#e9d5ff", "CROWN"),
    0xF129: ("badge_hakari", "#ec4899", "#fbcfe8", "STAR"),
    0xF12A: ("badge_joyboy", "#f59e0b", "#fef3c7", "CROWN"),
    0xF12B: ("badge_shichibukai", "#ef4444", "#fecaca", "SWORD"),
    0xF12C: ("badge_ssj3", "#eab308", "#fef9c3", "STAR"),
    0xF12D: ("badge_whis", "#38bdf8", "#e0f2fe", "SHIELD"),
}

def draw_motif(motif, c1, c2):
    g = PixelGrid(16, 16)
    OUT = hex_rgba("#0d1017")
    C1 = hex_rgba(c1)
    C2 = hex_rgba(c2)
    g.box(1, 1, 14, 14, hex_rgba("#161d29"), OUT, hi=C1, lo=OUT)
    if motif == "CROWN":
        g.rect(3, 9, 10, 3, C1)
        g.rect(3, 5, 2, 4, C2)
        g.rect(7, 4, 2, 5, C2)
        g.rect(11, 5, 2, 4, C2)
    elif motif == "STAR":
        g.rect(7, 3, 2, 10, C2)
        g.rect(3, 7, 10, 2, C2)
        g.rect(5, 5, 6, 6, C1)
        g.rect(7, 7, 2, 2, C2)
    elif motif == "SWORD":
        for i in range(7):
            g.rect(4 + i, 10 - i, 2, 2, C2 if i > 1 else C1)
        g.rect(3, 10, 4, 2, C1)
    elif motif == "SHIELD":
        g.box(4, 3, 8, 9, C1, OUT, hi=C2, lo=C1)
        g.rect(6, 12, 4, 2, C1)
    elif motif == "COIN":
        g.box(4, 4, 8, 8, C1, OUT, hi=C2, lo=C1)
        g.rect(7, 6, 2, 4, C2)
    elif motif == "GLOBE":
        g.box(3, 3, 10, 10, C1, OUT, hi=C2, lo=C1)
        g.rect(7, 4, 2, 8, C2)
        g.rect(4, 7, 8, 2, C2)
    return g

font_path = TP / "assets/minecraft/font/default.json"
font_data = json.loads(font_path.read_text())
target_cps = set(GLYPHS.keys())

# Remove any previous providers for these exact codepoints
cleaned = []
for p in font_data.get("providers", []):
    if p.get("type") == "bitmap" and any(ord(c) in target_cps for r in p.get("chars", []) for c in r):
        continue
    cleaned.append(p)

# Insert before TTF provider
insert_idx = len(cleaned)
for i, p in enumerate(cleaned):
    if p.get("type") == "ttf":
        insert_idx = i
        break

new_provs = []
for cp, (name, c1, c2, motif) in sorted(GLYPHS.items()):
    g16 = draw_motif(motif, c1, c2)
    (SVG_RANKS / f"{name}.svg").write_text(g16.to_svg(scale=2))
    g32 = g16.upscale_nearest(2)
    write_png32(PNG_RANKS / f"{name}.png", 32, 32, g32.buf)
    new_provs.append({
        "type": "bitmap",
        "file": f"drakescraft:font/ranks/{name}.png",
        "ascent": 8,
        "height": 9,
        "chars": [chr(cp)]
    })

font_data["providers"] = cleaned[:insert_idx] + new_provs + cleaned[insert_idx:]
font_path.write_text(json.dumps(font_data, indent=2, ensure_ascii=False) + "\n")
print(f"Generated and registered {len(new_provs)} SVG->32x32 PNG rank/TAB glyphs in default.json")
