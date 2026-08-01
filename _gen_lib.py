# -*- coding: utf-8 -*-
"""Shared HTML parts for Альфастоун site generator."""
import json

ROOT = None
BASE = "https://alfastoun.ru"
PHONE = "+7 961 425-26-60"
PHONE_RAW = "tel:+79614252660"
EMAIL = "lidiales@list.ru"
ADDRESS = "Балашиха, Новомилетское шоссе, 1а"
MAP_ROUTE = "https://yandex.ru/maps/1/moscow-and-moscow-oblast/house/novomiletskoye_shosse_1a/Z0EYdgFmT0QEQFtvfXtzdX9nYw==/?ll=38.066613%2C55.724347&z=16.48"
MAX_URL = "https://max.ru/u/f9LHodD0cOKww5HUejNdTSqsKwCQ0sLLiBPt1KMd9uHha6a0oHcwjWsfSLw"
TG_URL = "https://t.me/lidiales"
TG_CHANNEL = "https://t.me/lidiales"
WA_URL = "https://wa.me/79614252660"
LOGO_PATH = "assets/img/brand/logo.png"
LOGO = "https://alfastoun.ru/assets/img/brand/logo.png"
OG_IMAGE = "https://images.unsplash.com/photo-1615873968403-89e068629265?w=1500&h=800&fit=crop&q=85"
MAX_ICON = "assets/img/icons/max.png"
CTA_TITLE = "Оставьте телефон — перезвоним"
CTA_LEAD = "Свяжемся в рабочее время, уточним задачу и ответим на вопросы. При необходимости договоримся о бесплатном замере."
GEO_LAT, GEO_LNG = 55.724347, 38.066613
BRAND = "Альфастоун"

SOCIAL_LINKS = [
    ("Telegram", TG_CHANNEL, "tg", None),
    ("WhatsApp", WA_URL, "wa", None),
    ("MAX", MAX_URL, "max", "icons/max.png"),
]
SOCIAL_SAME_AS = [u for _, u, _, _ in SOCIAL_LINKS] + [TG_URL]
SOCIAL_LETTERS = {}

SVG_PHONE = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.2.2 2.4.6 3.6.1.4 0 .8-.3 1z"/></svg>'
SVG_WA = '<svg viewBox="0 0 32 32" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M16 3C9 3 3.5 8.6 3.5 15.5c0 2.3.6 4.5 1.8 6.4L3 29l7.4-2.2c1.8 1 3.9 1.5 6 1.5C22.9 28.3 28.5 22.7 28.5 15.8 28.5 8.9 22.9 3 16 3z"/></svg>'
SVG_TG = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M21.9 4.3l-3.3 15.6c-.2 1-.9 1.3-1.8.8l-4.9-3.6-2.4 2.3c-.3.3-.5.5-1 .5l.4-5 9.1-8.2c.4-.3-.1-.5-.6-.2L6.3 13 1.5 11.5c-1-.3-1-1 .2-1.5L20.6 2.7c.9-.3 1.6.2 1.3 1.6z"/></svg>'
SVG_NAV = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>'

PRODUCTS_DD = [
    ("Столешницы", "stoleshnitsy/index.html"),
    ("Подоконники", "podokonniki/index.html"),
    ("Мойки и раковины", "rakoviny/index.html"),
    ("Душевые поддоны", "dushevye/index.html"),
    ("Стойки ресепшн", "recepcion/index.html"),
    ("—", None),
    ("Мебель из камня", "mebel/index.html"),
    ("Облицовка стен", "oblicovka/index.html"),
    ("Лестницы", "lestnitsy/index.html"),
    ("Декоры камня", "dekory/index.html"),
]

USEFUL_DD = [
    ("Каталог декоров", "dekory/index.html"),
    ("Акции", "akciya/index.html"),
    ("Акрил vs кварц", "blog/akril-vs-kvarts.html"),
    ("Как мы работаем", "kak-rabotaem/index.html"),
    ("Блог", "blog/index.html"),
    ("Гарантия", "garantiya/index.html"),
    ("Портфолио", "portfolio/index.html"),
]

FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Philosopher:ital,wght@0,400;0,700;1,400&family=Roboto:wght@300;400;500;700&display=swap" rel="stylesheet">"""


def fonts_html(depth=0):
    return FONTS


def asset(path, depth):
    return ("../" * depth) + path


