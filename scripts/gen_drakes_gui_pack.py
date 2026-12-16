#!/usr/bin/env python3
"""Programmatic Pixel-Art SVG -> 32x32 transparent PNG icons & 256x256 Minecraft-aligned GUI panels.
Pure Python 3 + zlib/struct PNG32 encoder (nearest-neighbor pixel-art, zero external dependencies).
"""
import json, pathlib, struct, zlib

TP = pathlib.Path("/home/jack/workspace/drakescraft/drakescraft-texture-pack")
SVG_ICONS = TP / "assets/drakescraft/svg/icons"
SVG_MENUS = TP / "assets/drakescraft/svg/menus"
PNG_ICONS = TP / "assets/drakescraft/textures/gui/icons"
PNG_MENUS = TP / "assets/drakescraft/textures/gui/menus"
MOD_ICONS = TP / "assets/drakescraft/models/gui/icons"
ITM_DIR = TP / "assets/drakescraft/items"

for d in [SVG_ICONS, SVG_MENUS, PNG_ICONS, PNG_MENUS, MOD_ICONS, ITM_DIR]:
    d.mkdir(parents=True, exist_ok=True)

def hex_rgba(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def write_png32(path: pathlib.Path, w: int, h: int, buf: bytearray):
    def chunk(tag, data):
        return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    raw = bytearray()
    stride = w * 4
    for y in range(h):
        raw.append(0)
        raw.extend(buf[y*stride:(y+1)*stride])
    ihdr = struct.pack("!IIBBBBB", w, h, 8, 6, 0, 0, 0)
    idat = zlib.compress(bytes(raw), 9)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b""))

