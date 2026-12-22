#!/usr/bin/env python3
"""Merge EliteMobs and FreeMinecraftModels assets into a published client pack.

Usage: python3 -I merge_elitemobs_pack.py <base.zip> <fmm_output.zip> <elitemobs_resource_pack_dir> <out.zip>

Base files always win. In assets/minecraft only atlases, the default font and
sounds/custom are merged. Glyphs already used by the base pack are dropped from
the added fonts, and vanilla model or HUD overrides are never copied.
"""
import json
import pathlib
import struct
import sys
import zipfile

FONT = "assets/minecraft/font/default.json"
ATLASES = {"assets/minecraft/atlases/blocks.json", "assets/minecraft/atlases/gui.json"}


def glyphs(provider):
    return {c for row in provider.get("chars", []) for c in row if c != "\0"} | set(provider.get("advances", {}))


def main():
    base_path, fmm_path, em_dir, out_path = sys.argv[1:5]
    base = zipfile.ZipFile(base_path)
    have = set(base.namelist())
    layers = []
    with zipfile.ZipFile(fmm_path) as z:
        layers.append({n: z.read(n) for n in z.namelist() if not n.endswith("/")})
    for d in sorted(pathlib.Path(em_dir).iterdir()):
        layers.append({p.relative_to(d).as_posix(): p.read_bytes() for p in d.rglob("*") if p.is_file()})

    merged = {n: json.loads(base.read(n)) for n in ATLASES | {FONT}}
    used = set().union(*(glyphs(p) for p in merged[FONT]["providers"]))
    added, sounds, skipped, dropped = {}, {}, [], set()
    for layer in layers:
        for name, data in layer.items():
            parts = name.split("/")
            if parts[0] != "assets":
                continue
            if name in ATLASES:
                sources = merged[name]["sources"]
                sources += [s for s in json.loads(data)["sources"] if s not in sources]
            elif name == FONT:
                fresh = set()
                for p in json.loads(data)["providers"]:
                    if p["type"] == "reference":
                        continue
                    clash = glyphs(p) & used
                    dropped |= clash
                    if "advances" in p:
                        p["advances"] = {k: v for k, v in p["advances"].items() if k not in clash}
                    if "chars" in p:
                        p["chars"] = ["".join("\0" if c in clash else c for c in row) for row in p["chars"]]
                    if glyphs(p):
                        merged[FONT]["providers"].append(p)
                        fresh |= glyphs(p)
                used |= fresh
            elif parts[1] == "minecraft" and parts[2:4] != ["sounds", "custom"]:
                skipped.append(name)
            elif name.endswith("/sounds.json"):
                sounds.setdefault(name, {}).update(json.loads(data))
            elif name in have:
                skipped.append(name)
            else:
                added.setdefault(name, data)
    for name, value in sounds.items():
        if name in have:
            value = {**value, **json.loads(base.read(name))}
        merged[name] = value

    small = []
    for name, data in added.items():
        if name.endswith((".json", ".mcmeta")):
            json.loads(data)
        if name.endswith(".png"):
            assert data[:8] == b"\x89PNG\r\n\x1a\n", name
            w, h = struct.unpack(">II", data[16:24])
            if (w % 16 or h % 16) and "/entity/" in name:
                small.append((name, w, h))
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as out:
        for info in base.infolist():
            if info.filename not in merged:
                out.writestr(info, base.read(info), compress_type=info.compress_type)
        for name, value in sorted(merged.items()):
            out.writestr(name, json.dumps(value, ensure_ascii=True, separators=(",", ":")))
        for name, data in sorted(added.items()):
            out.writestr(name, data)
    print(f"added {len(added)}, merged {len(merged)}, skipped {len(skipped)}, dropped glyphs {len(dropped)}")
    print("sizes not multiple of 16:", small)


if __name__ == "__main__":
    main()
