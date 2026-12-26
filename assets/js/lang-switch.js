(function () {
  'use strict';

  var core = window.HelloLanguageNav;
  if (!core) return;

  var LANGUAGES = core.LANGUAGES;
  var activeLang = core.detectLanguage(window.location.pathname, LANGUAGES);
  var routeIndex = null;
  var tocProcessed = false;
  var pendingTimer = null;
  var menuButton = null;
  var menuList = null;
  var menuRoot = null;

  function addPendingGuard() {
    document.documentElement.classList.add('lang-nav-pending');
    pendingTimer = window.setTimeout(revealSidebar, 1500);
  }

  function revealSidebar() {
    document.documentElement.classList.remove('lang-nav-pending');
    if (pendingTimer) {
      window.clearTimeout(pendingTimer);
      pendingTimer = null;
    }
  }

  function getScrollbox() {
    return document.querySelector('mdbook-sidebar-scrollbox')
      || document.querySelector('#mdbook-sidebar .sidebar-scrollbox');
  }

  function getTocOl(scrollbox) {
    return scrollbox ? scrollbox.querySelector('ol.chapter') : null;
  }

  function captureRoutes(ol) {
    var hrefs = [];
    var links = ol.querySelectorAll('a[href]');
    for (var i = 0; i < links.length; i += 1) {
      hrefs.push(links[i].getAttribute('href') || links[i].href || '');
    }
    routeIndex = core.buildRouteIndex(hrefs, LANGUAGES);
  }

  function isPartTitleItem(item) {
    return item.classList.contains('part-title') || !!item.querySelector('.part-title');
  }

  function getPartTitleSectionLanguage(children, index) {
    for (var i = index + 1; i < children.length; i += 1) {
      if (isPartTitleItem(children[i])) break;
      var link = children[i].querySelector('a[href]');
      if (!link) continue;
      var info = core.extractLanguageFromHref(link.getAttribute('href') || '', LANGUAGES);
      if (info) return info.lang;
    }
    return null;
  }

  function buildActiveOl(ol, lang) {
    var next = document.createElement('ol');
    next.className = ol.className || 'chapter';
    var children = Array.prototype.slice.call(ol.children);
    children.forEach(function (item, index) {
      if (isPartTitleItem(item)) {
        var sectionLang = getPartTitleSectionLanguage(children, index);
        if (!sectionLang || sectionLang === lang) {
          next.appendChild(item.cloneNode(true));
        }
        return;
      }
      var link = item.querySelector('a[href]');
      if (!link) {
        next.appendChild(item.cloneNode(true));
        return;
      }
      var href = link.getAttribute('href') || '';
      if (core.shouldKeepTocEntry(href, lang, LANGUAGES)) {
        next.appendChild(item.cloneNode(true));
      }
    });
    return next;
  }

  function detachOnThisPage(ol) {
    var nodes = Array.prototype.slice.call(ol.querySelectorAll('.on-this-page'));
    nodes.forEach(function (node) {
      node.remove();
    });
    return nodes;
  }

  function restoreOnThisPage(scrollbox, nodes) {
    if (!nodes.length) return;
    var active = scrollbox.querySelector('a.active');
    var wrapper = active && active.closest ? active.closest('.chapter-link-wrapper') : null;
    if (wrapper && wrapper.parentElement) {
      var parent = wrapper.parentElement;
      var reference = wrapper.nextSibling;
      nodes.forEach(function (node) {
        parent.insertBefore(node, reference);
      });
      return;
    }
    var ol = scrollbox.querySelector('ol.chapter');
    if (ol) {
      nodes.forEach(function (node) {
        ol.appendChild(node);
      });
    }
  }

  function markActiveLink(scrollbox) {
    var links = scrollbox.querySelectorAll('a[href]');
    var currentPath = window.location.pathname.replace(/\/$/, '/index.html');
    for (var i = 0; i < links.length; i += 1) {
      var link = links[i];
      var href = link.getAttribute('href') || '';
      if (!href || href.charAt(0) === '#') continue;
      var resolved;
      try {
        resolved = new URL(link.href, window.location.href);
      } catch (error) {
        continue;
      }
      var samePath = resolved.pathname.replace(/\/$/, '/index.html') === currentPath;
      link.classList.toggle('active', samePath);
      if (samePath) {
        link.setAttribute('aria-current', 'page');
      } else {
        link.removeAttribute('aria-current');
      }
    }
  }

  function attachFoldHandler(scrollbox) {
    if (scrollbox.__helloLanguageFoldHandler) return;
    scrollbox.addEventListener('click', function (event) {
      var target = event.target;
      var toggle = target && target.closest ? target.closest('.chapter-fold-toggle') : null;
      if (!toggle) return;
      var item = toggle.closest('li');
      if (item) item.classList.toggle('expanded');
    });
    scrollbox.__helloLanguageFoldHandler = true;
  }

  function updateMenuLinks() {
    if (!menuList || !menuButton) return;
    var links = menuList.querySelectorAll('a[data-lang-code]');
    for (var i = 0; i < links.length; i += 1) {
      var link = links[i];
      var code = link.getAttribute('data-lang-code');
      var language = core.findLanguage(code, LANGUAGES);
      if (!language) continue;
      var resolved = core.resolveLanguageSwitch({
        pathname: window.location.pathname,
        search: window.location.search,
        targetLang: code,
        routeIndex: routeIndex,
        languages: LANGUAGES
      });
      if (resolved) link.setAttribute('href', resolved.href);
      var isActive = activeLang === code;
      link.classList.toggle('active', isActive);
      if (isActive) {
        link.setAttribute('aria-current', 'true');
      } else {
        link.removeAttribute('aria-current');
      }
    }
    var current = menuButton.querySelector('.language-menu-current');
    if (current) {
      current.textContent = activeLang
        ? core.findLanguage(activeLang, LANGUAGES).label
        : '语言';
    }
  }

  function injectMenu() {
    if (document.getElementById('language-menu')) return;
    var toolbar = document.querySelector('.right-buttons');
    if (!toolbar) return;

    var container = document.createElement('div');
    container.id = 'language-menu';
    container.className = 'language-menu';

    var button = document.createElement('button');
    button.id = 'language-menu-button';
    button.type = 'button';
    button.className = 'icon-button language-menu-button';
    button.setAttribute('aria-haspopup', 'menu');
    button.setAttribute('aria-expanded', 'false');
    button.setAttribute('aria-controls', 'language-menu-list');
    button.title = activeLang === 'en' ? 'Switch language' : '切换语言';
    button.setAttribute('aria-label', button.title);

    var current = document.createElement('span');
    current.className = 'language-menu-current';
    current.textContent = activeLang
      ? core.findLanguage(activeLang, LANGUAGES).label
      : '语言';
    var caret = document.createElement('span');
    caret.className = 'language-menu-caret';
    caret.setAttribute('aria-hidden', 'true');
    caret.textContent = '▾';
    button.appendChild(current);
    button.appendChild(caret);

    var list = document.createElement('ul');
    list.id = 'language-menu-list';
    list.className = 'language-menu-list';
    list.setAttribute('role', 'menu');
    list.hidden = true;

    LANGUAGES.forEach(function (language) {
      var item = document.createElement('li');
      item.setAttribute('role', 'none');
      var link = document.createElement('a');
      link.setAttribute('role', 'menuitem');
      link.setAttribute('data-lang-code', language.code);
      link.textContent = language.label;
      link.href = '#';
      item.appendChild(link);
      list.appendChild(item);
    });

    container.appendChild(button);
    container.appendChild(list);
    toolbar.insertBefore(container, toolbar.firstChild);

    menuButton = button;
    menuList = list;
    menuRoot = container;

    function closeMenu() {
      list.hidden = true;
      button.setAttribute('aria-expanded', 'false');
    }

    function openMenu() {
      updateMenuLinks();
      list.hidden = false;
      button.setAttribute('aria-expanded', 'true');
    }

    button.addEventListener('click', function (event) {
      event.stopPropagation();
      if (list.hidden) openMenu();
      else closeMenu();
    });

    document.addEventListener('click', function (event) {
      if (menuRoot && !menuRoot.contains(event.target)) closeMenu();
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && !list.hidden) {
        closeMenu();
        button.focus();
      }
    });

    list.addEventListener('click', function (event) {
      var link = event.target && event.target.closest
        ? event.target.closest('a[data-lang-code]')
        : null;
      if (link) closeMenu();
    });

    updateMenuLinks();
  }

  function processToc() {
    if (tocProcessed) return true;
    var scrollbox = getScrollbox();
    if (!scrollbox) return false;
    var ol = getTocOl(scrollbox);
    if (!ol) return false;

    captureRoutes(ol);
    if (activeLang) {
      var savedScrollTop = scrollbox.scrollTop;
      var onThisPageNodes = detachOnThisPage(ol);
      var nextOl = buildActiveOl(ol, activeLang);
      scrollbox.replaceChildren(nextOl);
      attachFoldHandler(scrollbox);
      markActiveLink(scrollbox);
      restoreOnThisPage(scrollbox, onThisPageNodes);
      scrollbox.scrollTop = savedScrollTop;
    }

    document.documentElement.setAttribute('data-active-lang', activeLang || 'root');
    tocProcessed = true;
    updateMenuLinks();
    revealSidebar();
    return true;
  }

  function waitForToc() {
    if (processToc()) return;
    var target = document.getElementById('mdbook-sidebar') || document.body;
    if (!target || typeof MutationObserver === 'undefined') {
      window.addEventListener('load', processToc);
      return;
    }
    var observer = new MutationObserver(function () {
      if (processToc()) observer.disconnect();
    });
    observer.observe(target, { childList: true, subtree: true });
    if (window.customElements && window.customElements.whenDefined) {
      window.customElements.whenDefined('mdbook-sidebar-scrollbox').then(function () {
        if (processToc()) observer.disconnect();
      }).catch(function () {});
    }
    window.addEventListener('load', function () {
      if (processToc()) observer.disconnect();
    });
  }

  function init() {
    addPendingGuard();
    injectMenu();
    waitForToc();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