class PixelGrid:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.buf = bytearray(w * h * 4)

    def px(self, x, y, rgba):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 4
            self.buf[i], self.buf[i+1], self.buf[i+2], self.buf[i+3] = rgba

    def rect(self, x0, y0, w, h, rgba):
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                self.px(x, y, rgba)

    def box(self, x0, y0, w, h, fill, border, hi=None, lo=None):
        self.rect(x0, y0, w, h, border)
        if w > 2 and h > 2:
            self.rect(x0 + 1, y0 + 1, w - 2, h - 2, fill)
        if hi and w > 3 and h > 3:
            self.rect(x0 + 1, y0 + 1, w - 2, 1, hi)
            self.rect(x0 + 1, y0 + 1, 1, h - 2, hi)
        if lo and w > 3 and h > 3:
            self.rect(x0 + 1, y0 + h - 2, w - 2, 1, lo)
            self.rect(x0 + w - 2, y0 + 1, 1, h - 2, lo)

    def upscale_nearest(self, scale):
        nw, nh = self.w * scale, self.h * scale
        out = bytearray(nw * nh * 4)
        for y in range(self.h):
            for x in range(self.w):
                si = (y * self.w + x) * 4
                p = self.buf[si:si+4]
                for dy in range(scale):
                    for dx in range(scale):
                        di = ((y * scale + dy) * nw + (x * scale + dx)) * 4
                        out[di:di+4] = p
        g = PixelGrid(nw, nh)
        g.buf = out
        return g

    def to_svg(self, scale=2):
        rects = []
        for y in range(self.h):
            for x in range(self.w):
                i = (y * self.w + x) * 4
                r, g, b, a = self.buf[i:i+4]
                if a > 0:
                    op = f' fill-opacity="{a/255:.2f}"' if a < 255 else ""
                    rects.append(f'<rect x="{x*scale}" y="{y*scale}" width="{scale}" height="{scale}" fill="#{r:02x}{g:02x}{b:02x}"{op}/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w*scale}" height="{self.h*scale}" viewBox="0 0 {self.w*scale} {self.h*scale}" shape-rendering="crispEdges">\n' + "\n".join(rects) + "\n</svg>\n"

def draw_16x16_icon(sprite_rows, palette):
    g = PixelGrid(16, 16)
    for y, row in enumerate(sprite_rows):
        for x, ch in enumerate(row):
            if ch in palette:
                g.px(x, y, hex_rgba(palette[ch]))
    return g

# 20 crisp 16x16 pixel-art sprites -> upscaled 2x nearest-neighbor to 32x32 RGBA
SPRITES = {
    "mode_survival": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob...GGGG...bO.",
            ".Ob..GGGGGG..bO.",
            ".Ob.GGGGGGGG.bO.",
            ".ObGGGGGGGGGGbO.",
            ".Ob.GGGGGGGG.bO.",
            ".Ob..GGWWGG..bO.",
            ".Ob....WW....bO.",
            ".Ob....WW....bO.",
            ".Ob....WW....bO.",
            ".Ob...WWWW...bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#1b3a2b", "G": "#4ade80", "W": "#92400e"}
    ),
    "mode_oneblock": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob....LL....bO.",
            ".Ob..LLLLLL..bO.",
            ".ObLLLLLLLLLLbO.",
            ".ObMMLLLLLLDDbO.",
            ".ObMMMMLLDDDDbO.",
            ".ObMMMMLLDDDDbO.",
            ".ObMMMMLLDDDDbO.",
            ".ObMMMMLLDDDDbO.",
            ".Ob..MMLLDD..bO.",
            ".Ob....LD....bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#1e293b", "L": "#7dd3fc", "M": "#0284c7", "D": "#0369a1"}
    ),
    "mode_skyblock": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob..........bO.",
            ".Ob...CCCC...bO.",
            ".Ob..CCCCCC..bO.",
            ".Ob.CCCCCCCC.bO.",
            ".Ob.CCCCCCCC.bO.",
            ".Ob..........bO.",
            ".Ob..GGGGGG..bO.",
            ".Ob..DDDDDD..bO.",
            ".Ob...DDDD...bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#172554", "C": "#e0f2fe", "G": "#4ade80", "D": "#92400e"}
    ),
    "mode_onechunk": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob.PPPPPPPP.bO.",
            ".Ob.P..PP..P.bO.",
            ".Ob.P..PP..P.bO.",
            ".Ob.P..PP..P.bO.",
            ".Ob.PPPPPPPP.bO.",
            ".Ob.PPPPPPPP.bO.",
            ".Ob.P..PP..P.bO.",
            ".Ob.P..PP..P.bO.",
            ".Ob.P..PP..P.bO.",
            ".Ob.PPPPPPPP.bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#2e1065", "P": "#d8b4fe"}
    ),
    "wallet": (
        [
            "................",
            "................",
            "..OOOOOOOOOOOO..",
            ".OGGGGGGGGGGGGO.",
            ".OGbbbbbbbbbbGO.",
            ".OGbbbbbbGGGGGO.",
            ".OGbbbbbbGYYYYO.",
            ".OGbbbbbbGYWWYO.",
            ".OGbbbbbbGYYYYO.",
            ".OGbbbbbbGGGGGO.",
            ".OGbbbbbbbbbbGO.",
            ".OGGGGGGGGGGGGO.",
            "..OOOOOOOOOOOO..",
            "................",
            "................",
            "................",
        ],
        {"O": "#0e1117", "G": "#fbbf24", "b": "#78350f", "Y": "#f59e0b", "W": "#fef3c7"}
    ),
    "shop_buy": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob....GG....bO.",
            ".Ob....GG....bO.",
            ".Ob....GG....bO.",
            ".Ob..GGGGGG..bO.",
            ".Ob...GGGG...bO.",
            ".Ob....GG....bO.",
            ".Ob..........bO.",
            ".Ob.GGGGGGGG.bO.",
            ".Ob.GGGGGGGG.bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#064e3b", "G": "#6ee7b7"}
    ),
    "shop_sell": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob.YYYYYYYY.bO.",
            ".Ob.YYYYYYYY.bO.",
            ".Ob..........bO.",
            ".Ob....YY....bO.",
            ".Ob...YYYY...bO.",
            ".Ob..YYYYYY..bO.",
            ".Ob....YY....bO.",
            ".Ob....YY....bO.",
            ".Ob....YY....bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#451a03", "Y": "#fde68a"}
    ),
    "slimefun_market": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob..GGGGGG..bO.",
            ".Ob.GLLLLLLG.bO.",
            ".Ob.GLDGGDLG.bO.",
            ".Ob.GLDGGDLG.bO.",
            ".Ob.GLLLLLLG.bO.",
            ".Ob.GLLDDLLG.bO.",
            ".Ob.GLLLLLLG.bO.",
            ".Ob..GGGGGG..bO.",
            ".Ob..........bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#14532d", "G": "#4ade80", "L": "#86efac", "D": "#052e16"}
    ),
    "auction_house": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob..YYYYYY..bO.",
            ".Ob..YYYYYY..bO.",
            ".Ob..YYYYYY..bO.",
            ".Ob....WW....bO.",
            ".Ob.....WW...bO.",
            ".Ob......WW..bO.",
            ".Ob.......WW.bO.",
            ".Ob.PPPPPP...bO.",
            ".Ob.PPPPPP...bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#3b0764", "Y": "#fbbf24", "W": "#fde68a", "P": "#c084fc"}
    ),
    "player_warps": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob...CCCC...bO.",
            ".Ob..C....C..bO.",
            ".Ob.C..WW..C.bO.",
            ".Ob.C.WWWW.C.bO.",
            ".Ob.C.WWWW.C.bO.",
            ".Ob.C..WW..C.bO.",
            ".Ob..C....C..bO.",
            ".Ob...CCCC...bO.",
            ".Ob..........bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#0f172a", "C": "#22d3ee", "W": "#a5f3fc"}
    ),
    "protection_claim": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob..IIIIII..bO.",
            ".Ob.IIIIIIII.bO.",
            ".Ob.IIIIIWII.bO.",
            ".Ob.IIIIWWII.bO.",
            ".Ob.IIWWIWII.bO.",
            ".Ob.IIIWWIII.bO.",
            ".Ob..IIIIII..bO.",
            ".Ob...IIII...bO.",
            ".Ob....II....bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#1e1b4b", "I": "#6366f1", "W": "#ffffff"}
    ),
    "quota_meter": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob........RRbO.",
            ".Ob........RRbO.",
            ".Ob....YY..RRbO.",
            ".Ob....YY..RRbO.",
            ".Ob....YY..RRbO.",
            ".Ob.GG.YY..RRbO.",
            ".Ob.GG.YY..RRbO.",
            ".Ob.GG.YY..RRbO.",
            ".Ob.GG.YY..RRbO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#1f2937", "G": "#34d399", "Y": "#fbbf24", "R": "#f87171"}
    ),
    "fee_tag": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob.YY....WW.bO.",
            ".Ob.YY...WW..bO.",
            ".Ob.....WW...bO.",
            ".Ob....WW....bO.",
            ".Ob...WW.....bO.",
            ".Ob..WW...YY.bO.",
            ".Ob.WW....YY.bO.",
            ".Ob..........bO.",
            ".Ob..........bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#312e81", "Y": "#fde047", "W": "#e0e7ff"}
    ),
    "nav_back": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob..........bO.",
            ".Ob.....WW...bO.",
            ".Ob....WW....bO.",
            ".Ob...WWWWWW.bO.",
            ".Ob..WWWWWWW.bO.",
            ".Ob...WWWWWW.bO.",
            ".Ob....WW....bO.",
            ".Ob.....WW...bO.",
            ".Ob..........bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#1e293b", "W": "#f8fafc"}
    ),
    "nav_next": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob..........bO.",
            ".Ob...WW.....bO.",
            ".Ob....WW....bO.",
            ".Ob.WWWWWW...bO.",
            ".Ob.WWWWWWW..bO.",
            ".Ob.WWWWWW...bO.",
            ".Ob....WW....bO.",
            ".Ob...WW.....bO.",
            ".Ob..........bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#1e293b", "W": "#f8fafc"}
    ),
    "state_disabled": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob..........bO.",
            ".Ob.RR....RR.bO.",
            ".Ob..RR..RR..bO.",
            ".Ob...RRRR...bO.",
            ".Ob....RR....bO.",
            ".Ob...RRRR...bO.",
            ".Ob..RR..RR..bO.",
            ".Ob.RR....RR.bO.",
            ".Ob..........bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#450a0a", "R": "#f87171"}
    ),
    "tool_search": (
        [
            "................",
            "................",
            "...OOOOO........",
            "..OCCCCCO.......",
            ".OCWWWWCCO......",
            ".OCWCCCCCO......",
            ".OCCCCCCCO......",
            "..OCCCCCO.......",
            "...OOOOOO.......",
            ".......OSSO.....",
            "........OSSO....",
            ".........OSSO...",
            "..........OO....",
            "................",
            "................",
            "................",
        ],
        {"O": "#0e1117", "C": "#38bdf8", "W": "#e0f2fe", "S": "#94a3b8"}
    ),
    "tool_sort": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob...W..W...bO.",
            ".Ob..WWW.W...bO.",
            ".Ob.WWWWWW...bO.",
            ".Ob...W..W...bO.",
            ".Ob...W..W...bO.",
            ".Ob...W..W...bO.",
            ".Ob...WWWWWW.bO.",
            ".Ob....WWW...bO.",
            ".Ob.....W....bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#1e293b", "W": "#e2e8f0"}
    ),
    "tool_filter": (
        [
            "................",
            "..OOOOOOOOOOOO..",
            ".ObbbbbbbbbbbbO.",
            ".Ob..........bO.",
            ".Ob.WWWWWWWW.bO.",
            ".Ob..WWWWWW..bO.",
            ".Ob...WWWW...bO.",
            ".Ob....WW....bO.",
            ".Ob....WW....bO.",
            ".Ob....WW....bO.",
            ".Ob.....W....bO.",
            ".Ob..........bO.",
            ".Ob..........bO.",
            ".ObbbbbbbbbbbbO.",
            "..OOOOOOOOOOOO..",
            "................",
        ],
        {"O": "#0e1117", "b": "#1e293b", "W": "#cbd5e1"}
    ),
    "action_add": (
        [
            "................",
            "......OOOO......",
            "......OGGO......",
            "......OGGO......",
            "......OGGO......",
            ".OOOOOOGGOOOOOO.",
            ".OGGGGGGGGGGGGO.",
            ".OGGGGGGGGGGGGO.",
            ".OOOOOOGGOOOOOO.",
            "......OGGO......",
            "......OGGO......",
            "......OGGO......",
            "......OOOO......",
            "................",
            "................",
            "................",
        ],
        {"O": "#0e1117", "G": "#4ade80"}
    ),
}

