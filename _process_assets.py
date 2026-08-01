# -*- coding: utf-8 -*-
"""Process stone renders into distinct images per Альфастоун category."""
from __future__ import annotations

import os
import re
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.abspath(__file__))
RENDERS_ROOT = os.path.join("d:\\D", "\u0420\u0415\u041d\u0414\u042b \u0432\u0441\u0435")

HUB_FOLDERS = {
    "stoleshnitsy": "stol",
    "podokonniki": "pod",
    "rakoviny": "rak",
    "dushevye": "dus",
    "recepcion": "rec",
    "mebel": "meb",
    "oblicovka": "obl",
    "lestnitsy": "les",
}

# Priority patterns — first match pool wins diversity per category
CATEGORY_PATTERNS: dict[str, list[str]] = {
    "stoleshnitsy": [r"countertop", r"kitchen", r"столеш", r"island"],
    "podokonniki": [r"window[-_]?sill", r"подокон", r"window"],
    "rakoviny": [r"sink(?!.*shower)", r"мойк", r"basin", r"раковин"],
    "dushevye": [r"shower", r"поддон", r"душ"],
    "recepcion": [r"reception", r"ресеп"],
    "mebel": [r"tabletop", r"dining", r"table(?!top)", r"барн", r"мебел"],
    "oblicovka": [r"wall.*panel|panel.*wall|фартук|backsplash|cladding", r"interior_wall|brick_wall"],
    "lestnitsy": [r"stair", r"лестниц", r"ступен"],
}

SLOTS = ["hero", "type1", "type2", "type3", "type4", "type5", "type6", "article", "benefit"] + [
    f"gallery-{i}" for i in range(1, 9)
]


def crop_ratio(im: Image.Image, ratio_w: int = 4, ratio_h: int = 3) -> Image.Image:
    w, h = im.size
    target = ratio_w / ratio_h
    current = w / h
    if current > target:
        nw = int(h * target)
        left = (w - nw) // 2
        box = (left, 0, left + nw, h)
    else:
        nh = int(w / target)
        top = (h - nh) // 2
        box = (0, top, w, top + nh)
    return im.crop(box)


def process_file(path: str, mirror: bool = False, max_w: int = 1400) -> Image.Image:
    im = Image.open(path).convert("RGB")
    if mirror:
        im = ImageOps.mirror(im)
    im = crop_ratio(im)
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    return im


def collect_pool(patterns: list[str]) -> list[str]:
    if not os.path.isdir(RENDERS_ROOT):
        return []
    compiled = [re.compile(p, re.I) for p in patterns]
    seen: set[str] = set()
    pool: list[str] = []
    for dirpath, _, filenames in os.walk(RENDERS_ROOT):
        for fn in filenames:
            if not fn.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
                continue
            if not any(rx.search(fn) for rx in compiled):
                continue
            full = os.path.join(dirpath, fn)
            key = os.path.normcase(full)
            if key in seen:
                continue
            seen.add(key)
            pool.append(full)
    pool.sort()
    return pool


def pick_unique(pool: list[str], used: set[str], count: int) -> list[str]:
    picked: list[str] = []
    for path in pool:
        if path in used:
            continue
        picked.append(path)
        used.add(path)
        if len(picked) >= count:
            break
    # If pool exhausted, allow reuse from this pool with different mirror later
    if len(picked) < count:
        for path in pool:
            if path in picked:
                continue
            picked.append(path)
            if len(picked) >= count:
                break
    return picked


def process_category(folder: str, prefix: str, used: set[str]) -> list[str]:
    out_dir = os.path.join(ROOT, "assets", "img", "content", folder)
    os.makedirs(out_dir, exist_ok=True)
    pool = collect_pool(CATEGORY_PATTERNS[folder])
    print(f"[{folder}] pool={len(pool)}")
    if not pool:
        print("  WARN empty pool")
        return []
    paths = pick_unique(pool, used, len(SLOTS))
    keys: list[str] = []
    for i, slot in enumerate(SLOTS):
        src = paths[i % len(paths)]
        mirror = i % 3 == 2
        slug = f"{prefix}-{slot}"
        out = os.path.join(out_dir, f"{slug}.jpg")
        try:
            im = process_file(src, mirror=mirror)
            im.save(out, "JPEG", quality=88, optimize=True)
            keys.append(slug)
            if slot in ("hero", "type1"):
                print(f"  {slug} <- {os.path.basename(src)[:70]}")
        except Exception as e:
            print("  WARN", slug, e)
    return keys


def main() -> None:
    used: set[str] = set()
    # Process rarer pools first so reception/stairs get their specific files
    order = [
        "recepcion", "lestnitsy", "podokonniki", "dushevye",
        "oblicovka", "mebel", "rakoviny", "stoleshnitsy",
    ]
    for folder in order:
        prefix = HUB_FOLDERS[folder]
        process_category(folder, prefix, used)
    # Verify heroes differ
    import hashlib
    print("\nHero MD5s:")
    for folder, prefix in HUB_FOLDERS.items():
        p = os.path.join(ROOT, "assets", "img", "content", folder, f"{prefix}-hero.jpg")
        if os.path.isfile(p):
            h = hashlib.md5(open(p, "rb").read()).hexdigest()[:10]
            print(f"  {folder}: {h} ({os.path.getsize(p)} b)")


if __name__ == "__main__":
    main()
