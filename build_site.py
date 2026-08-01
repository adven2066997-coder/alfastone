# -*- coding: utf-8 -*-
"""Build all Альфастоун prototype HTML pages."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _gen_lib import *
from _hub_lib import HUBS, HUB_CDN, STUB_PAGES, BLOG_STUBS, BLOG_ARTICLES
from _decor_data import DECORS, BRANDS, COLORS, INCLUSIONS
from _atlanta_data import ATLANTA_SINKS

IMG = {
    "hero1": "assets/img/hero/slide-1.jpg",
    "hero2": "assets/img/hero/slide-2.jpg",
    "hero3": "assets/img/hero/slide-3.jpg",
    "factory": "https://images.unsplash.com/photo-1565193566173-7a0ee3dbe261?w=1200&h=800&fit=crop&q=85",
    "stone_texture": "https://images.unsplash.com/photo-1620626011761-996317b8d101?w=1200&h=800&fit=crop&q=85",
    "team_ruben": "assets/img/team/ruben.jpg",
    "team_grigoriy": "assets/img/team/grigoriy.jpg",
    "team_lidia": "assets/img/team/lidia.jpg",
    "dekory_tile": "https://images.unsplash.com/photo-1584627810564-93d9cbab8de0?w=640&h=400&fit=crop&q=85",
    "akciya_tile": "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=640&h=400&fit=crop&q=85",
    "project1": "assets/img/hero/slide-1.jpg",
    "project2": "assets/img/hero/slide-2.jpg",
    "project3": "assets/img/hero/slide-3.jpg",
}

PRODUCT_TILES = [
    ("stoleshnitsy", "stol_hero", "Столешницы"),
    ("podokonniki", "pod_hero", "Подоконники"),
    ("rakoviny", "rak_hero", "Мойки и раковины"),
    ("dushevye", "dus_hero", "Душевые поддоны"),
    ("recepcion", "rec_hero", "Стойки ресепшн"),
    ("mebel", "meb_hero", "Мебель из камня"),
    ("oblicovka", "obl_hero", "Облицовка стен"),
    ("lestnitsy", "les_hero", "Лестницы"),
]

MAP_EMBED = "https://yandex.ru/map-widget/v1/?ll=38.066613%2C55.724347&z=16&pt=38.066613%2C55.724347%2Cpm2rdm&text=%D0%9D%D0%BE%D0%B2%D0%BE%D0%BC%D0%B8%D0%BB%D0%B5%D1%82%D1%81%D0%BA%D0%BE%D0%B5%20%D1%88%D0%BE%D1%81%D1%81%D0%B5%2C%201%D0%B0"

ICON = {
    "materials": '<svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.4"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/></svg>',
    "calc": '<svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M4 4h16v16H4z"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M12 3l8 3v5c0 5-3.5 8-8 10-4.5-2-8-5-8-10V6z"/></svg>',
    "factory": '<svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M3 21V9l7-4 7 4v12"/><path d="M3 21h18"/></svg>',
    "quality": '<svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M12 2l2.4 7.4H22l-6 4.6 2.3 7-6.3-4.6L5.7 21l2.3-7-6-4.6h7.6z"/></svg>',
    "home": '<svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M3 10.5L12 3l9 7.5V20a1 1 0 01-1 1h-5v-6H9v6H4a1 1 0 01-1-1v-9.5z"/></svg>',
}

COMMON_FAQ_HOME = [
    ("Сколько стоит изделие из камня?", "Зависит от площади, формы и бренда материала. По фото или чертежу подготовим расчёт. Ориентир: кухонная столешница 3 м — от ~80 000 ₽.", "stoleshnitsy/index.html"),
    ("Работаете ли с кварцем?", "Нет — только <strong>акриловый и полиэфирный</strong> камень. Это даёт бесшовные формы и интегрированные мойки, которые кварцем не сделать.", "blog/akril-vs-kvarts.html"),
    ("Чем акрил лучше кварца?", "Бесшовность, интегрированные мойки, термоформинг и локальный ремонт. Кварц твёрже — честно расскажем плюсы и минусы.", "blog/akril-vs-kvarts.html"),
    ("Работаете только в Москве?", "Замер, изготовление и монтаж — Москва и МО. Готовые изделия <strong>отправляем в регионы</strong> в надёжной упаковке.", "kontakty/index.html"),
    ("Сколько ждать изготовление?", "Типовые изделия — от 7 рабочих дней, ресепшены и сложные формы — от 10 дней. Точный срок — в смете.", "kak-rabotaem/index.html"),
    ("Какая гарантия?", "24 месяца на изделие. Локальная реставрация акрила — по согласованию.", "garantiya/index.html"),
]


def img(key, depth=0):
    u = IMG[key]
    if u.startswith(("http://", "https://", "//")):
        return u
    abs_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), u.replace("/", os.sep))
    if not os.path.isfile(abs_path):
        if key in HUB_CDN:
            return HUB_CDN[key]
    rel = ("../" * depth) + u
    if os.path.isfile(abs_path):
        rel += f"?v={int(os.path.getmtime(abs_path))}"
    return rel


def write(rel_path, html):
    path = os.path.join(ROOT, rel_path.replace("/", os.sep))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("  ", rel_path)


def cta_section(depth, title=None, btn="Мы вам перезвоним"):
    title = title or CTA_TITLE
    return f"""<section class="section section--tight" id="zayavka-block">
  <div class="container">
    <div class="section__head"><h2 class="section__title">{title}</h2>
    <p class="section__lead">{CTA_LEAD}</p></div>
    <div class="grid grid--2" style="align-items:start">
      {lead_form(depth, btn=btn)}
      <div class="prose"><p><strong>Что будет дальше:</strong></p><ol style="padding-left:20px;color:var(--muted)">
      <li style="margin-bottom:8px">Позвоним или напишем в мессенджер в рабочее время</li>
      <li style="margin-bottom:8px">Обсудим размеры, декор и ориентир по срокам</li>
      <li style="margin-bottom:8px">Договоримся о бесплатном замере — если вам удобно</li></ol>
      <p class="mt-16">Удобнее написать: <a href="{TG_URL}" class="text-accent">Telegram @lidiales</a></p></div>
    </div>
  </div>
