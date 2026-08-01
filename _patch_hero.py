# -*- coding: utf-8 -*-
from pathlib import Path

bp = Path("build_site.py")
src = bp.read_text(encoding="utf-8")

old_start = '<div class="home-first-screen">'
old_end = '</div>\n\n<section class="section" id="team">'
i0 = src.find(old_start)
i1 = src.find(old_end)
assert i0 > 0 and i1 > i0, (i0, i1)
print("OLD LEN", i1 - i0)

new = '''<div class="home-first-screen">
<section class="hero hero--g" id="hero">
  <div class="hero__stage">
    <div class="hero__sculpture" aria-hidden="false">
      <div class="hero__shutters" aria-hidden="true">
        <span class="hero__shutter hero__shutter--l"></span>
        <span class="hero__shutter hero__shutter--r"></span>
        <span class="hero__shutter hero__shutter--t"></span>
        <span class="hero__shutter hero__shutter--b"></span>
      </div>
      <img class="hero__sculpture-img" src="assets/img/hero/stone-r.png" alt="Альфастоун — акриловый камень" width="412" height="448" decoding="async">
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
    <img src="assets/img/hero/slide-1.jpg" alt="" class="products__overlap-img">
  </div>
  <h2 class="section__title">Продукция</h2>
  <p class="section__subtitle">Изделия из акрилового и полиэфирного камня — собственное производство</p>
  <div class="products__grid products__grid--6">{tiles}</div>
</section>
'''

bp.write_text(src[:i0] + new + src[i1:], encoding="utf-8")
print("OK build_site hero--g at", bp.read_text(encoding="utf-8").find("hero--g"))
