# -*- coding: utf-8 -*-
"""Copy Liana assets and apply Альфастоун light theme."""
import os
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
LIANA = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "Лиана", "сайт")
if not os.path.isdir(LIANA):
    LIANA = r"C:\Users\user\Desktop\CURSOR\Лиана\сайт"

for sub in ("assets/css", "assets/js", "assets/img/team", "assets/img/icons"):
    os.makedirs(os.path.join(ROOT, sub), exist_ok=True)

shutil.copy2(os.path.join(LIANA, "assets/css/main.css"), os.path.join(ROOT, "assets/css/main.css"))
shutil.copy2(os.path.join(LIANA, "assets/js/main.js"), os.path.join(ROOT, "assets/js/main.js"))
for f in ("favicon.svg",):
    src = os.path.join(LIANA, "assets", f)
    if os.path.isfile(src):
        shutil.copy2(src, os.path.join(ROOT, "assets", f))
for folder in ("team", "icons"):
    src_dir = os.path.join(LIANA, "assets/img", folder)
    dst_dir = os.path.join(ROOT, "assets/img", folder)
    if os.path.isdir(src_dir):
        for fn in os.listdir(src_dir):
            shutil.copy2(os.path.join(src_dir, fn), os.path.join(dst_dir, fn))

css_path = os.path.join(ROOT, "assets/css/main.css")
with open(css_path, encoding="utf-8") as f:
    css = f.read()

css = css.replace("/* Liana", "/* Альфастоун")
css = css.replace(
    "--bg-dark:#2c2c2c;--bg-dark2:#353535;--bg-header:#262626;",
    "--bg-dark:#e8e8ea;--bg-dark2:#f4f4f5;--bg-header:#ffffff;",
)
css = css.replace("--green:#3aa51f;--green-dark:#32901b;", "--green:#c41e3a;--green-dark:#a01830;")
css = css.replace("--grad-a:#7b5cff;--grad-b:#4ec5f7;", "--grad-a:#c41e3a;--grad-b:#a01830;")
css = css.replace(
    "--text:#f3f0ec;--text-muted:#c7c1b9;--line:#4a453f;",
    "--text:#1a1a1c;--text-muted:#5c5c62;--line:#d0d0d4;",
)
css = css.replace(
    "--silver-grad:linear-gradient(to top right,#6e6a64 0%,#dcd8d2 50%,#ece8e2 100%);",
    "--silver-grad:linear-gradient(to top right,#a8a8ac 0%,#e8e8ec 50%,#f8f8fa 100%);\n  --muted:var(--text-muted);",
)

css += """
/* Альфастоун light theme */
.header{box-shadow:0 1px 0 rgba(0,0,0,.08)}
.burger{background:rgba(0,0,0,.04);border-color:rgba(0,0,0,.1)}
.burger span{background:var(--text)}
.header__cell:hover,.nav-dd:hover .nav-dd__btn{color:var(--green)}
.logo__circle{background-image:linear-gradient(135deg,#fff,#f4f4f5),var(--silver-grad);box-shadow:0 8px 22px rgba(0,0,0,.12)}
.logo__text{font-family:var(--font-head);font-size:14px;font-weight:700;color:var(--green);letter-spacing:.04em}
.footer__brand{font-family:var(--font-head);font-size:20px;color:var(--green);margin-bottom:8px}
.hero{background-color:#d8d8dc}
.text-accent{color:var(--green)}
.decor-filters{margin-bottom:28px}
.decor-filters__group{margin-bottom:16px}
.decor-filters__label{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--text-muted);margin-bottom:8px}
.decor-filters__btns{display:flex;flex-wrap:wrap;gap:8px}
.decor-filter{padding:8px 14px;border:1px solid var(--line);border-radius:20px;background:#fff;font-size:13px;cursor:pointer}
.decor-filter.is-active,.decor-filter:hover{border-color:var(--green);color:var(--green)}
.decor-filter.is-active{background:var(--green);color:#fff}
.decor-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:20px}
.decor-card{border:1px solid transparent;border-radius:8px;overflow:hidden;background-image:linear-gradient(#fff,#fff),var(--silver-grad);background-origin:border-box;background-clip:padding-box,border-box}
.decor-card.is-hidden{display:none}
.decor-card__img{position:relative;aspect-ratio:4/3}
.decor-card__img img{width:100%;height:100%;object-fit:cover}
.decor-card__promo{position:absolute;top:8px;left:8px;background:var(--green);color:#fff;font-size:11px;padding:4px 8px;border-radius:4px}
.decor-card__body{padding:14px}
.decor-card__brand{font-size:11px;color:var(--text-muted);text-transform:uppercase}
.decor-card__title{font-family:var(--font-head);font-size:16px;margin:4px 0}
.decor-card__meta{font-size:12px;color:var(--text-muted)}
.decor-card__actions{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
.decor-card__actions button,.decor-card__actions a{font-size:12px;padding:6px 10px;border-radius:4px;border:1px solid var(--line);background:#fff;cursor:pointer;text-decoration:none;color:var(--text)}
.btn-compare.is-selected{background:var(--green)!important;color:#fff!important;border-color:var(--green)!important}
.decor-compare-bar{position:fixed;bottom:0;left:0;right:0;z-index:300;background:#fff;border-top:1px solid var(--line);padding:12px 20px;display:flex;align-items:center;justify-content:center;gap:16px;box-shadow:0 -4px 20px rgba(0,0,0,.1);transform:translateY(100%);transition:transform .3s}
.decor-compare-bar.is-visible{transform:none}
.decor-compare-table{width:100%;border-collapse:collapse;margin-top:24px}
.decor-compare-table th,.decor-compare-table td{padding:12px;border:1px solid var(--line);font-size:14px}
.decor-compare-table th{background:var(--bg-dark2)}
.decor-compare-table img{width:120px;height:90px;object-fit:cover;border-radius:4px}
.atlanta-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:20px}
.atlanta-card{border:1px solid transparent;border-radius:8px;overflow:hidden;background-image:linear-gradient(#fff,#fff),var(--silver-grad);background-origin:border-box;background-clip:padding-box,border-box}
.atlanta-card__img{aspect-ratio:4/3}
.atlanta-card__img img{width:100%;height:100%;object-fit:cover}
.atlanta-card__body{padding:14px}
.atlanta-card__series{font-size:11px;color:var(--green);text-transform:uppercase}
.atlanta-card__title{font-family:var(--font-head);font-size:17px;margin:4px 0}
.atlanta-card__meta{font-size:13px;color:var(--text-muted)}
"""

with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

# Extend main.js hero overlay for light theme
js_path = os.path.join(ROOT, "assets/js/main.js")
with open(js_path, encoding="utf-8") as f:
    js = f.read()
js = js.replace(
    "var overlay = 'linear-gradient(rgba(20,17,14,.35), rgba(20,17,14,.45)), ';",
    "var overlay = 'linear-gradient(rgba(30,30,32,.25), rgba(30,30,32,.45)), ';",
)
with open(js_path, "w", encoding="utf-8") as f:
    f.write(js)

print("Assets ready:", css_path)
