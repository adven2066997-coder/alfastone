# -*- coding: utf-8 -*-
import re
from pathlib import Path

bs = Path("build_site.py").read_text(encoding="utf-8")
funcs = re.findall(r"^def (\w+)\(", bs, re.M)
print("FUNCTIONS:", funcs)
print("\n--- hero-related lines ---")
for i, line in enumerate(bs.splitlines(), 1):
    if re.search(r"hero|sculpture|slider|HOME_HERO|home_hero|graviton-skin|first.?viewport", line, re.I):
        print(f"{i}: {line[:180]}")