def _dd_items(items, depth):
    html = ""
    for label, href in items:
        if href is None:
            html += "<hr>"
            continue
        html += f'<a href="{asset(href, depth)}">{label}</a>'
    return html


def products_dropdown(depth):
    return _dd_items(PRODUCTS_DD, depth)


def useful_dropdown(depth):
    return _dd_items(USEFUL_DD, depth)


def max_icon_html(depth=0, with_text=True, cls="max-icon-img"):
    src = asset(MAX_ICON, depth)
    img = f'<img src="{src}" alt="" class="{cls}" width="20" height="20" loading="lazy">'
    return f'{img}<span>MAX</span>' if with_text else img


def header_socials(depth):
    """Compact social icons for Graviton-style header right cluster."""
    a = asset
    max_src = a(MAX_ICON, depth)
    tg = SVG_TG.replace('width="18"', 'width="16"').replace('height="18"', 'height="16"')
    wa = SVG_WA.replace('width="18"', 'width="16"').replace('height="18"', 'height="16"')
    return f'''<div class="header__socials" aria-label="Соцсети">
  <a href="{TG_URL}" class="header__soc header__soc--tg" target="_blank" rel="noopener noreferrer" title="Telegram" aria-label="Telegram">{tg}</a>
  <a href="{WA_URL}" class="header__soc header__soc--wa" target="_blank" rel="noopener noreferrer" title="WhatsApp" aria-label="WhatsApp">{wa}</a>
  <a href="{MAX_URL}" class="header__soc header__soc--max" target="_blank" rel="noopener noreferrer" title="MAX" aria-label="MAX"><img src="{max_src}" alt="" width="16" height="16" loading="lazy"></a>
</div>'''


def header(depth, home=False):
    a = asset
    idx = a("index.html", depth)
    dd_prod = products_dropdown(depth)
    dd_use = useful_dropdown(depth)
    products_href = "#products" if home else idx + "#products"
    cta_href = "#zayavka-block" if home else a("kontakty/index.html", depth) + "#zayavka"

    return f"""<header class="header header--g" id="header">
  <div class="header__bar">
    <div class="header__inner">
      <button class="burger" id="burger" aria-label="Меню" aria-expanded="false"><span></span><span></span><span></span></button>
      <nav class="header__nav header__nav--left" aria-label="Основное меню">
        <a href="{a('o-proizvodstve/index.html', depth)}" class="header__cell">О ПРОИЗВОДСТВЕ</a>
        <div class="header__cell nav-dd">
          <button type="button" class="nav-dd__btn" aria-haspopup="true">ПРОДУКЦИЯ</button>
          <div class="nav-dd__menu">{dd_prod}</div>
        </div>
        <div class="header__cell nav-dd">
          <button type="button" class="nav-dd__btn" aria-haspopup="true">ПОЛЕЗНОЕ</button>
          <div class="nav-dd__menu">{dd_use}</div>
        </div>
        <a href="{a('dizaineram/index.html', depth)}" class="header__cell">ДИЗАЙНЕРАМ</a>
        <a href="{a('kontakty/index.html', depth)}" class="header__cell">КОНТАКТЫ</a>
      </nav>
      <a href="{idx}" class="header__logo" title="{BRAND} — на главную"><span class="header__logo-text">АЛЬФАСТОУН</span></a>
      <div class="header__right">
        {header_socials(depth)}
        <a href="{PHONE_RAW}" class="header__phone" aria-label="Позвонить: {PHONE}">{PHONE}</a>
        <a href="{cta_href}" class="header__cta">РАССЧИТАТЬ ИЗДЕЛИЕ</a>
      </div>
    </div>
  </div>
  <div class="mobile-menu" id="mobileMenu">
    <a href="{a('o-proizvodstve/index.html', depth)}">О производстве</a>
    <details><summary>Продукция</summary>{_dd_items(PRODUCTS_DD, depth)}</details>
    <details><summary>Полезное</summary>{_dd_items(USEFUL_DD, depth)}</details>
    <a href="{a('dizaineram/index.html', depth)}">Дизайнерам</a>
    <a href="{a('kontakty/index.html', depth)}">Контакты</a>
    <a href="{products_href}">Все категории</a>
    <a href="{PHONE_RAW}" class="btn-phone btn-phone--icon btn--uniform" aria-label="Позвонить">{SVG_PHONE}</a>
  </div>
</header>"""


