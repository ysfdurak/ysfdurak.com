// node --test araclar/i18n/i18n.test.mjs — ortak anahtar tabanlı çevirinin kuralları
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const kod = readFileSync(new URL('./i18n.js', import.meta.url), 'utf8');
function yukle(katalog, dil = 'en') {
  const store = {};
  const g = {
    I18N_EN: katalog, URLSearchParams, URL, Intl, Set,
    localStorage: { setItem(k, v) { store[k] = v; }, getItem(k) { return store[k] ?? null; } },
    location: { search: '?lang=' + dil, href: 'http://x/?lang=' + dil },
    document: { documentElement: {}, readyState: 'loading', title: '', addEventListener() {}, querySelectorAll() { return []; } },
  };
  g.window = g;
  new Function('globalThis', 'window', kod.replace(/typeof globalThis !== 'undefined' \? globalThis : this/, 'globalThis'))(g, g);
  return g;
}

test('düz metin ve yer tutucu', () => {
  const g = yukle({ 'Kaydet': 'Save', '{0} ile {1} çakışıyor.': '{0} and {1} overlap.' });
  assert.equal(g.__('Kaydet'), 'Save');
  assert.equal(g.__('{0} ile {1} çakışıyor.', ['Raf', 'Koridor']), 'Raf and Koridor overlap.');
});

test('çoğul: 1 error / 2 errors; # sayı yerine geçer', () => {
  const g = yukle({ '{0} hata': '{0, plural, one {# error} other {# errors}}' });
  assert.equal(g.__('{0} hata', [1]), '1 error');
  assert.equal(g.__('{0} hata', [2]), '2 errors');
  assert.equal(g.__('{0} hata', ['0']), '0 errors');
});

test('Türkçe ondalık virgül İngilizcede noktaya, binlik dokunulmaz', () => {
  const g = yukle({ '{0} dk': '{0} min', '{0} m': '{0} m' });
  assert.equal(g.__('{0} dk', ['6,5']), '6.5 min');
  assert.equal(g.__('{0} m', ['106,909']), '106,909 m');
});

test('bağlam: aynı Türkçe metnin farklı çevirisi', () => {
  const g = yukle({ 'Kat': 'Floor', 'raf|Kat': 'Level' });
  assert.equal(g.__('Kat'), 'Floor');
  assert.equal(g.__c('raf', 'Kat'), 'Level');
});

test('katalogda olmayan metin Türkçe kalır ve eksik listesine düşer; Türkçe kipte katalog kullanılmaz', () => {
  const g = yukle({ 'Kaydet': 'Save' });
  assert.equal(g.__('Bilinmeyen metin'), 'Bilinmeyen metin');
  assert.deepEqual(g.i18nEksik(), ['Bilinmeyen metin']);
  const tr = yukle({ 'Kaydet': 'Save', '{0} adres': '{0} locations' }, 'tr');
  assert.equal(tr.__('Kaydet'), 'Kaydet');
  assert.equal(tr.__('{0} adres', ['6,5']), '6,5 adres');
});

test('nitelik için kaçış', () => {
  const g = yukle({ 'Ad': 'Name "x"' });
  assert.equal(g.__a('Ad'), 'Name &quot;x&quot;');
});

test('select', () => {
  const g = yukle({ 'Durum: {0}': 'Status: {0, select, approved {Approved} other {Draft}}' });
  assert.equal(g.__('Durum: {0}', ['approved']), 'Status: Approved');
  assert.equal(g.__('Durum: {0}', ['x']), 'Status: Draft');
});

test('çoğul # olmadan ve aynı sayı iki kez: "2 errors, 1 warning"', () => {
  const g = yukle({ '{0} hata, {1} uyarı': '{0} {0, plural, one {error} other {errors}}, {1} {1, plural, one {warning} other {warnings}}' });
  assert.equal(g.__('{0} hata, {1} uyarı', [2, 1]), '2 errors, 1 warning');
});

test('statik öğe: betik sayfa yüklenmeden __() ile yazdıysa ikinci kez çevrilmez', () => {
  const g = yukle({ 'Plan bekleniyor…': 'Waiting for the plan…', 'Hareketi durdur': 'Stop motion' });
  const oge = { textContent: g.__('Plan bekleniyor…'), nit: { 'aria-label': g.__('Hareketi durdur'), 'data-i18n-attr': 'aria-label' },
    hasAttribute(n) { return n === 'data-i18n' || n in this.nit; }, getAttribute(n) { return this.nit[n] ?? null; }, setAttribute(n, v) { this.nit[n] = v; } };
  g.document.querySelectorAll = () => [oge];
  g.i18nStatik(g.document);
  assert.equal(oge.textContent, 'Waiting for the plan…');
  assert.equal(oge.nit['aria-label'], 'Stop motion');
  assert.deepEqual(g.i18nEksik(), []);
});