</section>"""


def hub_hero_actions(depth=1, anchor="#zayavka-block"):
    prefix = "../" * depth
    href = f"{prefix}index.html{anchor}" if depth else f"index.html{anchor}"
    if depth == 1 and anchor.startswith("#"):
        href = anchor
    return f'''<div class="hub-hero__actions">
  <a href="{href}" class="btn btn--green btn--uniform">Замер / заявка</a>
  <a href="{PHONE_RAW}" class="btn btn--outline btn--uniform">Позвонить</a>
  <a href="{WA_URL}" class="btn btn--outline btn--uniform" target="_blank" rel="noopener">WhatsApp</a>
  <a href="{TG_URL}" class="btn btn--outline btn--uniform" target="_blank" rel="noopener">Telegram</a>
</div>'''


def hub_nav_chips(items):
    chips = "".join(f'<a href="{href}" class="hub-chip">{label}</a>' for href, label in items)
    return f'<nav class="hub-chips" aria-label="Разделы страницы">{chips}</nav>'


def niche_card(img_key, title, text, depth=1):
    return f'''<article class="card card--niche">
  <div class="card__img card__img--photo"><img src="{img(img_key, depth)}" alt="{title}" loading="lazy"></div>
  <div class="card__body">
    <div class="card__title">{title}</div>
    <p class="card__text">{text}</p>
  </div>
</article>'''


def benefit_list(items):
    lis = "".join(f"<li>{it}</li>" for it in items)
    return f'<ul class="benefit-list">{lis}</ul>'


def showcase_grid(items, depth=1):
    html = '<div class="showcase-grid">'
    for img_key, title, meta, comment in items:
        html += f'''<article class="showcase-card">
  <div class="showcase-card__img"><img src="{img(img_key, depth)}" alt="{title}" loading="lazy"></div>
  <div class="showcase-card__body">
    <h3 class="showcase-card__title">{title}</h3>
    <p class="showcase-card__meta">{meta}</p>
    <p class="showcase-card__text">{comment}</p>
  </div>
</article>'''
    return html + "</div>"


def article_split(img_key, html, reverse=False, depth=1, alt="", extra_class=""):
    order = " article-split--reverse" if reverse else ""
    return f'''<div class="article-split{order}{extra_class}">
  <figure class="article-split__media"><img src="{img(img_key, depth)}" alt="{alt}" loading="lazy"></figure>
  <div class="article-split__text">{html}</div>
</div>'''


def team_card(img_key, name, role, bio, depth=0, photo_class=""):
    photo_cls = f"team__photo {photo_class}".strip()
    return f'''<div class="team__card">
  <div class="team__photo-frame"><img class="{photo_cls}" src="{img(img_key, depth)}" alt="{name}" width="132" height="176" loading="lazy"></div>
  <p class="team__role">{role}</p><p class="team__name">{name}</p>
  <p class="team__bio">{bio}</p>
</div>'''


def steps_flow_html(depth=0):
    tg_icon = SVG_TG.replace('width="18"', 'width="14"').replace('height="18"', 'height="14"')
    tg = f'<a href="{TG_URL}" class="step__btn step__btn--tg" target="_blank" rel="noopener">{tg_icon}<span>TG</span></a>'
    mx = f'<a href="{MAX_URL}" class="step__btn step__btn--max" target="_blank" rel="noopener">{max_icon_html(depth, with_text=False)}<span>MAX</span></a>'
    steps = [
        ("1", "Напишите нам в", None, "messengers"),
        ("2", "Расчёт", "по фото или чертежу", None),
        ("3", "Замер", "бесплатно в Москве и МО", None),
        ("4", "Договор", "и аванс удобным способом", None),
        ("5", "Изготовление", "от 7 рабочих дней", None),
        ("6", "Монтаж", "или отправка в регионы", None),
    ]
    parts = []
    for i, (num, title, desc, extra) in enumerate(steps):
        desc_html = f'<div class="step-flow__desc">{desc}</div>' if desc else ""
        if extra == "messengers":
            parts.append(f'''<div class="step-flow step-flow--messengers">
  <div class="step-flow__plate">
    <div class="step-flow__num">{num}</div>
    <h3 class="step-flow__title">{title}</h3>
  </div>
  <div class="step-flow__messengers">{tg}{mx}</div>
  {desc_html}
</div>''')
        else:
            parts.append(f'''<div class="step-flow">
  <div class="step-flow__plate">
    <div class="step-flow__num">{num}</div>
    <h3 class="step-flow__title">{title}</h3>
  </div>
  {desc_html}
</div>''')
        if i < len(steps) - 1:
            parts.append('<div class="step-flow__arrow" aria-hidden="true">→</div>')
    return '<div class="steps-flow">' + "".join(parts) + "</div>"


def stone_band_html():
    items = [
        (ICON["materials"], "Только акрил и полиэфир", (
            "Не работаем с кварцем — узкая специализация даёт бесшовные формы, интегрированные мойки и термоформинг.",
        )),
        (ICON["quality"], "Интегрированные мойки", (
            "Чаша монолитом из столешницы — без шва у бортика. То, что кварцу не под силу.",
        )),
        (ICON["factory"], "Полный спектр изделий", (
            "От столешницы до ресепшена, инфостойки и уличных форм — не только «столешницы+».",
        )),
        (ICON["shield"], "Ремонтопригодность", (
            "Царапины и сколы на акриле убираются на месте — без демонтажа изделия.",
        )),
        (ICON["calc"], "Расчёт по фото", (
            "Пришлите размеры или чертёж — подготовим ориентир по стоимости до выезда на замер.",
        )),
        (ICON["home"], "Отправка в регионы", (
            "Готовые изделия упаковываем и отгружаем по России. Монтаж — по согласованию.",
        )),
    ]
    return "".join(
        f'<div class="advantages-band__item"><div class="advantages-band__icon">{ic}</div>'
        f'<h3>{t}</h3>{"".join(f"<p>{p}</p>" for p in ps)}</div>'
        for ic, t, ps in items
    )


def blog_tile(href, img_key, meta, title, depth=1):
    return f'''<a href="{href}" class="blog-tile">
  <div class="blog-tile__img"><img src="{img(img_key, depth)}" alt="{title}" loading="lazy"></div>
  <div class="blog-tile__overlay"><span class="blog-tile__meta">{meta}</span><h3 class="blog-tile__title">{title}</h3></div>
</a>'''


def stub_hero_block(label, note, img_key, depth=1):
    return f"""
<div class="stub-hero">
  <img src="{img(img_key, depth)}" alt="" loading="lazy">
  <div class="stub-hero__overlay">
    <span class="stub-hero__badge">{label}</span>
    <p class="stub-hero__note">{note}</p>
  </div>
