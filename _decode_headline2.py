# -*- coding: utf-8 -*-
from pathlib import Path

raw = Path("assets/design-ref/graviton-home.html").read_bytes()
needle = b"data-elem-id='1753709918241'"
pos = 0
while True:
    idx = raw.find(needle, pos)
    if idx < 0:
        break
    print("FOUND at", idx)
    chunk = raw[idx:idx+900]
    print("---utf8---")
    print(chunk.decode("utf-8", errors="replace"))
    pos = idx + 1

idx = raw.find(b"data-replace-key='TZ'")
print("TZ at", idx)
if idx >= 0:
    print(raw[idx:idx+220].decode("utf-8", errors="replace"))
    Path("assets/design-ref/headline_utf8.txt").write_bytes(raw[idx:idx+220])
