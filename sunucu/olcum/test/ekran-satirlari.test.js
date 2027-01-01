// Ekranlar tablosu ve huni (30 Aralık 2026, Kesit Python): iki "Ana sayfa" satırı, ders geçişi ölçülmeyen eski günlerin
// süresi ilk derse yazılı, uygulamayı doğrudan açan kişide huninin ortasında iki sıfır.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur, projeOzeti, siteOzeti, dersAdlariniEkle, ekranEsleri, ESKI_DERS } from '../src/depo.js';
import { projeSayfasi } from '../src/yonetim.js';

const oku = (ad) => JSON.parse(readFileSync(new URL('../' + ad, import.meta.url), 'utf8'));
const projeler = dersAdlariniEkle(oku('projeler.json'), oku('ders-adlari.json'));

test('ana + home tek satır, eski ders süresi ayrı satır, toplam süre korunur', async () => {
  const db = new PGlite();
  await kur(db);
  const P = 'kesit-python', ayar = { ...projeler[P], dersAyrimi: new Date(Date.now() - 3600e3).toISOString() };
  const ekle = (z, ad, ekran = null, sure = null, dk = 0) => db.query(
    `INSERT INTO olay (proje, ziyaretci, oturum, ad, ekran, sure_ms, cihaz, at) VALUES ($1,$2,$3,$4,$5,$6,'masaustu', now() - ($7 || ' minutes')::interval)`,
    [P, z, 'o-' + z, ad, ekran, sure, String(dk)]);
  await ekle('eski', 'ekran', 'ders:python-nedir', null, 120);
  await ekle('eski', 'sure', 'ders:python-nedir', 1500000, 119);
  await ekle('a', 'oturum:basla');
  await ekle('a', 'ekran', 'ana');
  await ekle('a', 'sure', 'ana', 8000);
  await ekle('a', 'ekran', 'home');
  await ekle('a', 'sure', 'home', 31000);
  await ekle('a', 'ekran', 'ders:python-nedir');
  await ekle('a', 'sure', 'ders:python-nedir', 60000);
  const s = await projeOzeti(db, P, 7, ayar);
  const ana = s.ekranlar.filter((e) => e.ad === 'Ana sayfa');
  assert.equal(ana.length, 1);
  assert.deepEqual([ana[0].kisi, ana[0].goruntulenme, ana[0].ortSn], [1, 2, 20]);
  const bul = (e) => s.ekranlar.find((x) => x.ekran === e);
  assert.equal(bul('ders:python-nedir').ortSn, 60, 'eski süre bu derse karışmaz');
  assert.equal(bul(ESKI_DERS).ortSn, 1500);
  assert.equal(bul(ESKI_DERS).tanimsiz, false);
  assert.equal(s.ekranlar.reduce((t, e) => t + e.toplamDk, 0).toFixed(1), '26.7');
  const site = await siteOzeti(db, P, 7, ayar);
  assert.deepEqual(site.gecisler.map((g) => [g.neredenAd, g.nereyeAd]), [['Ana sayfa', 'Python nedir, nerede kullanılır?']], 'Ana sayfa → Ana sayfa geçişi yazılmaz');

  // Huni: doğrudan gelen kişide sıfırlar huninin ortasında değil, ayrı yolda.
  assert.deepEqual(s.huni.filter((h) => !h.yan).map((h) => h.kisi), [2, 2, 0, 0]);
  assert.deepEqual(s.huni.filter((h) => h.yan).map((h) => h.kisi), [0, 0]);
  const html = projeSayfasi('Kesit Python', s);
  assert.ok(html.indexOf('Uygulamada bir ders açtı') < html.indexOf('Ayrı giriş yolu'));
  assert.ok(html.indexOf('Ayrı giriş yolu') < html.indexOf('Ders okuma sayfasına geldi'));
  assert.match(html, />25 dk</);
  await db.close();
});

test('hiçbir projede aynı adlı iki menü satırı çıkmaz; dersler birleştirilmez', () => {
  for (const [p, v] of Object.entries(projeler)) {
    if (!v || typeof v !== 'object') continue;
    const es = ekranEsleri(v.ekranlar);
    const adlar = Object.entries(v.ekranlar ?? {}).filter(([e]) => !/^(ders|sayfa):|\*$/.test(e) && !es[e]).map(([, ad]) => ad);
    assert.equal(new Set(adlar).size, adlar.length, p);
  }
  assert.deepEqual(ekranEsleri({ 'ders:a': 'X', 'ders:b': 'X', ana: 'Ana', home: 'Ana' }), { home: 'ana' });
});
