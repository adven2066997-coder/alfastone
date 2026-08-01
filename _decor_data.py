# -*- coding: utf-8 -*-
"""Decor catalog data for Альфастоун — 36 decors (4 per brand)."""

BRANDS = [
    "Grandex", "Staron", "Hi-Macs", "Hanex", "Durasein",
    "Corian", "Akrilika", "Stonex", "Neomarm",
]

COLORS = [
    "черный", "белый", "бежевый", "коричневый", "синий",
    "красный", "зеленый", "желтый", "серый",
]

INCLUSIONS = [
    "мелкозернистый", "крупнозернистый", "однотон", "мрамор", "древесный",
]

# Unsplash stone texture seeds — different per decor
_UNSPLASH = [
    "photo-1615873968403-89e068629265", "photo-1600585154340-be6161a56a0c",
    "photo-1556912173-46d4c8ff9df0", "photo-1600607687920-4e2a09cf159d",
    "photo-1600566753190-17f0baa2a6c3", "photo-1620626011761-996317b8d101",
    "photo-1600607687644-c7171b42498f", "photo-1600566753086-00f18fb6b3ea",
    "photo-1600607687939-ce8a6c25118c", "photo-1600210492486-724fe5c67fb0",
    "photo-1584627810564-93d9cbab8de0", "photo-1631889993959-dc41fd519ff6",
]

_BRAND_PREFIX = {
    "Grandex": "grandex", "Staron": "staron", "Hi-Macs": "himacs",
    "Hanex": "hanex", "Durasein": "durasein", "Corian": "corian",
    "Akrilika": "akrilika", "Stonex": "stonex", "Neomarm": "neomarm",
}

_COLOR_CYCLE = ["белый", "серый", "бежевый", "черный", "коричневый", "мрамор", "синий", "красный"]
_INCL_CYCLE = ["мрамор", "мелкозернистый", "однотон", "крупнозернистый", "древесный"]

_NAMES = {
    "Grandex": ["G-002 Pure White", "G-078 Concrete", "G-112 Black Sand", "G-205 Carrara"],
    "Staron": ["AS670 Aspen", "SG065 Sanded Grey", "TM417 Tempest", "ON095 Onyx"],
    "Hi-Macs": ["S028 Alpine White", "G104 Grey Sand", "M701 Marble Grey", "R009 Red"],
    "Hanex": ["H001 Arctic", "H045 Stone Grey", "H112 Beige", "H203 Black"],
    "Durasein": ["DS-101 Snow", "DS-204 Concrete", "DS-308 Marble", "DS-412 Graphite"],
    "Corian": ["Glacier White", "Concrete", "Deep Nocturne", "Carrara"],
    "Akrilika": ["AK-01 White", "AK-15 Grey", "AK-28 Beige", "AK-42 Black"],
    "Stonex": ["SX-100 White", "SX-215 Sand", "SX-330 Marble", "SX-450 Anthracite"],
    "Neomarm": ["NM-01 White", "NM-18 Grey", "NM-25 Beige", "NM-40 Black"],
}

_PROMO_IDS = {
    "grandex-g-002-pure-white", "staron-as670-aspen", "himacs-s028-alpine-white",
    "corian-glacier-white", "hanex-h001-arctic", "durasein-ds-101-snow",
}


def _slugify(name: str) -> str:
    return name.lower().replace(" ", "-").replace("/", "-")


def _image_url(idx: int) -> str:
    pid = _UNSPLASH[idx % len(_UNSPLASH)]
    return f"https://images.unsplash.com/{pid}?w=600&h=450&fit=crop&q=85&sig={idx + 17}"


def _build_decors():
    decors = []
    idx = 0
    for brand in BRANDS:
        prefix = _BRAND_PREFIX[brand]
        for i, name in enumerate(_NAMES[brand]):
            slug = f"{prefix}-{_slugify(name)}"
            color = _COLOR_CYCLE[(idx + i) % len(_COLOR_CYCLE)]
            if "black" in name.lower() or "nocturne" in name.lower() or "graphite" in name.lower():
                color = "черный"
            elif "white" in name.lower() or "snow" in name.lower() or "arctic" in name.lower():
                color = "белый"
            elif "grey" in name.lower() or "gray" in name.lower() or "concrete" in name.lower():
                color = "серый"
            elif "beige" in name.lower() or "sand" in name.lower():
                color = "бежевый"
            elif "marble" in name.lower() or "carrara" in name.lower():
                color = "бежевый"
            inclusion = _INCL_CYCLE[(idx + i) % len(_INCL_CYCLE)]
            if "marble" in name.lower() or "carrara" in name.lower():
                inclusion = "мрамор"
            elif "concrete" in name.lower():
                inclusion = "мелкозернистый"
            decors.append({
                "id": slug,
                "name": name,
                "brand": brand,
                "color": color,
                "inclusion": inclusion,
                "image": _image_url(idx),
                "promo": slug in _PROMO_IDS,
                "thickness": "12 мм" if i % 2 else "12 / 40 мм",
                "finish": "матовый" if i % 2 else "полуматовый",
            })
            idx += 1
    return decors


DECORS = _build_decors()
