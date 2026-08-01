# -*- coding: utf-8 -*-
"""Download distinct hero/type images per Alfastone category (Unsplash)."""
from __future__ import annotations

import os
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "assets", "img", "content")

# One unique photo id per slot — different scene per category
CATEGORY_PHOTOS = {
    "stoleshnitsy": {  # kitchen countertops
        "stol-hero": "photo-1556912173-46d4c8ff9df0",
        "stol-type1": "photo-1600585154340-be6161a56a0c",
        "stol-type2": "photo-1600566753086-00f18fb6b3ea",
        "stol-type3": "photo-1584627810564-93d9cbab8de0",
        "stol-type4": "photo-1600607687920-4e2a09cf159d",
        "stol-type5": "photo-1600210492486-724fe5c67fb0",
        "stol-type6": "photo-1615873968403-89e068629265",
        "stol-article": "photo-1600566753190-17f0baa2a6c3",
        "stol-benefit": "photo-1556912173-46d4c8ff9df0",
    },
    "podokonniki": {  # windowsills / window light
        "pod-hero": "photo-1493809842364-78817add7ffb",
        "pod-type1": "photo-1505691938895-1758d7feb511",
        "pod-type2": "photo-1484154218962-a197022b5858",
        "pod-type3": "photo-1522708323590-d24dbb6b0267",
        "pod-type4": "photo-1560448204-e02f11c3d0e2",
        "pod-type5": "photo-1501183638710-841dd1904471",
        "pod-type6": "photo-1493663284031-b7e3aefcae8e",
        "pod-article": "photo-1484154218962-a197022b5858",
        "pod-benefit": "photo-1505691938895-1758d7feb511",
    },
    "rakoviny": {  # sinks / bathroom vanity
        "rak-hero": "photo-1584627810564-93d9cbab8de0",
        "rak-type1": "photo-1620626011761-996317b8d101",
        "rak-type2": "photo-1631889993959-dc41fd519ff6",
        "rak-type3": "photo-1552321554-5fefe8c9ef14",
        "rak-type4": "photo-1600566752355-35792bedcfea",
        "rak-type5": "photo-1600607687644-c7171b42498f",
        "rak-type6": "photo-1600489009808-b3ff0a0a0bba",
        "rak-article": "photo-1620626011761-996317b8d101",
        "rak-benefit": "photo-1584627810564-93d9cbab8de0",
    },
    "dushevye": {  # showers
        "dus-hero": "photo-1620626011761-996317b8d101",
        "dus-type1": "photo-1600566753190-17f0baa2a6c3",
        "dus-type2": "photo-1631889993959-dc41fd519ff6",
        "dus-type3": "photo-1552321554-5fefe8c9ef14",
        "dus-type4": "photo-1600607687939-ce8a6c25118c",
        "dus-type5": "photo-1600566752229-450ed830afa5",
        "dus-type6": "photo-1600585154526-990dced4db0d",
        "dus-article": "photo-1631889993959-dc41fd519ff6",
        "dus-benefit": "photo-1600566753190-17f0baa2a6c3",
    },
    "recepcion": {  # reception / lobby desks
        "rec-hero": "photo-1566073771259-6a8506099945",
        "rec-type1": "photo-1497366216548-37526070297c",
        "rec-type2": "photo-1497366754035-f200968a6e72",
        "rec-type3": "photo-1556761175-5973dc0f32e7",
        "rec-type4": "photo-1541746972996-800ccb17e798",
        "rec-type5": "photo-1497215842964-222b430dc094",
        "rec-type6": "photo-1524758631624-e2822e304c36",
        "rec-article": "photo-1497366216548-37526070297c",
        "rec-benefit": "photo-1566073771259-6a8506099945",
    },
    "mebel": {  # stone furniture / tables
        "meb-hero": "photo-1615874959474-d453340e79fc",
        "meb-type1": "photo-1538688525198-9b88f6f53126",
        "meb-type2": "photo-1555041469-a586c61ea9bc",
        "meb-type3": "photo-1618220179428-22790b461013",
        "meb-type4": "photo-1616486338812-3dadae4b4ace",
        "meb-type5": "photo-1598301257982-0cf0148acd6e",
        "meb-type6": "photo-1586023492125-27b2c045efd7",
        "meb-article": "photo-1538688525198-9b88f6f53126",
        "meb-benefit": "photo-1615874959474-d453340e79fc",
    },
    "oblicovka": {  # wall cladding / backsplash
        "obl-hero": "photo-1600607687939-ce8a6c25118c",
        "obl-type1": "photo-1600566753086-00f18fb6b3ea",
        "obl-type2": "photo-1618221195710-dd6b41faaea6",
        "obl-type3": "photo-1600210492490-ffb5fa71e53f",
        "obl-type4": "photo-1615529328331-f8917597711f",
        "obl-type5": "photo-1600585154340-be6161a56a0c",
        "obl-type6": "photo-1600047509807-ba8f99d2cd00",
        "obl-article": "photo-1618221195710-dd6b41faaea6",
        "obl-benefit": "photo-1600607687939-ce8a6c25118c",
    },
    "lestnitsy": {  # stairs
        "les-hero": "photo-1516455590571-18256e5bb9ff",
        "les-type1": "photo-1503387762-592deb58ef4e",
        "les-type2": "photo-1600585152220-90363fe7e115",
        "les-type3": "photo-1484154218962-a197022b5858",
        "les-type4": "photo-1600047509358-9dc4651285da",
        "les-type5": "photo-1600566752355-35792bedcfea",
        "les-type6": "photo-1600607687644-c7171b42498f",
        "les-article": "photo-1503387762-592deb58ef4e",
        "les-benefit": "photo-1516455590571-18256e5bb9ff",
    },
}

