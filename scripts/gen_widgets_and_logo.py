#!/usr/bin/env python3
"""Generate original DrakesCraft pixel-art Pause/Options widgets (200x20 9-slice)
and original DrakesCraft Dragon-Crest pixel-art emblem (128x64 RGBA).
"""
import json, pathlib
from gen_drakes_gui_pack import PixelGrid, hex_rgba, write_png32

TP = pathlib.Path("/home/jack/workspace/drakescraft/drakescraft-texture-pack")
W_DIR = TP / "assets/minecraft/textures/gui/sprites/widget"
W_DIR.mkdir(parents=True, exist_ok=True)

NINE_SLICE_200x20 = {
    "gui": {
        "scaling": {
            "type": "nine_slice",
            "width": 200,
            "height": 20,
            "border": {"left": 20, "top": 4, "right": 20, "bottom": 4}
        }
    }
}

NINE_SLICE_8x20 = {
    "gui": {
        "scaling": {
            "type": "nine_slice",
            "width": 8,
            "height": 20,
            "border": 3
        }
    }
}

def make_button_200x20(bg, border_outer, border_inner, hi, lo, corner_gem):
    g = PixelGrid(200, 20)
    # 1px obsidian outer frame + 1px metallic/gold trim + bevel + inner fill
    g.box(0, 0, 200, 20, bg, hex_rgba(border_outer), hi=hex_rgba(hi), lo=hex_rgba(lo))
    g.box(1, 1, 198, 18, bg, hex_rgba(border_inner), hi=hex_rgba(hi), lo=hex_rgba(lo))
    # Subtle DrakesCraft corner dragon-scale notch inside 20px left/right border
    gem = hex_rgba(corner_gem)
    for cx in (4, 193):
        g.rect(cx, 5, 3, 10, hex_rgba(border_outer))
        g.rect(cx + 1, 6, 1, 8, gem)
    # Subtle horizontal texture band
    g.rect(10, 3, 180, 1, hex_rgba(hi))
    g.rect(10, 16, 180, 1, hex_rgba(lo))
    return g

def make_slider_handle(bg, border, hi, lo):
    g = PixelGrid(8, 20)
    g.box(0, 0, 8, 20, hex_rgba(bg), hex_rgba(border), hi=hex_rgba(hi), lo=hex_rgba(lo))
    g.rect(3, 5, 2, 10, hex_rgba(hi))
    return g

# 1. Standard button (Obsidian-Slate + Bronze-Gold trim)
write_png32(W_DIR / "button.png", 200, 20,
            make_button_200x20(hex_rgba("#1b2432"), "#0b0e14", "#92600a", "#d99b26", "#5c3b07", "#f59e0b").buf)
(W_DIR / "button.png.mcmeta").write_text(json.dumps(NINE_SLICE_200x20, indent=4) + "\n")

# 2. Highlighted/Hover button (Arcane-Cyan + Bright Dragon-Gold trim)
write_png32(W_DIR / "button_highlighted.png", 200, 20,
            make_button_200x20(hex_rgba("#1e3a4c"), "#0b0e14", "#fbbf24", "#67e8f9", "#0e7490", "#22d3ee").buf)
(W_DIR / "button_highlighted.png.mcmeta").write_text(json.dumps(NINE_SLICE_200x20, indent=4) + "\n")

# 3. Disabled button (Muted Dark Slate)
write_png32(W_DIR / "button_disabled.png", 200, 20,
            make_button_200x20(hex_rgba("#131720"), "#0b0e14", "#334155", "#475569", "#1e293b", "#475569").buf)
(W_DIR / "button_disabled.png.mcmeta").write_text(json.dumps(NINE_SLICE_200x20, indent=4) + "\n")

# 4. Slider track & highlighted track (200x20)
write_png32(W_DIR / "slider.png", 200, 20,
            make_button_200x20(hex_rgba("#0f151f"), "#0b0e14", "#3b4a62", "#1e293b", "#090d14", "#38bdf8").buf)
(W_DIR / "slider.png.mcmeta").write_text(json.dumps(NINE_SLICE_200x20, indent=4) + "\n")

write_png32(W_DIR / "slider_highlighted.png", 200, 20,
            make_button_200x20(hex_rgba("#162336"), "#0b0e14", "#d99b26", "#38bdf8", "#0f172a", "#fbbf24").buf)
