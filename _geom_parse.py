# -*- coding: utf-8 -*-
import re
from pathlib import Path

root = Path(__file__).resolve().parent
css = ""
for p in sorted((root / "assets/design-ref").glob("sheet-*.css")):
    css += "\n" + p.read_text(encoding="utf-8", errors="ignore")

pat = re.compile(
    r'#rec1188850476 \.tn-elem\[data-elem-id="(\d+)"\]\s*\{([^}]+)\}',
    re.S,
)
seen = {}
for m in pat.finditer(css):
    eid, body = m.group(1), m.group(2)
    if eid in seen:
        continue
    def grab(k):
        mm = re.search(rf"{k}:([^;]+)", body)
        return mm.group(1).strip() if mm else None
    seen[eid] = {k: grab(k) for k in ("top", "left", "width", "height", "z-index")}

out = root / "assets/design-ref/hero_geom.txt"
lines = [f"COUNT {len(seen)}"]
for eid, v in sorted(seen.items()):
    lines.append(f"{eid}\t{v}")
out.write_text("\n".join(lines), encoding="utf-8")
print(out)
print("\n".join(lines[:80]))

# Also parse menu header rec1188836236
pat2 = re.compile(
    r'#rec1188836236 \.tn-elem\[data-elem-id="(\d+)"\]\s*\{([^}]+)\}',
    re.S,
)
seen2 = {}
for m in pat2.finditer(css):
    eid, body = m.group(1), m.group(2)
    if eid in seen2:
        continue
    def grab(k, body=body):
        mm = re.search(rf"{k}:([^;]+)", body)
        return mm.group(1).strip() if mm else None
    seen2[eid] = {k: grab(k) for k in ("top", "left", "width", "height", "z-index")}

out2 = root / "assets/design-ref/header_geom.txt"
lines2 = [f"COUNT {len(seen2)}"]
for eid, v in sorted(seen2.items()):
    lines2.append(f"{eid}\t{v}")
out2.write_text("\n".join(lines2), encoding="utf-8")
print("---HEADER---")
print("\n".join(lines2[:60]))

# products overlap rec1188975086
pat3 = re.compile(
    r'#rec1188975086 \.tn-elem\[data-elem-id="(\d+)"\]\s*\{([^}]+)\}',
    re.S,
)
seen3 = {}
for m in pat3.finditer(css):
    eid, body = m.group(1), m.group(2)
    if eid in seen3:
        continue
    def grab(k, body=body):
        mm = re.search(rf"{k}:([^;]+)", body)
        return mm.group(1).strip() if mm else None
    seen3[eid] = {k: grab(k) for k in ("top", "left", "width", "height", "z-index")}
out3 = root / "assets/design-ref/products_geom.txt"
lines3 = [f"COUNT {len(seen3)}"]
for eid, v in sorted(seen3.items()):
    lines3.append(f"{eid}\t{v}")
out3.write_text("\n".join(lines3), encoding="utf-8")
print("---PRODUCTS---")
print("\n".join(lines3[:40]))
