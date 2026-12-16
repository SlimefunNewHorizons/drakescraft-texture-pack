#!/usr/bin/env python3
"""Generate 15 non-global DrakesCraft 256x256 pixel-art container GUI panels (font-glyph overlays,
never replacing vanilla assets/minecraft/textures/gui/container/* globally).
"""
import json, pathlib
from gen_drakes_gui_pack import PixelGrid, hex_rgba, write_png32

TP = pathlib.Path("/home/jack/workspace/drakescraft/drakescraft-texture-pack")
PNG_CONT = TP / "assets/drakescraft/textures/gui/containers"
SVG_CONT = TP / "assets/drakescraft/svg/containers"
PNG_CONT.mkdir(parents=True, exist_ok=True)
SVG_CONT.mkdir(parents=True, exist_ok=True)

def base_166_frame(accent_hex, banner_hex, banner_trim_hex):
    """Standard 176x166 Minecraft container centered at (+40, +16) inside 256x256 canvas."""
    g = PixelGrid(256, 256)
    OUT = hex_rgba("#0d1017")
    STONE_D = hex_rgba("#1e2633")
    STONE_M = hex_rgba("#2b3648")
    STONE_L = hex_rgba("#3b4a62")
    GOLD_D = hex_rgba("#92600a")
    GOLD = hex_rgba(accent_hex)
    BANNER = hex_rgba(banner_hex)
    BANNER_T = hex_rgba(banner_trim_hex)
    WELL_LO = hex_rgba("#0c121a")

    # Main 176x166 container at x=40..215, y=16..181
    g.box(40, 16, 176, 166, STONE_M, OUT, hi=STONE_L, lo=STONE_D)
    # Top centered title plaque (y=4..25, x=68..187)
    g.box(68, 4, 120, 22, STONE_D, OUT, hi=GOLD, lo=GOLD_D)
    g.rect(72, 7, 112, 16, hex_rgba("#141a24"))

    # Side Obsidian-Dragon Pillars (shorter to match 166px height)
    for px in (12, 218):
        g.box(px - 4, 12, 34, 20, STONE_M, OUT, hi=STONE_L, lo=STONE_D)
        g.rect(px, 16, 26, 4, GOLD)
        g.box(px + 2, 32, 22, 68, STONE_D, OUT, hi=STONE_M, lo=OUT)
        for ry in range(40, 92, 16):
            g.rect(px + 6, ry, 14, 6, STONE_M)
            g.rect(px + 10, ry + 2, 6, 2, GOLD)
        g.box(px - 2, 100, 30, 14, STONE_M, OUT, hi=STONE_L, lo=STONE_D)
        g.box(px + 4, 114, 18, 36, BANNER, OUT, hi=BANNER_T, lo=OUT)
        g.rect(px + 11, 122, 4, 14, BANNER_T)

    # Player Inventory (y=100..176 inside container: 27-slot + 9-hotbar)
    for row in range(3):
        sy = 100 + row * 18
        for col in range(9):
            g.box(47 + col * 18, sy, 18, 18, STONE_D, WELL_LO, hi=WELL_LO, lo=STONE_L)
    for col in range(9):
        g.box(47 + col * 18, 158, 18, 18, STONE_D, WELL_LO, hi=WELL_LO, lo=STONE_L)
    return g

def slot(g, cx, cy):
    """Exact 18x18 slot at container-relative (cx, cy) -> canvas (40+cx, 16+cy)."""
    g.box(40 + cx, 16 + cy, 18, 18, hex_rgba("#16202d"), hex_rgba("#0c121a"),
          hi=hex_rgba("#0c121a"), lo=hex_rgba("#2b3a4f"))

def arrow(g, cx, cy, col="#fbbf24"):
    x, y = 40 + cx, 16 + cy
    g.rect(x, y + 5, 14, 6, hex_rgba("#0c121a"))
    g.rect(x + 1, y + 6, 12, 4, hex_rgba(col))
    g.rect(x + 13, y + 2, 3, 12, hex_rgba(col))
    g.rect(x + 16, y + 4, 3, 8, hex_rgba(col))
    g.rect(x + 19, y + 6, 2, 4, hex_rgba(col))

def flame(g, cx, cy, col="#f97316"):
    x, y = 40 + cx, 16 + cy
    g.rect(x + 4, y + 2, 6, 10, hex_rgba(col))
    g.rect(x + 2, y + 5, 10, 7, hex_rgba(col))
    g.rect(x + 5, y + 6, 4, 5, hex_rgba("#fde047"))

