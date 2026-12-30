(function () {
  'use strict';

  var LANGUAGES = ['zh', 'en'];

  function getCurrentLang() {
    var path = window.location.pathname;
    return path.indexOf('/en/') !== -1 ? 'en' : 'zh';
  }

  function hasOtherLanguageLinks(lang) {
    var links = document.querySelectorAll('#sidebar a[href]');
    for (var i = 0; i < links.length; i += 1) {
      var href = links[i].getAttribute('href');
      for (var j = 0; j < LANGUAGES.length; j += 1) {
        var other = LANGUAGES[j];
        if (other !== lang && (href.indexOf(other + '/') === 0 || href.indexOf('/' + other + '/') !== -1)) {
          return true;
        }
      }
    }
    return false;
  }

  function filterSidebar() {
    var toc = document.getElementById('sidebar');
    if (!toc) return;
    var lang = getCurrentLang();
    var other = lang === 'zh' ? 'en' : 'zh';
    var items = toc.querySelectorAll('li, .chapter-item');
    items.forEach(function (item) {
      var link = item.querySelector('a');
      if (!link) return;
      var href = link.getAttribute('href') || '';
      var isOther = href.indexOf(other + '/') === 0;
      if (isOther) {
        item.style.display = 'none';
        item.style.height = '0';
        item.style.overflow = 'hidden';
        item.style.visibility = 'hidden';
      }
    });
  }

  function injectButton() {
    var lang = getCurrentLang();
    if (!hasOtherLanguageLinks(lang)) return;

    var rightToolbar = document.querySelector('.right-buttons');
    if (!rightToolbar) return;

    var target = lang === 'zh' ? 'en' : 'zh';
    var path = window.location.pathname;
    var targetUrl = lang === 'zh'
      ? path.replace('/zh/', '/en/')
      : path.replace('/en/', '/zh/');

    var btn = document.createElement('button');
    btn.id = 'lang-toggle';
    btn.className = 'icon-button';
    btn.title = lang === 'zh' ? 'Switch to English' : '切换到中文';
    btn.setAttribute('aria-label', btn.title);

    var label = document.createElement('span');
    label.className = 'lang-label';
    label.textContent = lang === 'zh' ? '中文' : 'EN';
    btn.appendChild(label);
    btn.addEventListener('click', function () {
      window.location.href = targetUrl;
    });
    rightToolbar.insertBefore(btn, rightToolbar.firstChild);

    var separator = document.createElement('span');
    separator.className = 'lang-separator';
    separator.textContent = '|';
    rightToolbar.insertBefore(separator, btn.nextSibling);
  }

  function init() {
    filterSidebar();
    injectButton();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
