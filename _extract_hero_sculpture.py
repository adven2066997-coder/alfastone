# -*- coding: utf-8 -*-
"""Extract Graviton hero sculpture slider CSS + interactions from design-ref HTML."""
import re
from pathlib import Path

ROOT = Path(".")
HTML = ROOT / "assets/design-ref/graviton-home.html"
OUT = ROOT / "assets/design-ref/hero_sculpture_extract.txt"

text = HTML.read_text(encoding="utf-8", errors="replace")

# --- locate records ---
def find_rec(recid):
    m = re.search(rf'id=["\']rec{recid}["\']', text)
    return m.start() if m else None

hero_start = find_rec("1188850476")
kamni_start = find_rec("1188975086")
menu_start = find_rec("1188836236")
assert hero_start is not None, "hero rec not found"

# next sibling after hero
next_after_hero = kamni_start if kamni_start else len(text)
hero_html = text[hero_start:next_after_hero]

# kamni block until next rec or +200k
if kamni_start:
    m_next = re.search(r'id=["\']rec\d+["\']', text[kamni_start + 20 :])
    kamni_end = kamni_start + 20 + m_next.start() if m_next else min(len(text), kamni_start + 300000)
    kamni_html = text[kamni_start:kamni_end]
else:
    kamni_html = ""

if menu_start:
    m_next = re.search(r'id=["\']rec\d+["\']', text[menu_start + 20 :])
    menu_end = menu_start + 20 + m_next.start() if m_next else min(len(text), menu_start + 200000)
    menu_html = text[menu_start:menu_end]
else:
    menu_html = ""

# Collect ALL style blocks that mention relevant recs
style_blocks = []
for sm in re.finditer(r"<style[^>]*>(.*?)</style>", text, re.S | re.I):
    sc = sm.group(1)
    if any(x in sc for x in ("1188850476", "1188975086", "1188836236")):
        style_blocks.append(sc)
all_css = "\n".join(style_blocks)

def extract_rules_for_elem(css, recid, elem_id):
    """Return full CSS rule bodies for selectors containing this elem id under recid."""
    rules = []
    # Match selectors that may span lines; brace matching
    i = 0
    n = len(css)
    while i < n:
        # find next {
        brace = css.find("{", i)
        if brace < 0:
            break
        sel = css[i:brace].strip()
        # skip @media / @keyframes by tracking depth from this brace
        depth = 0
        j = brace
        while j < n:
            if css[j] == "{":
                depth += 1
            elif css[j] == "}":
                depth -= 1
                if depth == 0:
                    j += 1
                    break
            j += 1
        body = css[brace + 1 : j - 1]
        # if @ rule, recurse into body
        if sel.startswith("@"):
            # still search inside
            nested = extract_rules_for_elem(body, recid, elem_id)
            for ns, nb, media in nested:
                rules.append((ns, nb, sel if media is None else media))
            i = j
            continue
        eid_pat = f'data-elem-id="{elem_id}"'
        eid_pat2 = f"data-elem-id='{elem_id}'"
        eid_pat3 = f'data-elem-id=\\"{elem_id}\\"'
        if (recid in sel or True) and (eid_pat in sel or eid_pat2 in sel or str(elem_id) in sel):
            # prefer rules that mention recid OR elem
            if str(elem_id) in sel:
                if recid in sel or "tn-elem" in sel or ".tn-atom" in sel:
                    rules.append((sel.strip(), body.strip(), None))
        i = j
    return rules

def dump_elem_css(lines, label, recid, elem_ids):
    lines.append("")
    lines.append("=" * 72)
    lines.append(f"## {label} (rec{recid})")
    lines.append("=" * 72)
    for eid in elem_ids:
        lines.append("")
        lines.append(f"--- FULL CSS for elem {eid} ---")
        rules = extract_rules_for_elem(all_css, recid, eid)
        # also naive regex fallback for complete declarations
        pat = re.compile(
            rf'([^{{}}]*?data-elem-id=["\']?{eid}["\']?[^{{}}]*?)\{{([^{{}}]+)\}}',
            re.S,
        )
        seen = set()
        for sel, body, media in rules:
            key = (sel, body[:80])
            if key in seen:
                continue
            seen.add(key)
            if media:
                lines.append(f"/* inside {media[:80]} */")
            lines.append(f"{sel} {{")
            lines.append(body)
            lines.append("}")
            lines.append("")
        if not rules:
            # fallback
            for m in pat.finditer(all_css):
                sel, body = m.group(1).strip(), m.group(2).strip()
                if recid not in sel and f"rec{recid}" not in sel:
                    # still dump if elem matched
                    pass
                lines.append(f"{sel} {{")
                lines.append(body)
                lines.append("}")
                lines.append("")

