# -*- coding: utf-8 -*-
"""Parse graviton first-screen structure: menu, hero, colors, fonts from saved HTML/CSS."""
import os
import re
import json

ROOT = r"C:\Users\user\Desktop\CURSOR\Альфастоун\сайт-graviton-skin"
REF = os.path.join(ROOT, "assets", "design-ref")
html = open(os.path.join(REF, "graviton-home.html"), encoding="utf-8").read()
css = open(os.path.join(REF, "combined.css"), encoding="utf-8").read()

# First records / menu-ish
# Find t-menu / t450 / header blocks
for key in ["t450", "t282", "t228", "t396", "menu", "header", "slider", "owl"]:
    print(key, html.lower().count(key))

# Extract inline styles with rgba transparency and gray
rgba = sorted(set(re.findall(r"rgba?\([^)]+\)", html + css)))
print("RGBA sample:")
for r in rgba:
    if "255,255,255" in r.replace(" ", "") or "0,0,0" in r.replace(" ", "") or "188,199,207" in r.replace(" ", ""):
        print(" ", r)

# Find font-face / @font
faces = re.findall(r"@font-face\s*\{[^}]+\}", css, re.I)
print("font-face", len(faces))
for f in faces[:5]:
    print(f[:200])

# Montserrat / HelveticaNeue usage in page CSS (tilda blocks)
for fam in ["Montserrat", "HelveticaNeue", "tfutura", "Futura"]:
    print(fam, (html + css).count(fam))

# First screen images: look near beginning of body for background images
# tilda zero blocks often have data-original / background-image
bgs = re.findall(r'background-image:\s*url\(([^)]+)\)', html[:200000], re.I)
print("early BGs", len(bgs))
for b in bgs[:30]:
    print(" ", b.strip("\"'")[:160])

# Look for menu button styles - often white translucent pills
# Extract first ~80k of meaningful structure: class names for menu
menu_bits = re.findall(r'class="([^"]*(?:menu|burger|nav|header)[^"]*)"', html[:150000], re.I)
print("menu classes", menu_bits[:40])

# Color freqs in page CSS for #hex
from collections import Counter
hexes = re.findall(r"#[0-9a-fA-F]{6}", css + html[:500000])
c = Counter(h.lower() for h in hexes)
print("top hex:")
for h, n in c.most_common(25):
    print(f"  {h} {n}")

# Save useful summary
summary = {
    "fonts": ["HelveticaNeue", "Montserrat", "tfutura"],
    "palette_hint": {
        "bg_warm_gray": "#f0edeb",
        "bg_cool_gray": "#bcc7cf",
        "muted": "#95a3ad",
        "stone": "#cecdca",
        "text": "#000000",
        "accent": "#f49e50",
        "accent2": "#ef8354",
        "white_glass": "rgba(255,255,255,0.3-0.7)",
    },
}
open(os.path.join(REF, "summary.json"), "w", encoding="utf-8").write(json.dumps(summary, indent=2, ensure_ascii=False))
print("wrote summary")
