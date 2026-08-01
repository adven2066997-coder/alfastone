# -*- coding: utf-8 -*-
"""Download graviton design fonts + prepare Alpha hero slides locally."""
import os
import shutil
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(ROOT, "assets", "fonts")
HERO = os.path.join(ROOT, "assets", "img", "hero")
os.makedirs(FONTS, exist_ok=True)
os.makedirs(HERO, exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0"}


def fetch(url, dest):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    open(dest, "wb").write(data)
    print("ok", dest, len(data))


# HelveticaNeue from graviton/tilda (design fonts only)
FONT_FILES = [
    ("HelveticaNeue-Light.woff", "https://static.tildacdn.com/tild3639-3564-4431-b230-373365363637/try-grtsk-mega-bold.woff"),
    ("HelveticaNeue.woff", "https://static.tildacdn.com/tild3933-3262-4562-b035-356461366132/HelveticaNeue.woff"),
    ("HelveticaNeue-Medium.woff", "https://static.tildacdn.com/tild6563-3866-4263-b566-663539383630/HelveticaNeue-Medium.woff"),
    ("HelveticaNeue-Bold.woff", "https://static.tildacdn.com/tild3063-3035-4536-a337-656132343363/HelveticaNeue-Medium.woff"),
]

for name, url in FONT_FILES:
    dest = os.path.join(FONTS, name)
    if not os.path.isfile(dest) or os.path.getsize(dest) < 1000:
        try:
            fetch(url, dest)
        except Exception as e:
            print("font fail", name, e)

# Copy Alpha product heroes into local hero slides (Alpha content, not graviton)
MAP = [
    ("slide-1.jpg", "assets/img/content/stoleshnitsy/stol-hero.jpg"),
    ("slide-2.jpg", "assets/img/content/rakoviny/rak-hero.jpg"),
    ("slide-3.jpg", "assets/img/content/recepcion/rec-hero.jpg"),
]
for dest_name, src_rel in MAP:
    src = os.path.join(ROOT, src_rel.replace("/", os.sep))
    dest = os.path.join(HERO, dest_name)
    if os.path.isfile(src):
        shutil.copy2(src, dest)
        print("hero copy", dest_name, os.path.getsize(dest))
    else:
        # fallback gallery
        alt = src.replace("-hero.jpg", "-gallery-1.jpg")
        if os.path.isfile(alt):
            shutil.copy2(alt, dest)
            print("hero alt", dest_name)
        else:
            print("MISSING", src)

print("done")
