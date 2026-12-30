#!/usr/bin/env python3
"""Check a finished pack: in every client version, each Slimefun item has a case by id in the file of its material, and each
model, parent and texture behind it exists. Exit code 1 if anything is missing.

Usage: check_slimefun_mapping.py --pack t2-v55.zip --dump slimefun-dump.json.gz --client 26.2.jar
"""
import argparse
import collections
import gzip
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

from complete_slimefun_mapping import ITEMS, NEWER, Pack, cases, full, model_refs, path

# model paths drawn by DrakesCraft; the rest comes from the artists named in pack.mcmeta
OURS = re.compile(r"slimefun/drakes_(proc|heads|art)/")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("pack", "dump", "client"):
        ap.add_argument("--" + name, type=Path, required=True)
    ap.add_argument("--authors", action="store_true", help="count who drew the picture of each item (newest client)")
    a = ap.parse_args()
    pack = Pack(a.pack)
    vanilla = set(zipfile.ZipFile(a.client).namelist())
    items = [i for i in json.loads(gzip.open(a.dump).read())["items"] if not i["id"].startswith("_UI_")] + NEWER
    items = [i for i in items if not i["class"].endswith("GhostBlock")]
    formats = sorted({46, *(low for _, low, _ in pack.overlays), max(low for _, low, _ in pack.overlays) + 9})
    failed = 0
    for fmt in formats:
        problems, checked, files, who = collections.defaultdict(set), {}, {}, collections.Counter()

        def sound(ref, trail=()):
            if ref in trail:
                return "parent loop"
            if ref in checked or "builtin/" in ref:
                return checked.get(ref)
            name = path(ref, "models", "json")
            f = pack.find(name, fmt)
            why = None if f or name in vanilla else "no model"
            if f:
                doc = pack.json(f)
                for t in (doc.get("textures") or {}).values():
                    t = t if isinstance(t, str) else t.get("sprite", "#")
                    if t.startswith("#"):
                        continue
                    tex = path(t, "textures", "png")
                    g = pack.find(tex, fmt)
                    if not g and tex not in vanilla:
                        why = "no texture " + t
                    elif g and pack.zip.read(g)[:8] != b"\x89PNG\r\n\x1a\n":
                        why = "bad PNG " + t
                    elif g and not pack.find(tex + ".mcmeta", fmt):
                        w, h = struct.unpack(">II", pack.zip.read(g)[16:24])
                        if w != h and "drakes_art" in t:
                            why = "not square " + t
                if not why and doc.get("parent"):
                    why = sound(full(doc["parent"]), (*trail, ref))
            checked[ref] = why
            return why

        for i in items:
            name = f"{ITEMS}{i['material'].lower()}.json"
            if name not in files:
                f = pack.find(name, fmt)
                files[name] = cases(pack.json(f))[0] if f else {}
            node = files[name].get(i["id"])
            if node is None:
                problems["no case for the id"].add(i["id"])
                continue
            refs = list(model_refs(node))
            for ref in refs:
                if why := sound(ref):
                    problems[why].add(i["id"])
            r = refs[0] if refs else ""
            who["DrakesCraft" if OURS.search(r) else "vanilla block" if "drakes_mini" in r or r.startswith(("minecraft:item/", "minecraft:block/")) else "other artists"] += 1
        print("format", fmt, "items", len(items), "ok" if not problems else {k: (len(v), sorted(v)[:4]) for k, v in problems.items()})
        failed |= bool(problems)
    if a.authors:
        print(dict(who))
    sys.exit(failed)


if __name__ == "__main__":
    main()
