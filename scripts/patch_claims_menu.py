#!/usr/bin/env python3
"""Repair the ProtectionStones claim menu in a built pack.

Usage: patch_claims_menu.py IN.zip OUT.zip

- ProtectionStones jars up to 95fb6a6 build the title with U+DFFD0 and U+DFF2F (wrong surrogates of
  U+CFFD0 and U+CFF2F), which no font defines. Map them so the panel lines up without a new jar.
- Copy the redrawn panel_*.png files from this repository.
"""
import json
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = "assets/minecraft/font/default.json"
PANELS = "assets/drakescraft/textures/gui/menus/panel_"
ALIASES = {"\U000dffd0": -48, "\U000dff2f": -201}

src = zipfile.ZipFile(sys.argv[1])
font = json.loads(src.read(FONT))
assert not any(c in p.get("advances", {}) for p in font["providers"] for c in ALIASES), "already patched"
font["providers"].insert(0, {"type": "space", "advances": ALIASES})
with zipfile.ZipFile(sys.argv[2], "w") as out:
    for info in src.infolist():
        data = src.read(info)
        if info.filename == FONT:
            data = json.dumps(font).encode()
        elif info.filename.startswith(PANELS) and info.filename.endswith(".png"):
            data = (ROOT / info.filename).read_bytes()
        out.writestr(info, data, compress_type=info.compress_type, compresslevel=9)
