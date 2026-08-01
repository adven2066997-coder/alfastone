# -*- coding: utf-8 -*-
from pathlib import Path

# --- CSS ---
cp = Path("assets/css/graviton-skin.css")
css = cp.read_text(encoding="utf-8")

marker_start = "/* ===== Airy stone hero (Graviton composition) ===== */"
marker_keep = "/* Team portrait silver frames (override any circular leftovers) */"
marker_mobile = "@media(max-width:900px){"

i0 = css.find(marker_start)
i_keep = css.find(marker_keep)
assert i0 > 0 and i_keep > i0, (i0, i_keep)

# Find the mobile block that follows the airy hero - it's the one with hero--stone
# After keep section there is @media(max-width:900px) with hero rules
# We need: replace hero block (i0 to i_keep), keep middle, replace mobile hero media query

# Find end of mobile hero media - the closing } of @media(max-width:900px)
i_mob = css.find(marker_mobile, i_keep)
assert i_mob > 0
# The mobile block ends before next major section - find matching brace
depth = 0
i = i_mob
started = False
while i < len(css):
    c = css[i]
    if c == '{':
        depth += 1
        started = True
    elif c == '}':
        depth -= 1
        if started and depth == 0:
            i_mob_end = i + 1
            break
    i += 1
else:
    raise SystemExit('no mobile end')

print('hero block', i0, i_keep)
print('mobile', i_mob, i_mob_end)
print('mobile content preview:', css[i_mob:i_mob+80])

# Also add body.home padding override near body padding
# Insert after body padding-top rule if not present
if "body.home, body:has(.hero--g)" not in css:
    old_body_pad = "  padding-top:calc(var(--header-h) + 16px)!important;"
    # first occurrence in body{
    idx = css.find(old_body_pad)
    if idx > 0:
        insert = old_body_pad + "\n}\nbody.home,\nbody:has(.hero--g){\n  padding-top:0!important;"
        # Wait - that would break the body{ block. Better append a new rule after body block.
        # Find end of body{ ... }
        pass

hero_css = r'''/* ===== Graviton-geometry hero (1200×857 stage) ===== */
body.home,
body:has(.hero--g){
  padding-top:0!important;
}

.home-first-screen{
  position:relative;
  background:#e6e3e0;
}

.hero--g{
  position:relative;
  background:#e6e3e0;
  overflow:visible;
  min-height:0;
  height:auto;
  margin:0;
  border-radius:0;
  display:block;
  text-align:left;
  max-height:none!important;
  background-image:none!important;
  transition:none;
}
.hero--g .hero__brand,
.hero--g .hero__h1,
.hero--g .hero__shell,
.hero--g .hero__arrow,
.hero--g .hero__dots{display:none!important}

.hero__stage{
  position:relative;
  width:100%;
  max-width:1200px;
  margin:0 auto;
  height:857px;
}

/* Sculpture: measured 393/121 412×448 */
.hero__sculpture{
  position:absolute;
  top:121px;
  left:393px;
  width:412px;
  height:448px;
  z-index:3;
  overflow:hidden;
}
.hero__sculpture-img{
  position:absolute;
  inset:0;
  width:100%;
  height:100%;
  object-fit:contain;
  object-position:center;
  filter:drop-shadow(0 24px 40px rgba(60,70,80,.18));
  animation:stone-float 6s ease-in-out infinite;
  z-index:1;
}

/* Shutters — measured positions relative to artboard; local coords vs sculpture */
.hero__shutters{
  position:absolute;
  inset:0;
  z-index:2;
  pointer-events:none;
}
.hero__shutter{
  position:absolute;
  background:#e5e3e0;
  pointer-events:none;
  transition:transform .6s cubic-bezier(0.76, 0, 0.24, 1);
  will-change:transform;
}
/* Artboard: L 121/266 240×518 → relative to sculpture (121,393): top 0, left 266-393=-127 ≈ -127 */
/* Use measured absolute within stage, then clamp to sculpture via absolute on stage? */
/* Shutters sit on stage coordinates for fidelity */
.hero__shutter--l{
  top:0; left:266px; /* stage: 121 top → sculpture-relative 0; left 266 on stage */
  /* Better: position shutters on STAGE not sculpture */
}
'''

