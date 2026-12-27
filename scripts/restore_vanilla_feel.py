#!/usr/bin/env python3
"""Restore vanilla block sounds and container GUIs, and drop audio that no event can play.

Usage: restore_vanilla_feel.py IN.zip OUT.zip --vanilla-index 32.json [--drop-namespace drakescraft]

- Removes every `block.*` override and the tool-on-block events, so mining, placing, stepping,
  doors and chests use the vanilla sounds again.
- Pack files that shadow a vanilla file by path are moved to `sounds/drakes/`, otherwise the
  vanilla event would still play the pack clip. Rain is the only intentional path override.
- Drops the recoloured container GUIs (broken frames, mixed themes) so chests, furnaces and plugin
  menus fall back to vanilla. The custom player inventory and creative tabs stay.
- With --vanilla-jar (26.2), fixes the plain bed and concrete powder items: beds get the 26.2 model in
  an overlay for resource format 88+, and powders point at the block model that exists.
- Deletes .ogg files that no sounds.json references. Other namespaces are left untouched.
"""
import argparse
import json
import re
import zipfile

DROP = re.compile(r"^(block\..*|item\.(axe|hoe|shovel)\..*)$")
GUI = re.compile(r"^assets/minecraft/(textures/gui/container/(?!inventory\.png)[^/]+\.png|optifine/gui/container/.*)$")
KEEP_SHADOW = "ambient/weather/"
MC = "assets/minecraft/sounds.json"


def name_of(sound):
    return sound if isinstance(sound, str) else sound["name"]


def path_of(name):
    ns, _, rest = name.rpartition(":")
    return f"assets/{ns or 'minecraft'}/sounds/{rest}.ogg"


BED = re.compile(r"^assets/minecraft/items/(\w+)_bed\.json$")
POWDER = re.compile(r"minecraft:item/(\w+_concrete_powder)(?=\")")
BED_OVERLAY = "overlay_26_2"


def modern_bed(node, vanilla_model):
    """Replace the `minecraft:bed` special model, which 26.2 no longer knows."""
    if isinstance(node, dict):
        if node.get("type") == "minecraft:special" and node.get("model", {}).get("type") == "minecraft:bed":
            return vanilla_model
        return {k: modern_bed(v, vanilla_model) for k, v in node.items()}
    if isinstance(node, list):
        return [modern_bed(v, vanilla_model) for v in node]
    return node


def fix_items(src, names, jar):
    """Return {path: text} for the item files that do not render in 26.2."""
    van, out, have = zipfile.ZipFile(jar), {}, set(names)
    for n in names:
        if BED.match(n):
            doc = json.loads(src.read(n))
            fixed = modern_bed(doc, json.loads(van.read(n))["model"])
            assert fixed != doc, n
            out[f"{BED_OVERLAY}/{n}"] = json.dumps(fixed, ensure_ascii=False)
        elif n.startswith("assets/minecraft/items/") and n.endswith("_concrete_powder.json"):
            text = src.read(n).decode()
            fixed = POWDER.sub(lambda m: m[0] if f"assets/minecraft/models/item/{m[1]}.json" in have
                               else f"minecraft:block/{m[1]}", text)
            if fixed != text:
                out[n] = fixed
    if any(k.startswith(BED_OVERLAY) for k in out):
        meta = json.loads(src.read("pack.mcmeta"))
        meta["overlays"]["entries"].append({"directory": BED_OVERLAY, "formats": {"min_inclusive": 88, "max_inclusive": 500},
                                            "min_format": [88, 0], "max_format": [500, 0]})
        out["pack.mcmeta"] = json.dumps(meta, ensure_ascii=False, indent=2)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--vanilla-index", required=True)
    ap.add_argument("--drop-namespace", action="append", default=[],
                    help="namespace whose sounds.json is unused by any plugin or datapack")
    ap.add_argument("--vanilla-jar", help="26.2 client jar, to repair bed and concrete powder items")
    a = ap.parse_args()
    vanilla = {"assets/" + k for k in json.load(open(a.vanilla_index))["objects"]}
    src = zipfile.ZipFile(a.src)
    names = src.namelist()
    skip = {f"assets/{ns}/sounds.json" for ns in a.drop_namespace}
    docs = {n: json.loads(src.read(n)) for n in names if n.endswith("/sounds.json") and n not in skip}

    events = docs[MC]
    dropped = [e for e in events if DROP.match(e)]
    for e in dropped:
        del events[e]

    moved = {}
    for doc in docs.values():
        for ev in doc.values():
            for i, s in enumerate(ev.get("sounds", [])):
                if isinstance(s, dict) and s.get("type") == "event":
                    continue
                n = name_of(s)
                p = path_of(n)
                if p in names and p in vanilla and KEEP_SHADOW not in p:
                    new = "drakes/" + n.rpartition(":")[2]
                    moved[p] = path_of(new)
                    ev["sounds"][i] = new if isinstance(s, str) else {**s, "name": new}

    used = {path_of(name_of(s)) for d in docs.values() for ev in d.values() for s in ev.get("sounds", [])
            if not (isinstance(s, dict) and s.get("type") == "event")}
    items = fix_items(src, names, a.vanilla_jar) if a.vanilla_jar else {}
    removed = 0
    with zipfile.ZipFile(a.dst, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as out:
        for info in src.infolist():
            n = info.filename
            if n in skip or n in items or GUI.match(n):
                continue
            if n.endswith(".ogg"):
                target = moved.get(n, n)
                if target not in used:
                    removed += 1
                    continue
                out.writestr(target, src.read(n))
            elif n in docs:
                out.writestr(n, json.dumps(docs[n], ensure_ascii=False, separators=(",", ":")))
            else:
                out.writestr(info, src.read(n), compress_type=info.compress_type, compresslevel=9)
        for n, text in items.items():
            out.writestr(n, text)
    out_names = set(zipfile.ZipFile(a.dst).namelist())
    missing = [p for p in used if p not in out_names and p not in vanilla]
    assert not missing, f"broken references: {missing[:5]}"
    print(f"events dropped: {len(dropped)}, kept: {len(events)}; files removed: {removed}, moved: {len(moved)}, items fixed: {len(items)}")


if __name__ == "__main__":
    main()
