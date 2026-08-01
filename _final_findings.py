# -*- coding: utf-8 -*-
"""Final consolidated findings dump."""
import ast
import json
import re
from pathlib import Path

ROOT = Path(".")
text = (ROOT / "assets/design-ref/graviton-home.html").read_text(encoding="utf-8")
css_all = "\n".join(
    m.group(1)
    for m in re.finditer(r"<style[^>]*>(.*?)</style>", text, re.S | re.I)
    if any(x in m.group(1) for x in ("1188850476", "1188975086", "1188836236"))
)

def rules_for(eid, recid=None):
    out = []
    for m in re.finditer(
        rf'([^{{}}]*data-elem-id=["\']?{eid}["\']?[^{{}}]*)\{{([^{{}}]+)\}}',
        css_all,
        re.S,
    ):
        sel, body = m.group(1).strip(), m.group(2).strip()
        if recid and f"rec{recid}" not in sel and recid not in sel:
            # still include atom rules under elem
            if eid not in sel:
                continue
        out.append(f"{sel} {{\n  " + body.replace(";", ";\n  ").rstrip() + "\n}")
    return "\n\n".join(out)

def tag_for(eid):
    m = re.search(rf'<div[^>]*data-elem-id=["\']{eid}["\'][^>]*>', text)
    return m.group(0) if m else None

def sbs_opts(tag):
    if not tag:
        return None
    m = re.search(r'data-animate-sbs-opts=["\'](.*?)["\']', tag)
    if not m:
        return None
    raw = m.group(1).replace("'", '"')
    try:
        return json.loads(raw)
    except Exception:
        try:
            return ast.literal_eval(m.group(1))
        except Exception:
            return m.group(1)

imgs = {
    "1754533551002": "4.webp (last/longest hold dt=5300)",
    "1754533545859": "3.webp",
    "1754533539903": "2_1.webp",
    "1754525106997": "1_1.webp (no anim-hidden; starts visible)",
    "1754533457046": "derevo.webp (base/hold)",
}
masks = ["1754525657471", "1754525692626", "1754525697801", "1754525709139"]

lines = []
lines.append("# Graviton hero sculpture — consolidated findings\n")

lines.append("## 1. Full CSS — sculpture images\n")
for eid in imgs:
    lines.append(f"### {eid} — {imgs[eid]}\n```css\n{rules_for(eid, '1188850476')}\n```\n")

lines.append("## 1b. Full CSS — mask shapes\n")
for eid in masks:
    lines.append(f"### {eid}\n```css\n{rules_for(eid, '1188850476')}\n```\n")

lines.append("## 1c. Headline 1753709918241 typography CSS\n```css\n")
lines.append(rules_for("1753709918241", "1188850476"))
lines.append("\n```\n")
lines.append("Key: font-size:22px (14px @360); color:#000000; font-family:var(--t-text-font,Arial); font-weight:500; line-height:1.05; letter-spacing:0.2px; text-transform:uppercase\n")

lines.append("## 1d. Stats band 1753710408702\n```css\n")
lines.append(rules_for("1753710408702", "1188850476"))
lines.append("\n```\n")
lines.append("Key: bg #ffffff @ opacity 0.4 on .tn-atom; backdrop-filter:blur(30px) on elem; border-radius:30px (20px mobile)\n")

lines.append("## 1e. Menu glass #rec1188836236 shape 1753708847972\n```css\n")
lines.append(rules_for("1753708847972", "1188836236"))
lines.append("\n```\n")
lines.append("Key: bg #ffffff @ opacity 0.3; backdrop-filter:blur(10px); border-radius:12px; 1152x54\n")

lines.append("## 2. SBS animation (NOT click slider)\n")
lines.append("No onclick, no cursor:pointer, no custom JS referencing these IDs.\n")
lines.append("Switching is Tilda Step-by-Step (SBS) on `blockintoview` with staggered opacity timelines.\n")
lines.append("Class `t396__elem--anim-hidden` + CSS `opacity:0` until SBS runs on: 1754533551002, 1754533545859, 1754533539903.\n")
lines.append("Visible from start (no anim-hidden): 1754525106997 (1_1.webp), 1754533457046 (derevo.webp).\n\n")
for eid in list(imgs) + masks:
    tag = tag_for(eid)
    opts = sbs_opts(tag)
    lines.append(f"### SBS {eid}\n```json\n{json.dumps(opts, ensure_ascii=False, indent=2)}\n```\n")

lines.append("## 3. Headline HTML\n")
lines.append("```html\n<span data-replace-key='TZ'>регистрация товарного знака и&nbsp;логотипа<br />под ключ</span>\n```\n")
lines.append("Unicode: регистрация товарного знака и логотипа / под ключ\n")
lines.append("Also: data-animate-style=fadeinup duration=1 delay=2 distance=40\n")

lines.append("## 4. Left/right shapes are NOT slider controls\n")
lines.append("- type=shape, bg #e5e3e0, pointer-events:none\n")
lines.append("- No href, onclick, cursor\n")
lines.append("- SBS reveal masks that slide away on blockintoview:\n")
lines.append("  - LEFT 1754525657471: mx -170 then scale 0 / op 0\n")
lines.append("  - RIGHT 1754525692626: mx +170 then scale 0 / op 0\n")
lines.append("  - TOP 1754525697801: my -230 then hide\n")
lines.append("  - BOTTOM 1754525709139: my +230 then hide\n")
lines.append("- They form a closing shutter over the sculpture that opens outward\n")

lines.append("## 5. Kamni overlap 1754519499336 in rec1188975086\n```css\n")
lines.append(rules_for("1754519499336", "1188975086"))
lines.append("\n```\n")
lines.append("Geometry: top:-176px; left:calc(50% - 600px + 385px); width:470px; height:auto; z-index:3\n")

lines.append("## 6. build_site.py home hero path\n")
lines.append("Function: `build_index()` — emits `index.html` via `write(..., page(...))`.\n")
lines.append("Hero is an f-string template (`hero hero--stone`), NOT Tilda IDs.\n")
lines.append("CSS lives in `assets/css/graviton-skin.css` (Airy stone hero) + `assets/css/main.css` (.hero*).\n")
lines.append("Edit path for visual parity: primarily `build_site.py` `build_index()` body + `graviton-skin.css`; regenerate index with build_site (don't hand-edit index.html long-term).\n")

lines.append("## 7. Screenshots\n")
for name in ("graviton-first.png", "local-first.png"):
    p = ROOT / "assets/design-ref" / name
    lines.append(f"- {name}: exists={p.exists()} size={p.stat().st_size if p.exists() else 0}\n")

out = ROOT / "assets/design-ref/HERO_SCULPTURE_FINDINGS.md"
out.write_text("".join(lines), encoding="utf-8")
print("Wrote", out, "chars", out.stat().st_size)
