// "Ziyaretler" bölümü ve ekran adları (31 Aralık 2026): Ekranlar tablosu iki kişinin toplamıydı, tek kişinin yolu gibi okundu.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur, projeOzeti, siteOzeti, dersAdlariniEkle, ekranAdiBul, ZIYARET_SAYISI } from '../src/depo.js';
import { projeSayfasi, ziyaretBolumu, kaynakCihazBolumu } from '../src/yonetim.js';

const oku = (ad) => JSON.parse(readFileSync(new URL('../' + ad, import.meta.url), 'utf8'));
const projeler = dersAdlariniEkle(oku('projeler.json'), oku('ders-adlari.json'));
const P = 'kesit-python', AYAR = projeler[P];
const ekle = (db, z, o, dk, ad, { ekran = null, sn = null, kaynak = null, cihaz = 'masaustu' } = {}) => db.query(
  `INSERT INTO olay (proje, ziyaretci, oturum, ad, ekran, sure_ms, kaynak, cihaz, at) VALUES ($1,$2,$3,$4,$5,$6,$7,$8, now() - ($9 || ' minutes')::interval)`,
  [P, z, o, ad, ekran, sn && sn * 1000, kaynak, cihaz, String(dk)]);

test('iki kişinin gezdiği yerler karışmaz, sıra ve süre korunur', async () => {
  const db = new PGlite();
  await kur(db);
  // İç içe geçen iki ziyaret: gizli-a masaüstünde, gizli-b telefondaki kurulu uygulamada.
  await ekle(db, 'gizli-a', 'o-a', 9, 'oturum:basla');
  await ekle(db, 'gizli-a', 'o-a', 9, 'ekran', { ekran: 'ana' });
  await ekle(db, 'gizli-b', 'o-b', 8, 'oturum:basla', { kaynak: 'pwa', cihaz: 'mobil' });
  await ekle(db, 'gizli-b', 'o-b', 8, 'ekran', { ekran: 'ders:ilk-program', cihaz: 'mobil' });
  await ekle(db, 'gizli-a', 'o-a', 7, 'sure', { ekran: 'ana', sn: 8 });
  await ekle(db, 'gizli-a', 'o-a', 7, 'ekran', { ekran: 'ders:python-nedir' });
  await ekle(db, 'gizli-b', 'o-b', 6, 'sure', { ekran: 'ders:ilk-program', sn: 20, cihaz: 'mobil' });
  await ekle(db, 'gizli-b', 'o-b', 6, 'sure', { ekran: 'ders:ilk-program', sn: 15, cihaz: 'mobil' });
  await ekle(db, 'gizli-a', 'o-a', 5, 'sure', { ekran: 'ders:python-nedir', sn: 60 });
  await ekle(db, 'gizli-a', 'o-a', 5, 'ekran', { ekran: 'home' });
  await ekle(db, 'gizli-a', 'o-a', 4, 'ekran', { ekran: 'ders:python-nedir' });
  await ekle(db, 'gizli-a', 'o-a', 3, 'sure', { ekran: 'ders:python-nedir', sn: 5 });
  const s = await projeOzeti(db, P, 7, AYAR);
  const kisa = (z) => [z.kisi, z.cihaz, z.kurulu, z.sn, z.adimlar.map((a) => [a.ad, a.sn])];
  const NEDIR = 'Python nedir, nerede kullanılır?';
  assert.deepEqual(s.ziyaretler.map(kisa), [
    [1, 'masaustu', false, 73, [['Ana sayfa', 8], [NEDIR, 60], ['Ana sayfa', 0], [NEDIR, 5]]],
    [2, 'mobil', true, 35, [['İlk program: print, yorum, input', 35]]],
  ]);
  const toplam = (l, f) => l.reduce((t, x) => t + f(x), 0);
  // Ortalama yuvarlandığı için ekran başına en çok 1 saniye fark olur.
  assert.ok(Math.abs(toplam(s.ziyaretler, (z) => z.sn) - toplam(s.ekranlar, (e) => e.ortSn * e.goruntulenme)) <= s.ekranlar.length, 'ziyaretlerin toplamı Ekranlar toplamıyla aynı');
  assert.doesNotMatch(JSON.stringify(s), /gizli-|"o-a"/, 'kimlik ve oturum dışarı verilmez');
  const html = projeSayfasi('Kesit Python', s);
  assert.match(html, /Ziyaretler: kim nereyi gezdi/);
  assert.match(html, /kurulu uygulama/);
  assert.doesNotMatch(html, /gizli-/);
  await db.close();
});

