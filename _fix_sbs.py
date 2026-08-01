# -*- coding: utf-8 -*-
import re, json
from pathlib import Path

text = Path("assets/design-ref/graviton-home.html").read_text(encoding="utf-8")
ids = [
    "1754533551002","1754533545859","1754533539903","1754525106997","1754533457046",
    "1754525657471","1754525692626","1754525697801","1754525709139",
]
out = ["# Full SBS opts (parsed)\n"]
for eid in ids:
    m = re.search(rf'<div[^>]*data-elem-id=["\']{eid}["\'][^>]*>', text)
    tag = m.group(0)
    om = re.search(r'data-animate-sbs-opts="(\[.*?\])"', tag)
    if not om:
        om = re.search(r"data-animate-sbs-opts='(\[.*?\])'", tag)
    raw = om.group(1)
    # Tilda uses single quotes inside
    data = eval(raw, {"__builtins__": {}})
    hidden = "t396__elem--anim-hidden" in tag
    src_m = re.search(r'src=["\']([^"\']+)', text[m.start():m.start()+2500])
    out.append(f"## {eid} anim-hidden={hidden}\n")
    if src_m:
        out.append(f"src: {src_m.group(1)}\n")
    out.append("```json\n" + json.dumps(data, ensure_ascii=False, indent=2) + "\n```\n")
    # timeline summary
    for i, step in enumerate(data):
        out.append(f"- step{i}: mx={step.get('mx')} my={step.get('my')} sx={step.get('sx')} op={step.get('op')} ti={step.get('ti')} dt={step.get('dt')} ea={step.get('ea')}\n")
    out.append("\n")

# headline unicode escapes
hm = re.search(r"data-replace-key='TZ'>(.*?)</span>", text, re.S)
inner = hm.group(1)
out.append("## Headline\n")
out.append("HTML: " + inner + "\n")
out.append("unicode_escape: " + inner.encode('unicode_escape').decode('ascii') + "\n")

# stats CSS key
out.append("\n## Stats 1753710408702 keys\n")
out.append("elem: backdrop-filter blur(30px); border-radius 30px\n")
out.append("atom: opacity 0.4; background-color #ffffff; border-radius 30px\n")

Path("assets/design-ref/hero_sbs_parsed.md").write_text("".join(out), encoding="utf-8")
print("OK", len(out), "lines")
print(inner.encode('unicode_escape').decode('ascii'))
