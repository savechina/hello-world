(function (root, factory) {
  'use strict';
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.HelloLanguageNav = factory();
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  var LANGUAGES = [
    {
      code: 'zh',
      label: '简体中文',
      shortLabel: '中文',
      htmlLang: 'zh-CN',
      homePath: 'zh/introduction.html',
      tocPrefix: 'zh/'
    },
    {
      code: 'en',
      label: 'English',
      shortLabel: 'EN',
      htmlLang: 'en',
      homePath: 'en/introduction.html',
      tocPrefix: 'en/'
    }
  ];

  function findLanguage(code, languages) {
    var list = languages || LANGUAGES;
    for (var i = 0; i < list.length; i += 1) {
      if (list[i].code === code) return list[i];
    }
    return null;
  }

  function splitPathForLanguage(pathname, languages, bookBase) {
    var list = languages || LANGUAGES;
    var path = String(pathname || '');
    if (bookBase) {
      var base = bookBase.endsWith('/') ? bookBase : bookBase + '/';
      var parts = path.startsWith(base) ? path.slice(base.length).split('/') : [];
      var lang = findLanguage(parts[0], list);
      return { prefix: base, lang: lang && lang.code, relative: lang && parts.slice(1).join('/') };
    }
    var segments = path.split('/');
    for (var i = 0; i < segments.length; i += 1) {
      if (findLanguage(segments[i], list)) {
        var prefix = i > 0 ? segments.slice(0, i).join('/') + '/' : '';
        return {
          prefix: prefix,
          lang: segments[i],
          relative: segments.slice(i + 1).join('/')
        };
      }
    }
    return { prefix: null, lang: null, relative: null };
  }

  function detectLanguage(pathname, languages, bookBase) {
    return splitPathForLanguage(pathname, languages, bookBase).lang;
  }

  function getRelativePath(pathname, langCode, languages) {
    var split = splitPathForLanguage(pathname, languages);
    if (!split.lang) return '';
    if (langCode && split.lang !== langCode) return '';
    return split.relative || '';
  }

  function stripQueryAndHash(value) {
    return String(value || '').split('#')[0].split('?')[0];
  }

  function extractLanguageFromHref(href, languages) {
    var list = languages || LANGUAGES;
    var path = stripQueryAndHash(href);
    for (var i = 0; i < list.length; i += 1) {
      var code = list[i].code;
      var marker = '/' + code + '/';
      var index = path.indexOf(marker);
      if (index !== -1) {
        return { lang: code, relative: path.slice(index + marker.length) };
      }
      if (path.indexOf(code + '/') === 0) {
        return { lang: code, relative: path.slice(code.length + 1) };
      }
    }
    return null;
  }

  function isNeutralRootHref(href, languages) {
    if (extractLanguageFromHref(href, languages)) return false;
    var path = stripQueryAndHash(href);
    return /(?:^|\/)index\.html$/.test(path);
  }

  function shouldKeepTocEntry(href, activeLang, languages) {
    if (!activeLang) return true;
    if (isNeutralRootHref(href, languages)) return true;
    var info = extractLanguageFromHref(href, languages);
    if (!info) return true;
    return info.lang === activeLang;
  }

  function buildRouteIndex(hrefs, languages) {
    var list = languages || LANGUAGES;
    var index = {};
    list.forEach(function (language) {
      index[language.code] = [];
    });
    (hrefs || []).forEach(function (href) {
      var info = extractLanguageFromHref(href, list);
      if (!info || !info.relative) return;
      var routes = index[info.lang];
      if (routes.indexOf(info.relative) === -1) routes.push(info.relative);
    });
    return index;
  }

  function getHomeRelative(language) {
    var prefix = language.code + '/';
    return language.homePath.indexOf(prefix) === 0
      ? language.homePath.slice(prefix.length)
      : language.homePath;
  }

  function chooseHome(language, routes) {
    var home = getHomeRelative(language);
    if (routes && routes.indexOf(home) !== -1) return home;
    if (routes && routes.length) return routes[0];
    return home;
  }

  function parseOrder(relativePath) {
    var base = String(relativePath || '').split('/').pop();
    var match = /^(\d+)-/.exec(base);
    return match ? parseInt(match[1], 10) : null;
  }

  function chooseNearest(candidates, currentRelative) {
    var currentOrder = parseOrder(currentRelative);
    if (currentOrder === null) return candidates[0];
    var best = null;
    var bestDiff = null;
    var bestOrder = null;
    candidates.forEach(function (candidate) {
      var order = parseOrder(candidate);
      if (order === null) return;
      var diff = Math.abs(order - currentOrder);
      if (
        best === null ||
        diff < bestDiff ||
        (diff === bestDiff && order < bestOrder)
      ) {
        best = candidate;
        bestDiff = diff;
        bestOrder = order;
      }
    });
    return best === null ? candidates[0] : best;
  }

  function normalizePage(path) {
    if (!path) return '';
    if (path.endsWith('/')) return path + 'index.html';
    return /\.[^/]+$/.test(path) ? path : path + '.html';
  }

  function resolveLanguageRoute(options) {
    var languages = options.languages || LANGUAGES;
    var target = findLanguage(options.targetLang, languages);
    if (!target) return null;
    var routes = (options.routeIndex && options.routeIndex[target.code]) || [];
    var currentLang = options.currentLang || null;
    var currentRelative = normalizePage(options.currentRelativePath);

    if (!currentLang) {
      return {
        targetLang: target.code,
        targetPath: chooseHome(target, routes),
        resolution: 'home'
      };
    }

    if (currentRelative && routes.indexOf(currentRelative) !== -1) {
      return {
        targetLang: target.code,
        targetPath: currentRelative,
        resolution: 'exact'
      };
    }

    var slash = currentRelative.indexOf('/');
    if (slash !== -1) {
      var pathPrefix = currentRelative.slice(0, slash + 1);
      var candidates = routes.filter(function (route) {
        return route.indexOf(pathPrefix) === 0;
      });
      if (candidates.length) {
        return {
          targetLang: target.code,
          targetPath: chooseNearest(candidates, currentRelative),
          resolution: 'nearest-in-path'
        };
      }
    }

    return {
      targetLang: target.code,
      targetPath: chooseHome(target, routes),
      resolution: 'home'
    };
  }

  function targetUrlFromLocation(pathname, current, targetLang, targetPath) {
    var suffix = targetLang + '/' + String(targetPath || '');
    if (current.prefix !== null) return current.prefix + suffix;
    var base = String(pathname || '/');
    if (/index\.html$/.test(base)) {
      base = base.replace(/index\.html$/, '');
    } else if (base.charAt(base.length - 1) !== '/') {
      base += '/';
    }
    return base + suffix;
  }

  function buildTargetUrl(pathname, targetLang, targetPath, languages) {
    return targetUrlFromLocation(pathname, splitPathForLanguage(pathname, languages), targetLang, targetPath);
  }

  function resolveLanguageSwitch(options) {
    var languages = options.languages || LANGUAGES;
    var current = splitPathForLanguage(options.pathname, languages, options.bookBase);
    var route = resolveLanguageRoute({
      currentLang: current.lang,
      currentRelativePath: current.relative,
      targetLang: options.targetLang,
      routeIndex: options.routeIndex,
      languages: languages
    });
    if (!route) return null;
    var href = targetUrlFromLocation(options.pathname, current, route.targetLang, route.targetPath);
    var search = options.search || '';
    if (search) {
      href += search.charAt(0) === '?' ? search : '?' + search;
    }
    return {
      href: href,
      targetPath: route.targetPath,
      resolution: route.resolution,
      currentLang: current.lang,
      targetLang: route.targetLang
    };
  }

  return {
    LANGUAGES: LANGUAGES,
    findLanguage: findLanguage,
    detectLanguage: detectLanguage,
    getRelativePath: getRelativePath,
    extractLanguageFromHref: extractLanguageFromHref,
    isNeutralRootHref: isNeutralRootHref,
    shouldKeepTocEntry: shouldKeepTocEntry,
    buildRouteIndex: buildRouteIndex,
    normalizePage: normalizePage,
    resolveLanguageRoute: resolveLanguageRoute,
    buildTargetUrl: buildTargetUrl,
    resolveLanguageSwitch: resolveLanguageSwitch
  };
});