def social_icons_html(depth):
    a = asset
    html = '<div class="footer__social-icons" aria-label="Соцсети">'
    for label, url, key, icon_file in SOCIAL_LINKS:
        cls = f"footer__icon footer__icon--{key}"
        if icon_file:
            src = a(f"assets/img/{icon_file}", depth)
            inner = f'<img src="{src}" alt="" width="22" height="22" loading="lazy">'
        elif key == "tg":
            inner = SVG_TG.replace('width="18"', 'width="20"').replace('height="18"', 'height="20"')
        elif key == "wa":
            inner = SVG_WA.replace('width="18"', 'width="20"').replace('height="18"', 'height="20"')
        else:
            inner = label[:2]
        html += f'<a href="{url}" class="{cls}" target="_blank" rel="noopener noreferrer" title="{label}">{inner}</a>'
    html += "</div>"
    return html


def footer_block(depth):
    a = asset
    zayavka = a("kontakty/index.html", depth) + "#zayavka"
    return f"""<footer class="footer" id="footer">
  <div class="footer__cta">
    <a href="{PHONE_RAW}" class="footer__btn footer__btn--green btn--uniform">{SVG_PHONE}<span>{PHONE}</span></a>
    <a href="{WA_URL}" class="footer__btn footer__btn--wa btn--uniform" target="_blank" rel="noopener">{SVG_WA}<span>WhatsApp</span></a>
    <a href="{TG_URL}" class="footer__btn footer__btn--tg btn--uniform" target="_blank" rel="noopener">{SVG_TG}<span>Telegram</span></a>
    <a href="{MAX_URL}" class="footer__btn footer__btn--max btn--uniform" target="_blank" rel="noopener">{max_icon_html(depth)}</a>
  </div>
  <div class="footer__social-bar">{social_icons_html(depth)}</div>
  <div class="footer__inner">
    <div class="footer__col">
      <p class="footer__brand">{BRAND}</p>
      <p>ИП Аллахвердян Р.В.</p>
      <p>ИНН 614108179280 · ОГРН 32469600227315</p>
      <p>{ADDRESS}</p>
      <p>Пн–Пт 9–18, Сб 10–15</p>
    </div>
    <div class="footer__col">
      <p class="footer__nav-title">Связь</p>
      <a href="{PHONE_RAW}">{PHONE}</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="{TG_URL}" class="footer__social-link footer__social-link--tg" target="_blank" rel="noopener noreferrer">@lidiales</a>
    </div>
    <nav class="footer__col footer__nav">
      <p class="footer__nav-title">Разделы</p>
      <a href="{a('index.html', depth)}">Главная</a>
      <a href="{a('stoleshnitsy/index.html', depth)}">Столешницы</a>
      <a href="{a('dekory/index.html', depth)}">Декоры</a>
      <a href="{a('garantiya/index.html', depth)}">Гарантия</a>
      <a href="{a('kontakty/index.html', depth)}">Контакты</a>
    </nav>
  </div>
  <p class="footer__copy">© 2021–2026 {BRAND} · ИП Аллахвердян Р.В. · Сайт носит информационный характер</p>
</footer>
<button type="button" class="scroll-top" id="scrollTop" aria-label="Наверх">↑</button>
<div class="floats">
  <a href="{zayavka}" class="float float--call" title="Заявка" aria-label="Заявка">
    <svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.2.2 2.4.6 3.6.1.4 0 .8-.3 1z"/></svg>
  </a>
  <a href="{WA_URL}" class="float float--wa" target="_blank" rel="noopener" aria-label="WhatsApp">
    <svg viewBox="0 0 32 32" width="24" height="24" fill="currentColor"><path d="M16 3C9 3 3.5 8.6 3.5 15.5c0 2.3.6 4.5 1.8 6.4L3 29l7.4-2.2c1.8 1 3.9 1.5 6 1.5C22.9 28.3 28.5 22.7 28.5 15.8 28.5 8.9 22.9 3 16 3z"/></svg>
  </a>
  <a href="{TG_URL}" class="float float--tg" target="_blank" rel="noopener" aria-label="Telegram">
    <svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M21.9 4.3l-3.3 15.6c-.2 1-.9 1.3-1.8.8l-4.9-3.6-2.4 2.3c-.3.3-.5.5-1 .5l.4-5 9.1-8.2c.4-.3-.1-.5-.6-.2L6.3 13 1.5 11.5c-1-.3-1-1 .2-1.5L20.6 2.7c.9-.3 1.6.2 1.3 1.6z"/></svg>
  </a>
  <a href="{MAX_URL}" class="float float--max" target="_blank" rel="noopener" aria-label="MAX">{max_icon_html(depth, with_text=False)}</a>
</div>"""