# Target IDs
IMAGE_IDS = ["1754533551002", "1754533545859", "1754533539903", "1754525106997", "1754533457046"]
MASK_IDS = ["1754525657471", "1754525692626", "1754525697801", "1754525709139"]
HEADLINE_ID = "1753709918241"
STATS_ID = "1753710408702"
MENU_SHAPE = "1753708847972"
KAMNI_IMG = "1754519499336"

lines = []
lines.append("GRAVITON HERO SCULPTURE SLIDER EXTRACTION")
lines.append(f"Source: {HTML}")
lines.append(f"Hero HTML length: {len(hero_html)}")

dump_elem_css(lines, "SCULPTURE IMAGES", "1188850476", IMAGE_IDS)
dump_elem_css(lines, "MASK SHAPES (slider controls)", "1188850476", MASK_IDS)
dump_elem_css(lines, "HEADLINE TEXT", "1188850476", [HEADLINE_ID])
dump_elem_css(lines, "STATS BAND SHAPE", "1188850476", [STATS_ID])
dump_elem_css(lines, "MENU GLASS BAR shape", "1188836236", [MENU_SHAPE])
dump_elem_css(lines, "KAMNI OVERLAP IMAGE", "1188975086", [KAMNI_IMG])

# Headline typography focus
lines.append("")
lines.append("=" * 72)
lines.append("## HEADLINE TYPOGRAPHY FOCUS 1753709918241")
lines.append("=" * 72)
for prop in ("font-size", "font-family", "color", "font-weight", "line-height", "letter-spacing", "text-transform"):
    for m in re.finditer(
        rf'data-elem-id=["\']?{HEADLINE_ID}["\']?[^{{}}]*\{{([^{{}}]+)\}}',
        all_css,
        re.S,
    ):
        body = m.group(1)
        pm = re.search(rf"{prop}\s*:\s*([^;]+)", body, re.I)
        if pm:
            lines.append(f"  {prop}: {pm.group(1).strip()}")
# also search .tn-atom rules
for m in re.finditer(
    rf'#rec1188850476[^{{}}]*{HEADLINE_ID}[^{{}}]*\{{([^{{}}]+)\}}',
    all_css,
    re.S,
):
    body = m.group(1)
    for prop in ("font-size", "font-family", "color", "font-weight", "line-height", "letter-spacing", "text-transform", "opacity"):
        pm = re.search(rf"{prop}\s*:\s*([^;]+)", body, re.I)
        if pm:
            lines.append(f"  [rule] {prop}: {pm.group(1).strip()}")

# Stats band focus
lines.append("")
lines.append("=" * 72)
lines.append("## STATS BAND FOCUS 1753710408702 (bg, opacity, blur, border-radius)")
lines.append("=" * 72)
for m in re.finditer(
    rf'[^{{}}]*{STATS_ID}[^{{}}]*\{{([^{{}}]+)\}}',
    all_css,
    re.S,
):
    body = m.group(1)
    for prop in (
        "background", "background-color", "opacity", "backdrop-filter", "filter",
        "border-radius", "border", "box-shadow", "-webkit-backdrop-filter",
    ):
        pm = re.search(rf"(?<![\w-]){re.escape(prop)}\s*:\s*([^;]+)", body, re.I)
        if pm:
            lines.append(f"  {prop}: {pm.group(1).strip()}")

# Exact headline HTML
lines.append("")
lines.append("=" * 72)
lines.append("## EXACT HEADLINE HTML for 1753709918241")
lines.append("=" * 72)
hm = re.search(
    rf'(<div[^>]*data-elem-id=["\']{HEADLINE_ID}["\'][\s\S]*?</div>\s*</div>)',
    hero_html,
)
if not hm:
    # broader: find elem then until next tn-elem
    hm = re.search(
        rf'<div[^>]*data-elem-id=["\']{HEADLINE_ID}["\'][^>]*>[\s\S]{{0,3000}}?',
        hero_html,
    )
if hm:
    chunk = hm.group(0)
    # trim to reasonable
    end = chunk.find('data-elem-id="', 50)
    if end > 0:
        chunk = chunk[:end]
    lines.append(chunk[:4000])
    # plain text
    plain = re.sub(r"<[^>]+>", " ", chunk)
    plain = re.sub(r"\s+", " ", plain).strip()
    lines.append("")
    lines.append(f"PLAIN TEXT: {plain}")