def render_drakes_panel(accent_hex, banner_hex, banner_trim_hex):
    """256x256 pixel-art GUI frame aligned to Minecraft's 176x222 54-slot chest at (+40, +16)."""
    g = PixelGrid(256, 256)
    OUT = hex_rgba("#0d1017")
    STONE_D = hex_rgba("#1e2633")
    STONE_M = hex_rgba("#2b3648")
    STONE_L = hex_rgba("#3b4a62")
    GOLD_D = hex_rgba("#92600a")
    GOLD = hex_rgba(accent_hex)
    BANNER = hex_rgba(banner_hex)
    BANNER_T = hex_rgba(banner_trim_hex)
    WELL_BG = hex_rgba("#16202d")
    WELL_HI = hex_rgba("#2b3a4f")
    WELL_LO = hex_rgba("#0c121a")
    BAR_BG = hex_rgba("#1c2938")

    # 1. Main chest panel centered at x=40..215 (176px wide), y=16..237 (222px tall)
    g.box(40, 16, 176, 222, STONE_M, OUT, hi=STONE_L, lo=STONE_D)

    # 2. Top Centered Title Plaque (y=4..25, x=68..187)
    g.box(68, 4, 120, 22, STONE_D, OUT, hi=GOLD, lo=GOLD_D)
    g.rect(72, 7, 112, 16, hex_rgba("#141a24"))

    # 3. Left & Right Obsidian-Dragon Pillars (x=10..39 and x=216..245, y=14..156)
    for px in (12, 218):
        # Pillar capital
        g.box(px - 4, 12, 34, 22, STONE_M, OUT, hi=STONE_L, lo=STONE_D)
        g.rect(px, 16, 26, 4, GOLD)
        g.rect(px + 4, 22, 18, 4, GOLD_D)
        # Pillar shaft
        g.box(px + 2, 34, 22, 108, STONE_D, OUT, hi=STONE_M, lo=OUT)
        for ry in range(42, 134, 16):
            g.rect(px + 6, ry, 14, 6, STONE_M)
            g.rect(px + 10, ry + 2, 6, 2, GOLD)
        # Pillar base & DrakesCraft Banner
        g.box(px - 2, 142, 30, 14, STONE_M, OUT, hi=STONE_L, lo=STONE_D)
        # Hanging banner
        g.box(px + 4, 156, 18, 42, BANNER, OUT, hi=BANNER_T, lo=OUT)
        g.rect(px + 6, 196, 14, 4, OUT)
        g.rect(px + 8, 198, 4, 4, BANNER)
        g.rect(px + 14, 198, 4, 4, BANNER)
        g.rect(px + 11, 166, 4, 16, BANNER_T)

    # 4. Row 0 Top Toolbar (chest y=16+17=33, x=40+7=47, 9 slots x 18 = 162px)
    g.box(46, 32, 164, 20, BAR_BG, OUT, hi=STONE_L, lo=WELL_LO)

    # 5. Rows 1..4 Content Grid (36 exact 18x18 Minecraft slots: x=47..208, y=51..122)
    for row in range(1, 5):
        sy = 33 + row * 18
        for col in range(9):
            sx = 47 + col * 18
            g.box(sx, sy, 18, 18, WELL_BG, WELL_LO, hi=WELL_LO, lo=WELL_HI)

    # 6. Row 5 Footer Bar (y=123..141)
    g.box(46, 123, 164, 19, BAR_BG, OUT, hi=STONE_L, lo=WELL_LO)

    # 7. Player Inventory Frame (y=154..231, x=46..209)
    for row in range(3):
        sy = 155 + row * 18
        for col in range(9):
            sx = 47 + col * 18
            g.box(sx, sy, 18, 18, STONE_D, WELL_LO, hi=WELL_LO, lo=STONE_L)
    for col in range(9):
        sx = 47 + col * 18
        g.box(sx, 213, 18, 18, STONE_D, WELL_LO, hi=WELL_LO, lo=STONE_L)

    return g

