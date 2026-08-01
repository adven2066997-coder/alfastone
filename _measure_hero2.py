# -*- coding: utf-8 -*-
import re
from pathlib import Path

html = Path("assets/design-ref/graviton-home.html").read_text(encoding="utf-8")
block = re.search(r'id="rec1188850476".*?<!-- /T396 -->', html, re.S).group(0)

# Extract each tn-elem opening tag + following content snippet
parts = re.split(r"(?=<div class='t396__elem )", block)
print("parts", len(parts))
elems = []
for p in parts[1:]:
    tag_end = p.find(">")
    tag = p[: tag_end + 1]
    attrs = dict(re.findall(r"data-([a-z0-9_-]+)=\"([^\"]*)\"", tag, re.I))
    # also single quotes
    attrs.update(dict(re.findall(r"data-([a-z0-9_-]+)='([^']*)'", tag, re.I)))
    eid = attrs.get("elem-id")
    etype = attrs.get("elem-type")
    top = attrs.get("field-top-value")
    left = attrs.get("field-left-value")
    h = attrs.get("field-height-value")
    w = attrs.get("field-width-value")
    content = p[tag_end + 1 : tag_end + 800]
    text = ""
    if etype == "text":
        m = re.search(r"tn-atom[^>]*>(.*?)</div>", content, re.S)
        if m:
            text = re.sub(r"<[^>]+>", "", m.group(1))
            text = re.sub(r"\s+", " ", text).strip()[:120]
    elif etype == "button":
        m = re.search(r"tn-atom__button-text[^>]*>(.*?)</span>", content, re.S)
        if m:
            text = re.sub(r"<[^>]+>", "", m.group(1)).strip()[:80]
    elif etype in ("image", "gallery"):
        m = re.search(r'src=["\']([^"\']+)["\']', content)
        if m:
            text = m.group(1)[-60:]
        # also background
        m2 = re.search(r"background-image:\s*url\(['\"]?([^'\")]+)", content)
        if m2 and not text:
            text = m2.group(1)[-60:]
    elems.append((etype, top, left, h, w, eid, text, attrs))

# sort by top then left
def key(e):
    try:
        return (int(e[1] or 0), int(e[2] or 0))
    except Exception:
        return (0, 0)


elems.sort(key=key)
print("\nALL ELEMS sorted by top/left:")
for e in elems:
    print(
        f"  type={e[0]:8} top={str(e[1]):5} left={str(e[2]):5} h={str(e[3]):5} w={str(e[4]):5} id={e[5]} :: {e[6][:90]}"
    )

# CSS for large images in hero
print("\n===== CSS rules for large hero images =====")
style_m = re.search(r"#rec1188850476 \.t396__artboard \{[^}]+\}(.*?)(?=#rec1188850476 \.tn-atom|$)", html, re.S)
# better: extract style block
style = re.search(r'<style>#rec1188850476(.*?)</style>', html, re.S)
if style:
    css = style.group(1)
    Path("_hero_css_snip.css").write_text("#rec1188850476" + css[:50000], encoding="utf-8")
    # find image elem rules with width/height/top/left
    for eid in set(e[5] for e in elems if e[0] in ("image", "gallery", "shape")):
        rules = re.findall(rf"\.tn-elem__1188850476{eid}\s*\{{([^}}]+)\}}", "#x" + css)
        if rules:
            print(f"\nid {eid}:")
            for r in rules[:3]:
                print(" ", r[:300])

# artboard data attributes
ab = re.search(r'id="rec1188850476".{0,12000}?class="t396__artboard[^"]*"([^>]*)>', html, re.S)
if ab:
    print("\nARTBOARD ATTRS:")
    for a in re.findall(r'(data-[a-z0-9_-]+="[^"]*")', ab.group(1)):
        print(" ", a)

# middle HTML block between hero and next
mid = re.search(r'id="rec1207277121".*?<!-- /T123 -->|id="rec1207277121".*?id="rec1188975086"', html, re.S)
if mid:
    chunk = mid.group(0)[:5000]
    print("\n===== MIDDLE BLOCK rec1207277121 =====")
    print(chunk[:3000])

# next section top elements (the crawling stone section)
block2 = re.search(r'id="rec1188975086".*?<!-- /T396 -->', html, re.S).group(0)
parts2 = re.split(r"(?=<div class='t396__elem )", block2)
print("\n===== NEXT SECTION top elems (top < 200) =====")
for p in parts2[1:]:
    tag_end = p.find(">")
    tag = p[: tag_end + 1]
    attrs = dict(re.findall(r'data-([a-z0-9_-]+)="([^"]*)"', tag, re.I))
    attrs.update(dict(re.findall(r"data-([a-z0-9_-]+)='([^']*)'", tag, re.I)))
    top = int(attrs.get("field-top-value") or 0)
    if top > 250 and attrs.get("elem-type") != "image":
        continue
    left = attrs.get("field-left-value")
    h = attrs.get("field-height-value")
    w = attrs.get("field-width-value")
    etype = attrs.get("elem-type")
    eid = attrs.get("elem-id")
    content = p[tag_end + 1 : tag_end + 600]
    text = ""
    if etype == "text":
        m = re.search(r"tn-atom[^>]*>(.*?)</div>", content, re.S)
        if m:
            text = re.sub(r"<[^>]+>", "", m.group(1))
            text = re.sub(r"\s+", " ", text).strip()[:100]
    elif etype == "image":
        m = re.search(r'src=["\']([^"\']+)["\']', content)
        text = (m.group(1)[-70:] if m else "")
    if top <= 250 or etype == "image":
        print(f"  type={etype:8} top={top:5} left={left:5} h={h:5} w={w:5} id={eid} :: {text[:90]}")