else:
    lines.append("NOT FOUND via regex — trying atom content")
    am = re.search(
        rf'data-elem-id=["\']{HEADLINE_ID}["\'][\s\S]{{0,800}}?class=["\'][^"\']*tn-atom[^"\']*["\'][^>]*>([\s\S]*?)</div>',
        hero_html,
    )
    if am:
        lines.append(am.group(0)[:3000])
        lines.append("INNER: " + am.group(1)[:1000])

# Mask shapes as controls — HTML attrs
lines.append("")
lines.append("=" * 72)
lines.append("## MASK / LEFT-RIGHT CONTROLS — HTML attrs (cursor, onclick, href, data-animate)")
lines.append("=" * 72)
for eid in MASK_IDS + IMAGE_IDS:
    m = re.search(
        rf'<div[^>]*data-elem-id=["\']{eid}["\'][^>]*>',
        hero_html,
    )
    if not m:
        lines.append(f"{eid}: OPENING TAG NOT FOUND")
        continue
    tag = m.group(0)
    lines.append(f"\n### elem {eid} opening tag:")
    lines.append(tag)
    # following ~2500 chars for links / sbs
    pos = m.start()
    chunk = hero_html[pos : pos + 3500]
    # close at next tn-elem
    nxt = re.search(r'<div[^>]*class="[^"]*tn-elem', chunk[100:])
    if nxt:
        chunk = chunk[: 100 + nxt.start()]
    for attr in (
        "cursor", "onclick", "href", "data-animate", "data-animate-sbs",
        "data-elem-type", "data-field-tip", "style=", "class=",
    ):
        if attr.rstrip("=") in chunk.lower() or attr in chunk:
            pass
    # extract all data-* and href/onclick/style from chunk tags
    attrs_found = re.findall(
        r'\s((?:data-[\w-]+|onclick|href|style|class|cursor)=["\'][^"\']{0,500})',
        chunk,
    )
    lines.append("  attrs sample:")
    for a in attrs_found[:40]:
        lines.append(f"    {a}")
    # cursor in CSS
    for rm in re.finditer(rf'[^{{}}]*{eid}[^{{}}]*\{{([^{{}}]+)\}}', all_css, re.S):
        body = rm.group(1)
        for prop in ("cursor", "pointer-events", "opacity", "z-index", "transition"):
            pm = re.search(rf"{prop}\s*:\s*([^;]+)", body, re.I)
            if pm:
                lines.append(f"  CSS {prop}: {pm.group(1).strip()}")

# JS / SBS / fade near sculpture IDs
lines.append("")
lines.append("=" * 72)
lines.append("## JS / SBS / FADE / HOVER near sculpture IDs")
lines.append("=" * 72)
search_ids = IMAGE_IDS + MASK_IDS
# search whole document for script mentions
for eid in search_ids:
    hits = []
    for m in re.finditer(re.escape(eid), text):
        ctx = text[max(0, m.start() - 200) : m.end() + 300]
        # classify
        kind = "html"
        if "<script" in text[max(0, m.start() - 5000) : m.start()].lower()[-200:]:
            kind = "near-script"
        hits.append((m.start(), ctx.replace("\n", " ")[:400]))
    lines.append(f"\n### mentions of {eid}: {len(hits)}")
    for i, (pos, ctx) in enumerate(hits[:8]):
        lines.append(f"  [{i}] @{pos}: ...{ctx}...")

# SBS animation attributes in hero
lines.append("")
lines.append("### data-animate / sbs / hover / fade in hero HTML")
for pat in [
    r'data-animate-sbs-[a-z-]+=["\'][^"\']+["\']',
    r'data-animate=["\'][^"\']+["\']',
    r'data-field-tip[^>]{0,200}',
    r'tn-atom__sbs[^"\']*',
    r'opacity\s*:\s*[^;]+',
    r'fade',
    r'hover',
]:
    found = re.findall(pat, hero_html, re.I)
    lines.append(f"  pattern {pat[:50]}: {len(found)} hits")
    for f in found[:15]:
        lines.append(f"    {f[:200]}")

