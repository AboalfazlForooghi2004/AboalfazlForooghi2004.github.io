/* Progressive enhancements. Content and links remain available without JS. */
(function () {
  'use strict';
  var root = document.documentElement;
  var preference = window.matchMedia('(prefers-color-scheme: light)');
  var themeButton = document.getElementById('themeToggle');
  function currentTheme() { return root.dataset.theme || (preference.matches ? 'light' : 'dark'); }
  function updateTheme() {
    var light = currentTheme() === 'light';
    if (themeButton) {
      document.getElementById('themeIcon').textContent = light ? '☾' : '☀';
      document.getElementById('themeLabel').textContent = light ? 'Dark' : 'Light';
      themeButton.setAttribute('aria-label', light ? 'Switch to dark theme' : 'Switch to light theme');
      themeButton.hidden = false;
    }
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = light ? '#f5f5f2' : '#101317';
  }
  if (themeButton) themeButton.addEventListener('click', function () {
    root.dataset.theme = currentTheme() === 'light' ? 'dark' : 'light';
    try { localStorage.setItem('portfolio-theme', root.dataset.theme); } catch (e) {}
    updateTheme();
  });
  if (preference.addEventListener) preference.addEventListener('change', updateTheme);
  updateTheme();

  document.querySelectorAll('[data-filter-root]').forEach(function (scope) {
    var controls = scope.querySelector('[data-filter-controls]');
    if (!controls) return;
    var search = controls.querySelector('[data-filter-search]');
    var type = controls.querySelector('[data-filter-type]');
    var groups = scope.querySelectorAll('[data-filter-group]');
    var count = controls.querySelector('[data-filter-count]');
    var empty = scope.querySelector('[data-filter-empty]');
    function render() {
      var terms = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      var shown = 0;
      groups.forEach(function (group) {
        var groupVisible = 0;
        var category = group.dataset.filterGroup;
        group.querySelectorAll('[data-filter-item]').forEach(function (item) {
          var haystack = (item.textContent + ' ' + category).toLowerCase();
          var visible = (!type || type.value === 'all' || type.value === category) && terms.every(function (term) { return haystack.indexOf(term) !== -1; });
          item.hidden = !visible;
          if (visible) { groupVisible++; shown++; }
        });
        group.hidden = groupVisible === 0;
      });
      if (count) count.textContent = shown + (shown === 1 ? ' result' : ' results');
      if (empty) empty.hidden = shown !== 0;
    }
    search.addEventListener('input', render);
    if (type) type.addEventListener('change', render);
    controls.querySelector('[data-filter-reset]').addEventListener('click', function () { search.value = ''; if (type) type.value = 'all'; render(); search.focus(); });
    controls.hidden = false; render();
  });

  var toc = document.querySelector('[data-toc]');
  var content = document.querySelector('[data-toc-content]');
  if (toc && content) {
    var headings = content.querySelectorAll('h2, h3');
    if (headings.length >= 2) {
      var list = toc.querySelector('ol');
      headings.forEach(function (heading, i) {
        if (!heading.id) {
          var candidate = 'section-' + (i + 1);
          while (document.getElementById(candidate)) candidate += '-';
          heading.id = candidate;
        }
        var li = document.createElement('li');
        if (heading.tagName === 'H3') li.className = 'toc-subheading';
        var anchor = document.createElement('a');
        anchor.href = '#' + encodeURIComponent(heading.id);
        anchor.textContent = heading.textContent;
        li.appendChild(anchor); list.appendChild(li);
      });
      toc.hidden = false;
    }
  }
  var topButton = document.getElementById('backTop');
  if (topButton) {
    topButton.hidden = false;
    topButton.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      var logo = document.querySelector('.nav__logo');
      if (logo) logo.focus({preventScroll:true});
    });
  }
})();
