# -*- coding: utf-8 -*-
import re
from pathlib import Path

html = Path("assets/design-ref/graviton-home.html").read_text(encoding="utf-8")

recs = re.findall(
    r'id="(rec\d+)"[^>]*class="r t-rec([^"]*)"[^>]*data-record-type="(\d+)"',
    html,
)
print("first 20 recs:")
for r in recs[:20]:
    print(" ", r)

for rid in ["1188836236", "1188850476", "1188975086", "1207007076"]:
    m = re.search(rf"#rec{rid} \.t396__artboard \{{([^}}]+)}}", html)
    print(f"\nrec{rid} artboard css:", (m.group(1)[:240] if m else "NONE"))
    # data attrs on artboard
    m2 = re.search(
        rf'id="rec{rid}".{{0,800}}?class="t396__artboard[^"]*"[^>]*>',
        html,
        re.S,
    )
    if m2:
        tag = m2.group(0)
        attrs = dict(re.findall(r'data-([a-z0-9_-]+)="([^"]*)"', tag, re.I))
        keys = [
            "artboard-height",
            "artboard-height_vh",
            "artboard-height-res-640",
            "artboard-height-res-360",
            "artboard-height_vh-res-640",
            "artboard-height_vh-res-360",
            "artboard-valign",
            "artboard-upscale",
        ]
        print("  artboard data:")
        for k in keys:
            if k in attrs:
                print(f"    {k}={attrs[k]}")

print("\nuc-hero count", html.count("uc-hero"))

# Hero record appears to be 1188850476 (from earlier grep of molecule)
for rid in ["1188850476", "1188975086"]:
    block_m = re.search(rf'id="rec{rid}".*?<!-- /T396 -->', html, re.S)
    if not block_m:
        print(f"\nrec{rid}: NOT FOUND")
        continue
    b = block_m.group(0)
    print(f"\n===== rec{rid} len={len(b)} =====")

    # all elems with geometry
    elems = re.findall(
        r"<div class='t396__elem tn-elem[^']*'[^>]*"
        r'data-elem-id="(\d+)"[^>]*'
        r'data-elem-type="([^"]+)"[^>]*'
        r'data-field-top-value="(-?\d+)"[^>]*'
        r'data-field-left-value="(-?\d+)"[^>]*'
        r'data-field-height-value="(-?\d+)"[^>]*'
        r'data-field-width-value="(-?\d+)"',
        b,
    )
    print(f"elems: {len(elems)}")
    # sort by size (area) for images/shapes
    big = sorted(
        [e for e in elems if e[1] in ("image", "shape", "gallery")],
        key=lambda e: int(e[4]) * int(e[5]),
        reverse=True,
    )
    print("largest image/shape/gallery:")
    for e in big[:15]:
        print(f"  id={e[0]} type={e[1]} top={e[2]} left={e[3]} h={e[4]} w={e[5]}")

    # text contents
    for m in re.finditer(
        r"data-elem-id='(\d+)' data-elem-type='text'[^>]*"
        r'data-field-top-value="(-?\d+)"[^>]*'
        r'data-field-left-value="(-?\d+)"[^>]*'
        r'data-field-height-value="(-?\d+)"[^>]*'
        r'data-field-width-value="(-?\d+)"[^>]*>'
        r".*?<div class='tn-atom'[^>]*>(.*?)</div>",
        b,
        re.S,
    ):
        txt = re.sub(r"<[^>]+>", "", m.group(6))
        txt = re.sub(r"\s+", " ", txt).strip()[:100]
        print(
            f"  TEXT id={m.group(1)} top={m.group(2)} left={m.group(3)} "
            f"h={m.group(4)} w={m.group(5)} :: {txt}"
        )

    for m in re.finditer(
        r"data-elem-id='(\d+)' data-elem-type='button'[^>]*"
        r'data-field-top-value="(-?\d+)"[^>]*'
        r'data-field-left-value="(-?\d+)"[^>]*'
        r'data-field-height-value="(-?\d+)"[^>]*'
        r'data-field-width-value="(-?\d+)"',
        b,
    ):
        # try find button text nearby
        snip = b[m.start() : m.start() + 1200]
        t = re.search(r'tn-atom__button-text[^>]*>(.*?)</span>', snip, re.S)
        label = re.sub(r"<[^>]+>", "", t.group(1)).strip() if t else ""
        print(
            f"  BTN id={m.group(1)} top={m.group(2)} left={m.group(3)} "
            f"h={m.group(4)} w={m.group(5)} :: {label[:60]}"
        )

    # image srcs
    imgs = re.findall(r'(https?://[^"\']+\.(?:png|jpg|jpeg|webp|svg)[^"\']*)', b, re.I)
    seen = []
    for u in imgs:
        if u not in seen:
            seen.append(u)
    print("images:")
    for u in seen[:25]:
        print(" ", u[:160])

# Look for negative margin / overlap styles between hero and next
print("\n===== overlap / margin hints =====")
for pat in [
    r"margin-top:\s*-?\d+px",
    r"margin-bottom:\s*-?\d+px",
    r"transform:\s*translateY\([^)]+\)",
    r"z-index:\s*\d+",
    r"border-radius:[^;]+",
]:
    hits = re.findall(pat, html[:200000])
    # only unique near early styles - print few
print("early style blocks with negative margin:")
for m in re.finditer(r"#rec1188850476[^}]{0,400}margin[^;]{0,40}", html):
    print(m.group(0)[:200])
for m in re.finditer(r"#rec1188975086[^}]{0,400}margin[^;]{0,40}", html):
    print(m.group(0)[:200])

# Find artboard height_vh for hero
m = re.search(
    r'id="rec1188850476".{0,2500}?data-artboard-height_vh="([^"]*)"',
    html,
    re.S,
)
print("\nhero height_vh attr search:", m.group(1) if m else "not found")
m = re.search(
    r'<div class="t396__artboard[^"]*"([^>]*)>[\s\S]{0,200}?rec1188850476|id="rec1188850476"[\s\S]{0,5000}?t396__artboard([^>]*)>',
    html,
)
# simpler: extract artboard opening tag inside rec
block = re.search(r'id="rec1188850476".{0,8000}?class="t396__artboard[^"]*"([^>]*)>', html, re.S)
if block:
    attrs = block.group(1)
    print("hero artboard attrs snippet:")
    for a in re.findall(r'data-[a-z0-9_-]+="[^"]*"', attrs):
        if any(k in a for k in ("height", "valign", "upscale", "screens", "proxy")):
            print(" ", a)
