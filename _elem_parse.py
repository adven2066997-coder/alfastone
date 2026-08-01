# -*- coding: utf-8 -*-
import re
from pathlib import Path

root = Path(__file__).resolve().parent
html = (root / "assets/design-ref/graviton-home.html").read_text(encoding="utf-8", errors="ignore")
idx = html.find("rec1188850476")
print("idx", idx)
# Get a large chunk until next major record
chunk = html[idx:idx + 120000] if idx >= 0 else ""

# Find each tn-elem block
blocks = re.finditer(
    r'<div[^>]*data-elem-id="(\d+)"[^>]*>',
    chunk,
)
lines = []
for m in blocks:
    eid = m.group(1)
    tag = m.group(0)
    typ = re.search(r'data-elem-type="([^"]+)"', tag)
    # look ahead for text/img
    ahead = chunk[m.end(): m.end() + 800]
    texts = re.findall(r'>([^<]{2,120})<', ahead)
    texts = [t.strip() for t in texts if t.strip() and not t.strip().startswith("{")]
    src = re.search(r'src="([^"]+)"', ahead)
    href = re.search(r'href="([^"]+)"', ahead)
    lines.append(
        f"{eid}\ttype={typ.group(1) if typ else '?'}\t"
        f"href={(href.group(1)[:50] if href else '')}\t"
        f"src={(src.group(1).split('/')[-1] if src else '')}\t"
        f"txt={' | '.join(texts[:3])}"
    )

out = root / "assets/design-ref/hero_elems.txt"
out.write_text("\n".join(lines), encoding="utf-8")
print(f"wrote {len(lines)} elems")
print("\n".join(lines))
