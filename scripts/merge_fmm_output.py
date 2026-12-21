#!/usr/bin/env python3
"""Merge the FreeMinecraftModels output pack into this repository.

Usage: python3 scripts/merge_fmm_output.py <output.zip> [--apply]

Only assets outside the `minecraft` namespace are copied. Files under
assets/minecraft/ are listed and left for a manual merge, so existing
DrakesCraft overrides are never replaced. Without --apply it only reports.
"""
import pathlib
import sys
import zipfile


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    root = pathlib.Path(__file__).resolve().parent.parent
    apply = "--apply" in sys.argv[2:]
    new, changed, manual = 0, [], []
    with zipfile.ZipFile(sys.argv[1]) as pack:
        for info in pack.infolist():
            parts = pathlib.PurePosixPath(info.filename).parts
            if info.is_dir() or len(parts) < 3 or parts[0] != "assets" or ".." in parts:
                continue
            if parts[1] == "minecraft":
                manual.append(info.filename)
                continue
            target = root.joinpath(*parts)
            data = pack.read(info)
            if target.exists():
                if target.read_bytes() == data:
                    continue
                changed.append(info.filename)
            else:
                new += 1
            if apply:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
    print(f"{'applied' if apply else 'dry run'}: {new} new, {len(changed)} changed, {len(manual)} need manual review")
    for name in changed[:20]:
        print("changed", name)
    for name in manual[:40]:
        print("manual", name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
