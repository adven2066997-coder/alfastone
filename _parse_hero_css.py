# -*- coding: utf-8 -*-
import re
from pathlib import Path

p = Path(r"assets/design-ref/graviton-home.html")
text = p.read_text(encoding="utf-8", errors="replace")

m = re.search(r'id=["\']rec1188850476["\']', text)
if not m:
    print("HERO REC NOT FOUND")
    raise SystemExit(1)
start = m.start()
m2 = re.search(r'id=["\']rec1188975086["\']', text)
next_start = m2.start() if m2 else len(text)
hero = text[start:next_start]

print("=== HERO BLOCK #rec1188850476 length", len(hero))

styles = []
for sm in re.finditer(r"<style[^>]*>(.*?)</style>", text, re.S | re.I):
    sc = sm.group(1)
    if "1188850476" in sc:
        styles.append(sc)
print("style tags with hero id:", len(styles))
all_css = "\n".join(styles)

rule_re = re.compile(r"([^{}@]+)\{([^}]+)\}", re.S)
elems = []
for sel, body in rule_re.findall(all_css):
    if "1188850476" not in sel:
        continue
    props = {}
    for prop in ["top","left","width","height","z-index","opacity","background-image","background-position","transform"]:
        pm = re.search(rf"{prop}\s*:\s*([^;]+)", body, re.I)
        if pm:
            props[prop] = pm.group(1).strip()
    if any(k in props for k in ("top","left","width","height","background-image")):
        elems.append((sel.strip()[:140], props))

print("\n=== GEOMETRY CSS RULES (%d) ===" % len(elems))
for sel, props in elems:
    print(sel)
    for k, v in props.items():
        print("  %s: %s" % (k, v))
    print()

imgs = re.findall(r'(?:src|data-original|data-img-zoom-url)=["\']([^"\']+)["\']', hero)
bgs = re.findall(r'url\(["\']?([^"\')\s]+)', hero + all_css)
print("=== IMAGE SRCs in hero HTML ===")
for u in sorted(set(imgs)):
    print(u)
print("\n=== background-image URLs (filtered) ===")
for u in sorted(set(bgs)):
    lu = u.lower()
    if any(x in lu for x in (".webp",".png",".jpg",".jpeg",".svg",".gif","tilda")):
        print(u)

print("\n=== SLIDER/GALLERY HINTS ===")
for pat in ["t-slds","swiper","gallery","slider","carousel","tn-atom__sbs","data-slide","t396__artboard","js-product"]:
    c = len(re.findall(pat, hero, re.I))
    if c:
        print("  %s: %d" % (pat, c))

print("\n=== ARTBOARD DATA ATTRS ===")
for am in re.finditer(r'(data-artboard-[a-z0-9-]+=["\'][^"\']+["\'])', hero):
    print(" ", am.group(1))

print("\n=== ALL tn-elem geometry from data-field-* ===")
for em in re.finditer(r'<div[^>]*class="[^"]*tn-elem[^"]*"[^>]*>', hero):
    tag = em.group(0)
    eid = re.search(r'data-elem-id=["\'](\d+)', tag)
    typ = re.search(r'data-elem-type=["\']([^"\']+)', tag)
    top = re.search(r'data-field-top-value=["\']([^"\']+)', tag)
    left = re.search(r'data-field-left-value=["\']([^"\']+)', tag)
    w = re.search(r'data-field-width-value=["\']([^"\']+)', tag)
    h = re.search(r'data-field-height-value=["\']([^"\']+)', tag)
    if eid and (top or left or w or h):
        print("type=%-8s id=%s top=%-6s left=%-6s w=%-6s h=%s" % (
            typ.group(1) if typ else "?",
            eid.group(1),
            top.group(1) if top else "?",
            left.group(1) if left else "?",
            w.group(1) if w else "?",
            h.group(1) if h else "?",
        ))

print("\n=== NEXT SECTION #rec1188975086 ===")
if not m2:
    print("NOT FOUND")
else:
    next_styles = []
    for sm in re.finditer(r"<style[^>]*>(.*?)</style>", text, re.S | re.I):
        sc = sm.group(1)
        if "1188975086" in sc:
            next_styles.append(sc)
    nc = "\n".join(next_styles)
    print("style tags:", len(next_styles))
    neg = []
    for sel, body in rule_re.findall(nc):
        if "1188975086" not in sel:
            continue
        props = {}
        for prop in ["top","left","width","height","z-index","margin-top","margin"]:
            pm = re.search(rf"{prop}\s*:\s*([^;]+)", body, re.I)
            if pm:
                props[prop] = pm.group(1).strip()
        top = props.get("top", "")
        mt = props.get("margin-top", "")
        zi = props.get("z-index", "")
        mm = re.match(r"-?[\d.]+", top or "")
        tv = float(mm.group()) if mm else 9999
        if tv < 250 or (mt and str(mt).startswith("-")) or zi:
            neg.append((sel.strip()[:120], props, tv))
    print("elems with top<250 or neg margin or z-index:", len(neg))
    for sel, props, tv in sorted(neg, key=lambda x: x[2]):
        print(sel)
        for k, v in props.items():
            print("  %s: %s" % (k, v))
        print()

print("=== LARGE IMAGES (w or h >= 300 in CSS) ===")
def px(v):
    if not v: return 0
    mm = re.match(r"([\d.]+)", v)
    return float(mm.group(1)) if mm else 0
for sel, props in elems:
    if px(props.get("width")) >= 300 or px(props.get("height")) >= 300:
        print(sel)
        for k, v in props.items():
            print("  %s: %s" % (k, v))
        print()

# Hero image URLs paired with geometry via CSS class containing elem id
print("=== HERO SCULPTURE STACK (images sharing same box) ===")
for em in re.finditer(r'<div[^>]*data-elem-type=["\']image["\'][^>]*>', hero):
    tag = em.group(0)
    eid = re.search(r'data-elem-id=["\'](\d+)', tag)
    top = re.search(r'data-field-top-value=["\']([^"\']+)', tag)
    left = re.search(r'data-field-left-value=["\']([^"\']+)', tag)
    w = re.search(r'data-field-width-value=["\']([^"\']+)', tag)
    h = re.search(r'data-field-height-value=["\']([^"\']+)', tag)
    # find following img src within next 1500 chars
    pos = em.end()
    chunk = hero[pos:pos+2000]
    src = re.search(r'src=["\']([^"\']+)', chunk)
    print("id=%s top=%s left=%s w=%s h=%s" % (
        eid.group(1) if eid else "?",
        top.group(1) if top else "?",
        left.group(1) if left else "?",
        w.group(1) if w else "?",
        h.group(1) if h else "?",
    ))
    if src:
        print("  src=%s" % src.group(1))