</div>"""


def simple_page(rel, depth, meta, h1, content_html, faq=None, cta_variant="default"):
    bc = meta.get("bc", [])
    faq_sec = ""
    if faq:
        faq_sec = f'<section class="section"><div class="container"><h2 class="section__title">Частые вопросы</h2>{faq_block(faq, depth)}</div></section>'
    cta_html = cta_section(depth) if cta_variant != False else ""
    body = f'{breadcrumbs(bc, depth)}<section class="page-hero"><div class="container"><h1>{h1}</h1></div></section>{content_html}{faq_sec}{cta_html}'
    write(rel, page(depth, meta, body, active=meta.get("active", ""), extra_schema={"faq": faq or [], "breadcrumbs": [(n, u) for n, u in bc]}))


HUB_PREFIX = {
    "stoleshnitsy": "stol", "podokonniki": "pod", "rakoviny": "rak", "dushevye": "dus",
    "recepcion": "rec", "mebel": "meb", "oblicovka": "obl", "lestnitsy": "les",
}


def register_hub_images():
    for hub in HUBS:
        folder = hub["slug"]
        pfx = HUB_PREFIX.get(folder, folder[:3])
        IMG[f"{pfx}_hero"] = f"assets/img/content/{folder}/{pfx}-hero.jpg"
        for img_key, _, _ in hub.get("types", []):
            slug = img_key.replace("_", "-")
            IMG[img_key] = f"assets/img/content/{folder}/{slug}.jpg"
        for key in ("article_img", "benefit_img"):
            if hub.get(key):
                slug = hub[key].replace("_", "-")
                IMG[hub[key]] = f"assets/img/content/{folder}/{slug}.jpg"
        prefix = hub["gallery_prefix"]
        for i in range(1, 9):
            k = f"{prefix}_{i}"
            IMG[k] = f"assets/img/content/{folder}/{prefix.replace('_', '-')}-{i}.jpg"
        hero = hub.get("types", [[None]])[0][0] if hub.get("types") else None
        if hero:
            IMG[f"{hub['slug']}_page"] = IMG.get(hero, IMG["hero1"])


def hub_gallery_generic(hub, depth=1):
    prefix = hub["gallery_prefix"]
    alt = hub["gallery_alt"]
    lb = hub["lightbox"]
    keys = [f"{prefix}_{i}" for i in range(1, 9)]
    imgs = "".join(
        f'<button type="button" class="gallery__item" data-lightbox="{lb}" '
        f'data-full="{img(k, depth)}" aria-label="Открыть фото {i}">'
        f'<img src="{img(k, depth)}" alt="{alt} — фото {i}" loading="lazy"></button>'
        for i, k in enumerate(keys, 1)
    )
    return f'<div class="gallery gallery--kitchen">{imgs}</div>'


def _hub_nav_items(hub):
    items = [
        ("#types", "Типы"),
        ("#examples", "Примеры"),
        ("#gallery", "Галерея"),
        ("#faq", "Вопросы"),
    ]
    extra = hub.get("extra_nav") or []
    if extra:
        items = items[:2] + extra + items[2:]
    return items


def build_product_hub(hub, extra_sections=None):
    depth = 1
    slug = hub["slug"]
    faq = hub["faq"]
    types_html = "".join(niche_card(k, t, d, depth) for k, t, d in hub["types"])
    showcase = showcase_grid(hub["showcase"], depth)
    hero_key = hub["types"][0][0]
    layout = hub.get("layout", "default")

    sublinks = ""
    if hub.get("subpages"):
        links = " · ".join(f'<a href="{href}">{label}</a>' for href, label in hub["subpages"])
        sublinks = f'<p class="section__lead mt-16">{links}</p>'

    types_sec = f"""
<section class="section section--tight section--peek-product" id="types">
  <div class="container">
    <div class="section__head"><h2 class="section__title">Что изготавливаем</h2>
    <p class="section__lead">{hub["types_lead"]}</p></div>
    <div class="grid grid--3 niche-grid">{types_html}</div>
    {sublinks}
  </div>
</section>"""

    showcase_sec = f"""
<section class="section section--alt" id="examples"><div class="container">
  <div class="section__head"><h2 class="section__title">Примеры решений</h2>
  <p class="section__lead">{hub["examples_lead"]}</p></div>
  {showcase}
</div></section>"""

    article_sec = f"""
<section class="section"><div class="container article-prose">
  {article_split(hub["article_img"], hub["article_html"], layout == "article_first", depth, hub["article_title"])}
</div></section>"""

    gallery_sec = f"""
<section class="section section--alt section--tight" id="gallery"><div class="container">
  <div class="section__head"><h2 class="section__title">Галерея</h2>
  <p class="section__lead">{hub["gallery_lead"]}</p></div>
  {hub_gallery_generic(hub, depth)}
</div></section>"""

    benefits_sec = f"""
<section class="section section--tight"><div class="container">
  <div class="section__head"><h2 class="section__title">Что учитываем на замере</h2></div>
  <div class="grid grid--2" style="align-items:start">
    <div class="prose"><p>{hub["benefit_intro"]}</p>
    {benefit_list(hub["benefits"])}</div>
    <div class="hero__visual"><img src="{img(hub['benefit_img'], depth)}" alt="{hub['h1']}" loading="lazy"></div>
  </div>
</div></section>"""

    faq_sec = f"""
<section class="section" id="faq"><div class="container"><h2 class="section__title">Вопросы и ответы</h2>{faq_block(faq, depth)}</div></section>"""

    hero = f"""
{breadcrumbs([(hub["bc"], "index.html")], depth)}
<section class="page-hero page-hero--split page-hero--peek page-hero--peek-product">
  <div class="container">
    <div class="hub-hero__intro hub-hero__intro--raised">
      <h1>{hub["h1"]}<br><span class="hub-hero__subline">{hub["subline"]}</span></h1>
      <p class="hub-hero__lead">{hub["lead"]}</p>
      {hub_hero_actions(depth)}
    </div>
    <div class="hub-hero hub-hero--kitchen hub-hero--compact">
      <div class="hub-hero__visual hub-hero__visual--wide">
        <img src="{img(hero_key, depth)}" alt="{hub['h1']}" loading="eager">
      </div>
      <div class="hub-hero__side">
        {hub_nav_chips(_hub_nav_items(hub))}
      </div>
    </div>
  </div>
