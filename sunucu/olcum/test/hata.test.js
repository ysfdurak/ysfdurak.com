// Tarayıcı hatası yakalama (Aralık 2026, "canlıda sessiz hata"): ileti temizlenir, kişiye bağlanmaz, yeni hata bir kez haber verir.
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur, temizle, hataMetni, hataYeri } from '../src/depo.js';
import { uygulamaOlustur } from '../src/uygulama.js';

const projeler = JSON.parse(readFileSync(new URL('../projeler.json', import.meta.url), 'utf8'));
const KOKEN = 'https://ivme.ysfdurak.com';
const SIFRE = 'test-sifresi-uzun-12';
const haberler = [];
let db, sunucu, adres;

before(async () => {
  db = new PGlite();
  const tuz = await kur(db);
  const isle = uygulamaOlustur({
    db, tuz, projeler, kokenler: ['https://*.ysfdurak.com'], yonetim: { kullanici: 'yusuf', sifre: SIFRE }, dakikaSiniri: 1000,
    haberVer: async (m) => { haberler.push(m); },
  });
  sunucu = createServer(isle);
  await new Promise((r) => sunucu.listen(0, r));
  adres = `http://127.0.0.1:${sunucu.address().port}`;
});
after(async () => { sunucu.close(); await db.close(); });

const gonder = (e, z = 'ziyaretci-hata-0001', c = 'mobil') =>
  fetch(adres + '/v1/olay', { method: 'POST', headers: { 'Content-Type': 'text/plain', Origin: KOKEN }, body: JSON.stringify({ p: 'ivme', z, o: 'oturum-hata-0001', d: 'tr', c, e }) });
const yonetim = (yol) => fetch(adres + yol, { headers: { Authorization: 'Basic ' + Buffer.from('yusuf:' + SIFRE).toString('base64') } });

test('hata iletisi: kod adı kalır, kullanıcı verisi gider', () => {
  assert.equal(hataMetni("Uncaught TypeError: Cannot read properties of undefined (reading 'kayitlar')"),
    "Uncaught TypeError: Cannot read properties of undefined (reading 'kayitlar')");
  // JSON.parse hatası girilen metnin başını gösterir: ad, telefon tırnak içinde → silinir
  assert.equal(hataMetni('SyntaxError: Unexpected token \'A\', "Ahmet Yılmaz 0532 111 22 33" is not valid JSON'),
    'SyntaxError: Unexpected token \'A\', "…" is not valid JSON');
  assert.equal(hataMetni('Error: ahmet@ornek.com için kayıt yok'), 'Error: <e-posta> için kayıt yok');
  assert.equal(hataMetni('Error: https://ivme.ysfdurak.com/api/oneri/12345?t=gizli yüklenemedi'), 'Error: <adres> yüklenemedi');
  assert.equal(hataMetni('RangeError: dizi 123456 öğe'), 'RangeError: dizi # öğe');
  assert.equal(hataMetni('   '), null);
  assert.ok(hataMetni('x'.repeat(1000)).length <= 160);
  assert.equal(hataYeri('https://ivme.ysfdurak.com/assets/app-3f2a.js?v=2:120:5'), 'app-3f2a.js:120:5');
  assert.equal(hataYeri(''), '');
  for (const [g, b] of [['app.js:10:2', 'app.js:10:2'], ['app.js', 'app.js'], ['app.js:7 ', 'app.js:7'], ['https://a.b/x/y.js#k?z', 'y.js'], ['https://a.b/?q=ad', 'ad'], ['x::5', '5'], ['a.js:12345678', '12345678'], [null, ''], ['???', '']]) assert.equal(hataYeri(g), b, g);
});

test('hatanın yeri: uzun metin beklemez, sorgunun içi ad diye saklanmaz', () => {
  const t = performance.now();
  const harf = [...'a1:?#. /!'], ikili = harf.flatMap((x) => harf.map((y) => x + y));   // alfabenin her ikilisi yinelenir
  for (const x of ikili) for (const n of [1000, 8000]) for (const son of ['', ...harf]) hataYeri(x.repeat(n) + son);
  assert.ok(performance.now() - t < 2000, `${performance.now() - t} ms`);
  assert.equal(hataYeri('https://a.b/app.js?' + 'gizli'.repeat(500) + ':1:2'), '');
});

test('hata yazılır: ayrı tabloda kimliksiz, olay olarak kişi sayılır, işlemlere karışmaz', async () => {
  const r = await gonder([{ a: 'ekran', s: 'yeni' }, { a: 'hata', s: 'yeni', m: "TypeError: x is not a function (reading 'kaydet')", f: 'app.js:10:2' }]);
  assert.equal(r.status, 200);
  const satir = (await db.query('SELECT * FROM hata')).rows;
  assert.equal(satir.length, 1);
  assert.deepEqual(Object.keys(satir[0]).sort(), ['at', 'cihaz', 'ekran', 'id', 'imza', 'mesaj', 'proje', 'yer']);
  assert.equal(satir[0].yer, 'app.js:10:2');
  const s = await (await yonetim('/yonetim/p/ivme.json?gun=7')).json();
  assert.equal(s.hatalar.kisi, 1);
  assert.equal(s.hatalar.liste[0].adet, 1);
  assert.equal(s.hatalar.liste[0].mobil, 1);
  assert.ok(!s.olaylar.some((o) => o.olay === 'hata'), 'hata işlem listesinde görünmez');
});

test('yeni hata bir kez haber verir; aynı ileti ve satır (sütun farklı olsa da) tekrar haber vermez', async () => {
  haberler.length = 0;
  await gonder([{ a: 'hata', s: 'rapor', m: 'ReferenceError: grafik is not defined', f: 'rapor.js:40:1' }]);
  await gonder([{ a: 'hata', s: 'rapor', m: 'ReferenceError: grafik is not defined', f: 'rapor.js:40:9' }], 'ziyaretci-hata-0002');
  assert.equal(haberler.length, 1);
  assert.match(haberler[0], /Yeni tarayıcı hatası · İvme.*grafik is not defined \(rapor\.js:40:1\)/);
  const s = await (await yonetim('/yonetim/p/ivme.json?gun=7')).json();
  assert.equal(s.hatalar.liste.find((h) => /grafik/.test(h.mesaj)).adet, 2);
});

test('iletisi boş hata yazılmaz; yönetim sayfalarında görünür; süre dolunca silinir', async () => {
  await gonder([{ a: 'hata', m: '' }]);
  assert.equal((await db.query("SELECT count(*)::int AS n FROM hata WHERE mesaj = ''")).rows[0].n, 0);
  const ana = await (await yonetim('/yonetim?gun=7')).text();
  assert.match(ana, /<th class="sag"[^>]*>Hata<\/th>/);
  assert.match(ana, /2 tür/);
  const proje = await (await yonetim('/yonetim/p/ivme?gun=7')).text();
  assert.match(proje, /Tarayıcı hataları/);
  assert.match(proje, /grafik is not defined/);
  await db.query("UPDATE hata SET at = now() - interval '200 days'");
  await temizle(db, 180);
  assert.equal((await db.query('SELECT count(*)::int AS n FROM hata')).rows[0].n, 0);
});
