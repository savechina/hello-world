(function () {
  'use strict';

  function getHeadings(content) {
    var nodes = content.querySelectorAll('main h1[id], main h2[id], main h3[id], main h4[id]');
    var headings = [];
    nodes.forEach(function (node) {
      var text = node.textContent.replace(/\s+/g, ' ').trim();
      if (text) {
        headings.push({ id: node.id, text: text, level: parseInt(node.tagName.substring(1), 10), element: node });
      }
    });
    return headings;
  }

  function buildPageToc() {
    if (!document.querySelector('#mdbook-sidebar, #sidebar')) return;
    var content = document.querySelector('#mdbook-content, #content');
    if (!content) return;

    var headings = getHeadings(content);
    if (!headings.length) return;

    var aside = document.createElement('aside');
    aside.className = 'sidetoc';
    aside.setAttribute('aria-label', '本页目录');

    var title = document.createElement('div');
    title.className = 'pagetoc-title';
    title.textContent = '本页目录';
    aside.appendChild(title);

    var nav = document.createElement('nav');
    nav.className = 'pagetoc';
    nav.setAttribute('aria-label', '本页目录');

    var links = [];
    headings.forEach(function (heading) {
      var link = document.createElement('a');
      link.href = '#' + heading.id;
      link.className = 'pagetoc-H' + heading.level;
      link.textContent = heading.text;
      nav.appendChild(link);
      links.push(link);
    });

    aside.appendChild(nav);
    document.body.appendChild(aside);

    function updateActive() {
      var marker = window.scrollY + 120;
      var active = headings[0].id;
      headings.forEach(function (heading) {
        if (heading.element.getBoundingClientRect().top + window.scrollY <= marker) {
          active = heading.id;
        }
      });
      links.forEach(function (link) {
        var isActive = link.getAttribute('href') === '#' + active;
        link.classList.toggle('active', isActive);
        if (isActive) {
          link.setAttribute('aria-current', 'location');
        } else {
          link.removeAttribute('aria-current');
        }
      });
    }

    var ticking = false;
    function scheduleActive() {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(function () {
        updateActive();
        ticking = false;
      });
    }

    window.addEventListener('scroll', scheduleActive, { passive: true });
    window.addEventListener('resize', scheduleActive);
    updateActive();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', buildPageToc);
  } else {
    buildPageToc();
  }
})();