</section>"""

    order = {
        "default": [types_sec, showcase_sec, article_sec, gallery_sec, benefits_sec],
        "benefits_first": [types_sec, benefits_sec, showcase_sec, article_sec, gallery_sec],
        "article_first": [types_sec, article_sec, showcase_sec, gallery_sec, benefits_sec],
        "gallery_early": [types_sec, gallery_sec, showcase_sec, article_sec, benefits_sec],
        "showcase_heavy": [types_sec, showcase_sec, article_sec, benefits_sec, gallery_sec],
    }
    sections = list(order.get(layout, order["default"]))
    if extra_sections:
        for anchor, html in extra_sections:
            if anchor == "#faq":
                sections.append(html)
            else:
                insert_at = len(sections) - 0
                for i, sec in enumerate(sections):
                    if 'id="faq"' in sec:
                        insert_at = i
                        break
                sections.insert(insert_at, html)
    sections.append(faq_sec)
    body = hero + "".join(sections) + cta_section(depth)

    write(f"{slug}/index.html", page(depth, {
        "title": hub["title"],
        "desc": hub["desc"],
        "path": hub["path"],
        "active": hub.get("active", slug),
        "og_image": img(hero_key, depth),
    }, body, extra_schema={"faq": faq, "breadcrumbs": [(hub["bc"], "index.html")]}))


def atlanta_catalog_html(depth=1):
    cards = []
    for s in ATLANTA_SINKS:
        cards.append(f'''<article class="model-card" data-room="{s['room']}" data-type="{s['type']}">
  <div class="model-card__img"><img src="{s['image']}" alt="{s['name']}" loading="lazy"></div>
  <div class="model-card__body">
    <p class="model-card__series">{s['series']}</p>
    <h3 class="model-card__title">{s['name']}</h3>
    <ul class="model-card__meta">
      <li>{s['type']}</li>
      <li>{s['size']}</li>
      <li>{s['material']}</li>
      <li>{s['room']}</li>
    </ul>
    <a href="#zayavka-block" class="btn btn--outline btn--sm btn--uniform">Запросить цену</a>
  </div>
</article>''')
    return f'''<section class="section section--alt" id="atlanta">
  <div class="container">
    <div class="section__head">
      <h2 class="section__title">Каталог Atlanta (ТД Атланта)</h2>
      <p class="section__lead">Литые мойки и раковины — для проектов и магазинов сантехники. Модели ниже — ориентир; уточним наличие и оттенок.</p>
    </div>
    <div class="grid grid--3 model-grid">{"".join(cards)}</div>
    <p class="section__subtitle mt-24"><a href="../opt/index.html" class="btn btn--outline btn--uniform">Условия для дилеров →</a></p>
  </div>
</section>'''


def build_rakoviny_hub():
    hub = next(h for h in HUBS if h["slug"] == "rakoviny")
    build_product_hub(hub, extra_sections=[("#atlanta", atlanta_catalog_html(1))])


def build_all_product_hubs():
    register_hub_images()
    for hub in HUBS:
        if hub["slug"] == "rakoviny":
            build_rakoviny_hub()
        else:
            build_product_hub(hub)


def decor_card(d, depth=1):
    promo = '<span class="decor-card__promo">Акция</span>' if d.get("promo") else ""
    return f'''<article class="decor-card" data-id="{d['id']}" data-brand="{d['brand']}" data-color="{d['color']}" data-inclusion="{d['inclusion']}">
  <div class="decor-card__img"><img src="{d['image']}" alt="{d['name']}" loading="lazy">{promo}</div>
  <div class="decor-card__body">
    <p class="decor-card__brand">{d['brand']}</p>
    <h3 class="decor-card__title">{d['name']}</h3>
    <p class="decor-card__meta">{d['color']} · {d['inclusion']} · {d.get('thickness', '')}</p>
    <div class="decor-card__actions">
      <button type="button" class="btn-compare" data-id="{d['id']}">Сравнить</button>
      <a href="sravnenie.html?ids={d['id']}">Открыть</a>
    </div>
  </div>
</article>'''


def decor_filters_html():
  def group(label, items, attr):
    btns = f'<button type="button" class="decor-filter is-active" data-filter="{attr}" data-value="">Все</button>'
    btns += "".join(f'<button type="button" class="decor-filter" data-filter="{attr}" data-value="{v}">{v}</button>' for v in items)
    return f'<div class="decor-filters__group"><span class="decor-filters__label">{label}</span><div class="decor-filters__btns">{btns}</div></div>'
  return f'''<div class="decor-filters" id="decorFilters">
  {group("Бренд", BRANDS, "brand")}
  {group("Цвет", COLORS, "color")}
  {group("Рисунок", INCLUSIONS, "inclusion")}
</div>'''


def build_decor_pages():
    depth = 1
    cards = "".join(decor_card(d, depth) for d in DECORS)
    body = f"""
{breadcrumbs([("Декоры камня", "index.html")], depth)}
<section class="page-hero page-hero--peek"><div class="container">
  <h1>Каталог декоров искусственного камня</h1>
  <p class="section__lead">36 декоров · 9 брендов · акрил и полиэфир. Образцы привозим на замер.</p>
  <p class="mt-16"><a href="sravnenie.html" class="btn btn--outline btn--uniform">Сравнение материалов →</a></p>
</div></section>
<section class="section section--tight"><div class="container">
  {decor_filters_html()}
  <p class="section__lead">Показано: <span id="decorCount">{len(DECORS)}</span> декоров</p>
  <div class="decor-grid" id="decorGrid">{cards}</div>
</div></section>
<div class="decor-compare-bar" id="decorCompareBar">
  <span>Выбрано: <strong id="decorCompareCount">0 / 4</strong></span>
  <button type="button" class="btn btn--green btn--uniform" id="decorCompareGo">Сравнить выбранные</button>
  <a href="sravnenie.html" class="btn btn--outline btn--uniform">Страница сравнения</a>
</div>
<script type="application/json" id="decorData">{json.dumps([{"id": d["id"], "name": d["name"], "brand": d["brand"], "color": d["color"], "inclusion": d["inclusion"], "image": d["image"], "promo": d.get("promo", False), "thickness": d.get("thickness", ""), "finish": d.get("finish", "")} for d in DECORS], ensure_ascii=False)}</script>
{cta_section(depth)}"""
    write("dekory/index.html", page(depth, {
        "title": "Каталог декоров искусственного камня — Grandex, Staron, Corian | Альфастоун",
        "desc": "36 декоров акрилового и полиэфирного камня. Фильтр по бренду, цвету и рисунку. Образцы на замере.",
        "path": "/dekory/",
        "active": "dekory",
        "og_image": IMG["dekory_tile"],
    }, body, extra_schema={"breadcrumbs": [("Декоры камня", "index.html")]}, extra_scripts=f'<script src="{asset("assets/js/decor-catalog.js", depth)}"></script>'))

    decor_json = json.dumps([{"id": d["id"], "name": d["name"], "brand": d["brand"], "color": d["color"],
                    "inclusion": d["inclusion"], "image": d["image"], "promo": d.get("promo", False),
                    "thickness": d.get("thickness", ""), "finish": d.get("finish", "")} for d in DECORS], ensure_ascii=False)
    compare_body = f"""
{breadcrumbs([("Декоры камня", "index.html"), ("Сравнение декоров", "sravnenie.html")], depth)}
<section class="page-hero"><div class="container">
  <h1>Сравнение декоров</h1>
  <p class="section__lead">До 4 декоров бок о бок — ссылку можно отправить менеджеру для коммерческого предложения.</p>
  <p class="mt-16"><button type="button" class="btn btn--outline btn--uniform" id="copyCompareLink">Скопировать ссылку</button></p>
