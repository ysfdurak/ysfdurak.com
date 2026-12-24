// Panelin bölümleri aynı kişiyi ve oturumu saymalı (24 Aralık 2026, Kesit Python).
// Kullanıcının ekranı: huni 1 kişi, ekranlar 2 kişi / 1 görüntülenme / ort. 1557 sn, cihaz 2 oturum, giriş 1 oturum.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur, projeOzeti, siteOzeti, dersAdlariniEkle } from '../src/depo.js';

const oku = (ad) => JSON.parse(readFileSync(new URL('../' + ad, import.meta.url), 'utf8'));
const projeler = dersAdlariniEkle(oku('projeler.json'), oku('ders-adlari.json'));
const P = 'kesit-python', AYAR = projeler[P];

test('açılış kaydı eksik oturum: huni, ekran, cihaz ve giriş aynı sayıyı verir', async () => {
  const db = new PGlite();
  await kur(db);
  const ekle = (z, ad, { ekran = null, sure = null, at = 'now()', kaynak = null } = {}) =>
    db.query(`INSERT INTO olay (proje, ziyaretci, oturum, ad, ekran, sure_ms, cihaz, kaynak, at) VALUES ($1,$2,$3,$4,$5,$6,'masaustu',$7,${at})`, [P, z, 'o-' + z, ad, ekran, sure, kaynak]);
  await ekle('a', 'oturum:basla', { kaynak: '' });
  await ekle('a', 'ekran', { ekran: 'ders:python-nedir' });
  await ekle('a', 'sure', { ekran: 'ders:python-nedir', sure: 1500000 });
  // b sayfayı dünden önce açmış, bugün okumayı sürdürüyor: açılışı "Bugün" döneminin dışında.
  await ekle('b', 'oturum:basla', { at: "now() - interval '2 days'" });
  await ekle('b', 'ekran', { ekran: 'ders:python-nedir', at: "now() - interval '2 days'" });
  await ekle('b', 'sure', { ekran: 'ders:python-nedir', sure: 57000 });

  const s = await projeOzeti(db, P, 1, AYAR);
  const site = await siteOzeti(db, P, 1, AYAR);
  const huni = Object.fromEntries(s.huni.map((h) => [h.adim, h.kisi]));
  assert.equal(huni['Uygulamayı ya da ders sayfasını açtı'], 2);
  assert.equal(huni['Uygulamada bir ders açtı'], 2);
  const [e] = s.ekranlar;
  assert.deepEqual([e.kisi, e.goruntulenme, e.toplamDk, e.ortSn], [2, 2, 26, 779]);
  assert.equal(e.ortSn, s.ortOturumSn, 'tek ekranlı oturumlarda ekran ve oturum ortalaması aynı');
  assert.equal(s.kanallar[0].oturum, 2);
  assert.equal(site.oturum, 2);
  assert.deepEqual(site.girisler[0].kaynaklar, [{ kaynak: 'bilinmiyor', oturum: 1 }, { kaynak: 'doğrudan', oturum: 1 }]);
  assert.equal(e.ad, 'Python nedir, nerede kullanılır?');
  assert.equal(e.tanimsiz, false);
  await db.close();
});

test('beş Kesit uygulamasının dersleri okunur adla kayıtlı; elle yazılan ad önceliklidir', () => {
  for (const p of ['kesit-sql', 'kesit-powerbi', 'kesit-python', 'kesit-istatistik', 'kesit-excel']) {
    assert.ok(Object.keys(projeler[p].ekranlar).filter((k) => k.startsWith('ders:')).length > 50, p);
  }
  const x = dersAdlariniEkle({ a: { ekranlar: { ana: 'Elle' } } }, { a: { ana: 'Üretilen', 'ders:x': 'X' }, yok: {} });
  assert.deepEqual(x.a.ekranlar, { ana: 'Elle', 'ders:x': 'X' });
  assert.match(readFileSync(new URL('../Dockerfile', import.meta.url), 'utf8'), /COPY .*ders-adlari\.json/, 'imajda dosya yoksa servis açılmaz');
});
