#!/usr/bin/env python3
"""1) Restore vanilla appearance for bows, crossbows, shovels, spears, and mace
   (preserving all Slimefun custom_data cases).
   2) Create original 3D pixel-art Aura models for DrakesRankup under assets/drakescraft/models/item/auras/.
"""
import json, pathlib

TP = pathlib.Path("/home/jack/workspace/drakescraft/drakescraft-texture-pack")

EXTRA_TARGETS = (
    "bow", "crossbow", "mace",
    "wooden_shovel", "stone_shovel", "copper_shovel", "iron_shovel", "golden_shovel", "diamond_shovel", "netherite_shovel",
    "wooden_spear", "stone_spear", "copper_spear", "iron_spear", "golden_spear", "diamond_spear", "netherite_spear",
)

def is_extra_target(stem):
    return stem in EXTRA_TARGETS

def strip_to_vanilla_keeping_slimefun(obj, vanilla_model, stripped):
    if isinstance(obj, dict):
        # Preserve Slimefun custom_data select at top level, replace non-Slimefun fallback/gear3d/jackstar
        if obj.get("type") == "minecraft:select" and obj.get("component") == "minecraft:custom_data":
            cases = [c for c in obj.get("cases", []) if "slimefun:slimefun_item" in str(c)]
            if cases:
                obj["cases"] = cases
                obj["fallback"] = {"type": "minecraft:model", "model": f"minecraft:item/{vanilla_model}"}
                stripped.append(vanilla_model)
                return obj
            stripped.append(vanilla_model)
            return {"type": "minecraft:model", "model": f"minecraft:item/{vanilla_model}"}
        m = obj.get("model")
        if isinstance(m, str) and (m.startswith("drakescraft:item/gear3d/") or m.startswith("jackstar:item/1_handheld/")):
            stripped.append(m)
            return {"type": "minecraft:model", "model": f"minecraft:item/{vanilla_model}"}
        for k, v in list(obj.items()):
            obj[k] = strip_to_vanilla_keeping_slimefun(v, vanilla_model, stripped)
        return obj
    elif isinstance(obj, list):
        return [strip_to_vanilla_keeping_slimefun(v, vanilla_model, stripped) for v in obj]
    return obj

roots = [TP] + sorted((TP / "overlays").glob("*"))
restored = []
removed = []

for root in roots:
    if not root.is_dir(): continue
    items_dir = root / "assets/minecraft/items"
    if items_dir.exists():
        for jf in sorted(items_dir.glob("*.json")):
            if is_extra_target(jf.stem):
                data = json.loads(jf.read_text(errors="replace"))
                stripped = []
                new_data = strip_to_vanilla_keeping_slimefun(data, jf.stem, stripped)
                if stripped:
                    jf.write_text(json.dumps(new_data, indent=2, ensure_ascii=False) + "\n")
                    restored.append((str(jf.relative_to(TP)), len(stripped)))

    # Remove gear3d models for shovels/spears/mace
    g3d = root / "assets/drakescraft/models/item/gear3d"
    if g3d.exists():
        for f in sorted(g3d.glob("*.json")):
            if any(t in f.stem for t in ("shovel", "spear", "mace")):
                f.unlink()
                removed.append(str(f.relative_to(TP)))

    # Remove vanilla bow/crossbow/shovel/spear/mace overrides in models/item and textures/item
    mi = root / "assets/minecraft/models/item"
    if mi.exists():
        for f in sorted(mi.glob("*.json")):
            if is_extra_target(f.stem) or f.stem.startswith("bow_") or f.stem.startswith("crossbow_"):
                f.unlink()
                removed.append(str(f.relative_to(TP)))

    ti = root / "assets/minecraft/textures/item"
    if ti.exists():
        for f in sorted(ti.glob("*")):
            if f.is_file() and (is_extra_target(f.stem) or f.stem.startswith("bow") or f.stem.startswith("crossbow")):
                f.unlink()
                removed.append(str(f.relative_to(TP)))