for name, (rows, pal) in SPRITES.items():
    g16 = draw_16x16_icon(rows, pal)
    (SVG_ICONS / f"{name}.svg").write_text(g16.to_svg(scale=2))
    g32 = g16.upscale_nearest(2)
    write_png32(PNG_ICONS / f"{name}.png", 32, 32, g32.buf)
    (MOD_ICONS / f"{name}.json").write_text(json.dumps({
        "parent": "minecraft:item/generated",
        "textures": {"layer0": f"drakescraft:gui/icons/{name}"}
    }, indent=2) + "\n")
    (ITM_DIR / f"gui_{name}.json").write_text(json.dumps({
        "model": {"type": "minecraft:model", "model": f"drakescraft:gui/icons/{name}"}
    }, indent=2) + "\n")

PANELS = {
    "panel_shop": ("#22d3ee", "#0e7490", "#67e8f9"),
    "panel_auctions": ("#fbbf24", "#991b1b", "#fcd34d"),
    "panel_claims": ("#818cf8", "#312e81", "#c7d2fe"),
    "panel_warps": ("#34d399", "#065f46", "#6ee7b7"),
}

for name, (acc, ban, btrim) in PANELS.items():
    pg = render_drakes_panel(acc, ban, btrim)
    write_png32(PNG_MENUS / f"{name}.png", 256, 256, pg.buf)
    (SVG_MENUS / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256"><rect x="40" y="16" width="176" height="222" fill="#2b3648" stroke="{acc}" stroke-width="2"/></svg>\n'
    )

