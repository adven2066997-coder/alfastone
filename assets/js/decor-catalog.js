(function () {
  'use strict';

  var MAX_COMPARE = 4;
  var selected = [];
  var filters = { brand: '', color: '', inclusion: '' };

  function qs(sel, root) {
    return (root || document).querySelector(sel);
  }
  function qsa(sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  }

  function getIdsFromUrl() {
    var params = new URLSearchParams(window.location.search);
    var raw = params.get('ids');
    if (!raw) return [];
    return raw.split(',').map(function (s) { return s.trim(); }).filter(Boolean).slice(0, MAX_COMPARE);
  }

  function setIdsInUrl(ids) {
    var url = new URL(window.location.href);
    if (ids.length) {
      url.searchParams.set('ids', ids.join(','));
    } else {
      url.searchParams.delete('ids');
    }
    window.history.replaceState({}, '', url.toString());
  }

  function loadDecors() {
    var el = qs('#decorData');
    if (el && el.textContent) {
      try { return JSON.parse(el.textContent); } catch (e) { return []; }
    }
    if (window.DECORS_DATA) return window.DECORS_DATA;
    return [];
  }

  function applyFilters() {
    qsa('.decor-card').forEach(function (card) {
      var ok = true;
      if (filters.brand && card.dataset.brand !== filters.brand) ok = false;
      if (filters.color && card.dataset.color !== filters.color) ok = false;
      if (filters.inclusion && card.dataset.inclusion !== filters.inclusion) ok = false;
      card.classList.toggle('is-hidden', !ok);
    });
    var count = qsa('.decor-card:not(.is-hidden)').length;
    var counter = qs('#decorCount');
    if (counter) counter.textContent = count;
  }

  function updateCompareBar() {
    var bar = qs('#decorCompareBar');
    if (!bar) return;
    var label = qs('#decorCompareCount', bar);
    if (label) label.textContent = selected.length + ' / ' + MAX_COMPARE;
    bar.classList.toggle('is-visible', selected.length > 0);
    qsa('.btn-compare').forEach(function (btn) {
      var id = btn.dataset.id;
      btn.classList.toggle('is-selected', selected.indexOf(id) !== -1);
      btn.textContent = selected.indexOf(id) !== -1 ? '✓ В сравнении' : 'Сравнить';
    });
  }

  function toggleCompare(id) {
    var idx = selected.indexOf(id);
    if (idx !== -1) {
      selected.splice(idx, 1);
    } else if (selected.length < MAX_COMPARE) {
      selected.push(id);
    }
    updateCompareBar();
  }

  function initFilters() {
    qsa('.decor-filter').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var type = btn.dataset.filter;
        var val = btn.dataset.value || '';
        filters[type] = val;
        qsa('.decor-filter[data-filter="' + type + '"]').forEach(function (b) {
          b.classList.toggle('is-active', b === btn);
        });
        applyFilters();
      });
    });
    applyFilters();
  }

  function initCompareButtons() {
    qsa('.btn-compare').forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        toggleCompare(btn.dataset.id);
      });
    });
    var goBtn = qs('#decorCompareGo');
    if (goBtn) {
      goBtn.addEventListener('click', function () {
        if (!selected.length) return;
        var depth = window.location.pathname.indexOf('/dekory/') !== -1 ? '' : 'dekory/';
        window.location.href = depth + 'sravnenie.html?ids=' + selected.join(',');
      });
    }
    updateCompareBar();
  }

  function renderComparePage() {
    var wrap = qs('#decorCompareTable');
    if (!wrap) return;
    var decors = loadDecors();
    var ids = getIdsFromUrl();
    if (!ids.length) {
      wrap.innerHTML = '<p class="section__lead">Выберите до 4 декоров в <a href="index.html">каталоге</a> или укажите в URL: <code>?ids=grandex-g-002-pure-white,staron-as670-aspen</code></p>';
      return;
    }
    var items = ids.map(function (id) {
      return decors.find(function (d) { return d.id === id; });
    }).filter(Boolean);
    if (!items.length) {
      wrap.innerHTML = '<p>Декоры не найдены. Проверьте параметр <code>ids</code> в URL.</p>';
      return;
    }
    var fields = [
      ['Название', 'name'], ['Бренд', 'brand'], ['Цвет', 'color'],
      ['Рисунок', 'inclusion'], ['Толщина', 'thickness'], ['Фактура', 'finish']
    ];
    var html = '<table class="decor-compare-table"><thead><tr><th></th>';
    items.forEach(function (d) {
      html += '<th><img src="' + d.image + '" alt=""><br>' + d.name + '</th>';
    });
    html += '</tr></thead><tbody>';
    fields.forEach(function (pair) {
      html += '<tr><th>' + pair[0] + '</th>';
      items.forEach(function (d) {
        html += '<td>' + (d[pair[1]] || '—') + '</td>';
      });
      html += '</tr>';
    });
    html += '<tr><th>Акция</th>';
    items.forEach(function (d) { html += '<td>' + (d.promo ? 'Да' : '—') + '</td>'; });
    html += '</tr></tbody></table>';
    html += '<p class="mt-24"><strong>Ссылка для КП:</strong><br><code style="word-break:break-all">' + window.location.href + '</code></p>';
    wrap.innerHTML = html;
  }

  function initCatalogPage() {
    if (!qs('#decorGrid')) return;
    initFilters();
    initCompareButtons();
    var urlIds = getIdsFromUrl();
    if (urlIds.length) {
      selected = urlIds.slice(0, MAX_COMPARE);
      updateCompareBar();
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () {
      initCatalogPage();
      renderComparePage();
    });
  } else {
    initCatalogPage();
    renderComparePage();
  }
})();
