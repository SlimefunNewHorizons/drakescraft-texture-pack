#!/usr/bin/env python3
"""Generate pixel-art panel_bank (27-slot, U+F12E) and panel_votes (54-slot, U+F12F),
plus dev configs for UltimateShop/menus/main.yml, SBank, DrakesVotes, and drakes_votes.yml.
"""
import json, pathlib, yaml
from gen_drakes_gui_pack import PixelGrid, hex_rgba, write_png32, render_drakes_panel
from add_container_panels import base_166_frame, slot

TP = pathlib.Path("/home/jack/workspace/drakescraft/drakescraft-texture-pack")
PNG_MENUS = TP / "assets/drakescraft/textures/gui/menus"
SVG_MENUS = TP / "assets/drakescraft/svg/menus"
DEV = pathlib.Path("/home/jack/workspace/drakescraft/drakescraft-dev-review")
AUDIT = pathlib.Path("/tmp/dallas_audit/plugins")

# 1. panel_bank (27-slot, 176x166 frame) in Dragon-Gold & Emerald
g_bank = base_166_frame("#fbbf24", "#065f46", "#34d399")
for r in range(3):
    for c in range(9):
        slot(g_bank, 7 + c * 18, 17 + r * 18)
write_png32(PNG_MENUS / "panel_bank.png", 256, 256, g_bank.buf)
(SVG_MENUS / "panel_bank.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256"><rect x="40" y="16" width="176" height="166" fill="#2b3648" stroke="#fbbf24" stroke-width="2"/></svg>\n'
)

# 2. panel_votes (54-slot, 176x222 frame) in Arcane-Cyan & Magenta
g_votes = render_drakes_panel("#38bdf8", "#831843", "#f472b6")
write_png32(PNG_MENUS / "panel_votes.png", 256, 256, g_votes.buf)
(SVG_MENUS / "panel_votes.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256"><rect x="40" y="16" width="176" height="222" fill="#2b3648" stroke="#38bdf8" stroke-width="2"/></svg>\n'
)

# Register U+F12E (panel_bank) and U+F12F (panel_votes) in default.json + drakescraft:gui
font_path = TP / "assets/minecraft/font/default.json"
font_data = json.loads(font_path.read_text())
provs = [p for p in font_data.get("providers", [])
         if p.get("file") not in ("drakescraft:gui/menus/panel_bank.png", "drakescraft:gui/menus/panel_votes.png")]

insert_idx = len(provs)
for i, p in enumerate(provs):
    if p.get("type") == "ttf":
        insert_idx = i
        break

extra = [
    {"type": "bitmap", "file": "drakescraft:gui/menus/panel_bank.png", "ascent": 29, "height": 256, "chars": ["\uF12E"]},
    {"type": "bitmap", "file": "drakescraft:gui/menus/panel_votes.png", "ascent": 29, "height": 256, "chars": ["\uF12F"]},
]
font_data["providers"] = provs[:insert_idx] + extra + provs[insert_idx:]
font_path.write_text(json.dumps(font_data, indent=2, ensure_ascii=False) + "\n")

gui_fp = TP / "assets/drakescraft/font/gui.json"
gui_fp.write_text(json.dumps({
    "providers": [p for p in font_data["providers"] if str(p.get("file", "")).startswith("drakescraft:gui/")]
}, indent=2, ensure_ascii=False) + "\n")

# 3. Dev config: UltimateShop/menus/main.yml with panel_shop (\uF116)
NEG_48 = "\U000CFFD0"
NEG_209 = "\U000CFF2F"
us_menu_dir = DEV / "plugins/UltimateShop/menus"
us_menu_dir.mkdir(parents=True, exist_ok=True)
us_main = yaml.safe_load((AUDIT / "UltimateShop/menus/main.yml").read_text(errors="replace"))
us_main["title"] = f"&f{NEG_48}\uF116{NEG_209}&b&lTIENDA DRAKESCRAFT"
(us_menu_dir / "main.yml").write_text(yaml.safe_dump(us_main, sort_keys=False, allow_unicode=True))

# 4. Dev config: SBank title snippet
sbank_dir = DEV / "plugins/SBank"
sbank_dir.mkdir(parents=True, exist_ok=True)
(sbank_dir / "gui_title_patch.yml").write_text(yaml.safe_dump({
    "gui": {
        "bank-home-title": f"&f{NEG_48}\uF12E{NEG_209}&6&lBANCO DRAKESCRAFT"
    }
}, sort_keys=False, allow_unicode=True))