</div></section>
<section class="section"><div class="container">
  <div id="decorCompareTable"></div>
  <p class="mt-24"><a href="index.html" class="btn btn--outline btn--uniform">← К каталогу декоров</a></p>
  <p class="mt-16 section__lead">Материалы: <a href="../blog/akril-vs-kvarts.html">акрил vs кварц</a> · <a href="../blog/akril-vs-poliester.html">акрил vs полиэфир</a></p>
</div></section>
<script type="application/json" id="decorData">{decor_json}</script>
{cta_section(depth)}"""
    write("dekory/sravnenie.html", page(depth, {
        "title": "Сравнение декоров искусственного камня | Альфастоун",
        "desc": "Сравните до 4 декоров Grandex, Staron, Corian и других. Shareable URL для КП.",
        "path": "/dekory/sravnenie.html",
    }, compare_body, extra_scripts=f'<script src="{asset("assets/js/decor-catalog.js", depth)}"></script><script>document.getElementById("copyCompareLink")&&document.getElementById("copyCompareLink").addEventListener("click",function(){{navigator.clipboard.writeText(location.href);this.textContent="Ссылка скопирована";}});</script>'))

    decors_json = [{"id": d["id"], "name": d["name"], "brand": d["brand"], "color": d["color"],
                    "inclusion": d["inclusion"], "image": d["image"], "promo": d.get("promo", False),
                    "thickness": d.get("thickness", ""), "finish": d.get("finish", "")} for d in DECORS]
    write("data/decors.json", json.dumps(decors_json, ensure_ascii=False, indent=2))


def build_akciya():
    depth = 1
    promos = [d for d in DECORS if d.get("promo")]
    cards = "".join(decor_card(d, depth) for d in promos)
    body = f"""
{breadcrumbs([("Акции", "index.html")], depth)}
<section class="page-hero page-hero--peek"><div class="container">
  <h1>Акции на декоры камня</h1>
  <p class="section__lead">Популярные белые и мраморные декоры — уточняйте условия у менеджера. Список обновляется.</p>
</div></section>
<section class="section section--tight"><div class="container">
  <div class="decor-grid">{cards or '<p class="section__lead">Акции уточняйте по телефону.</p>'}</div>
  <p class="section__subtitle mt-24"><a href="../dekory/index.html" class="btn btn--outline btn--uniform">Весь каталог декоров →</a></p>
</div></section>
{cta_section(depth, btn="Узнать условия акции")}"""
    write("akciya/index.html", page(depth, {
        "title": "Акции на искусственный камень — декоры со скидкой | Альфастоун",
        "desc": "Акционные декоры Grandex, Staron, Corian и других брендов. Москва и МО.",
        "path": "/akciya/",
        "active": "akciya",
    }, body, extra_schema={"breadcrumbs": [("Акции", "index.html")]}))


def build_stub_pages():
    st = STUB_PAGES["portfolio"]
    cards = "".join(
        f'<article class="card project-card card--stub">'
        f'<div class="card__img card__img--stub"><img src="{img(k, 1)}" alt="{title}" loading="lazy">'
        f'<span class="card__stub-badge">ЗАГЛУШКА</span></div>'
        f'<div class="card__body"><span class="tag">{tag}</span>'
        f'<h3 class="card__title mt-16">{title}</h3><p class="card__text">{meta}</p></div></article>'
        for k, tag, title, meta in st["cards"]
    )
    simple_page("portfolio/index.html", 1, {
        "title": st["title"], "desc": st["desc"], "path": st["path"],
        "active": st.get("active", ""), "bc": [(st["bc"], "index.html")],
    }, st["h1"],
    f'<section class="section"><div class="container">'
    f'{stub_hero_block(st["stub_label"], st["stub_note"], st["img_key"], 1)}'
    f'<div class="prose mt-24">{st["body"]}</div>'
    f'<div class="grid grid--3 mt-32">{cards}</div></div></section>')

    st = STUB_PAGES["blog"]
    existing = "".join(
        blog_tile(f"{slug}.html", art["img_key"], art["meta"], art["h1"].split(":")[0], 1)
        for slug, art in BLOG_ARTICLES.items()
    )
    stubs = "".join(
        f'<div class="blog-tile blog-tile--stub">'
        f'<div class="blog-tile__img blog-tile__img--stub">'
        f'<img src="{img(k, 1)}" alt="" loading="lazy">'
        f'<span class="blog-tile__stub-badge">ЗАГЛУШКА</span></div>'
        f'<div class="blog-tile__overlay"><span class="blog-tile__meta">{meta}</span>'
        f'<span class="blog-tile__title">{title}</span></div></div>'
        for href, k, meta, title in BLOG_STUBS
    )
    simple_page("blog/index.html", 1, {
        "title": st["title"], "desc": st["desc"], "path": st["path"], "bc": [(st["bc"], "index.html")],
    }, st["h1"],
    f'<section class="section"><div class="container">'
    f'{stub_hero_block(st["stub_label"], st["stub_note"], st["img_key"], 1)}'
    f'<div class="blog-tiles mt-32">{existing}{stubs}</div></div></section>')

    for href, k, meta, title in BLOG_STUBS:
        simple_page(f"blog/{href}", 1, {
            "title": f"{title} | {BRAND}",
            "desc": f"{title}. Статья в подготовке — заглушка для структуры сайта.",
            "path": f"/blog/{href}",
            "bc": [("Блог", "./index.html"), (title[:28], href)],
        }, title,
        f'<section class="section"><div class="container">'
        f'{stub_hero_block("ЗАГЛУШКА — статья", "Текст статьи будет добавлен.", k, 1)}'
        f'<div class="prose mt-24"><p>Пока читайте: '
        f'<a href="akril-vs-kvarts.html">акрил vs кварц</a>, '
        f'<a href="akril-vs-poliester.html">акрил vs полиэфир</a>.</p></div></div></section>')


def article_akril_vs_kvarts(depth=1):
    return f"""
{article_split("hero1", "<h2>Короткий ответ</h2><p><strong>Акрил</strong> выигрывает там, где нужны бесшовность, интегрированная мойка, радиусы и ремонт без демонтажа. <strong>Кварц</strong> — там, где важнее твёрдость и термостойкость.</p><p>Мы сознательно работаем только с акрилом и полиэфиром — это специализация, а не «не умеем кварц».</p>", False, depth, "Сравнение акрила и кварца")}
<h2>Где акрил объективно лучше</h2>
<ul>
<li><strong>Бесшовные стыки</strong> — шов полируется почти невидимо</li>
<li><strong>Интегрированная мойка</strong> — чаша из того же листа</li>
<li><strong>Термоформинг</strong> — радиусы, эркеры, сложные формы</li>
<li><strong>Ремонт на месте</strong> — царапины шлифуются у вас дома</li>
<li><strong>Тёплый на ощупь</strong> — приятнее в жилых интерьерах</li>
</ul>
<h2>Где кварц сильнее</h2>
<ul>
<li>Твёрдость и стойкость к царапинам</li>
<li>Термостойкость (горячая посуда)</li>
<li>Готовые слэбы для прямых столешниц</li>
</ul>
{article_callout("<p>Нужна столешница с интегрированной мойкой? Кварц не даст монолит — акрил даст. <a href=\"../stoleshnitsy/index.html\">Столешницы →</a></p>")}
<p><a href="akril-vs-poliester.html">Читать: акрил vs полиэфир →</a></p>"""


def article_akril_vs_poliester(depth=1):
    return f"""
{article_split("hero2", "<h2>Два вида искусственного камня</h2><p><strong>Акрил (PMMA)</strong> — универсальный материал для столешниц, моек и сложных форм. <strong>Полиэфир</strong> — чаще для литых моек и бюджетных задач; термоформинг ограничен.</p>", False, depth, "Акрил и полиэфир")}
<div class="table-wrap">
<table class="compare-table">
<thead><tr><th></th><th>Акрил (PMMA)</th><th>Полиэфир</th></tr></thead>
<tbody>
<tr><td>Термоформинг</td><td>Отлично</td><td>Ограничено</td></tr>
<tr><td>Бесшовная склейка</td><td>Да</td><td>Да</td></tr>
<tr><td>УФ-стойкость</td><td>Выше</td><td>Ниже — уточняйте для улицы</td></tr>
<tr><td>Ремонт</td><td>Шлифовка и полировка</td><td>Зависит от толщины покрытия</td></tr>
<tr><td>Цена</td><td>Шире вилка</td><td>Часто доступнее для моек</td></tr>
</tbody>
</table>
</div>
<p>Полиэфир — не «плохой» материал: для ряда моек и коммерческих задач он уместен. Подберём по сценарию на замере.</p>
<p><a href="../dekory/sravnenie.html">Таблица с кварцем →</a> · <a href="../dekory/index.html">Каталог декоров →</a></p>"""


def article_callout(html):
    return f'<aside class="article-callout">{html}</aside>'


def build_blog_articles():
    depth = 1
    articles = {
        "akril-vs-kvarts": (article_akril_vs_kvarts, "akril-vs-kvarts"),
        "akril-vs-poliester": (article_akril_vs_poliester, "akril-vs-poliester"),
    }
    for slug, (fn, key) in articles.items():
        art = BLOG_ARTICLES[key]
        simple_page(f"blog/{slug}.html", depth, {
            "title": art["title"],
            "desc": art["desc"],
            "path": f"/blog/{slug}.html",
            "bc": [("Блог", "./index.html"), (art["h1"][:30], f"{slug}.html")],
        }, art["h1"],
        f'<section class="section"><div class="container prose article-prose">{fn(depth)}</div></section>',
        cta_variant=False)


def build_index():
    tiles = "".join(
        f'<a href="{slug}/index.html" class="card tile-card"><div class="card__img" style="background-image:url(\'{img(img_key, 0)}\')">'
        f'<span class="tile-overlay"><strong>{title}</strong></span></div></a>'
        for slug, img_key, title in PRODUCT_TILES
    )
    tiles += f'''<a href="dekory/index.html" class="card tile-card"><div class="card__img" style="background-image:url('{IMG['dekory_tile']}')"><span class="tile-overlay"><strong>Декоры камня</strong></span></div></a>'''
    tiles += f'''<a href="akciya/index.html" class="card tile-card"><div class="card__img" style="background-image:url('{IMG['akciya_tile']}')"><span class="tile-overlay"><strong>Акции</strong></span></div></a>'''

    body = f"""
