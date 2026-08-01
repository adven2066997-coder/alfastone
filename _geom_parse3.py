# -*- coding: utf-8 -*-
import re
from pathlib import Path

root = Path(__file__).resolve().parent
html = (root / "assets/design-ref/graviton-home.html").read_text(encoding="utf-8", errors="ignore")

# Find first occurrence context of hero record
idx = html.find('id="rec1188850476"')
print("idx", idx)
snippet = html[idx:idx+2500]
(root / "assets/design-ref/hero_html_snip.txt").write_text(snippet, encoding="utf-8")
print(snippet[:1500])

# Find tn-elem class quote style near sculpture id known from findings
for needle in ["1754525106997", "1753709918241", "tn-elem", "data-elem-id"]:
    print(needle, "count", html.count(needle))

idx2 = html.find("1754525106997")
print("\nsculpture context:")
print(html[max(0,idx2-300):idx2+500])

# Find CSS with sculpture
for p in (root / "assets/design-ref").glob("*"):
    if p.suffix.lower() not in {".css", ".html", ".txt", ".md", ".json"}:
        continue
    t = p.read_text(encoding="utf-8", errors="ignore")
    if "1754525106997" in t or "1753709918241" in t:
        print("FOUND in", p.name, "len", len(t))
