import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const core = require('../assets/js/language-nav-core.js');

test('language registry exposes zh and en metadata', () => {
  const zh = core.findLanguage('zh');
  const en = core.findLanguage('en');
  assert.equal(zh.label, '简体中文');
  assert.equal(zh.homePath, 'zh/introduction.html');
  assert.equal(zh.tocPrefix, 'zh/');
  assert.equal(en.label, 'English');
  assert.equal(en.homePath, 'en/introduction.html');
  assert.equal(en.tocPrefix, 'en/');
});

test('detectLanguage handles language prefixes and root paths', () => {
  assert.equal(core.detectLanguage('/hello-world/zh/life/04-after-action-review.html'), 'zh');
  assert.equal(core.detectLanguage('/hello-world/en/math/01-probability-intuition.html'), 'en');
  assert.equal(core.detectLanguage('/zh/introduction.html'), 'zh');
  assert.equal(core.detectLanguage('/en/introduction.html'), 'en');
  assert.equal(core.detectLanguage('/hello-world/'), null);
  assert.equal(core.detectLanguage('/hello-world/index.html'), null);
});

test('getRelativePath strips the language prefix', () => {
  assert.equal(
    core.getRelativePath('/hello-world/zh/life/04-after-action-review.html', 'zh'),
    'life/04-after-action-review.html'
  );
  assert.equal(
    core.getRelativePath('/hello-world/en/math/01-probability-intuition.html', 'en'),
    'math/01-probability-intuition.html'
  );
  assert.equal(core.getRelativePath('/hello-world/', null), '');
});

test('buildRouteIndex captures routes for all languages from TOC hrefs', () => {
  const index = core.buildRouteIndex([
    '../index.html',
    '../zh/introduction.html',
    '../zh/life/01-abz-planning.html',
    '../zh/life/04-after-action-review.html',
    '../en/introduction.html',
    '../en/life/01-abz-planning.html',
    '../en/life/06-knowledge-types-and-gaps.html',
    'en/faq.html'
  ]);
  assert.deepEqual(index.zh, [
    'introduction.html',
    'life/01-abz-planning.html',
    'life/04-after-action-review.html'
  ]);
  assert.deepEqual(index.en, [
    'introduction.html',
    'life/01-abz-planning.html',
    'life/06-knowledge-types-and-gaps.html',
    'faq.html'
  ]);
});

test('TOC entry selection keeps neutral root and active language only', () => {
  assert.equal(core.shouldKeepTocEntry('../index.html', 'zh'), true);
  assert.equal(core.shouldKeepTocEntry('../zh/introduction.html', 'zh'), true);
  assert.equal(core.shouldKeepTocEntry('../en/introduction.html', 'zh'), false);
  assert.equal(core.shouldKeepTocEntry('../en/introduction.html', 'en'), true);
  assert.equal(core.shouldKeepTocEntry('../zh/introduction.html', 'en'), false);
  assert.equal(core.shouldKeepTocEntry('../en/introduction.html', null), true);
  assert.equal(core.isNeutralRootHref('../index.html'), true);
  assert.equal(core.isNeutralRootHref('../en/index.html'), false);
});

test('exact language switch keeps the same relative page', () => {
  const routeIndex = core.buildRouteIndex([
    '../zh/introduction.html',
    '../zh/life/04-after-action-review.html',
    '../en/introduction.html',
    '../en/life/04-after-action-review.html'
  ]);
  const result = core.resolveLanguageSwitch({
    pathname: '/hello-world/zh/life/04-after-action-review.html',
    search: '?from=share',
    targetLang: 'en',
    routeIndex
  });
  assert.equal(result.resolution, 'exact');
  assert.equal(result.targetPath, 'life/04-after-action-review.html');
  assert.equal(result.href, '/hello-world/en/life/04-after-action-review.html?from=share');
});

test('nearest-in-path fallback chooses closest chapter order and lower tie', () => {
  const routeIndex = core.buildRouteIndex([
    '../zh/life/04-after-action-review.html',
    '../en/life/02-iceberg-model.html',
    '../en/life/06-knowledge-types-and-gaps.html',
    '../en/introduction.html'
  ]);
  const result = core.resolveLanguageSwitch({
    pathname: '/hello-world/zh/life/04-after-action-review.html',
    targetLang: 'en',
    routeIndex
  });
  assert.equal(result.resolution, 'nearest-in-path');
  assert.equal(result.targetPath, 'life/02-iceberg-model.html');
});

test('nearest-in-path fallback handles non-numbered path pages', () => {
  const routeIndex = core.buildRouteIndex([
    '../zh/nature/frontier.html',
    '../en/nature/02-complexity.html',
    '../en/nature/01-systems-beauty.html'
  ]);
  const result = core.resolveLanguageSwitch({
    pathname: '/hello-world/zh/nature/frontier.html',
    targetLang: 'en',
    routeIndex
  });
  assert.equal(result.resolution, 'nearest-in-path');
  assert.equal(result.targetPath, 'nature/02-complexity.html');
});

test('fallback to home when target path has no pages', () => {
  const routeIndex = core.buildRouteIndex([
    '../zh/society/01-money-from-where.html',
    '../en/introduction.html'
  ]);
  const result = core.resolveLanguageSwitch({
    pathname: '/hello-world/zh/society/01-money-from-where.html',
    targetLang: 'en',
    routeIndex
  });
  assert.equal(result.resolution, 'home');
  assert.equal(result.targetPath, 'introduction.html');
  assert.equal(result.href, '/hello-world/en/introduction.html');
});

test('root page selection opens target language home', () => {
  const routeIndex = core.buildRouteIndex([
    '../zh/introduction.html',
    '../en/introduction.html'
  ]);
  const zh = core.resolveLanguageSwitch({
    pathname: '/hello-world/',
    targetLang: 'zh',
    routeIndex
  });
  const en = core.resolveLanguageSwitch({
    pathname: '/hello-world/',
    targetLang: 'en',
    routeIndex
  });
  assert.equal(zh.href, '/hello-world/zh/introduction.html');
  assert.equal(en.href, '/hello-world/en/introduction.html');
  assert.equal(zh.resolution, 'home');
  assert.equal(en.resolution, 'home');
});

test('hash is dropped while query is preserved', () => {
  const routeIndex = core.buildRouteIndex([
    '../zh/introduction.html',
    '../en/introduction.html'
  ]);
  const result = core.resolveLanguageSwitch({
    pathname: '/hello-world/zh/introduction.html',
    search: '?x=1',
    hash: '#section',
    targetLang: 'en',
    routeIndex
  });
  assert.equal(result.href, '/hello-world/en/introduction.html?x=1');
});

test('buildTargetUrl works for root and file-style paths', () => {
  assert.equal(
    core.buildTargetUrl('/hello-world/', 'en', 'introduction.html'),
    '/hello-world/en/introduction.html'
  );
  assert.equal(
    core.buildTargetUrl('/hello-world/index.html', 'zh', 'introduction.html'),
    '/hello-world/zh/introduction.html'
  );
  assert.equal(
    core.buildTargetUrl('/Users/example/book/zh/life/01-abz-planning.html', 'en', 'life/02-iceberg-model.html'),
    '/Users/example/book/en/life/02-iceberg-model.html'
  );
});