# Actually shutters should be positioned on the STAGE at absolute measured coords,
# OR relative to sculpture. User said:
# L: 121/266 240×518 → mx -170
# Meaning top:121 left:266 width:240 height:518, animate margin/translate X -170
# These are artboard coords, so position on .hero__stage

hero_css = r'''/* ===== Graviton-geometry hero (1200×857 stage) ===== */
body.home,
body:has(.hero--g){
  padding-top:0!important;
}

.home-first-screen{
  position:relative;
  background:#e6e3e0;
}

.hero--g{
  position:relative;
  background:#e6e3e0;
  overflow:visible;
  min-height:0;
  height:auto;
  margin:0;
  border-radius:0;
  display:block;
  text-align:left;
  max-height:none!important;
  background-image:none!important;
  transition:none;
}
.hero--g .hero__brand,
.hero--g .hero__h1,
.hero--g .hero__shell,
.hero--g .hero__arrow,
.hero--g .hero__dots{display:none!important}

.hero__stage{
  position:relative;
  width:100%;
  max-width:1200px;
  margin:0 auto;
  height:857px;
}

.hero__sculpture{
  position:absolute;
  top:121px;
  left:393px;
  width:412px;
  height:448px;
  z-index:3;
}
.hero__sculpture-img{
  display:block;
  width:100%;
  height:100%;
  object-fit:contain;
  object-position:center bottom;
  filter:drop-shadow(0 24px 40px rgba(60,70,80,.18));
  animation:stone-float 6s ease-in-out infinite;
  position:relative;
  z-index:1;
}

.hero__shutters{
  position:absolute;
  left:0; top:0;
  width:1200px;
  height:857px;
  z-index:4;
  pointer-events:none;
}
.hero__sculpture .hero__shutters{
  /* reposition shutters relative to stage: pull out of sculpture via fixed stage coords */
  position:fixed; /* NO - bad */
}

'''

print("Rewriting CSS with final block...")

