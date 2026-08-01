# -*- coding: utf-8 -*-
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path("assets/design-ref/local-first-v3.png")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    page.goto("http://127.0.0.1:8082/", wait_until="domcontentloaded", timeout=30000)
    page.wait_for_timeout(500)
    page.evaluate(
        """() => {
      const h = document.querySelector('.hero--g');
      const s = document.querySelector('.hero__sculpture');
      if (h) h.classList.add('is-revealed');
      if (s) { s.classList.add('is-revealed'); s.classList.add('is-grown'); }
      document.querySelectorAll('.hero__sculpture-img').forEach((img, i) => {
        img.classList.toggle('is-active', img.src.includes('stone-r'));
      });
    }"""
    )
    page.wait_for_timeout(1800)  # allow grow transition
    # measure geometry
    geom = page.evaluate(
        """() => {
      const stage = document.querySelector('.hero__stage');
      const sc = document.querySelector('.hero__sculpture');
      const glass = document.querySelector('.hero__glass');
      const ov = document.querySelector('.products__overlap');
      const sr = stage.getBoundingClientRect();
      const cr = sc.getBoundingClientRect();
      const gr = glass.getBoundingClientRect();
      const or_ = ov ? ov.getBoundingClientRect() : null;
      return {
        stage: {w: sr.width, h: sr.height},
        sculpture: {top: cr.top-sr.top, left: cr.left-sr.left, w: cr.width, h: cr.height, bottom: cr.bottom-sr.top},
        glass: {top: gr.top-sr.top, h: gr.height},
        overlap: or_ ? {top: or_.top-sr.top, left: or_.left-sr.left, w: or_.width} : null,
        transform: getComputedStyle(sc).transform,
      };
    }"""
    )
    print("GEOM", geom)
    page.screenshot(path=str(out), full_page=False)
    browser.close()

print("saved", out.stat().st_size)
