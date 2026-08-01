# -*- coding: utf-8 -*-
import re
import os
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "assets", "design-ref")
os.makedirs(OUT, exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=45) as r:
        return r.read()


html = fetch("https://graviton24.ru/").decode("utf-8", "replace")
open(os.path.join(OUT, "graviton-home.html"), "w", encoding="utf-8").write(html)
print("html", len(html))

links = re.findall(r'<link[^>]+>', html, re.I)
print("LINKS", len(links))
for l in links:
    print(l[:220])

css_urls = []
for l in links:
    m = re.search(r'href=["\']([^"\']+)["\']', l, re.I)
    if not m:
        continue
    href = m.group(1)
    if ".css" in href or "font" in href.lower() or "stylesheet" in l.lower():
        if href.startswith("//"):
            href = "https:" + href
        elif href.startswith("/"):
            href = "https://graviton24.ru" + href
        css_urls.append(href)

print("CSS_URLS")
for u in css_urls:
    print(" ", u)

# also collect preload / fonts / images from first screen-ish
fonts = re.findall(r'https?://[^"\']+font[^"\']+', html, re.I)
print("FONTS", fonts[:20])

# tilda / static assets often in style or data
img_candidates = re.findall(
    r'(https?://[^"\'\s>]+\.(?:jpg|jpeg|png|webp|svg|gif)(?:\?[^"\'\s>]*)?)',
    html,
    re.I,
)
# unique preserve order
seen = set()
imgs = []
for u in img_candidates:
    if u not in seen:
        seen.add(u)
        imgs.append(u)
print("IMGS", len(imgs))
for u in imgs[:40]:
    print(" ", u[:180])

# download stylesheets
combined = []
for i, u in enumerate(css_urls):
    try:
        data = fetch(u)
        path = os.path.join(OUT, f"sheet-{i}.css")
        open(path, "wb").write(data)
        text = data.decode("utf-8", "replace")
        combined.append(f"/* SOURCE {u} */\n{text}")
        print("saved css", u, len(data))
    except Exception as e:
        print("css fail", u, e)

open(os.path.join(OUT, "combined.css"), "w", encoding="utf-8").write("\n\n".join(combined))

# extract CSS variables and font-family from combined
blob = "\n".join(combined) + "\n" + html
vars_ = sorted(set(re.findall(r"--[a-zA-Z0-9_-]+\s*:\s*[^;{}]+", blob)))
print("VARS", len(vars_))
for v in vars_[:80]:
    print(" ", v.strip()[:160])

families = sorted(set(re.findall(r"font-family\s*:\s*([^;!}{]+)", blob, re.I)))
print("FAMILIES")
for f in families[:40]:
    print(" ", f.strip()[:160])

# colors hex near header/hero keywords
colors = sorted(set(re.findall(r"#[0-9a-fA-F]{3,8}", blob)))
print("HEX count", len(colors))
print("sample", colors[:60])
