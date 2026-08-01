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
<section class="hero hero--stone" id="hero">
  <div class="hero__layout">
    <div class="hero__copy">
      <h1 class="hero__headline">ИЗДЕЛИЯ ИЗ<br>АКРИЛОВОГО<br>КАМНЯ<br>НА ЗАКАЗ</h1>
      <p class="hero__sub">Бесшовные столешницы, мойки и ресепшены · Москва и МО · отправка в регионы</p>
      <div class="hero__cta">
        <a href="#zayavka-block" class="hero__btn hero__btn--green btn--uniform">Рассчитать изделие</a>
        <a href="{TG_URL}" class="hero__btn hero__btn--tg btn--uniform" target="_blank" rel="noopener noreferrer">{SVG_TG}<span>Telegram</span></a>
      </div>
    </div>
    <div class="hero__visual" aria-hidden="false">
      <img src="assets/img/hero/stone-r.png" alt="Альфастоун — изделия из акрилового камня" class="hero__stone" width="720" height="720" decoding="async">
    </div>
  </div>
</section>

<section class="section products section--peek" id="products">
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