<div class="home-first-screen">
<section class="hero hero--g" id="hero">
  <div class="hero__stage">
    <div class="hero__shutters" aria-hidden="true">
      <span class="hero__shutter hero__shutter--l"></span>
      <span class="hero__shutter hero__shutter--r"></span>
      <span class="hero__shutter hero__shutter--t"></span>
      <span class="hero__shutter hero__shutter--b"></span>
    </div>
    <div class="hero__sculpture" aria-hidden="false">
      <div class="hero__sculpture-stack">
        <img class="hero__sculpture-img is-active" src="assets/img/hero/stone-r.png" alt="Альфастоун — акриловый камень" width="412" height="448" decoding="async" data-slide="0">
        <img class="hero__sculpture-img" src="assets/img/hero/sculpt-1.webp" alt="" width="412" height="448" decoding="async" data-slide="1" aria-hidden="true">
        <img class="hero__sculpture-img" src="assets/img/hero/sculpt-2.webp" alt="" width="412" height="448" decoding="async" data-slide="2" aria-hidden="true">
        <img class="hero__sculpture-img" src="assets/img/hero/sculpt-3.webp" alt="" width="412" height="448" decoding="async" data-slide="3" aria-hidden="true">
        <img class="hero__sculpture-img" src="assets/img/hero/sculpt-4.webp" alt="" width="412" height="448" decoding="async" data-slide="4" aria-hidden="true">
      </div>
    </div>

    <h1 class="hero__headline">изделия из<br>акрилового камня<br>на заказ</h1>

    <a class="hero__rating" href="{MAP_ROUTE}" target="_blank" rel="noopener">
      <span class="hero__rating-label">Яндекс.Карты и 2GIS</span>
      <span class="hero__rating-row"><span class="hero__stars" aria-hidden="true">★★★★★</span><span class="hero__rating-num">5.0</span></span>
    </a>

    <div class="hero__glass">
      <div class="hero__stats">
        <div class="hero__stat"><span class="hero__stat-num" data-count-to="30">20–30</span><span class="hero__stat-cap">проектов в месяц на производстве</span></div>
        <div class="hero__stat"><span class="hero__stat-num">от 7</span><span class="hero__stat-cap">дней — типовые изделия из камня</span></div>
        <div class="hero__stat"><span class="hero__stat-num">24</span><span class="hero__stat-cap">месяца гарантии на изделие</span></div>
      </div>
      <div class="hero__lead-row">
        <div class="hero__lead">
          <p class="hero__lead-title">сделаем вашу кухню <strong>бесшовной</strong></p>
          <p class="hero__lead-sub">Столешницы, интегрированные мойки и ресепшены из акрила и полиэфира. Москва и МО · отправка в регионы.<br><strong><u>Расчёт по фото или чертежу.</u></strong></p>
          <div class="hero__cta">
            <a href="#zayavka-block" class="hero__btn hero__btn--green btn--uniform">Рассчитать изделие</a>
            <a href="{TG_URL}" class="hero__btn hero__btn--tg btn--uniform" target="_blank" rel="noopener noreferrer">{SVG_TG}<span>Telegram</span></a>
          </div>
        </div>
        <img class="hero__portrait" src="{img('team_lidia', 0)}" alt="Лидия Лескова" width="66" height="96" loading="lazy">
      </div>
    </div>
  </div>
