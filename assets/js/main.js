(function () {
  'use strict';

  var burger = document.getElementById('burger');
  var mobileMenu = document.getElementById('mobileMenu');
  if (burger && mobileMenu) {
    burger.addEventListener('click', function () {
      var open = mobileMenu.classList.toggle('is-open');
      burger.classList.toggle('is-open', open);
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    mobileMenu.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        mobileMenu.classList.remove('is-open');
        burger.classList.remove('is-open');
      });
    });
  }

  document.querySelectorAll('.nav-dd__btn').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var dd = btn.closest('.nav-dd');
      var open = dd.classList.toggle('is-open');
      document.querySelectorAll('.nav-dd.is-open').forEach(function (el) {
        if (el !== dd) el.classList.remove('is-open');
      });
      if (!open) dd.classList.remove('is-open');
    });
  });
  document.addEventListener('click', function () {
    document.querySelectorAll('.nav-dd.is-open').forEach(function (el) {
      el.classList.remove('is-open');
    });
  });

  var scrollTop = document.getElementById('scrollTop');
  if (scrollTop) {
    window.addEventListener('scroll', function () {
      scrollTop.classList.toggle('is-visible', window.scrollY > 400);
    }, { passive: true });
    scrollTop.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  var hero = document.getElementById('hero');
  if (hero && !hero.classList.contains('hero--stone') && !hero.classList.contains('hero--g')) {
    var slides = document.querySelectorAll('.hero__slide');
    var dots = document.querySelectorAll('#heroDots button');
    var overlay = 'linear-gradient(180deg, rgba(188,199,207,.35) 0%, rgba(40,44,48,.45) 55%, rgba(30,32,36,.62) 100%), ';
    var idx = 0;
    var timer;

    function show(n) {
      if (!slides.length) return;
      idx = (n + slides.length) % slides.length;
      slides.forEach(function (s, i) { s.classList.toggle('is-active', i === idx); });
      dots.forEach(function (d, i) { d.classList.toggle('is-active', i === idx); });
      var bg = slides[idx].getAttribute('data-bg');
      if (bg) hero.style.backgroundImage = overlay + "url('" + bg + "')";
    }
    function restart() { clearInterval(timer); timer = setInterval(function () { show(idx + 1); }, 6000); }

    var prev = document.getElementById('heroPrev');
    var next = document.getElementById('heroNext');
    if (prev) prev.addEventListener('click', function () { show(idx - 1); restart(); });
    if (next) next.addEventListener('click', function () { show(idx + 1); restart(); });
    dots.forEach(function (d) {
      d.addEventListener('click', function () { show(+d.dataset.idx); restart(); });
    });
    if (slides.length) { show(0); restart(); }
  }


  /* Graviton-geometry: shutters → grow (1.24/-55) → SBS sculpture slider */
  var gHero = document.querySelector('.hero--g');
  if (gHero) {
    var sculp = gHero.querySelector('.hero__sculpture');
    var slides = gHero.querySelectorAll('.hero__sculpture-img');
    var slideIdx = 0;
    var slideTimer;

    function showSlide(n) {
      if (!slides.length) return;
      slideIdx = (n + slides.length) % slides.length;
      slides.forEach(function (img, i) {
        var on = i === slideIdx;
        img.classList.toggle('is-active', on);
        img.setAttribute('aria-hidden', on ? 'false' : 'true');
      });
    }

    function startSlider() {
      if (slides.length < 2) return;
      clearInterval(slideTimer);
      /* Longest hold on Alpha stone-r (first frame), then morph cycle */
      var holds = [5300, 1800, 2200, 2800, 1600];
      function tick() {
        showSlide(slideIdx + 1);
        slideTimer = setTimeout(tick, holds[slideIdx % holds.length]);
      }
      slideTimer = setTimeout(tick, holds[0]);
    }

    requestAnimationFrame(function () {
      /* shutters open ~600ms after 200ms settle — mirrors SBS ti=1000/dt=600 */
      setTimeout(function () {
        if (sculp) sculp.classList.add('is-revealed');
        gHero.classList.add('is-revealed');
      }, 200);
      /* grow starts with shutter (derevo/1_1: ti=1600) */
      setTimeout(function () {
        if (sculp) sculp.classList.add('is-grown');
      }, 800);
      setTimeout(startSlider, 2400);
    });
  }

  document.querySelectorAll('form[data-lead]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var phoneInput = form.querySelector('input[name="phone"]');
      if (phoneInput && !validatePhone(phoneInput.value)) {
        phoneInput.classList.add('is-invalid');
        phoneInput.setCustomValidity('Введите номер: +7 и не менее 10 цифр');
        phoneInput.reportValidity();
        return;
      }
      if (phoneInput) phoneInput.setCustomValidity('');
      var emailInput = form.querySelector('input[name="email"]');
      if (emailInput && !emailInput.checkValidity()) {
        emailInput.reportValidity();
        return;
      }
      var btn = form.querySelector('[type="submit"]');
      if (btn) { btn.disabled = true; btn.textContent = 'Отправлено — свяжемся с вами'; }
    });
  });

  function digitsOnly(val) {
    return (val || '').replace(/\D/g, '');
  }

  function normalizePhoneDigits(val) {
    var d = digitsOnly(val);
    if (!d) return '';
    if (d.charAt(0) === '8') d = '7' + d.slice(1);
    if (d.charAt(0) !== '7') d = '7' + d;
    return d.slice(0, 11);
  }

  function validatePhone(val) {
    var d = normalizePhoneDigits(val);
    return d.length === 11 && d.charAt(0) === '7';
  }

  function formatPhoneDisplay(d) {
    if (!d || d === '7') return '+7 ';
    var n = d.slice(1);
    var out = '+7';
    if (n.length > 0) out += ' (' + n.slice(0, 3);
    if (n.length >= 3) out += ') ' + n.slice(3, 6);
    if (n.length >= 6) out += '-' + n.slice(6, 8);
    if (n.length >= 8) out += '-' + n.slice(8, 10);
    return out;
  }

  document.querySelectorAll('.js-phone').forEach(function (input) {
    if (!input.value.trim()) input.value = '+7 ';

    input.addEventListener('focus', function () {
      if (!input.value.trim()) input.value = '+7 ';
    });

    input.addEventListener('input', function () {
      input.classList.remove('is-invalid');
      input.setCustomValidity('');
      var d = normalizePhoneDigits(input.value);
      input.value = formatPhoneDisplay(d);
    });

    input.addEventListener('blur', function () {
      if (input.value.trim() === '+7' || input.value.trim() === '+7 ') {
        input.value = '+7 ';
      }
    });
  });

  var kitchenMoreWrap = document.getElementById('kitchenProjectsMoreWrap');
  var kitchenMoreBtn = document.getElementById('kitchenProjectsMore');
  if (kitchenMoreWrap && kitchenMoreBtn) {
    var hiddenProjects = function () {
      return document.querySelectorAll('.kitchen-project-tile.is-hidden');
    };
    if (!hiddenProjects().length) {
      kitchenMoreWrap.classList.add('is-empty');
    }
    kitchenMoreBtn.addEventListener('click', function () {
      var shown = 0;
      hiddenProjects().forEach(function (tile) {
        if (shown < 6) {
          tile.classList.remove('is-hidden');
          shown += 1;
        }
      });
      if (!hiddenProjects().length) {
        kitchenMoreWrap.classList.add('is-empty');
      }
    });
  }

  var projectCarousel = document.getElementById('projectCarousel');
  if (projectCarousel) {
    var track = projectCarousel.querySelector('.project-carousel__track');
    var prevBtn = projectCarousel.querySelector('.project-carousel__arrow--prev');
    var nextBtn = projectCarousel.querySelector('.project-carousel__arrow--next');

    function scrollCarousel(direction) {
      if (!track) return;
      var tile = track.querySelector('.project-tile');
      if (!tile) return;
      var gap = parseFloat(window.getComputedStyle(track).gap) || 22;
      track.scrollBy({ left: direction * (tile.offsetWidth + gap), behavior: 'smooth' });
    }

    if (prevBtn) prevBtn.addEventListener('click', function () { scrollCarousel(-1); });
    if (nextBtn) nextBtn.addEventListener('click', function () { scrollCarousel(1); });
  }

  var lightboxTriggers = document.querySelectorAll('[data-lightbox="kitchen"], [data-lightbox="review-letter"]');
  if (lightboxTriggers.length) {
    var lb = document.createElement('div');
    lb.className = 'lightbox';
    lb.id = 'kitchenLightbox';
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-modal', 'true');
    lb.setAttribute('aria-label', 'Просмотр фото');
    lb.innerHTML =
      '<button type="button" class="lightbox__close" aria-label="Закрыть">&times;</button>' +
      '<button type="button" class="lightbox__nav lightbox__nav--prev" aria-label="Предыдущее фото">&#10094;</button>' +
      '<button type="button" class="lightbox__nav lightbox__nav--next" aria-label="Следующее фото">&#10095;</button>' +
      '<div class="lightbox__backdrop" aria-hidden="true"></div>' +
      '<div class="lightbox__panel">' +
      '<img class="lightbox__img" src="" alt="">' +
      '<p class="lightbox__caption"></p></div>';
    document.body.appendChild(lb);

    var lbImg = lb.querySelector('.lightbox__img');
    var lbCaption = lb.querySelector('.lightbox__caption');
    var lbClose = lb.querySelector('.lightbox__close');
    var lbBackdrop = lb.querySelector('.lightbox__backdrop');
    var lbPrev = lb.querySelector('.lightbox__nav--prev');
    var lbNext = lb.querySelector('.lightbox__nav--next');
    var items = [];
    var index = 0;
    var touchStartX = 0;

    function collectItems(fromBtn) {
      var gallery = fromBtn.closest('.gallery--kitchen');
      if (!gallery) return [fromBtn];
      return Array.prototype.slice.call(gallery.querySelectorAll('[data-lightbox="kitchen"]'));
    }

    function render() {
      var item = items[index];
      if (!item) return;
      var imgEl = item.querySelector('img');
      lbImg.src = item.getAttribute('data-full') || (imgEl && imgEl.src) || '';
      lbImg.alt = imgEl ? imgEl.alt : '';
      lbCaption.textContent = item.getAttribute('data-caption') || (imgEl ? imgEl.alt : '');
      var multi = items.length > 1;
      lbPrev.disabled = !multi || index === 0;
      lbNext.disabled = !multi || index === items.length - 1;
      lbPrev.hidden = !multi;
      lbNext.hidden = !multi;
    }

    function open(fromBtn) {
      items = collectItems(fromBtn);
      index = Math.max(0, items.indexOf(fromBtn));
      render();
      lb.classList.add('is-open');
      document.body.classList.add('lightbox-open');
      lbClose.focus();
    }

    function close() {
      lb.classList.remove('is-open');
      document.body.classList.remove('lightbox-open');
      lbImg.removeAttribute('src');
    }

    function step(delta) {
      if (items.length < 2) return;
      index = (index + delta + items.length) % items.length;
      render();
    }

    lightboxTriggers.forEach(function (btn) {
      btn.addEventListener('click', function () { open(btn); });
    });
    lbClose.addEventListener('click', close);
    lbBackdrop.addEventListener('click', close);
    lbPrev.addEventListener('click', function () { step(-1); });
    lbNext.addEventListener('click', function () { step(1); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('is-open')) return;
      if (e.key === 'Escape') close();
      else if (e.key === 'ArrowLeft') step(-1);
      else if (e.key === 'ArrowRight') step(1);
    });
    lb.addEventListener('touchstart', function (e) {
      touchStartX = e.changedTouches[0].screenX;
    }, { passive: true });
    lb.addEventListener('touchend', function (e) {
      var dx = e.changedTouches[0].screenX - touchStartX;
      if (Math.abs(dx) < 50) return;
      step(dx > 0 ? -1 : 1);
    }, { passive: true });
  }
})();
