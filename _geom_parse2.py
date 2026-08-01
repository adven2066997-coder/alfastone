# -*- coding: utf-8 -*-
import re
from pathlib import Path

root = Path(__file__).resolve().parent
html = (root / "assets/design-ref/graviton-home.html").read_text(encoding="utf-8", errors="ignore")

# Check how IDs appear
for rid in ["1188850476", "1188836236", "1188975086"]:
    print(rid, "count", html.count(rid), "id=rec", html.count(f'id="rec{rid}"'), "id='rec", html.count(f"id='rec{rid}'"))

# Find artboard height
for rid in ["1188850476", "1188836236", "1188975086"]:
    m = re.search(rf'id="rec{rid}".{{0,2000}}?class="t396__artboard[^"]*"', html, re.S)
    if not m:
        m = re.search(rf"id='rec{rid}'.{{0,2000}}?class='t396__artboard[^']*'", html, re.S)
    if m:
        tag = m.group(0)
        attrs = dict(re.findall(r'data-([a-zA-Z0-9_-]+)="([^"]*)"', tag))
        print(f"\nrec{rid} artboard attrs (subset):")
        for k, v in attrs.items():
            if "height" in k or "valign" in k or "upscale" in k or k.startswith("artboard"):
                print(f"  {k}={v}")

# Parse elems with flexible attribute order
block_pat = re.compile(r'id="rec(1188850476|1188836236|1188975086)".*?(?=id="rec\d+"|$)', re.S)
for m in block_pat.finditer(html):
    rid = m.group(1)
    b = m.group(0)[:200000]
    print(f"\n===== rec{rid} block_len={len(m.group(0))} =====")
    elems = []
    for em in re.finditer(r'<div[^>]*class="[^"]*tn-elem[^"]*"[^>]*>', b):
        tag = em.group(0)
        eid = re.search(r'data-elem-id="(\d+)"', tag)
        if not eid:
            continue
        def gv(name):
            mm = re.search(rf'data-field-{name}-value="([^"]*)"', tag)
            return mm.group(1) if mm else None
        typ = re.search(r'data-elem-type="([^"]+)"', tag)
        ahead = b[em.end(): em.end() + 600]
        texts = [t.strip() for t in re.findall(r'>([^<]{2,100})<', ahead) if t.strip()]
        src = re.search(r'src="([^"]+)"', ahead)
        elems.append({
            "id": eid.group(1),
            "type": typ.group(1) if typ else "?",
            "top": gv("top"),
            "left": gv("left"),
            "width": gv("width"),
            "height": gv("height"),
            "txt": " | ".join(texts[:2])[:80],
            "src": (src.group(1).split("/")[-1] if src else ""),
        })
    print("elems", len(elems))
    out = root / f"assets/design-ref/rec{rid}_elems.txt"
    lines = []
    for e in elems:
        lines.append(
            f"{e['id']}\t{e['type']}\ttop={e['top']}\tleft={e['left']}\tw={e['width']}\th={e['height']}\tsrc={e['src']}\ttxt={e['txt']}"
        )
    out.write_text("\n".join(lines), encoding="utf-8")
    print("wrote", out.name)
    for line in lines:
        print(line)

# Also sample CSS format for sculpture
css1 = (root / "assets/design-ref/sheet-1.css").read_text(encoding="utf-8", errors="ignore")
print("\nsheet1 len", len(css1))
print("has space after rec?", "#rec1188850476 .tn-elem" in css1)
print("no space?", "#rec1188850476.tn-elem" in css1)
idx = css1.find("1754525106997")
print("sculpture id idx", idx)
if idx >= 0:
    print(css1[idx-80:idx+400])