test('her ziyaretin kaynağı kendi satırında, toplamı Kaynak tablosuyla aynı', async () => {
  const db = new PGlite();
  await kur(db);
  const KAYNAK = { a: 'chatgpt_com', b: 'pwa', c: null, d: '', e: '<b>x</b>' };
  let dk = 50;
  for (const [z, kaynak] of Object.entries(KAYNAK)) {
    await ekle(db, z, 'o-' + z, dk, 'oturum:basla', { kaynak });
    await ekle(db, z, 'o-' + z, (dk -= 5), 'ekran', { ekran: 'ana' });
  }
  const s = await projeOzeti(db, P, 7, AYAR);
  assert.deepEqual(s.ziyaretler.map((z) => z.kaynak).reverse(), ['chatgpt_com', 'pwa', 'doğrudan', 'doğrudan', '<b>x</b>']);
  const say = {};
  for (const z of s.ziyaretler) say[z.kaynak] = (say[z.kaynak] ?? 0) + 1;
  assert.deepEqual(say, Object.fromEntries(s.kaynaklar.map((k) => [k.kaynak, k.oturum])));
  // Başlangıcı dönemden önce kalan ziyaret "doğrudan" sayılmaz.
  await ekle(db, 'f', 'o-f', 1, 'ekran', { ekran: 'ana' });
  const s2 = await projeOzeti(db, P, 7, AYAR);
  assert.equal(s2.ziyaretler[0].kaynak, null);
  const html = ziyaretBolumu(s2.ziyaretler);
  assert.match(html, /<th>Cihaz<\/th><th>Kaynak<\/th>/);
  assert.match(html, /<td>chatgpt_com<\/td>/);
  assert.match(html, /<td>bilinmiyor<\/td>/);
  assert.match(html, /&lt;b&gt;x/);
  const sutun = (html.match(/<th[ >]/g) || []).length;
  for (const tr of html.split('<tr>').slice(2)) assert.equal((tr.match(/<td[ >]/g) || []).length, sutun);
  await db.close();
});

test('özet: kişi ilk kaynağına yazılır, kişi ve ziyaret ayrı sayılır, toplam oturum sayısıyla aynı', async () => {
  const db = new PGlite();
  await kur(db);
  const gez = async (z, o, dk, kaynak, cihaz, ekranlar, sn = 1) => {
    await ekle(db, z, o, dk, 'oturum:basla', { kaynak, cihaz });
    for (const e of ekranlar) await ekle(db, z, o, dk, 'ekran', { ekran: e, cihaz });
    await ekle(db, z, o, dk, 'sure', { ekran: ekranlar.at(-1), sn, cihaz });
  };
  await gez('kuran', 'k0', 60 * 24 * 20, 'chatgpt_com', 'masaustu', ['ana']);   // dönemden önce: ilk kaynak buradan okunur
  await gez('kuran', 'k1', 90, 'pwa', 'masaustu', ['ana', 'lessons', 'ana', 'lessons'], 200);
  await gez('kuran', 'k2', 80, 'pwa', 'masaustu', ['ana', 'lessons'], 179);
  await gez('tel', 't1', 70, 'chatgpt_com', 'mobil', ['ana', 'home']);           // ana = home: ikinci ekran değil
  await gez('tel', 't2', 60, 'chatgpt_com', 'mobil', ['ana']);
  await gez('iphone', 'i1', 50, 'pwa', 'mobil', ['lessons']);
  await gez('duz', 'd1', 40, '', 'masaustu', ['ana', 'lessons']);
  await ekle(db, 'kayip', 'x1', 30, 'ekran', { ekran: 'ana' });                  // açılış kaydı yok
  const [s, y] = [await projeOzeti(db, P, 7, AYAR), await siteOzeti(db, P, 7, AYAR)];
  const satir = (k) => [k.kaynak, k.cihaz, k.kisi, k.oturum, k.ikinciEkran, k.uzun];
  assert.deepEqual(y.kaynakCihaz.map(satir), [
    ['chatgpt_com', 'masaustu', 1, 2, 2, 1],
    ['chatgpt_com', 'mobil', 1, 2, 0, 0],
    ['bilinmiyor', 'masaustu', 1, 1, 0, 0],
    ['doğrudan', 'masaustu', 1, 1, 1, 0],
    ['pwa', 'mobil', 1, 1, 0, 0],
  ]);
  assert.equal(y.kaynakCihaz.reduce((t, k) => t + k.oturum, 0), s.oturum);
  const g = y.gecisler.find((x) => x.neredenAd === 'Ana sayfa' && x.nereye === 'lessons');
  assert.deepEqual([g.adet, g.kisi], [4, 2], 'aynı kişinin geçişleri tek kişi sayılır');
  assert.doesNotMatch(JSON.stringify(y), /kuran|kayip/, 'kimlik dışarı verilmez');
  const html = kaynakCihazBolumu([{ kaynak: '<b>', cihaz: 'mobil', kisi: 1, oturum: 1, ikinciEkran: 0, uzun: 0 }]);
  assert.match(html, /&lt;b&gt;/);
  assert.equal(kaynakCihazBolumu([]), '');
  await db.close();
});

