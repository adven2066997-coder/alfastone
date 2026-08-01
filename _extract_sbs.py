# -*- coding: utf-8 -*-
import re
from pathlib import Path

text = Path("assets/design-ref/graviton-home.html").read_text(encoding="utf-8", errors="replace")
m = re.search(r'id=["\']rec1188850476["\']', text)
m2 = re.search(r'id=["\']rec1188975086["\']', text)
hero = text[m.start() : m2.start()]

ids = [
    "1754533551002",
    "1754533545859",
    "1754533539903",
    "1754525106997",
    "1754533457046",
    "1754525657471",
    "1754525692626",
    "1754525697801",
    "1754525709139",
]

out = []
for eid in ids:
    mm = re.search(rf'<div[^>]*data-elem-id=["\']{eid}["\'][^>]*>', hero)
    if not mm:
        out.append(f"{eid} NO TAG")
        continue
    tag = mm.group(0)
    chunk = hero[mm.start() : mm.start() + 2800]
    src_m = re.search(r'src=["\']([^"\']+)', chunk)
    out.append("=" * 60)
    out.append(f"ID {eid}")
    out.append("TAG: " + tag)
    out.append("SRC: " + (src_m.group(1) if src_m else "none"))
    for a in re.findall(r'(data-animate[\w-]*=["\'][^"\']+["\'])', tag):
        out.append("  " + a)

hm = re.search(
    r"data-elem-id=['\"]1753709918241['\"][\s\S]{0,2000}?class=['\"]tn-atom['\"][^>]*>([\s\S]*?)</div>",
    hero,
)
out.append("\nHEADLINE INNER HTML:")
out.append(hm.group(1) if hm else "NONE")

# scripts mentioning ids
out.append("\nSCRIPT HITS:")
for sm in re.finditer(r"<script[^>]*>(.*?)</script>", text, re.S | re.I):
    sc = sm.group(1)
    if any(eid in sc for eid in ids):
        out.append(sc[:4000])

# pointer-events / cursor in mask CSS
css = "\n".join(
    sm.group(1)
    for sm in re.finditer(r"<style[^>]*>(.*?)</style>", text, re.S | re.I)
    if "1188850476" in sm.group(1)
)
out.append("\ncursor occurrences in hero css: " + str(len(re.findall(r"cursor\s*:", css))))
out.append("onclick in hero html: " + str(len(re.findall(r"onclick", hero, re.I))))
out.append("<a tags in hero: " + str(len(re.findall(r"<a\s", hero, re.I))))

# class t396__elem--anim-hidden usage on images
for eid in ids[:5]:
    if f't396__elem--anim-hidden' in hero and eid in hero:
        # check if class present on element
        mm = re.search(rf'<div[^>]*data-elem-id=["\']{eid}["\'][^>]*>', hero)
        out.append(f"class-for-{eid}: " + mm.group(0)[:200])

Path("assets/design-ref/hero_sbs_detail.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out)[:12000])
print("... wrote hero_sbs_detail.txt")
