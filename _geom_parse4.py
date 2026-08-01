# -*- coding: utf-8 -*-
import re
from pathlib import Path

root = Path(__file__).resolve().parent
html = (root / "assets/design-ref/graviton-home.html").read_text(encoding="utf-8", errors="ignore")

# Extract style block for hero
m = re.search(
    r'id="rec1188850476"[^>]*>\s*<!-- T396 -->\s*<style>(.*?)</style>',
    html,
    re.S,
)
style = m.group(1) if m else ""
print("style len", len(style))

# Desktop rules only: before first @media for each id — take first top/left/width/height per id
# Match rules that are NOT inside @media by scanning manually
# Simpler: find all `#rec1188850476 .tn-elem[data-elem-id="ID"]{...}` occurrences
# and take the FIRST one for each ID (desktop base)

pat = re.compile(
    r'#rec1188850476 \.tn-elem\[data-elem-id="(\d+)"\]\{([^}]+)\}'
)
first = {}
for mm in pat.finditer(style):
    eid = mm.group(1)
    body = mm.group(2)
    if eid in first:
        continue
    def g(k):
        x = re.search(rf"{k}:([^;]+)", body)
        return x.group(1).strip() if x else None
    first[eid] = {
        "top": g("top"),
        "left": g("left"),
        "width": g("width"),
        "height": g("height"),
        "z": g("z-index"),
    }

print("css elems", len(first))

# HTML elems — single quotes likely
idx = html.find('id="rec1188850476"')
# find end of this record: next id="rec
end = html.find('id="rec', idx + 10)
block = html[idx:end]
print("block len", len(block))

# class='t396__elem tn-elem ...' with single quotes
elems_html = []
for em in re.finditer(r"<div class='t396__elem tn-elem[^']*'([^>]*)>", block):
    attrs = em.group(1)
    eid = re.search(r'data-elem-id="(\d+)"', attrs)
    if not eid:
        continue
    def gv(name):
        x = re.search(rf'data-field-{name}-value="([^"]*)"', attrs)
        return x.group(1) if x else None
    typ = re.search(r'data-elem-type="([^"]+)"', attrs)
    ahead = block[em.end(): em.end() + 900]
    texts = [t.strip() for t in re.findall(r">([^<]{1,120})<", ahead) if t.strip()]
    # filter junk
    texts = [t for t in texts if not t.startswith("window") and t not in {"/", ""}]
    src = re.search(r"src='([^']+)'", ahead) or re.search(r'src="([^"]+)"', ahead)
    href = re.search(r"href='([^']+)'", ahead) or re.search(r'href="([^"]+)"', ahead)
    elems_html.append({
        "id": eid.group(1),
        "type": typ.group(1) if typ else "?",
        "top": gv("top"),
        "left": gv("left"),
        "w": gv("width"),
        "h": gv("height"),
        "txt": " || ".join(texts[:4])[:120],
        "src": (src.group(1).split("/")[-1] if src else ""),
        "href": (href.group(1)[:60] if href else ""),
    })

print("html elems", len(elems_html))
lines = []
for e in elems_html:
    css = first.get(e["id"], {})
    lines.append(
        f"{e['id']}\t{e['type']}\thtml_top={e['top']} left={e['left']} w={e['w']} h={e['h']}\t"
        f"css_top={css.get('top')} left={css.get('left')} w={css.get('width')} h={css.get('height')}\t"
        f"src={e['src']}\thref={e['href']}\ttxt={e['txt']}"
    )

out = root / "assets/design-ref/hero_full_geom.txt"
out.write_text("\n".join(lines), encoding="utf-8")
print("wrote", out)
for line in lines:
    print(line)

# Header record similarly
idx = html.find('id="rec1188836236"')
end = html.find('id="rec', idx + 10)
hblock = html[idx:end]
print("\nHEADER block", len(hblock))
hlines = []
for em in re.finditer(r"<div class='t396__elem tn-elem[^']*'([^>]*)>", hblock):
    attrs = em.group(1)
    eid = re.search(r'data-elem-id="(\d+)"', attrs)
    if not eid:
        continue
    def gv(name, attrs=attrs):
        x = re.search(rf'data-field-{name}-value="([^"]*)"', attrs)
        return x.group(1) if x else None
    typ = re.search(r'data-elem-type="([^"]+)"', attrs)
    ahead = hblock[em.end(): em.end() + 700]
    texts = [t.strip() for t in re.findall(r">([^<]{1,80})<", ahead) if t.strip()]
    texts = [t for t in texts if len(t) < 80]
    hlines.append(f"{eid.group(1)}\t{typ.group(1) if typ else '?'}\ttop={gv('top')} left={gv('left')} w={gv('width')} h={gv('height')}\ttxt={' || '.join(texts[:3])[:100]}")
(root / "assets/design-ref/header_full_geom.txt").write_text("\n".join(hlines), encoding="utf-8")
for line in hlines:
    print(line)

# Products overlap
idx = html.find('id="rec1188975086"')
end = html.find('id="rec', idx + 10)
pblock = html[idx:end]
print("\nPRODUCTS", len(pblock))
plines = []
for em in re.finditer(r"<div class='t396__elem tn-elem[^']*'([^>]*)>", pblock):
    attrs = em.group(1)
    eid = re.search(r'data-elem-id="(\d+)"', attrs)
    if not eid:
        continue
    def gv(name, attrs=attrs):
        x = re.search(rf'data-field-{name}-value="([^"]*)"', attrs)
        return x.group(1) if x else None
    typ = re.search(r'data-elem-type="([^"]+)"', attrs)
    ahead = pblock[em.end(): em.end() + 500]
    src = re.search(r"src='([^']+)'", ahead) or re.search(r'src="([^"]+)"', ahead)
    texts = [t.strip() for t in re.findall(r">([^<]{2,60})<", ahead) if t.strip()]
    plines.append(f"{eid.group(1)}\t{typ.group(1) if typ else '?'}\ttop={gv('top')} left={gv('left')} w={gv('width')} h={gv('height')}\tsrc={(src.group(1).split('/')[-1] if src else '')}\ttxt={' || '.join(texts[:2])[:80]}")
(root / "assets/design-ref/products_full_geom.txt").write_text("\n".join(plines), encoding="utf-8")
for line in plines[:40]:
    print(line)