hero_css = '''/* ===== Graviton-geometry hero (1200×857 stage) ===== */
body.home,
body:has(.hero--g){
  padding-top:0!important;
}

.home-first-screen{
  position:relative;
  background:#e6e3e0;
}

.hero--g{
  position:relative;
  background:#e6e3e0;
  overflow:visible;
  min-height:0;
  height:auto;
  margin:0;
  border-radius:0;
  display:block;
  text-align:left;
  max-height:none!important;
  background-image:none!important;
  transition:none;
}
.hero--g .hero__brand,
.hero--g .hero__h1,
.hero--g .hero__shell,
.hero--g .hero__arrow,
.hero--g .hero__dots{display:none!important}

.hero__stage{
  position:relative;
  width:100%;
  max-width:1200px;
  margin:0 auto;
  height:857px;
}

/* Sculpture stack: top 121, left 393, 412×448 */
.hero__sculpture{
  position:absolute;
  top:121px;
  left:393px;
  width:412px;
  height:448px;
  z-index:3;
}
.hero__sculpture-img{
  display:block;
  width:100%;
  height:100%;
  object-fit:contain;
  object-position:center;
  filter:drop-shadow(0 24px 40px rgba(60,70,80,.18));
  animation:stone-float 6s ease-in-out infinite;
  position:relative;
  z-index:1;
}

/* Shutters on stage coords (pointer-events:none), open via is-revealed */
.hero__shutters{
  position:absolute;
  inset:0;
  z-index:4;
  pointer-events:none;
}
.hero__shutter{
  position:absolute;
  background:#e5e3e0;
  pointer-events:none;
  transition:transform .6s cubic-bezier(0.76, 0, 0.24, 1);
  will-change:transform;
}
.hero__shutter--l{
  top:121px; left:266px;
  width:240px; height:518px;
  transform:translateX(0);
}
.hero__shutter--r{
  top:121px; left:694px;
  width:240px; height:518px;
  transform:translateX(0);
}
.hero__shutter--t{
  top:121px; left:450px;
  width:300px; height:164px;
  transform:translateY(0);
}
.hero__shutter--b{
  top:475px; left:450px;
  width:300px; height:164px;
  transform:translateY(0);
}
.hero__sculpture.is-revealed .hero__shutter--l,
.hero__stage.is-revealed .hero__shutter--l,
.hero--g.is-revealed .hero__shutter--l{ transform:translateX(-170px); }
.hero__sculpture.is-revealed .hero__shutter--r,
.hero__stage.is-revealed .hero__shutter--r,
.hero--g.is-revealed .hero__shutter--r{ transform:translateX(170px); }
.hero__sculpture.is-revealed .hero__shutter--t,
.hero__stage.is-revealed .hero__shutter--t,
.hero--g.is-revealed .hero__shutter--t{ transform:translateY(-230px); }
.hero__sculpture.is-revealed .hero__shutter--b,
.hero__stage.is-revealed .hero__shutter--b,
.hero--g.is-revealed .hero__shutter--b{ transform:translateY(230px); }

/* Move shutters markup is inside sculpture — re-anchor to stage via absolute offsets */
.hero__sculpture > .hero__shutters{
  position:absolute;
  top:-121px;
  left:-393px;
  width:1200px;
  height:857px;
  z-index:2;
}

.hero__headline{
  position:absolute;
  top:202px;
  left:24px;
  width:299px;
  margin:0;
  z-index:4;
  font-family:var(--font-brand);
  font-size:22px;
  font-weight:500;
  line-height:1.05;
  letter-spacing:.2px;
  text-transform:uppercase;
  color:#000!important;
  text-shadow:none!important;
}

.hero__rating{
  position:absolute;
  top:100px;
  left:1016px;
  width:160px;
  height:60px;
  z-index:5;
  display:flex;
  flex-direction:column;
  justify-content:center;
  align-items:flex-start;
  gap:4px;
  padding:8px 10px;
  box-sizing:border-box;
  text-decoration:none;
  color:#111;
  background:rgba(255,255,255,.45);
  border:1px solid rgba(255,255,255,.65);
  border-radius:12px;
  -webkit-backdrop-filter:blur(12px);
  backdrop-filter:blur(12px);
  font-family:var(--font-body);
}
.hero__rating-label{
  font-size:10px;
  line-height:1.2;
  color:#444;
}
.hero__rating-row{
  display:flex;
  align-items:center;
  gap:6px;
}
.hero__stars{
  color:#e6a817;
  font-size:12px;
  letter-spacing:1px;
}
.hero__rating-num{
  font-size:14px;
  font-weight:600;
}

.hero__glass{
  position:absolute;
  top:407px;
  left:0;
  right:0;
  height:320px;
  border-radius:30px;
  background:rgba(255,255,255,.4);
  -webkit-backdrop-filter:blur(30px);
  backdrop-filter:blur(30px);
  z-index:5;
  padding:20px 24px 24px;
  box-sizing:border-box;
}

.hero__stats{
  display:grid;
  grid-template-columns:repeat(3,1fr);
  gap:12px 24px;
  margin:0 0 18px;
  /* numbers at ~427 → 20px pad from glass top */
}
.hero__stat{
  display:flex;
  flex-direction:column;
  gap:6px;
}
.hero__stat-num{
  font-family:var(--font-brand);
  font-size:42px;
  font-weight:500;
  line-height:1;
  color:#111;
  letter-spacing:-.02em;
}
.hero__stat-cap{
  font-family:var(--font-body);
  font-size:13px;
  font-weight:300;
  line-height:1.35;
  color:#333;
  max-width:220px;
}

.hero__lead-row{
  display:flex;
  align-items:flex-end;
  justify-content:space-between;
  gap:20px;
}
.hero__lead{ flex:1; min-width:0; max-width:820px; }
.hero__lead-title{
  font-family:var(--font-brand);
  font-size:28px;
  font-weight:500;
  line-height:1.15;
  margin:0 0 10px;
  color:#111;
  text-transform:lowercase;
}
.hero__lead-title strong{ font-weight:700; }
.hero__lead-sub{
  font-family:var(--font-body);
  font-size:14px;
  font-weight:300;
  line-height:1.45;
  color:#333;
  margin:0 0 16px;
  max-width:640px;
}
.hero__lead-sub strong u{ text-underline-offset:3px; }

.hero__cta{
  display:flex;
  flex-wrap:wrap;
  gap:10px;
  justify-content:flex-start;
  margin-top:0;
}
.hero__btn{
  display:inline-flex;
  align-items:center;
  gap:8px;
  padding:12px 18px;
  border-radius:var(--radius);
  font-family:var(--font-body);
  font-size:13px;
  font-weight:500;
  text-decoration:none;
  color:#fff;
  border:1px solid transparent;
  transition:transform .2s,box-shadow .2s,background .2s;
}
.hero__btn:hover{transform:translateY(-2px);box-shadow:0 10px 26px rgba(60,70,80,.16)}
.hero__btn--green{
  background:var(--accent)!important;
  background-image:linear-gradient(var(--accent),var(--accent)),var(--silver-grad)!important;
  background-origin:border-box;
  background-clip:padding-box,border-box;
  border-color:transparent;
  box-shadow:0 8px 22px rgba(196,30,58,.28);
}
.hero__btn--tg{background:#0088cc!important}
.hero__btn--wa{background:#25d366!important}
.hero__btn--outline{
  background:rgba(255,255,255,.55)!important;
  color:#111!important;
  border-color:rgba(255,255,255,.7)!important;
}

.hero__portrait{
  width:66px;
  height:96px;
  object-fit:cover;
  object-position:center top;
  border-radius:8px;
  flex-shrink:0;
  box-shadow:0 6px 18px rgba(60,70,80,.16);
}

@keyframes stone-float{
  0%,100%{transform:translateY(0)}
  50%{transform:translateY(-10px)}
}

.section--crawl{
  position:relative;
  margin-top:-40px;
  z-index:6;
  background:#e6e3e0;
  border-radius:30px 30px 0 0;
  padding-top:80px;
}
.products__overlap{
  position:absolute;
  top:-176px;
  left:50%;
  transform:translateX(-50%);
  width:470px;
  pointer-events:none;
  z-index:4;
  opacity:.55;
}
.products__overlap-img{
  width:100%;
  height:auto;
  display:block;
  border-radius:16px;
  object-fit:cover;
  max-height:220px;
  filter:saturate(.9);
}

'''

