#!/usr/bin/env python3
"""Give every Slimefun item of the server a picture in a finished resource pack.

An item counts as mapped only if the file of its real material has a case for its id in every client version, because an
overlay file replaces the base file completely. For each unmapped item the first source that has a picture wins:

  hidden    the pack maps it in one version of the file (base or overlay) but not in another
  public    Slimefun-Texture-Drake maps it (the model, its parents and its textures are copied)
  existing  the pack already ships a model with that name and no item uses it
  block     MiniBlocks: the vanilla model of the block, drawn small
  drawn     scripts/slimefun_art/*.py: original SVG, exported to PNG 128x128
  name      only a case by display name exists: the same model is also mapped by id

FoxyMachines ghost blocks are left alone on purpose: they must look like the block they imitate.

Usage: complete_slimefun_mapping.py --base t2-v54.zip --public public.zip --dump slimefun-dump.json.gz
                                    --client 1.21.11.jar --png DIR --out t2-v55.zip [--report report.json]
Export the PNG files first: complete_slimefun_mapping.py --export-svg DIR, then any SVG converter.
"""
import argparse
import collections
import gzip
import hashlib
import importlib
import json
import re
import sys
import zipfile
from pathlib import Path

KEY = "slimefun:slimefun_item"
ITEMS = "assets/minecraft/items/"
SAME = {"fuel_tank_2": "fuel_tank_mk2", "cooling_unit_1": "cooling_unit_machine", "cooling_unit_2": "cooling_unit_machine_2",
        "cooling_unit_3": "cooling_unit_machine_3", "hotbar_pet_ender_man": "hotbar_pet_enderman", "gn_perfect_apple_cider": "gn_apple_cider"}
NEWER = [{"id": "LEAD_LINED_CHEST", "name": "Lead-Lined Chest", "addon": "Slimefun", "class": "LeadLinedChest", "material": "BARREL"}]   # not in the dump yet
ART = ("food", "creatures", "tech")
CREDITS = {"DrakesCraft Labs": "https://github.com/SlimefunNewHorizons", "JackStar6677-1": "https://github.com/JackStar6677-1"}


def full(ref):
    return ref if ":" in ref else "minecraft:" + ref


def path(ref, kind, ext):
    space, name = full(ref).split(":", 1)
    return f"assets/{space}/{kind}/{name}.{ext}"


def drawings():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    ready = [f for f in ART if (Path(__file__).resolve().parent / "slimefun_art" / f"{f}.py").exists()]
    return {i: (family, svg) for family in ready for i, svg in importlib.import_module(f"slimefun_art.{family}").draw().items()}


class Pack:
    """A resource pack zip as each client version sees it: the last active overlay that has the file wins."""

    def __init__(self, file):
        self.zip = zipfile.ZipFile(file)
        self.names = set(self.zip.namelist())
        self.meta = json.loads(self.zip.read("pack.mcmeta"))
        self.overlays = [(e["directory"], e["formats"]["min_inclusive"], e["formats"]["max_inclusive"])
                         for e in self.meta.get("overlays", {}).get("entries", [])]

    def find(self, name, fmt):
        for folder, low, high in reversed(self.overlays):
            if low <= fmt <= high and f"{folder}/{name}" in self.names:
                return f"{folder}/{name}"
        return name if name in self.names else None

    def json(self, name):
        return json.loads(self.zip.read(name))


def text(o):
    if isinstance(o, dict):
        return o.get("text", "") + "".join(map(text, o.get("extra", [])))
    return "".join(map(text, o)) if isinstance(o, list) else o if isinstance(o, str) else ""