CONTAINERS = {
    "container_chest_27": ("#22d3ee", "#0e7490", "#67e8f9"),
    "container_furnace": ("#f97316", "#9a3412", "#fdba74"),
    "container_blast_furnace": ("#fb923c", "#7c2d12", "#fed7aa"),
    "container_smoker": ("#a3e635", "#3f6212", "#d9f99d"),
    "container_crafting": ("#fbbf24", "#92400e", "#fde68a"),
    "container_dispenser": ("#94a3b8", "#334155", "#e2e8f0"),
    "container_hopper": ("#64748b", "#1e293b", "#cbd5e1"),
    "container_anvil": ("#cbd5e1", "#334155", "#f8fafc"),
    "container_brewing": ("#a855f7", "#581c87", "#e9d5ff"),
    "container_enchanting": ("#38bdf8", "#1e3a8a", "#bae6fd"),
    "container_shulker": ("#c084fc", "#6b21a8", "#f3e8ff"),
    "container_smithing": ("#f59e0b", "#78350f", "#fef3c7"),
    "container_grindstone": ("#9ca3af", "#374151", "#e5e7eb"),
    "container_stonecutter": ("#cbd5e1", "#475569", "#f1f5f9"),
    "container_loom": ("#f472b6", "#831843", "#fbcfe8"),
}

for name, (acc, ban, btrim) in CONTAINERS.items():
    g = base_166_frame(acc, ban, btrim)
    if name in ("container_chest_27", "container_shulker"):
        for r in range(3):
            for c in range(9):
                slot(g, 7 + c * 18, 17 + r * 18)
    elif name in ("container_furnace", "container_blast_furnace", "container_smoker"):
        slot(g, 55, 16)   # input
        slot(g, 55, 52)   # fuel
        slot(g, 115, 34)  # output
        flame(g, 56, 36)
        arrow(g, 80, 35, acc)
    elif name == "container_crafting":
        for r in range(3):
            for c in range(3):
                slot(g, 29 + c * 18, 16 + r * 18)
        arrow(g, 90, 34, acc)
        slot(g, 123, 34)
    elif name == "container_dispenser":
        for r in range(3):
            for c in range(3):
                slot(g, 61 + c * 18, 16 + r * 18)
    elif name == "container_hopper":
        for c in range(5):
            slot(g, 43 + c * 18, 19)
    elif name == "container_anvil":
        slot(g, 26, 46)
        slot(g, 75, 46)
        arrow(g, 100, 47, acc)
        slot(g, 133, 46)
    elif name == "container_brewing":
        slot(g, 16, 16)  # blaze fuel
        slot(g, 78, 16)  # ingredient
        slot(g, 55, 50)
        slot(g, 78, 57)
        slot(g, 101, 50)
    elif name == "container_enchanting":
        slot(g, 14, 46)  # item
        slot(g, 34, 46)  # lapis
        for r in range(3):
            g.box(40 + 60, 16 + 14 + r * 19, 108, 18, hex_rgba("#1b2638"), hex_rgba("#0c121a"), hi=hex_rgba(acc))
    elif name == "container_smithing":
        slot(g, 7, 47)
        slot(g, 25, 47)
        slot(g, 43, 47)
        arrow(g, 68, 48, acc)
        slot(g, 97, 47)
    elif name == "container_grindstone":
        slot(g, 48, 18)
        slot(g, 48, 39)
        arrow(g, 92, 33, acc)
        slot(g, 128, 33)
    elif name == "container_stonecutter":
        slot(g, 19, 32)
        for r in range(3):
            for c in range(4):
                slot(g, 51 + c * 18, 14 + r * 18)
        slot(g, 142, 32)
    elif name == "container_loom":
        slot(g, 12, 25)
        slot(g, 32, 25)
        slot(g, 22, 44)
        for r in range(3):
            for c in range(4):
                slot(g, 59 + c * 14, 13 + r * 14)
        slot(g, 142, 56)

    write_png32(PNG_CONT / f"{name}.png", 256, 256, g.buf)
    (SVG_CONT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256"><rect x="40" y="16" width="176" height="166" fill="#2b3648" stroke="{acc}" stroke-width="2"/></svg>\n'
    )

# Register in default.json + drakescraft:gui at U+F118..U+F126
font_path = TP / "assets/minecraft/font/default.json"
font_data = json.loads(font_path.read_text())
providers = [p for p in font_data.get("providers", [])
             if not str(p.get("file", "")).startswith("drakescraft:gui/containers/")]

cp = 0xF118
pua_map = {}
for name in sorted(CONTAINERS.keys()):
    ch = chr(cp)
    pua_map[name] = f"U+{cp:04X}"
    providers.append({
        "type": "bitmap",
        "file": f"drakescraft:gui/containers/{name}.png",
        "ascent": 29,
        "height": 256,
        "chars": [ch]
    })
    cp += 1

font_data["providers"] = providers
font_path.write_text(json.dumps(font_data, indent=2, ensure_ascii=False) + "\n")

gui_font_path = TP / "assets/drakescraft/font/gui.json"
gui_font_path.write_text(json.dumps({
    "providers": [p for p in providers if str(p.get("file", "")).startswith("drakescraft:gui/")]
}, indent=2, ensure_ascii=False) + "\n")

print(f"Generated {len(CONTAINERS)} non-global 256x256 container panels: {json.dumps(pua_map)}")