# Create 5 original 3D Rankup Aura models (floating geometric halos/crowns for head/display)
AURAS_DIR = TP / "assets/drakescraft/models/item/auras"
AURAS_DIR.mkdir(parents=True, exist_ok=True)
AURA_TEX_DIR = TP / "assets/drakescraft/textures/item/auras"
AURA_TEX_DIR.mkdir(parents=True, exist_ok=True)

from gen_drakes_gui_pack import PixelGrid, hex_rgba, write_png32

AURAS = {
    "aura_golden_ki": ("#fbbf24", "#fde68a"),
    "aura_shadow_monarch": ("#7c3aed", "#c4b5fd"),
    "aura_cursed_flame": ("#dc2626", "#fca5a5"),
    "aura_divine_silver": ("#38bdf8", "#e0f2fe"),
    "aura_omni_supreme": ("#f59e0b", "#22d3ee"),
}

for name, (c1, c2) in AURAS.items():
    # 16x16 crisp aura rune texture
    g = PixelGrid(16, 16)
    g.box(2, 2, 12, 12, hex_rgba(c1), hex_rgba("#0d1017"), hi=hex_rgba(c2), lo=hex_rgba(c1))
    g.rect(5, 5, 6, 6, hex_rgba(c2))
    write_png32(AURA_TEX_DIR / f"{name}.png", 16, 16, g.buf)

    # 3D floating halo/crown geometry (4 rotated/elevated prism bars above head)
    model = {
        "textures": {"0": f"drakescraft:item/auras/{name}", "particle": f"drakescraft:item/auras/{name}"},
        "elements": [
            {"from": [2, 17, 2], "to": [14, 18.5, 3.5], "faces": {"north": {"uv": [0,0,16,4], "texture": "#0"}, "south": {"uv": [0,0,16,4], "texture": "#0"}, "up": {"uv": [0,0,16,4], "texture": "#0"}, "down": {"uv": [0,0,16,4], "texture": "#0"}}},
            {"from": [2, 17, 12.5], "to": [14, 18.5, 14], "faces": {"north": {"uv": [0,0,16,4], "texture": "#0"}, "south": {"uv": [0,0,16,4], "texture": "#0"}, "up": {"uv": [0,0,16,4], "texture": "#0"}, "down": {"uv": [0,0,16,4], "texture": "#0"}}},
            {"from": [2, 17, 3.5], "to": [3.5, 18.5, 12.5], "faces": {"east": {"uv": [0,0,16,4], "texture": "#0"}, "west": {"uv": [0,0,16,4], "texture": "#0"}, "up": {"uv": [0,0,16,4], "texture": "#0"}, "down": {"uv": [0,0,16,4], "texture": "#0"}}},
            {"from": [12.5, 17, 3.5], "to": [14, 18.5, 12.5], "faces": {"east": {"uv": [0,0,16,4], "texture": "#0"}, "west": {"uv": [0,0,16,4], "texture": "#0"}, "up": {"uv": [0,0,16,4], "texture": "#0"}, "down": {"uv": [0,0,16,4], "texture": "#0"}}},
            {"from": [7, 19.5, 1], "to": [9, 22, 3], "faces": {"north": {"uv": [4,4,12,12], "texture": "#0"}, "south": {"uv": [4,4,12,12], "texture": "#0"}, "east": {"uv": [4,4,12,12], "texture": "#0"}, "west": {"uv": [4,4,12,12], "texture": "#0"}, "up": {"uv": [4,4,12,12], "texture": "#0"}}}
        ],
        "display": {
            "head": {"translation": [0, 6, 0], "scale": [1.35, 1.35, 1.35]},
            "gui": {"rotation": [30, 45, 0], "translation": [0, -2, 0], "scale": [0.7, 0.7, 0.7]}
        }
    }
    (AURAS_DIR / f"{name}.json").write_text(json.dumps(model, indent=2) + "\n")
    (TP / "assets/drakescraft/items" / f"{name}.json").write_text(json.dumps({
        "model": {"type": "minecraft:model", "model": f"drakescraft:item/auras/{name}"}
    }, indent=2) + "\n")

print(f"Restored {len(restored)} bow/crossbow/shovel/spear/mace items/*.json; removed {len(removed)} override files; created {len(AURAS)} 3D Rankup aura models")