(W_DIR / "slider_highlighted.png.mcmeta").write_text(json.dumps(NINE_SLICE_200x20, indent=4) + "\n")

# 5. Slider handles (8x20)
write_png32(W_DIR / "slider_handle.png", 8, 20,
            make_slider_handle("#d99b26", "#0b0e14", "#fde68a", "#78350f").buf)
(W_DIR / "slider_handle.png.mcmeta").write_text(json.dumps(NINE_SLICE_8x20, indent=4) + "\n")

write_png32(W_DIR / "slider_handle_highlighted.png", 8, 20,
            make_slider_handle("#22d3ee", "#0b0e14", "#e0f2fe", "#0369a1").buf)
(W_DIR / "slider_handle_highlighted.png.mcmeta").write_text(json.dumps(NINE_SLICE_8x20, indent=4) + "\n")

# 6. Original DrakesCraft Dragon-Crest Pixel-Art Emblem (128x64)
logo = PixelGrid(128, 64)
OUT = hex_rgba("#0b0e14")
GOLD_L = hex_rgba("#fde68a")
GOLD = hex_rgba("#fbbf24")
GOLD_D = hex_rgba("#b45309")
CYAN = hex_rgba("#22d3ee")
CYAN_L = hex_rgba("#a5f3fc")
SLATE = hex_rgba("#1e293b")
CRIM = hex_rgba("#dc2626")

# Central shield + dragon wings (100% original pixel art, 2x pixel blocks for crisp 64x32->128x64 look)
# Wings left & right
for side in (-1, 1):
    cx = 64
    for i in range(4):
        wx = cx + side * (16 + i * 7)
        wy = 12 + i * 4
        x0 = min(wx, wx - side * 6)
        logo.box(x0, wy, 8, 16 - i * 2, GOLD if i % 2 == 0 else GOLD_D, OUT, hi=GOLD_L, lo=GOLD_D)
# Center crest shield
logo.box(48, 8, 32, 34, SLATE, OUT, hi=GOLD, lo=GOLD_D)
logo.box(52, 12, 24, 26, hex_rgba("#0f172a"), GOLD_D, hi=GOLD, lo=OUT)
# Arcane dragon crystal inside shield
logo.rect(61, 16, 6, 18, CYAN)
logo.rect(58, 20, 12, 10, CYAN)
logo.rect(62, 18, 4, 12, CYAN_L)
# Crown horns
logo.box(52, 2, 6, 8, GOLD, OUT, hi=GOLD_L, lo=GOLD_D)
logo.box(70, 2, 6, 8, GOLD, OUT, hi=GOLD_L, lo=GOLD_D)
logo.box(61, 0, 6, 10, CRIM, OUT, hi=GOLD_L, lo=GOLD_D)
# Bottom nameplate ribbon
logo.box(22, 44, 84, 16, hex_rgba("#141b26"), OUT, hi=GOLD, lo=GOLD_D)
logo.rect(24, 46, 80, 12, hex_rgba("#1e293b"))
logo.rect(26, 48, 76, 2, GOLD)
logo.rect(26, 54, 76, 2, GOLD_D)

logo_path = TP / "assets/drakescraft/textures/gui/logo_drakescraft.png"
write_png32(logo_path, 128, 64, logo.buf)

# Register logo at U+F127 in default.json + drakescraft:gui
font_path = TP / "assets/minecraft/font/default.json"
font_data = json.loads(font_path.read_text())
providers = [p for p in font_data.get("providers", [])
             if p.get("file") != "drakescraft:gui/logo_drakescraft.png"]
providers.append({
    "type": "bitmap",
    "file": "drakescraft:gui/logo_drakescraft.png",
    "ascent": 48,
    "height": 64,
    "chars": ["\uF127"]
})
font_data["providers"] = providers
font_path.write_text(json.dumps(font_data, indent=2, ensure_ascii=False) + "\n")

gui_font_path = TP / "assets/drakescraft/font/gui.json"
gui_font_path.write_text(json.dumps({
    "providers": [p for p in providers if str(p.get("file", "")).startswith("drakescraft:gui/")]
}, indent=2, ensure_ascii=False) + "\n")

print("Generated 7 pixel-art Pause/Options widget sprites + 9-slice mcmeta + 128x64 DrakesCraft Dragon-Crest logo (U+F127)")
