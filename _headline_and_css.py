# -*- coding: utf-8 -*-
import re, os
from pathlib import Path

text = Path("assets/design-ref/graviton-home.html").read_text(encoding="utf-8")
m = re.search(
    r"data-elem-id=['\"]1753709918241['\"][\s\S]{0,2000}?class=['\"]tn-atom['\"][^>]*>([\s\S]*?)</div>",
    text,
)
inner = m.group(1) if m else "NONE"
Path("assets/design-ref/headline_utf8.txt").write_text(inner, encoding="utf-8")
print("HEADLINE_REPR", repr(inner))

# files
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if d not in (".git", "__pycache__", "node_modules")]
    for f in files:
        fl = f.lower()
        if "graviton" in fl and fl.endswith((".css", ".py", ".html", ".js")):
            print("FILE", os.path.join(root, f))
        if fl in ("style.css", "main.css", "site.css", "home.css"):
            print("CSS", os.path.join(root, f))

# hero css in assets
for p in Path("assets").rglob("*.css"):
    print("ASSETS_CSS", p, p.stat().st_size)