def breadcrumbs(items, depth):
    prefix = "../" * depth
    parts = [f'<a href="{prefix}index.html">Главная</a>']
    for i, (label, href) in enumerate(items):
        if i == len(items) - 1:
            parts.append(f"<span>{label}</span>")
        else:
            url = href if href.startswith(("../", "./", "http", "#")) else prefix + href
            parts.append(f'<a href="{url}">{label}</a>')
    return '<nav class="breadcrumbs" aria-label="Хлебные крошки">' + " / ".join(parts) + "</nav>"


def lead_form(depth=0, btn="Мы вам перезвоним", form_id="zayavka"):
    return f"""<form class="callback__form" data-lead id="{form_id}">
  <input type="tel" name="phone" class="js-phone" placeholder="+7 (___) ___-__-__" required autocomplete="tel" inputmode="tel">
  <button type="submit">{btn}</button>
</form>"""


def faq_items_plain(items):
    return [(x[0], x[1]) for x in (items or [])]


def faq_block(items, depth=0):
    a = asset
    html = '<div class="faq">'
    for item in items:
        q, ans = item[0], item[1]
        more = ""
        if len(item) >= 3 and item[2]:
            slug = item[2]
            href = slug if slug.startswith(("http", "#", "tel:", "mailto:")) else a(slug, depth)
            more = f'<p class="faq__more"><a href="{href}" class="btn btn--outline btn--sm">Подробнее →</a></p>'
        html += f'<details><summary>{q}</summary><div class="faq__a"><p>{ans}</p>{more}</div></details>'
    return html + "</div>"


def head_extras(meta, depth):
    path = meta.get("path", "/")
    if not path.startswith("/"):
        path = "/" + path
    url = (BASE.rstrip("/") + path) if path != "/" else BASE + "/"
    og_image = meta.get("og_image", OG_IMAGE)
    return f"""<link rel="icon" href="{asset('assets/favicon.svg', depth)}" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{meta['title']}">
<meta property="og:description" content="{meta['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{meta['title']}">
<meta name="twitter:description" content="{meta['desc']}">
<meta name="twitter:image" content="{og_image}">"""


def schema_extra(data):
    scripts = []
    base = {
        "@context": "https://schema.org",
        "@type": ["LocalBusiness", "HomeAndConstructionBusiness"],
        "@id": BASE + "/#organization",
        "name": BRAND,
        "url": BASE,
        "logo": LOGO,
        "image": OG_IMAGE,
        "telephone": PHONE,
        "email": EMAIL,
        "priceRange": "$$",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Новомилетское шоссе, 1а",
            "addressLocality": "Балашиха",
            "addressRegion": "Московская область",
            "postalCode": "143900",
            "addressCountry": "RU",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": GEO_LAT, "longitude": GEO_LNG},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "18:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "15:00"},
        ],
        "areaServed": [
            {"@type": "City", "name": "Москва"},
            {"@type": "State", "name": "Московская область"},
        ],
        "sameAs": SOCIAL_SAME_AS,
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": PHONE,
            "contactType": "customer service",
            "areaServed": "RU",
            "availableLanguage": "Russian",
        },
    }
    scripts.append(json.dumps(base, ensure_ascii=False))
    faq = faq_items_plain(data.get("faq"))
    if faq:
        scripts.append(json.dumps({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]
        }, ensure_ascii=False))
    return "\n".join(f'<script type="application/ld+json">{s}</script>' for s in scripts)


def page(depth, meta, body, active="", extra_schema=None, home=False, extra_scripts=""):
    a = asset
    scripts = f'<script src="{a("assets/js/main.js", depth)}"></script>'
    if extra_scripts:
        scripts += extra_scripts
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{meta['title']}</title>
<meta name="description" content="{meta['desc']}">
<link rel="canonical" href="{BASE}{meta.get('path','/')}">
{head_extras(meta, depth)}
{fonts_html(depth)}
<link rel="stylesheet" href="{a('assets/css/main.css', depth)}">
<link rel="stylesheet" href="{a('assets/css/graviton-skin.css', depth)}">
{schema_extra(extra_schema or {})}
</head>
<body>
{header(depth, home=home)}
<main>
{body}
</main>
{footer_block(depth)}
{scripts}
</body>
</html>"""