def cases(doc):
    """-> {id: model}, {display name: model} of one item definition; the first case wins, as in the client."""
    by_id, by_name = {}, {}

    def walk(o):
        if isinstance(o, dict):
            named = "custom_name" in str(o.get("component"))
            for c in o.get("cases") or []:
                when = c.get("when")
                for w in when if isinstance(when, list) and not named else [when]:
                    if isinstance(w, dict) and isinstance(w.get("PublicBukkitValues"), dict):
                        if i := w["PublicBukkitValues"].get(KEY):
                            by_id.setdefault(i, c["model"])
                    elif named:
                        by_name.setdefault(text(w).strip(), c["model"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(doc)
    return by_id, by_name


def id_select(node):
    """The select by custom_data at the top of a definition (inside range_dispatch entry 0 too), or None."""
    if node.get("type", "").endswith("range_dispatch") and node.get("entries"):
        node = node["entries"][0]["model"]
    return node if node.get("type", "").endswith("select") and node.get("component") == "minecraft:custom_data" else None


def add_cases(doc, new):
    select = id_select(doc["model"])
    if select is None:
        select = {"type": "minecraft:select", "property": "minecraft:component", "component": "minecraft:custom_data",
                  "cases": [], "fallback": doc["model"]}
        doc["model"] = select
    select["cases"] += [{"when": {"PublicBukkitValues": {KEY: i}}, "model": new[i]} for i in sorted(new)]


def model_refs(node):
    if isinstance(node, dict):
        for k, v in node.items():
            if k in ("model", "base") and isinstance(v, str):
                yield full(v)
            else:
                yield from model_refs(v)
    elif isinstance(node, list):
        for v in node:
            yield from model_refs(v)


def mini_block(client, block):
    """-> a model that draws the vanilla block at about half size, and the vanilla definition node that will use it."""
    if f"{ITEMS}{block}.json" not in client:
        return None
    node = json.loads(client[f"{ITEMS}{block}.json"])["model"]
    while "model" not in node and "base" not in node:   # a block with several states: its default look
        node = node.get("fallback") or node.get("on_false")
    first = parent = node.get("base") or node["model"]
    while parent and not parent.endswith(("builtin/generated", "item/generated")):
        parent = json.loads(client.get(path(parent, "models", "json"), b"{}")).get("parent")
    flat = bool(parent)
    size = {"gui": .8 if flat else .42, "ground": .3 if flat else .16, "fixed": .6 if flat else .33, "hand": .4 if flat else .24}
    turn = [0, 0, 0] if flat else [30, 225, 0]
    display = {"gui": {"rotation": turn, "scale": [size["gui"]] * 3},
               "ground": {"translation": [0, 2, 0], "scale": [size["ground"]] * 3},
               "fixed": {"rotation": [0, 180, 0] if flat else [0, 0, 0], "scale": [size["fixed"]] * 3}}
    for hand in ("thirdperson_righthand", "thirdperson_lefthand"):
        display[hand] = {"rotation": [0, 0, 0] if flat else [75, 45, 0], "translation": [0, 3, 1], "scale": [size["hand"]] * 3}
    for hand in ("firstperson_righthand", "firstperson_lefthand"):
        display[hand] = {"rotation": [0, -90, 25] if flat else [0, 45, 0], "translation": [1, 3, 1], "scale": [size["hand"] * 1.2] * 3}
    return {"parent": first, "display": display}, node


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--export-svg", type=Path)
    for name in ("base", "public", "dump", "client", "png", "out", "report"):
        ap.add_argument("--" + name, type=Path)
    a = ap.parse_args()
    art = drawings()
    if a.export_svg:
        for i, (family, svg) in art.items():
            f = a.export_svg / family / f"{i.lower()}.svg"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(svg, encoding="utf-8", newline="\n")
        return print("svg", len(art))

    pack, public = Pack(a.base), Pack(a.public)
    with zipfile.ZipFile(a.client) as z:
        client = {n: z.read(n) for n in z.namelist() if n.startswith((ITEMS, "assets/minecraft/models/")) and n.endswith(".json")}
    items = [i for i in json.loads(gzip.open(a.dump).read())["items"] if not i["id"].startswith("_UI_")]
    items += [n for n in NEWER if all(n["id"] != i["id"] for i in items)]
    by_material = collections.defaultdict(list)
    for i in items:
        by_material[i["material"].lower()].append(i)
    spare = {}
    for n in sorted(pack.names):   # models of this pack by file name; the numbered folders and drakes_* are the item art
        if m := re.fullmatch(r"assets/minecraft/models/(slimefun/(?:\d+_\w+|drakes_\w+)/(?:.+/)?([^/]+))\.json", n):
            spare.setdefault(m[2], m[1])
    for n in sorted(pack.names):
        if m := re.fullmatch(r"assets/(exotic_garden|cultivation)/models/((?:.+/)?([^/]+))\.json", n):
            spare.setdefault(m[3], f"{m[1]}:{m[2]}")

    changed, count, addons, left, seen = {}, collections.Counter(), collections.defaultdict(collections.Counter), [], {}

    def copy_public(ref, fmt):
        """Copy a public model with its parents and textures unless this pack or the vanilla client has it."""
        name = path(ref, "models", "json")
        if name in pack.names or name in changed:
            return True
        src = public.find(name, fmt)
        if not src:
            return name in client
        changed[name] = public.zip.read(src)
        doc = json.loads(changed[name])
        for t in (doc.get("textures") or {}).values():
            t = t if isinstance(t, str) else t.get("sprite", "#")
            tex = path(t, "textures", "png") if not t.startswith("#") else ""
            for f in (tex, tex + ".mcmeta"):
                if tex and f not in pack.names and (s := public.find(f, fmt)):
                    changed.setdefault(f, public.zip.read(s))
        return copy_public(doc["parent"], fmt) if doc.get("parent") and "builtin/" not in doc["parent"] else True

    def picture(item, fmt, variants, names):
        """-> (source, model node) for one item."""
        i, low = item["id"], item["id"].lower()
        for ids in variants:
            if i in ids:
                return "hidden", ids[i]
        src = public.find(f"{ITEMS}{item['material'].lower()}.json", max(fmt, 55))
        if src:
            node = public_cases.setdefault(src, cases(public.json(src))[0]).get(i)
            if node and all([copy_public(r, max(fmt, 55)) for r in model_refs(node)]):
                return "public", node
        if ref := next((spare[n] for n in (low, SAME.get(low), re.sub(r"^(clt|av)_", "", low)) if n in spare), None):
            return "existing", {"type": "minecraft:model", "model": ref}
        if i.endswith("MINIBLOCK") and (mini := mini_block(client, low[:-9])):
            ref = f"slimefun/drakes_mini/{low[:-9]}"
            changed[path(ref, "models", "json")] = json.dumps(mini[0], separators=(",", ":")).encode()
            return "block", {**mini[1], "base" if "base" in mini[1] else "model": ref}
        if i in art:
            png = a.png / art[i][0] / f"{low}.png"
            data = png.read_bytes()
            ref = seen.setdefault(hashlib.md5(data).hexdigest(), f"slimefun/drakes_art/{art[i][0]}/{low}")
            tex = "slimefun:item/" + ref.split("/", 1)[1]
            changed[path(tex, "textures", "png")] = data
            changed[path(ref, "models", "json")] = json.dumps({"parent": "item/generated", "textures": {"layer0": tex}}, separators=(",", ":")).encode()
            return "drawn", {"type": "minecraft:model", "model": ref}
        if (name := item["name"].strip()) in names:
            return "name", names[name]
        return None

    public_cases = {}
    for material, group in sorted(by_material.items()):
        name = f"{ITEMS}{material}.json"
        files = [n for n in [name] + [f"{d}/{name}" for d, _, _ in pack.overlays] if n in pack.names]
        docs = {n: pack.json(n) for n in files}
        if not files:
            if name not in client:
                left += [i["id"] for i in group if not i["class"].endswith("GhostBlock")]
                continue
            docs = {name: json.loads(client[name])}
        found = {n: cases(d) for n, d in docs.items()}
        for n, doc in docs.items():
            fmt = next((low for d, low, _ in pack.overlays if n.startswith(d + "/")), 46)
            new = {}
            for item in group:
                i = item["id"]
                if i in found[n][0] or item["class"].endswith("GhostBlock"):
                    continue
                got = picture(item, fmt, [found[o][0] for o in docs if o != n], found[n][1])
                if got:
                    new[i] = got[1]
                if n == list(docs)[-1]:   # the newest clients read this file
                    count[got[0] if got else "none"] += 1
                    addons[item["addon"]][got[0] if got else "none"] += 1
                    if not got:
                        left.append(i)
            if new:
                add_cases(doc, new)
                changed[n] = (json.dumps(doc, ensure_ascii=False, separators=(",", ":")) + "\n").encode()

    meta = pack.meta
    meta["Credits"] = {**CREDITS, **{k: v for k, v in meta.get("Credits", {}).items() if k not in CREDITS}}
    changed["pack.mcmeta"] = (json.dumps(meta, ensure_ascii=False, indent=2) + "\n").encode()
    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for info in pack.zip.infolist():
            z.writestr(zipfile.ZipInfo(info.filename, (2026, 1, 1, 0, 0, 0)), changed.pop(info.filename, None) or pack.zip.read(info),
                       zipfile.ZIP_DEFLATED)
        for n in sorted(changed):
            z.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), changed[n], zipfile.ZIP_DEFLATED)
    report = {"items": len(items), "added": dict(count), "by_addon": {k: dict(v) for k, v in sorted(addons.items())}, "without_picture": sorted(left),
              "size": a.out.stat().st_size, "sha1": hashlib.sha1(a.out.read_bytes()).hexdigest()}
    if a.report:
        a.report.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8", newline="\n")
    print({k: v for k, v in report.items() if k != "by_addon"})


if __name__ == "__main__":
    main()
