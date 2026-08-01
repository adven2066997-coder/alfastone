# -*- coding: utf-8 -*-
from pathlib import Path
import re

raw = Path("assets/design-ref/graviton-home.html").read_bytes()
# find elem id as ascii
needle = b"1753709918241"
idx = raw.find(needle)
print("idx", idx)
chunk = raw[idx:idx+1200]
print("RAW CHUNK BYTES around headline:")
# find tn-atom content
i = chunk.find(b"tn-atom")
print(chunk[i:i+250])
print("--- try decode utf-8 ---")
print(chunk[i:i+250].decode("utf-8", errors="replace"))
print("--- try decode cp1251 ---")
print(chunk[i:i+250].decode("cp1251", errors="replace"))

# Also search for common Russian phrase in utf-8
for enc in ("utf-8", "cp1251", "latin-1"):
    try:
        t = raw.decode(enc)
    except Exception as e:
        print(enc, "fail", e)
        continue
    m = re.search(r"data-elem-id=.1753709918241.[\s\S]{0,2000}?tn-atom[^>]*>([\s\S]*?)</div>", t)
    if m:
        print(enc, "INNER:", m.group(1)[:200])
