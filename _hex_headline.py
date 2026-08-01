# -*- coding: utf-8 -*-
from pathlib import Path

raw = Path("assets/design-ref/graviton-home.html").read_bytes()
idx = raw.find(b"data-replace-key='TZ'>")
start = idx + len(b"data-replace-key='TZ'>")
end = raw.find(b"</span>", start)
blob = raw[start:end]
print("HEX:", blob.hex())
print("LEN", len(blob))
# try encodings
for enc in ("utf-8", "cp1251", "koi8-r", "utf-16le", "mac_cyrillic"):
    try:
        s = blob.decode(enc)
        print(enc, "OK:", s)
    except Exception as e:
        print(enc, "FAIL", type(e).__name__)

# write unicode escapes
try:
    s = blob.decode("utf-8")
    Path("assets/design-ref/headline_unicode.txt").write_text(
        "UNICODE_ESCAPES: " + s.encode("unicode_escape").decode("ascii") + "\nTEXT: " + s,
        encoding="utf-8",
    )
except Exception as e:
    # maybe double-encoded?
    try:
        s = blob.decode("latin-1")
        Path("assets/design-ref/headline_unicode.txt").write_text(
            "LATIN1_AS_TEXT: " + repr(s) + "\nHEX: " + blob.hex(),
            encoding="utf-8",
        )
    except Exception as e2:
        Path("assets/design-ref/headline_unicode.txt").write_text("HEX: " + blob.hex(), encoding="utf-8")
print("done")
print(Path("assets/design-ref/headline_unicode.txt").read_text(encoding="utf-8"))