# Look for tilda SBS JSON in hero
lines.append("")
lines.append("### SBS / animation JSON blobs mentioning sculpture ids")
for eid in IMAGE_IDS + MASK_IDS:
    for m in re.finditer(rf'.{{0,80}}{eid}.{{0,200}}', hero_html):
        s = m.group(0)
        if any(k in s.lower() for k in ("sbs", "anim", "opacity", "fade", "hover", "click", "int")):
            lines.append(s.replace("\n", " ")[:280])

# Also search scripts globally for these ids
lines.append("")
lines.append("### <script> blocks mentioning sculpture/mask ids")
for sm in re.finditer(r"<script[^>]*>(.*?)</script>", text, re.S | re.I):
    sc = sm.group(1)
    if any(eid in sc for eid in search_ids):
        lines.append("--- script hit ---")
        lines.append(sc[:5000])
        lines.append("--- end ---")

# data-elem-onclick / link wrappers for masks
lines.append("")
lines.append("=" * 72)
lines.append("## LINK / CLICK wrappers around masks")
lines.append("=" * 72)
for eid in MASK_IDS:
    m = re.search(rf'data-elem-id=["\']{eid}["\'][\s\S]{{0,2000}}', hero_html)
    if not m:
        continue
    chunk = m.group(0)
    links = re.findall(r'<a\s[^>]+>', chunk, re.I)
    onclick = re.findall(r'onclick=["\'][^"\']+["\']', chunk, re.I)
    lines.append(f"{eid}: links={links[:5]} onclick={onclick[:5]}")
    # data-field-link / data-field-tiporientation etc
    fields = re.findall(r'data-field-[\w-]+=["\'][^"\']*["\']', chunk)
    for f in fields:
        if any(k in f for k in ("link", "tip", "anim", "click", "cursor", "opacity", "bgcolor", "bgcolorhover", "container", "axis", "width", "height", "top", "left")):
            lines.append(f"  {f}")

# Image initial opacity from CSS
lines.append("")
lines.append("=" * 72)
lines.append("## IMAGE STACK opacities / visibility (which is default visible)")
lines.append("=" * 72)
for eid in IMAGE_IDS:
    opacities = []
    for m in re.finditer(rf'[^{{}}]*{eid}[^{{}}]*\{{([^{{}}]+)\}}', all_css, re.S):
        body = m.group(1)
        for prop in ("opacity", "visibility", "display", "z-index", "transition", "filter"):
            pm = re.search(rf"{prop}\s*:\s*([^;]+)", body, re.I)
            if pm:
                opacities.append(f"{prop}={pm.group(1).strip()}")
    lines.append(f"{eid}: {opacities}")

# HTML img tags with src
lines.append("")
lines.append("## IMAGE src mapping")
for eid in IMAGE_IDS:
    m = re.search(
        rf'data-elem-id=["\']{eid}["\'][\s\S]{{0,2500}}?<img[^>]+>',
        hero_html,
        re.I,
    )
    if m:
        img = re.search(r'<img[^>]+>', m.group(0), re.I).group(0)
        lines.append(f"{eid}: {img[:500]}")
    else:
        lines.append(f"{eid}: no img found")

# Menu glass bar CSS dump already done; also print bgcolor fields from HTML
lines.append("")
lines.append("=" * 72)
lines.append("## MENU GLASS 1753708847972 HTML fields")
lines.append("=" * 72)
if menu_html:
    m = re.search(rf'data-elem-id=["\']{MENU_SHAPE}["\'][\s\S]{{0,2500}}', menu_html)
    if m:
        fields = re.findall(r'data-field-[\w-]+=["\'][^"\']*["\']', m.group(0))
        for f in fields:
            lines.append(f"  {f}")
        lines.append("TAG+CHUNK:")
        lines.append(m.group(0)[:2000])
else:
    lines.append("menu rec not found")

# Kamni HTML
lines.append("")
lines.append("=" * 72)
lines.append("## KAMNI 1754519499336 HTML")
lines.append("=" * 72)
if kamni_html:
    m = re.search(rf'data-elem-id=["\']{KAMNI_IMG}["\'][\s\S]{{0,2500}}', kamni_html)
    if m:
        lines.append(m.group(0)[:2000])
        fields = re.findall(r'data-field-[\w-]+=["\'][^"\']*["\']', m.group(0))
        for f in fields[:40]:
            lines.append(f"  {f}")

out_text = "\n".join(lines)
OUT.write_text(out_text, encoding="utf-8")
print(f"Wrote {OUT} ({len(out_text)} chars, {len(lines)} lines)")
print("--- PREVIEW first 8000 chars ---")
print(out_text[:8000])
