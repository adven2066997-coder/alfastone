# -*- coding: utf-8 -*-
"""Prepare hero assets: knock out black bg on stone-r, fetch kamni + sculpture frames."""
from pathlib import Path
import urllib.request
import ssl

try:
    from PIL import Image
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pillow", "-q"])
    from PIL import Image

root = Path(__file__).resolve().parent
hero = root / "assets" / "img" / "hero"
hero.mkdir(parents=True, exist_ok=True)

# 1) Make stone-r transparent (knock out near-black)
src = Image.open(hero / "stone-r.png").convert("RGBA")
pixels = src.load()
w, h = src.size
for y in range(h):
    for x in range(w):
        r, g, b, a = pixels[x, y]
        # near-black background
        if r < 18 and g < 18 and b < 18:
            pixels[x, y] = (r, g, b, 0)
        elif r < 40 and g < 40 and b < 40:
            # soft edge
            soft = max(0, min(255, int((max(r, g, b) - 18) * (255 / 22))))
            pixels[x, y] = (r, g, b, soft)
out = hero / "stone-r.png"
src.save(out, "PNG")
print("saved transparent", out, src.size)

# 2) Download graviton frames + kamni if missing
ctx = ssl.create_default_context()
assets = {
    "sculpt-1.webp": "https://static.tildacdn.com/tild3537-3861-4632-b766-373335343635/1_1.webp",
    "sculpt-2.webp": "https://static.tildacdn.com/tild3533-3437-4434-a637-303339313735/2_1.webp",
    "sculpt-3.webp": "https://static.tildacdn.com/tild3664-3361-4662-a338-616235303966/3.webp",
    "sculpt-4.webp": "https://static.tildacdn.com/tild6165-3338-4763-a531-343432633933/4.webp",
    "sculpt-derevo.webp": "https://static.tildacdn.com/tild3737-3465-4863-b037-646439306661/derevo.webp",
}

# kamni from local html
html = (root / "assets/design-ref/graviton-home.html").read_text(encoding="utf-8", errors="ignore")
import re
m = re.search(r"1754519499336[\s\S]{0,2500}?src=['\"]([^'\"]+)", html)
if not m:
    m = re.search(r"kamni[^\"']*['\"]|(tild[^\"']*kamni[^\"']*)", html, re.I)
if m:
    assets["kamni.webp"] = m.group(1)
    print("kamni url", m.group(1))
else:
    # try imgfield
    m = re.search(r"imgfield='tn_img_1754519499336'[\s\S]{0,200}?src=['\"]([^'\"]+)", html)
    if m:
        assets["kamni.webp"] = m.group(1)
        print("kamni url2", m.group(1))
    else:
        print("kamni not found in html, searching...")
        for mm in re.finditer(r"src=['\"]([^'\"]*kamni[^'\"]*)['\"]", html, re.I):
            print(" ", mm.group(1))
        for mm in re.finditer(r"src=['\"]([^'\"]*(?:stone|rock|pebb)[^'\"]*)['\"]", html, re.I):
            print(" rockish", mm.group(1)[-80:])

for name, url in assets.items():
    dest = hero / name
    if dest.exists() and dest.stat().st_size > 1000:
        print("skip", name)
        continue
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, context=ctx, timeout=60) as r:
            dest.write_bytes(r.read())
        print("dl", name, dest.stat().st_size)
    except Exception as e:
        print("FAIL", name, e)

print("done")