test('uzun yol katlanır, ziyaret sayısı sınırlıdır, dönemden önce açılan ekranın süresi kaybolmaz', async () => {
  const db = new PGlite();
  await kur(db);
  for (let i = 0; i < ZIYARET_SAYISI + 15; i++) await ekle(db, 'z' + i, 'o' + i, 100 + i, 'ekran', { ekran: 'lessons' });
  for (let i = 0; i < 30; i++) await ekle(db, 'uzun', 'uzun-1', 60 - i, 'ekran', { ekran: i % 2 ? 'lessons' : 'ders:python-nedir' });
  await ekle(db, 'yarim', 'yarim-1', 1, 'sure', { ekran: 'ders:ilk-program', sn: 12 });
  const s = await projeOzeti(db, P, 7, AYAR);
  assert.equal(s.ziyaretler.length, ZIYARET_SAYISI);
  assert.deepEqual(s.ziyaretler[0].adimlar.map((a) => a.sn), [12]);
  assert.equal(s.ziyaretler[1].adimlar.length, 30);
  assert.match(projeSayfasi('x', s), /20 ekran daha/);
  await db.close();
});

test('öğrenme sonucu: alıştırma ve ders bitişi huniye girer, ders adıyla görünür', async () => {
  const db = new PGlite();
  await kur(db);
  await ekle(db, 'z', 'o', 5, 'oturum:basla');
  await ekle(db, 'z', 'o', 5, 'ekran', { ekran: 'ders:python-nedir' });
  await ekle(db, 'z', 'o', 4, 'alistirma-cozdu');
  await ekle(db, 'z', 'o', 4, 'alistirma-cozdu');
  await ekle(db, 'z', 'o', 3, 'ders-bitti:python-nedir');
  const s = await projeOzeti(db, P, 7, AYAR);
  const huni = Object.fromEntries(s.huni.map((h) => [h.adim, h.kisi]));
  assert.deepEqual([huni['Bir alıştırma çözdü'], huni['Bir dersi bitirdi']], [1, 1]);
  assert.deepEqual(s.olaylar.map((o) => [o.ad, o.kisi, o.adet]), [['Alıştırma çözdü', 1, 2], ['Dersi bitirdi: Python nedir, nerede kullanılır?', 1, 1]]);
  await db.close();
});

test('kimliği adreste değişen ekran panelde tek satırdır', async () => {
  const db = new PGlite();
  await kur(db);
  const A = projeler['kesit-powerbi'];
  for (const e of ['lab', 'lab-toplam', 'lab-oran', 'patika-vaka', 'patika-satis']) {
    await db.query("INSERT INTO olay (proje, ziyaretci, oturum, ad, ekran) VALUES ('kesit-powerbi', 'z', 'o', 'ekran', $1)", [e]);
  }
  const s = await projeOzeti(db, 'kesit-powerbi', 7, A);
  assert.deepEqual(s.ekranlar.map((e) => [e.ad, e.kisi, e.goruntulenme, e.tanimsiz]).sort(), [['Measure Lab', 1, 3, false], ['Öğrenme yolu içi', 1, 2, false]]);
  assert.deepEqual(s.ziyaretler[0].adimlar.map((a) => a.ad), ['Measure Lab', 'Öğrenme yolu içi']);
  await db.close();
});

test('Kesit ekranlarının okunur adı var; önekli ad kimliği değişen ekranı karşılar', () => {
  // Uygulamalar gerçek tarayıcıda gezilince görülen adlar.
  const gorulen = {
    'kesit-python': ['path', 'arena-p', 'arena-c', 'task', 'dataset', 'interview-sim', 'menu', 'main'],
    'kesit-powerbi': ['menu', 'hedef', 'puf', 'karistirilanlar', 'final', 'gorev-12', 'patika-vaka', 'lab-arac-kutusu', 'main'],
    'kesit-istatistik': ['advanced', 'business', 'curriculum', 'glossary', 'method', 'review', 'sources'],
    'kesit-excel': ['hakkinda', 'main'],
  };
  for (const [p, l] of Object.entries(gorulen)) for (const e of l) assert.ok(ekranAdiBul(projeler[p].ekranlar, e), `${p}: ${e}`);
  assert.equal(ekranAdiBul({ 'lab-*': 'Lab', 'lab-x-*': 'X', lab: 'L' }, 'lab-x-1'), 'X');
  assert.equal(ekranAdiBul({ 'lab-*': 'Lab' }, 'yok'), null);
  assert.equal(ekranAdiBul({}, 'constructor'), null);
});