# 5. Dev config: DrakesVotes/config.yml (replace obsolete atenea key with artemisa/hefesto)
dv_dir = DEV / "plugins/DrakesVotes"
dv_dir.mkdir(parents=True, exist_ok=True)
dv_txt = (AUDIT / "DrakesVotes/config.yml").read_text(errors="replace")
dv_txt = dv_txt.replace("oraculo givekey %player% atenea 1", "oraculo givekey %player% artemisa 1")
dv_txt = dv_txt.replace("oraculo givekey %player% atenea 2", "oraculo givekey %player% hefesto 1")
(dv_dir / "config.yml").write_text(dv_txt)

# 6. Dev config: DeluxeMenus drakes_votes.yml using panel_votes (\uF12F)
dm_votes = {
    "menu_title": f"&f{NEG_48}\uF12F{NEG_209}&b&lVOTOS &8· &7%world_name%",
    "open_command": ["drakesvotes", "votosgui"],
    "size": 54,
    "open_requirement": {
        "requirements": {
            "not_classic": {"type": "string equals", "input": "%world_name%", "output": "clasico", "invert": True},
            "not_classic_nether": {"type": "string equals", "input": "%world_name%", "output": "clasico_nether", "invert": True},
            "not_classic_end": {"type": "string equals", "input": "%world_name%", "output": "clasico_the_end", "invert": True},
        },
        "deny_commands": ["[message] &cEl menu de votos con recompensas Slimefun no esta disponible en Clasico."]
    },
    "items": {
        "info_streak": {
            "material": "NETHER_STAR", "item_model": "drakescraft:gui_quota_meter", "slot": 4,
            "display_name": "&e&lRecompensas por Votar",
            "lore": [
                "&7Por cada voto: &a+$150 &7+ &b2x Steel Ingot &7+ &6Llave Hercules",
                "&7Racha 7d: &a+$1000 &7+ &6Gold 24K &7+ &eLlave Artemisa",
                "&7Racha 30d: &a+$6000 &7+ &bSynthetic Diamond &7+ &6Llave Zeus"
            ]
        },
        "site_1": {"material": "EMERALD", "item_model": "drakescraft:gui_action_add", "slot": 20, "display_name": "&a&l1. Minerank", "lore": ["&7Clic para recibir enlace en el chat"], "left_click_commands": ["[message] &bVota en Minerank: &fhttps://www.minerank.com/drakescraft/vote"]},
        "site_2": {"material": "EMERALD", "item_model": "drakescraft:gui_action_add", "slot": 21, "display_name": "&a&l2. Minecraft-MP", "lore": ["&7Clic para recibir enlace en el chat"], "left_click_commands": ["[message] &bVota en Minecraft-MP: &fhttps://minecraft-mp.com/server/351633/vote/"]},
        "site_3": {"material": "EMERALD", "item_model": "drakescraft:gui_action_add", "slot": 22, "display_name": "&a&l3. ServidoresDeMinecraft", "lore": ["&7Clic para recibir enlace en el chat"], "left_click_commands": ["[message] &bVota en ServidoresDeMinecraft: &fhttps://servidoresdeminecraft.es/server/status/DAg9fYpz/mc.drakescraft.cl"]},
        "site_4": {"material": "EMERALD", "item_model": "drakescraft:gui_action_add", "slot": 23, "display_name": "&a&l4. TopMinecraftServers", "lore": ["&7Clic para recibir enlace en el chat"], "left_click_commands": ["[message] &bVota en TopMinecraftServers: &fhttps://topminecraftservers.org/server/45114"]},
        "site_5": {"material": "EMERALD", "item_model": "drakescraft:gui_action_add", "slot": 24, "display_name": "&a&l5. MinecraftServers.org", "lore": ["&7Clic para recibir enlace en el chat"], "left_click_commands": ["[message] &bVota en MinecraftServers.org: &fhttps://minecraftservers.org/vote/693662"]},
        "site_6": {"material": "EMERALD", "item_model": "drakescraft:gui_action_add", "slot": 31, "display_name": "&a&l6. PlanetMinecraft", "lore": ["&7Clic para recibir enlace en el chat"], "left_click_commands": ["[message] &bVota en PlanetMinecraft: &fhttps://www.planetminecraft.com/server/drakescraft-7111349/vote/"]},
        "close_btn": {"material": "BARRIER", "item_model": "drakescraft:gui_state_disabled", "slot": 49, "display_name": "&cCerrar", "left_click_commands": ["[close]"]}
    }
}
(DEV / "plugins/DeluxeMenus/gui_menus/drakes_votes.yml").write_text(yaml.safe_dump(dm_votes, sort_keys=False, allow_unicode=True))

print("Generated panel_bank (U+F12E), panel_votes (U+F12F), UltimateShop main.yml, SBank patch, DrakesVotes config & drakes_votes.yml")