mobile_css = '''@media(max-width:900px){
  .hero__stage{
    height:auto;
    min-height:0;
    padding:72px 16px 24px;
    box-sizing:border-box;
  }
  .hero__sculpture{
    position:relative;
    top:auto; left:auto;
    width:min(280px,72vw);
    height:auto;
    aspect-ratio:412/448;
    margin:12px auto 0;
  }
  .hero__sculpture > .hero__shutters{
    display:none;
  }
  .hero__headline{
    position:relative;
    top:auto; left:auto;
    width:auto;
    max-width:18em;
    font-size:20px;
    margin:8px 0 12px;
  }
  .hero__rating{
    position:relative;
    top:auto; left:auto;
    width:auto;
    height:auto;
    margin:0 0 12px;
  }
  .hero__glass{
    position:relative;
    top:auto; left:auto; right:auto;
    height:auto;
    margin-top:8px;
    border-radius:20px;
    padding:16px;
  }
  .hero__stats{
    grid-template-columns:1fr;
    gap:14px;
  }
  .hero__stat-num{font-size:32px}
  .hero__lead-title{font-size:22px}
  .hero__lead-row{flex-direction:column;align-items:flex-start}
  .hero__portrait{align-self:flex-end}
  .products__overlap{display:none}
  .section--crawl{
    margin-top:0;
    border-radius:20px 20px 0 0;
    padding-top:40px;
  }
  .hero__cta{justify-content:flex-start!important;flex-wrap:wrap!important}
}

@media(min-width:901px) and (max-width:1199px){
  .hero__stage{
    height:calc(857 * (100vw / 1200) * 1px);
    height:calc(100vw * 857 / 1200);
    max-width:100%;
  }
  .hero__sculpture{
    top:calc(100% * 121 / 857);
    left:calc(100% * 393 / 1200);
    width:calc(100% * 412 / 1200);
    height:calc(100% * 448 / 857);
  }
  .hero__sculpture > .hero__shutters{
    top:calc(-100% * 121 / 448 * 448 / 448);
    /* keep shutter open animation off on mid sizes if broken — scale via stage % */
    top:calc(-121px * (100vw / 1200));
    left:calc(-393px * (100vw / 1200));
    width:100vw;
    max-width:1200px;
    height:calc(857px * (100vw / 1200));
  }
  .hero__shutter--l{
    top:calc(121px * (100vw / 1200));
    left:calc(266px * (100vw / 1200));
    width:calc(240px * (100vw / 1200));
    height:calc(518px * (100vw / 1200));
  }
  .hero__shutter--r{
    top:calc(121px * (100vw / 1200));
    left:calc(694px * (100vw / 1200));
    width:calc(240px * (100vw / 1200));
    height:calc(518px * (100vw / 1200));
  }
  .hero__shutter--t{
    top:calc(121px * (100vw / 1200));
    left:calc(450px * (100vw / 1200));
    width:calc(300px * (100vw / 1200));
    height:calc(164px * (100vw / 1200));
  }
  .hero__shutter--b{
    top:calc(475px * (100vw / 1200));
    left:calc(450px * (100vw / 1200));
    width:calc(300px * (100vw / 1200));
    height:calc(164px * (100vw / 1200));
  }
  .hero__headline{
    top:calc(202px * (100vw / 1200));
    left:calc(24px * (100vw / 1200));
    width:calc(299px * (100vw / 1200));
    font-size:clamp(16px,1.85vw,22px);
  }
  .hero__rating{
    top:calc(100px * (100vw / 1200));
    left:auto;
    right:calc(24px * (100vw / 1200));
    width:calc(160px * (100vw / 1200));
    height:auto;
    min-height:calc(60px * (100vw / 1200));
  }
  .hero__glass{
    top:calc(407px * (100vw / 1200));
    height:calc(320px * (100vw / 1200));
    border-radius:clamp(16px,2.5vw,30px);
  }
  .hero__stat-num{font-size:clamp(28px,3.5vw,42px)}
  .hero__lead-title{font-size:clamp(20px,2.4vw,28px)}
}
'''

