import { test } from 'node:test';
import assert from 'node:assert/strict';
import { donustur } from './uret.mjs';

const ORNEK = `<head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self' data:; base-uri 'none'; form-action 'none'"><script src="../../tasima.js"></script><title>x</title><footer class="st-f"><a href="/">Kesit ana sayfası</a></footer>`;

test('politika ölçüm adresine açılır, etiket tasima.js ardına girer', () => {
  const h = donustur(ORNEK, 'kesit-sql');
  assert.match(h, /script-src 'self' https:\/\/olcum\.ysfdurak\.com;/);
  assert.match(h, /font-src 'self' data:; connect-src https:\/\/olcum\.ysfdurak\.com; base-uri 'none'/);
  assert.match(h, /tasima\.js"><\/script><script src="\.\.\/\.\.\/olcum-ders\.js" data-proje="kesit-sql" defer><\/script>/);
});
test('alt bilgiye gizlilik bağlantısı girer', () => {
  assert.match(donustur(ORNEK, 'kesit-sql'), /Kesit ana sayfası<\/a> · <a href="https:\/\/ysfdurak\.com\/tr\/gizlilik\/">Anonim kullanım ölçümü<\/a><\/footer>/);
});
test('ikinci çalıştırma bir şey değiştirmez', () => {
  const h = donustur(ORNEK, 'kesit-sql');
  assert.equal(donustur(h, 'kesit-sql'), h);
});
test('dizin sayfasında yol derinliği korunur', () => {
  const h = donustur(ORNEK.replace('../../tasima', '../tasima'), 'kesit-python');
  assert.match(h, /src="\.\.\/olcum-ders\.js" data-proje="kesit-python"/);
});
test('beklenmeyen sayfada sessizce geçmez', () => {
  assert.throws(() => donustur('<head><title>x</title>', 'kesit-sql'));
});

import { readFileSync } from 'node:fs';
import vm from 'node:vm';
const KOD = readFileSync(new URL('./olcum-ders.js', import.meta.url), 'utf8');
function calistir({ host = 'kesit.ysfdurak.com', yol = '/sql/', hash = '', uygulama = false, proje = 'kesit-sql' }) {
  const eklenen = [], dinleyici = {};
  const w = {
    location: { hostname: host, pathname: yol, hash, origin: 'https://' + host },
    addEventListener: (t, f) => { dinleyici[t] = f; },
    document: {
      currentScript: { getAttribute: (a) => (a === 'data-proje' ? proje : null), hasAttribute: (a) => a === 'data-uygulama' && uygulama },
      createElement: () => ({ setAttribute(k, v) { this[k] = v; } }),
      head: { appendChild: (e) => eklenen.push(e) },
      addEventListener: (t, f) => { dinleyici['d' + t] = f; },
    },
    URL,
    setTimeout: (f) => f(),
    history: {
      pushState: (_d, _b, u) => { w.location.hash = u; },
      replaceState: (_d, _b, u) => { w.location.hash = u; },
    },
  };
  w.window = w;
  vm.runInNewContext(KOD, w);
  return { w, eklenen, dinleyici, ekranlar: () => JSON.parse(JSON.stringify((w.olcumKuyruk || []).filter((c) => c[0] === 'ekran').map((c) => c[1]))) };
}
test('başka adreste (kurum, yerel) hiçbir şey yüklenmez', () => {
  const r = calistir({ host: 'localhost', yol: '/sql/ders/join/' });
  assert.equal(r.eklenen.length, 0);
  assert.equal(r.w.olcumKuyruk, undefined);
});
test('ders okuma sayfası sayfa:<ders> adını alır', () => {
  const r = calistir({ yol: '/sql/ders/join/' });
  assert.equal(r.eklenen[0].src, 'https://olcum.ysfdurak.com/olcum.js');
  assert.equal(r.eklenen[0]['data-proje'], 'kesit-sql');
  assert.deepEqual(r.ekranlar(), ['sayfa:join']);
  assert.deepEqual(calistir({ yol: '/sql/ders/' }).ekranlar(), ['sayfa:dersler']);
});
test('uygulamada # kısmından ders ve ekran adı çıkar', () => {
  const ad = (hash) => calistir({ yol: '/python/', hash, uygulama: true, proje: 'kesit-python' }).ekranlar()[0];
  assert.equal(ad(''), 'ana');
  assert.equal(ad('#ders-join/1'), 'ders:join');
  assert.equal(ad('#/lesson/donguler/alistirma'), 'ders:donguler');
  assert.equal(ad('#lesson/s01'), 'ders:s01');
  assert.equal(ad('#info/s01'), 'ders:s01');
  assert.equal(ad('#library'), 'library');
  assert.equal(ad('#ders/m01-d1'), 'ders:m01-d1');
  assert.equal(ad('#ilerleme?1734'), 'ilerleme');
  assert.equal(ad('#Çok Garip!'), '-ok-garip-');
});
test('uygulamada ekran değişince yeni ad, aynı ekranda tekrar yok', () => {
  const r = calistir({ yol: '/powerbi/', hash: '#home', uygulama: true, proje: 'kesit-powerbi' });
  r.w.location.hash = '#ders-calculate'; r.dinleyici.hashchange();
  r.w.location.hash = '#ders-calculate'; r.dinleyici.hashchange();
  assert.deepEqual(r.ekranlar(), ['home', 'ders:calculate']);
});

test('ana sayfadan uygulamaya geçiş gecis:<uygulama> olayı, aynı uygulama içi bağlantı sayılmaz', () => {
  const r = calistir({ yol: '/', uygulama: true, proje: 'kesit' });
  const tikla = (href) => r.dinleyici.dclick({ target: { closest: () => ({ href }) } });
  tikla('https://kesit.ysfdurak.com/sql/');
  tikla('https://kesit.ysfdurak.com/#nasil');
  tikla('https://ysfdurak.com/');
  const olay = JSON.parse(JSON.stringify(r.w.olcumKuyruk.filter((c) => c[0] === 'olay').map((c) => c[1])));
  assert.deepEqual(olay, ['gecis:sql']);
});

// 24 Aralık 2026: Python ve Power BI pushState kullanıyor, hashchange gelmiyordu; bütün süre ilk derse yazıldı.
test('pushState ve replaceState ile değişen ders de sayılır', () => {
  const r = calistir({ yol: '/python/', hash: '#/lesson/python-nedir', uygulama: true, proje: 'kesit-python' });
  r.w.history.pushState(null, '', '#/lesson/ilk-program');
  r.w.history.pushState(null, '', '#/lesson/ilk-program/alistirma');
  r.w.history.replaceState(null, '', '#/lesson/listeler');
  assert.deepEqual(r.ekranlar(), ['ders:python-nedir', 'ders:ilk-program', 'ders:listeler']);
});
test('öğrenme yolundan açılan ders aynı ders sayılır (#ders-x@yol)', () => {
  assert.deepEqual(calistir({ yol: '/powerbi/', hash: '#ders-arayuz@veri-analisti/2', uygulama: true, proje: 'kesit-powerbi' }).ekranlar(), ['ders:arayuz']);
});

test('ilerleme: alıştırma ve ders bitişi sayılır, içerik geçmez (1 Ocak 2027)', () => {
  const r = calistir({ yol: '/python/', uygulama: true, proje: 'kesit-python' });
  const yay = (detail) => r.dinleyici['kesit-ilerleme']({ detail });
  yay({ tur: 'alistirma', ders: 'python-nedir', kod: 'print(1)' });
  yay({ tur: 'ders', ders: 'python-nedir' });
  yay({ tur: 'ders' }); yay(null); yay({ tur: 'baska' });
  const olaylar = JSON.parse(JSON.stringify(r.w.olcumKuyruk.filter((c) => c[0] === 'olay')));
  assert.deepEqual(olaylar, [['olay', 'alistirma-cozdu'], ['olay', 'ders-bitti:python-nedir']]);
});