# Register in default.json + drakescraft:gui font
font_path = TP / "assets/minecraft/font/default.json"
font_data = json.loads(font_path.read_text(errors="replace"))
providers = [p for p in font_data.get("providers", [])
             if not str(p.get("file", "")).startswith("drakescraft:gui/")]

# Find negative space characters in default.json
neg_spaces = {}
for p in providers:
    if p.get("type") == "space":
        for ch, adv in p.get("advances", {}).items():
            if adv in (-48, -176, -209, -256, -8):
                neg_spaces[adv] = ch

cp = 0xF100
pua_map = {}
for name in sorted(SPRITES.keys()):
    ch = chr(cp)
    pua_map[name] = f"U+{cp:04X}"
    providers.append({
        "type": "bitmap",
        "file": f"drakescraft:gui/icons/{name}.png",
        "ascent": 9,
        "height": 12,
        "chars": [ch]
    })
    cp += 1

for name in sorted(PANELS.keys()):
    ch = chr(cp)
    pua_map[name] = f"U+{cp:04X}"
    providers.append({
        "type": "bitmap",
        "file": f"drakescraft:gui/menus/{name}.png",
        "ascent": 29,
        "height": 256,
        "chars": [ch]
    })
    cp += 1

font_data["providers"] = providers
font_path.write_text(json.dumps(font_data, indent=2, ensure_ascii=False) + "\n")

(TP / "assets/drakescraft/font").mkdir(parents=True, exist_ok=True)
(TP / "assets/drakescraft/font/gui.json").write_text(json.dumps({
    "providers": [p for p in providers if str(p.get("file", "")).startswith("drakescraft:gui/")]
}, indent=2, ensure_ascii=False) + "\n")

print(f"Generated {len(SPRITES)} pixel-art 32x32 RGBA icons + {len(PANELS)} 256x256 pixel-art GUI panels")
print("PUA map:", json.dumps(pua_map))
print("Negative space chars:", {k: f"U+{ord(v):04X}" for k, v in neg_spaces.items()})