# Keep middle (team + sections) from i_keep to i_mob
middle = css[i_keep:i_mob]
new_css = css[:i0] + hero_css + "\n" + middle + mobile_css + css[i_mob_end:]
cp.write_text(new_css, encoding="utf-8")
print("CSS written", len(new_css))
print("has hero--g", "hero--g{" in new_css)
print("has section--crawl", "section--crawl" in new_css)

# --- JS ---
jp = Path("assets/js/main.js")
js = jp.read_text(encoding="utf-8")
old = "if (hero && !hero.classList.contains('hero--stone')) {"
new = "if (hero && !hero.classList.contains('hero--stone') && !hero.classList.contains('hero--g')) {"
if old not in js:
    raise SystemExit('JS skip pattern missing')
js = js.replace(old, new, 1)

shutter = '''
  /* Graviton-geometry shutters open */
  var gHero = document.querySelector('.hero--g');
  if (gHero) {
    var sculp = gHero.querySelector('.hero__sculpture');
    requestAnimationFrame(function () {
      setTimeout(function () {
        if (sculp) sculp.classList.add('is-revealed');
        gHero.classList.add('is-revealed');
      }, 200);
    });
  }

'''
# Insert after the hero slider block closing
anchor = "  document.querySelectorAll('form[data-lead]').forEach(function (form) {"
if shutter.strip() not in js:
    if anchor not in js:
        raise SystemExit('JS form anchor missing')
    js = js.replace(anchor, shutter + anchor, 1)

jp.write_text(js, encoding="utf-8")
print("JS updated")