GALLERY_EXTRA = {
    "stoleshnitsy": ["photo-1600585154340-be6161a56a0c", "photo-1556912173-46d4c8ff9df0", "photo-1600607687920-4e2a09cf159d", "photo-1615873968403-89e068629265", "photo-1600566753190-17f0baa2a6c3", "photo-1584627810564-93d9cbab8de0", "photo-1600210492486-724fe5c67fb0", "photo-1600566753086-00f18fb6b3ea"],
    "podokonniki": ["photo-1493809842364-78817add7ffb", "photo-1505691938895-1758d7feb511", "photo-1484154218962-a197022b5858", "photo-1522708323590-d24dbb6b0267", "photo-1560448204-e02f11c3d0e2", "photo-1501183638710-841dd1904471", "photo-1493663284031-b7e3aefcae8e", "photo-1600210492486-724fe5c67fb0"],
    "rakoviny": ["photo-1584627810564-93d9cbab8de0", "photo-1620626011761-996317b8d101", "photo-1631889993959-dc41fd519ff6", "photo-1552321554-5fefe8c9ef14", "photo-1600566752355-35792bedcfea", "photo-1600607687644-c7171b42498f", "photo-1600489009808-b3ff0a0a0bba", "photo-1600566752229-450ed830afa5"],
    "dushevye": ["photo-1620626011761-996317b8d101", "photo-1600566753190-17f0baa2a6c3", "photo-1631889993959-dc41fd519ff6", "photo-1552321554-5fefe8c9ef14", "photo-1600607687939-ce8a6c25118c", "photo-1600566752229-450ed830afa5", "photo-1600585154526-990dced4db0d", "photo-1600047509807-ba8f99d2cd00"],
    "recepcion": ["photo-1566073771259-6a8506099945", "photo-1497366216548-37526070297c", "photo-1497366754035-f200968a6e72", "photo-1556761175-5973dc0f32e7", "photo-1541746972996-800ccb17e798", "photo-1497215842964-222b430dc094", "photo-1524758631624-e2822e304c36", "photo-1486406146926-c627a92ad1ab"],
    "mebel": ["photo-1615874959474-d453340e79fc", "photo-1538688525198-9b88f6f53126", "photo-1555041469-a586c61ea9bc", "photo-1618220179428-22790b461013", "photo-1616486338812-3dadae4b4ace", "photo-1598301257982-0cf0148acd6e", "photo-1586023492125-27b2c045efd7", "photo-1493663284031-b7e3aefcae8e"],
    "oblicovka": ["photo-1600607687939-ce8a6c25118c", "photo-1600566753086-00f18fb6b3ea", "photo-1618221195710-dd6b41faaea6", "photo-1600210492490-ffb5fa71e53f", "photo-1615529328331-f8917597711f", "photo-1600585154340-be6161a56a0c", "photo-1600047509807-ba8f99d2cd00", "photo-1615873968403-89e068629265"],
    "lestnitsy": ["photo-1516455590571-18256e5bb9ff", "photo-1503387762-592deb58ef4e", "photo-1600585152220-90363fe7e115", "photo-1484154218962-a197022b5858", "photo-1600047509358-9dc4651285da", "photo-1600566752355-35792bedcfea", "photo-1600607687644-c7171b42498f", "photo-1493809842364-78817add7ffb"],
}

PREFIX = {
    "stoleshnitsy": "stol",
    "podokonniki": "pod",
    "rakoviny": "rak",
    "dushevye": "dus",
    "recepcion": "rec",
    "mebel": "meb",
    "oblicovka": "obl",
    "lestnitsy": "les",
}


def url(pid: str, w=1400, h=875) -> str:
    return f"https://images.unsplash.com/{pid}?w={w}&h={h}&fit=crop&q=85"


def fetch(pid: str, dest: str) -> None:
    req = urllib.request.Request(
        url(pid),
        headers={"User-Agent": "AlfastoneSiteBuilder/1.0"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    if len(data) < 2000:
        raise RuntimeError(f"too small: {pid} -> {len(data)}")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "wb") as f:
        f.write(data)


def main():
    for folder, mapping in CATEGORY_PHOTOS.items():
        print(f"[{folder}]")
        for slug, pid in mapping.items():
            dest = os.path.join(OUT, folder, f"{slug}.jpg")
            try:
                fetch(pid, dest)
                print(f"  OK {slug}")
            except Exception as e:
                print(f"  FAIL {slug}: {e}")
        pfx = PREFIX[folder]
        for i, pid in enumerate(GALLERY_EXTRA[folder], 1):
            slug = f"{pfx}-gallery-{i}"
            dest = os.path.join(OUT, folder, f"{slug}.jpg")
            try:
                fetch(pid, dest)
                print(f"  OK {slug}")
            except Exception as e:
                print(f"  FAIL {slug}: {e}")


if __name__ == "__main__":
    main()