</section>

<section class="section products section--crawl" id="products">
  <div class="products__overlap" aria-hidden="true">
    <img src="assets/img/hero/kamni.webp" alt="" class="products__overlap-img" width="470" height="180" decoding="async">
  </div>
  <h2 class="section__title">Продукция</h2>
  <p class="section__subtitle">Изделия из акрилового и полиэфирного камня — собственное производство</p>
  <div class="products__grid products__grid--6">{tiles}</div>
</section>
</div>

<section class="section" id="team">
  <h2 class="section__title">Команда</h2>
  <div class="stats-row">
    <div class="stat"><span class="stat__num">20–30</span><span class="stat__label">проектов в месяц</span></div>
    <div class="stat"><span class="stat__num">от 7</span><span class="stat__label">дней — типовые изделия</span></div>
    <div class="stat"><span class="stat__num">24</span><span class="stat__label">месяца гарантии</span></div>
  </div>
  <div class="team">
    {team_card("team_ruben", "Рубен Аллахвердян", "Директор производства", "Управление производством и сложные проекты из камня.", 0)}
    {team_card("team_lidia", "Лидия Лескова", "Дизайнер", "Подбор декора, эскиз и сопровождение до монтажа.", 0)}
    {team_card("team_grigoriy", "Григорий Аллахвердян", "Технолог", "Технология склейки, термоформинг и контроль качества.", 0)}
  </div>
  <p class="section__subtitle mt-24"><a href="o-proizvodstve/index.html" class="btn btn--outline btn--uniform">О производстве</a></p>
</section>

<section class="advantages-band" id="advantages">
  <div class="advantages-band__bg" style="background-image:url('{img('stone_texture', 0)}')"></div>
  <div class="container advantages-band__inner">
    <h2 class="advantages-band__title">Мастерская акрилового и полиэфирного камня</h2>
    <p class="advantages-band__lead">Любые изделия и сложные бесшовные формы — не только столешницы</p>
    <div class="advantages-band__grid">{stone_band_html()}</div>
  </div>
</section>

<section class="section howto" id="steps">
  <h2 class="section__title">Как мы работаем</h2>
  {steps_flow_html(0)}
</section>

<section class="section">
  <div class="container">
    <div class="section__head"><h2 class="section__title" id="faq">Частые вопросы</h2></div>
    {faq_block(COMMON_FAQ_HOME, 0)}
  </div>
</section>

<section class="section callback" id="contacts">
  <div class="section__head contacts-head" id="zayavka-block">
    <h2 class="section__title">Контакты и как добраться</h2>
    <p class="section__lead">{ADDRESS} · Пн–Пт 9–18, Сб 10–15</p>
  </div>
  <div class="contacts-block contacts-block--center">
    <div class="contacts-block__info">
      <p>Запишитесь на замер — выезд бесплатно по Москве и области. Рассчитаем изделие по фото или чертежу.</p>
      {lead_form(0)}
      <div class="btn-row btn-row--center">
        <a href="{MAP_ROUTE}" class="btn btn--route btn--uniform" target="_blank" rel="noopener">{SVG_NAV}<span>Построить маршрут</span></a>
      </div>
    </div>
    <div class="contacts-block__map">
      <iframe src="{MAP_EMBED}" title="Карта — {BRAND}" loading="lazy" allowfullscreen></iframe>
    </div>
  </div>
