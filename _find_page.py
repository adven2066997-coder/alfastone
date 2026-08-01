from pathlib import Path
t = Path("build_site.py").read_text(encoding="utf-8")
# find "page =" or "def page" or from import
import re
for m in re.finditer(r"^.*\bpage\b.*$", t, re.M):
    line = m.group(0)
    if "def " in line or "page =" in line or "import" in line or "lambda" in line:
        print(m.start(), line[:120])
# also search in other py files
for p in Path(".").glob("*.py"):
    if p.name.startswith("_"): continue
    txt = p.read_text(encoding="utf-8", errors="ignore")
    if re.search(r"def page\b", txt):
        print("FOUND in", p)