</section>
"""
    write("index.html", page(0, {
        "title": "Изделия из искусственного (акрилового) камня на заказ в Москве и МО — Альфастоун",
        "desc": "Столешницы, интегрированные мойки, подоконники, ресепшены. Только акрил и полиэфир. Замер, изготовление, монтаж. Отправка в регионы.",
        "path": "/",
        "og_image": IMG["hero1"],
    }, body, home=True, extra_schema={"faq": COMMON_FAQ_HOME}))


def build_structural_pages():
    depth = 1

    simple_page("dizaineram/index.html", depth, {
        "title": "Дизайнерам: изделия из камня по чертежам | Альфастоун",
        "desc": "Расчёт по чертежу, образцы декоров, бесшовные формы и коммерческие объекты.",
        "path": "/dizaineram/", "bc": [("Дизайнерам", "index.html")],
    }, "Дизайнерам и архитекторам: камень по вашим чертежам",
    f'''<section class="section section--tight"><div class="container">
    <div class="prose prose--wide">
    <p>Воплотим проект в <strong>акриле или полиэфире</strong> точно по чертежу: радиусы, интеграции, бесшовные переходы столешница → фартук → подоконник.</p>
    <ul>
    <li>Расчёт по визуализации или DWG</li>
    <li>Библиотека декоров — <a href="../dekory/index.html">каталог</a></li>
    <li>Ресепшены, короба под тачскрины, нестандарт</li>
    <li>Размещение в портфолио — по согласованию</li>
    </ul>
    </div>
    {article_split("rec_type2", "<p>Работаем как производственное звено студии: клиент остаётся у дизайнера. Согласованный эскиз — без отступлений на объекте.</p>", True, depth, "Проект дизайнера")}
    </div></section>''')

    simple_page("podryadchikam/index.html", depth, {
        "title": "Подрядчикам: изделия из камня на объект | Альфастоун",
        "desc": "Договор, документы, монтаж на объекте. HoReCa, офисы, жилые комплексы.",
        "path": "/podryadchikam/", "bc": [("Подрядчикам", "index.html")],
    }, "Подрядчикам и застройщикам",
    '<section class="section"><div class="container prose"><p>Изготовление → доставка → <strong>монтаж на объекте</strong>. Договор, закрывающие документы. Безнал с НДС или без.</p><p>Сроки согласуем под график стройки. Столешницы, ресепшены, санузлы, партии для объектов.</p></div></section>')

    simple_page("opt/index.html", depth, {
        "title": "Магазинам сантехники: мойки оптом | Альфастоун",
        "desc": "Литые мойки и раковины из искусственного камня — опт от производителя.",
        "path": "/opt/", "bc": [("Опт", "index.html")],
    }, "Магазинам сантехники: мойки и раковины оптом",
    f'''<section class="section"><div class="container prose">
    <p><strong>Литые мойки и раковины</strong> из акрила и полиэфира — под реализацию в магазинах сантехники.</p>
    <ul>
    <li>Дилерские цены и шкала скидок</li>
    <li>Каталог моделей <a href="../rakoviny/index.html#atlanta">Atlanta</a></li>
    <li>Выставочные образцы</li>
    <li>Отгрузка в регионы</li>
  <li>Персональный менеджер</li>
    </ul>
    <p><a href="../rakoviny/index.html" class="btn btn--green btn--uniform">Каталог моек →</a></p>
    </div></section>''')

    simple_page("o-proizvodstve/index.html", depth, {
        "title": "О производстве Альфастоун: мастерская камня в Балашихе",
        "desc": "Специализация на акриле и полиэфире. Термоформинг, склейка, полировка. Команда.",
        "path": "/o-proizvodstve/", "active": "o-proizvodstve", "bc": [("О производстве", "index.html")],
        "og_image": IMG["factory"],
    }, "О компании Альфастоун: мастерская акрилового камня",
    f'''<section class="section section--tight"><div class="container">
    <div class="about-deck">
      <figure class="about-deck__hero">
        <img src="{img('factory', depth)}" alt="Производство {BRAND}" loading="eager">
        <figcaption class="about-deck__caption">Производство в Балашихе — экскурсия по записи</figcaption>
      </figure>
      <div class="about-deck__intro prose">
        <p class="about-deck__lead"><strong>Альфастоун</strong> — мастерская изделий из акрилового и полиэфирного камня. Не работаем с кварцем — это специализация, а не ограничение.</p>
        <p>Бесшовные монолиты, интегрированные мойки, радиусы и ремонт без демонтажа — то, ради чего выбирают акрил.</p>
      </div>
    </div>
    </div></section>
<section class="section"><div class="container">
    <h2 class="section__title">Команда</h2>
    <div class="team team--about">
      {team_card("team_ruben", "Рубен Аллахвердян", "Директор производства", "Сложные проекты и контроль качества.", depth)}
      {team_card("team_lidia", "Лидия Лескова", "Дизайнер", "Декор, эскиз, сопровождение объекта.", depth)}
      {team_card("team_grigoriy", "Григорий Аллахвердян", "Технолог", "Склейка, термоформинг, снабжение.", depth)}
    </div>
    </div></section>''')

    simple_page("kak-rabotaem/index.html", depth, {
        "title": "Как мы работаем: замер, расчёт, изготовление | Альфастоун",
        "desc": "Этапы от заявки до монтажа или отправки в регионы.",
        "path": "/kak-rabotaem/", "bc": [("Как мы работаем", "index.html")],
    }, "Как мы работаем",
    f'<section class="section"><div class="container">{steps_flow_html(depth)}</div></section>')

    simple_page("garantiya/index.html", depth, {
        "title": "Гарантия 24 месяца | Альфастоун",
        "desc": "Гарантия на изделия из искусственного камня. Сервис и реставрация.",
        "path": "/garantiya/", "bc": [("Гарантия", "index.html")],
    }, "Гарантия 24 месяца",
    f'''<section class="section"><div class="container prose">
    <p><strong>24 месяца</strong> гарантии на изделие при соблюдении правил эксплуатации.</p>
    <h2>Реставрация акрила</h2>
    <p>Локальные царапины и сколы устраняем шлифовкой и полировкой — часто без демонтажа столешницы.</p>
    <h2>Договор</h2>
    <p>Фиксированная спецификация: размеры, декор, срок, стоимость. Без скрытых доплат по согласованным позициям.</p>
    </div></section>''')

    simple_page("kontakty/index.html", depth, {
        "title": f"Контакты {BRAND}: Москва и МО",
        "desc": "Адрес в Балашихе, телефон, мессенджеры. Бесплатный замер.",
        "path": "/kontakty/", "active": "kontakty", "bc": [("Контакты", "index.html")],
    }, "Контакты",
    f'''<section class="section"><div class="container contacts-page">
    <div class="contacts-page__top">
      <div class="contacts-page__photo">
        <img src="{IMG['factory']}" alt="Производство {BRAND}" loading="lazy">
      </div>
      <div class="contacts-page__details">
        <h2 class="contacts-page__subtitle">Адрес и режим</h2>
        <ul class="contacts-page__list">
          <li><strong>Адрес:</strong> {ADDRESS}</li>
          <li><strong>Телефон:</strong> <a href="{PHONE_RAW}">{PHONE}</a></li>
          <li><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><strong>Telegram:</strong> <a href="{TG_URL}">@lidiales</a></li>
          <li><strong>Режим:</strong> Пн–Пт 9–18, Сб 10–15</li>
        </ul>
        <a href="{MAP_ROUTE}" class="btn btn--route btn--uniform" target="_blank" rel="noopener">{SVG_NAV}<span>Маршрут</span></a>
      </div>
    </div>
    <div class="contacts-page__map">
      <iframe src="{MAP_EMBED}" title="Карта" loading="lazy" allowfullscreen></iframe>
    </div>
    <div class="contacts-page__form" id="zayavka">
      <h2 class="section__title">Заявка</h2>
      {lead_form(depth)}
    </div>
    </div></section>''', cta_variant=False)


def build_all():
    global ROOT
    ROOT = os.path.dirname(os.path.abspath(__file__))
    print(f"Building {BRAND} site...")
    register_hub_images()
    build_index()
    build_all_product_hubs()
    build_decor_pages()
    build_akciya()
    build_structural_pages()
    build_stub_pages()
    build_blog_articles()

    pages = [
        "/",
        "/stoleshnitsy/", "/podokonniki/", "/rakoviny/", "/dushevye/",
        "/recepcion/", "/mebel/", "/oblicovka/", "/lestnitsy/",
        "/dekory/", "/dekory/sravnenie.html", "/akciya/",
        "/dizaineram/", "/podryadchikam/", "/opt/",
        "/o-proizvodstve/", "/kak-rabotaem/", "/garantiya/",
        "/portfolio/", "/blog/",
        "/blog/akril-vs-kvarts.html", "/blog/akril-vs-poliester.html",
        "/blog/uhod-za-akrilom.html", "/blog/remont-stoleshnitsy.html", "/blog/integrirovannaya-moyka.html",
        "/kontakty/",
    ]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for p in pages:
        loc = BASE + (p if p.endswith("/") or p.endswith(".html") else p + "/")
        sm += f"  <url><loc>{loc}</loc></url>\n"
    sm += "</urlset>"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print("Done:", len(pages), "URLs in sitemap")


if __name__ == "__main__":
    build_all()
