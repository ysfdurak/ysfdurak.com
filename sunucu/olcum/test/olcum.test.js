// Servis testleri: gerçek Postgres yerine aynı SQL'i çalıştıran PGlite (tarayıcıda/Node'da çalışan Postgres).
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur, temizle } from '../src/depo.js';
import { uygulamaOlustur, kokenUyar } from '../src/uygulama.js';

const projeler = JSON.parse(readFileSync(new URL('../projeler.json', import.meta.url), 'utf8'));
const KOKEN = 'https://ivme.ysfdurak.com';
const SIFRE = 'test-sifresi-uzun-12';
let db, sunucu, adres;

before(async () => {
  db = new PGlite();
  const tuz = await kur(db);
  const isle = uygulamaOlustur({
    db, tuz, projeler, kokenler: ['https://ysfdurak.com', 'https://*.ysfdurak.com'],
    yonetim: { kullanici: 'yusuf', sifre: SIFRE }, dakikaSiniri: 1000,
    ekOku: async (ayar, gun) => (ayar.ek?.url?.includes('pusula') && EK_ACIK ? { ...PUSULA_OZET, donem: { gun } } : null),
  });
  sunucu = createServer(isle);
  await new Promise((r) => sunucu.listen(0, r));
  adres = `http://127.0.0.1:${sunucu.address().port}`;
});
after(async () => { sunucu.close(); await db.close(); });

const gonder = (yol, govde, koken = KOKEN) =>
  fetch(adres + yol, { method: 'POST', headers: { 'Content-Type': 'text/plain', ...(koken ? { Origin: koken } : {}) }, body: JSON.stringify(govde) });
const yonetim = (yol, ek = {}) =>
  fetch(adres + yol, { ...ek, headers: { Authorization: 'Basic ' + Buffer.from('yusuf:' + SIFRE).toString('base64'), ...(ek.headers || {}) } });
const Z1 = 'ziyaretci-bir-0001', Z2 = 'ziyaretci-iki-0002';
let EK_ACIK = true;
const PUSULA_OZET = {
  claudeKullanan: 1, claudeBaglayan: 1, gunluk: [{ gun: '2026-11-25', kisi: 1 }],
  ozellikler: [{ olay: 'claude:panom', ad: 'Claude: panom', kanal: 'claude', kullanim: 9, kisi: 1 }, { olay: 'is:created', ad: 'Eski web kaydı', kanal: 'web', kullanim: 4, kisi: 3 }],
  geriBildirim: { adet: 1, ortalamaPuan: 4, son: [{ tarih: '2026-11-25', puan: 4, metin: '<b>güzel</b>', ekran: 'tasks', kanal: 'web' }] },
};

test('köken kalıpları', () => {
  assert.ok(kokenUyar('https://ivme.ysfdurak.com', ['https://*.ysfdurak.com']));
  assert.ok(!kokenUyar('https://ivme.ysfdurak.com.kotu.com', ['https://*.ysfdurak.com']));
  assert.ok(!kokenUyar('https://kotuysfdurak.com', ['https://*.ysfdurak.com']));
  assert.ok(!kokenUyar(undefined, ['https://*.ysfdurak.com']));
});

test('olaylar yazılır; ham kimlik, IP ve içerik saklanmaz', async () => {
  const r = await gonder('/v1/olay', {
    p: 'ivme', z: Z1, o: 'oturum-bir-0001', d: 'tr', c: 'masaustu', k: 'linkedin.com',
    e: [
      { a: 'oturum:basla' }, { a: 'oturum:giris', s: 'giris' }, { a: 'ekran', s: 'overview' },
      { a: 'sure', s: 'overview', t: 45000 }, { a: 'ekran', s: 'new' }, { a: 'sure', s: 'new', t: 30000 },
      { a: 'islem:create', s: 'new' }, { a: 'Kötü Ad!<script>', s: 'new' },
    ],
  });
  assert.equal(r.status, 200);
  assert.equal(r.headers.get('access-control-allow-origin'), KOKEN);
  assert.equal((await r.json()).adet, 8);
  const { rows } = await db.query('SELECT * FROM olay');
  assert.ok(rows.every((x) => x.ziyaretci !== Z1 && x.ziyaretci.length === 22), 'ham kimlik yok');
  assert.ok(rows.some((x) => x.ad === 'k_t__ad__script_'), 'ad temizlenir');
  assert.equal(rows.filter((x) => x.kaynak).length, 1, 'kaynak yalnızca oturum başında');
  assert.ok(!JSON.stringify(rows).includes('127.0.0.1'));
});

// Adında "bot" geçmeyen otomatik araçlar (8 Aralık 2026: Search Console'un "dizine eklenmesini iste" denetimi
// 13 rehberi telefon + masaüstü açtı, 26 sahte ziyaret ve sıfır süre olarak sayıldı).
const ADI_BOT_OLMAYAN = [
  'Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.7390.122 Mobile Safari/537.36 (compatible; Google-InspectionTool/1.0;)',
  'Mozilla/5.0 (compatible; Google-InspectionTool/1.0;)',
  'Mozilla/5.0 (compatible; GoogleOther)',
  'Mozilla/5.0 (Linux; Android 7.0; SM-G930V Build/NRD90M) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/59.0.3071.125 Mobile Safari/537.36 (compatible; Google-Read-Aloud; +https://support.google.com/webmasters/answer/1061943)',
  'Mediapartners-Google',
  'FeedFetcher-Google; (+http://www.google.com/feedfetcher.html)',
  'APIs-Google (+https://developers.google.com/webmasters/APIs-Google.html)',
  'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) BingPreview/1.0b',
  'facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)',
  'meta-externalagent/1.1 (+https://developers.facebook.com/docs/sharing/webmasters/crawler)',
  'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; +https://openai.com/bot',
  'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user)',
  'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36 PTST/250101.000000',
  'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36 GTmetrix',
  'Pingdom.com_bot_version_1.4_(http://www.pingdom.com/)',
];

test('tarayıcıdaki ve sunucudaki otomatik ziyaret listeleri aynı kimlikleri yakalar', async () => {
  const { readFileSync } = await import('node:fs');
  const betik = readFileSync(new URL('../public/olcum.js', import.meta.url), 'utf8');
  const kalip = betik.match(/var OTOMASYON = (\/.*\/i);/);
  assert.ok(kalip, "olcum.js'te 'var OTOMASYON = /…/i;' satırı olmalı");
  const istemci = new Function('return ' + kalip[1])();
  const { OTOMASYON } = await import('../src/uygulama.js');
  assert.equal(istemci.source, OTOMASYON.source, 'iki liste birebir aynı olmalı');
  for (const ua of ADI_BOT_OLMAYAN) assert.ok(istemci.test(ua), ua);
  assert.ok(!istemci.test('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36'), 'gerçek Chrome');
  assert.ok(!istemci.test('Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1'), 'gerçek iPhone Safari');
  assert.ok(!istemci.test('Mozilla/5.0 (Linux; Android 14; SM-A546E) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36 [LinkedInApp]'), 'LinkedIn uygulama içi tarayıcı (gerçek kişi)');
});

test('otomatik ziyaret (Claude, başsız tarayıcı, bot) ölçüme yazılmaz', async () => {
  const once = (await db.query('SELECT count(*)::int AS n FROM olay')).rows[0].n;
  for (const ua of [
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/140.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Claude/1.4.0 Chrome/138.0.0.0 Electron/37.0.0 Safari/537.36',
    'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-User/1.0; +Claude-User@anthropic.com)',
    'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)',
    'python-requests/2.32.3',
    ...ADI_BOT_OLMAYAN,
  ]) {
    const r = await fetch(adres + '/v1/olay', { method: 'POST', headers: { 'Content-Type': 'text/plain', Origin: KOKEN, 'User-Agent': ua },
      body: JSON.stringify({ p: 'ivme', z: 'otomatik-ziyaretci-01', o: 'otomatik-oturum-001', e: [{ a: 'oturum:basla' }] }) });
    assert.equal(r.status, 200, ua);
    assert.equal((await r.json()).adet, 0, ua);
  }
  assert.equal((await db.query('SELECT count(*)::int AS n FROM olay')).rows[0].n, once);
  // Gerçek bir tarayıcı kimliği yazılır.
  const r = await fetch(adres + '/v1/olay', { method: 'POST', headers: { 'Content-Type': 'text/plain', Origin: KOKEN,
    'User-Agent': 'Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36' },
    body: JSON.stringify({ p: 'ivme', z: 'gercek-ziyaretci-01', o: 'gercek-oturum-0001', e: [{ a: 'oturum:basla' }] }) });
  assert.equal((await r.json()).adet, 1);
  await db.query('DELETE FROM olay WHERE id = (SELECT max(id) FROM olay)'); // sonraki özet testleri etkilenmesin
});

test('izinsiz köken, tanınmayan proje, başka projenin adresi ve bozuk istek reddedilir', async () => {
  assert.equal((await gonder('/v1/olay', { p: 'ivme', z: Z1, o: 'oturum-bir-0001', e: [] }, 'https://kotu.com')).status, 403);
  assert.equal((await gonder('/v1/olay', { p: 'ivme', z: Z1, o: 'oturum-bir-0001', e: [] }, null)).status, 403);
  assert.equal((await gonder('/v1/olay', { p: 'yok', z: Z1, o: 'oturum-bir-0001', e: [] })).status, 400);
  assert.equal((await gonder('/v1/olay', { p: 'ivme-en', z: Z1, o: 'oturum-bir-0001', e: [] })).status, 403, 'ivme-en yalnızca kendi adresinden');
  assert.equal((await gonder('/v1/olay', { p: 'ivme', z: 'kısa', o: 'oturum-bir-0001', e: [] })).status, 400);
  const buyuk = await fetch(adres + '/v1/olay', { method: 'POST', headers: { Origin: KOKEN }, body: 'x'.repeat(20000) });
  assert.equal(buyuk.status, 413);
  const on = await fetch(adres + '/v1/olay', { method: 'OPTIONS', headers: { Origin: KOKEN } });
  assert.equal(on.status, 204);
});

test('geri bildirim: doğrulama, e-posta yalnızca izinle', async () => {
  assert.equal((await gonder('/v1/geri-bildirim', { p: 'ivme', z: Z2, o: 'oturum-iki-0002' })).status, 400, 'boş');
  assert.equal((await gonder('/v1/geri-bildirim', { p: 'ivme', z: Z2, r: 7 })).status, 400, 'puan 1-5');
  assert.equal((await gonder('/v1/geri-bildirim', { p: 'ivme', z: Z2, r: 4, m: 'x', i: 'eposta-degil' })).status, 400);
  assert.equal((await gonder('/v1/geri-bildirim', { p: 'ivme', z: Z2, o: 'oturum-iki-0002', d: 'tr', s: 'list', r: 4, m: 'Filtreler güzel <b>ama</b>' })).status, 200);
  assert.equal((await gonder('/v1/geri-bildirim', { p: 'ivme', z: Z1, o: 'oturum-bir-0001', r: 5, m: '', i: 'a@b.co' })).status, 200);
  const { rows } = await db.query('SELECT * FROM geri_bildirim ORDER BY id');
  assert.equal(rows.length, 2);
  assert.equal(rows[0].iletisim, null);
  assert.equal(rows[1].iletisim, 'a@b.co');
});

test('denetim D09: ölçüm kapalı tarayıcının kimliksiz geri bildirimi kabul edilir, ziyarete bağlanmaz', async () => {
  const K = 'https://aday.ysfdurak.com';
  const once = (await db.query("SELECT count(*)::int AS n FROM olay WHERE proje = 'aday'")).rows[0].n;
  assert.equal((await gonder('/v1/geri-bildirim', { p: 'aday', z: '', o: '', r: 3, m: 'kimliksiz' }, K)).status, 200);
  assert.equal((await gonder('/v1/geri-bildirim', { p: 'aday', z: '', o: '', r: 4 }, K)).status, 200);
  const { rows } = await db.query("SELECT ziyaretci FROM geri_bildirim WHERE proje = 'aday' ORDER BY id");
  assert.equal(rows.length, 2);
  assert.notEqual(rows[0].ziyaretci, rows[1].ziyaretci, 'iki kimliksiz kayıt birbirine bağlanmaz');
  assert.equal((await db.query("SELECT count(*)::int AS n FROM olay WHERE proje = 'aday'")).rows[0].n, once, 'huniye olay yazılmaz');
  assert.equal((await gonder('/v1/olay', { p: 'aday', z: '', o: '', e: [{ a: 'ekran', s: 'x' }] }, K)).status, 400, 'olayda kimlik zorunlu');
});

test('yönetim şifresiz açılmaz', async () => {
  assert.equal((await fetch(adres + '/yonetim')).status, 401);
  const yanlis = await fetch(adres + '/yonetim', { headers: { Authorization: 'Basic ' + Buffer.from('yusuf:yanlis').toString('base64') } });
  assert.equal(yanlis.status, 401);
});

test('proje özeti: ekran süreleri, huni, kaynak, geri bildirim', async () => {
  await gonder('/v1/olay', { p: 'ivme', z: Z2, o: 'oturum-iki-0002', d: 'en', c: 'mobil', e: [{ a: 'oturum:basla' }, { a: 'ekran', s: 'overview' }, { a: 'sure', s: 'overview', t: 15000 }] });
  const s = await (await yonetim('/yonetim/p/ivme.json?gun=30')).json();
  assert.equal(s.ziyaretci, 2);
  assert.equal(s.oturum, 2);
  const ob = s.ekranlar.find((e) => e.ekran === 'overview');
  assert.equal(ob.ad, 'Genel bakış');
  assert.equal(ob.goruntulenme, 2);
  assert.equal(ob.kisi, 2);
  assert.equal(ob.ortSn, 30);
  assert.equal(s.ortOturumDk, Math.round((90000 / 2 / 60000) * 10) / 10);
  assert.equal(s.ortOturumSn, 45);
  assert.deepEqual(s.kurulu, { kisi: 0, oturum: 0, toplamDk: 0, ortOturumSn: 0 });
  assert.deepEqual(s.huni.map((h) => h.kisi), [1, 1, 1, 0, 0, 2]);
  assert.equal(s.olaylar.find((o) => o.olay === 'islem:create').ad, 'Öneri gönderdi');
  assert.ok(!s.olaylar.some((o) => ['ekran', 'sure', 'oturum:basla'].includes(o.olay)));
  assert.deepEqual(s.kaynaklar.map((k) => k.kaynak).sort(), ['doğrudan', 'linkedin.com']);
  assert.equal(s.geriBildirim.adet, 2);
  assert.equal(s.geriBildirim.ortPuan, 4.5);
  assert.equal(s.gunluk.length, 30);
  assert.equal(s.gunluk.at(-1).ziyaretci, 2);
});

test('yönetim sayfaları HTML üretir, içerik kaçışlıdır; geri bildirim durumu güncellenir', async () => {
  const ana = await yonetim('/yonetim?gun=7');
  assert.equal(ana.status, 200);
  // no-referrer olursa tarayıcı kendi formumuzda Origin: null gönderir ve kayıt CSRF denetimine takılır.
  assert.equal(ana.headers.get('referrer-policy'), 'same-origin');
  const h = await ana.text();
  assert.match(h, /İvme \(TR\)/);
  assert.match(h, /İvme \(EN\)/);
  const p = await (await yonetim('/yonetim/p/ivme')).text();
  assert.match(p, /&lt;b&gt;ama&lt;\/b&gt;/);
  assert.ok(!p.includes('<b>ama</b>'));
  const id = (await db.query("SELECT id FROM geri_bildirim WHERE metin LIKE 'Filtre%'")).rows[0].id;
  const kotu = await yonetim(`/yonetim/geri-bildirim/${id}`, { method: 'POST', redirect: 'manual', headers: { Origin: 'https://kotu.com', Host: '127.0.0.1', 'Content-Type': 'application/x-www-form-urlencoded' }, body: 'durum=uygulandi' });
  assert.equal(kotu.status, 403, 'başka siteden form reddedilir');
  const form = { 'Content-Type': 'application/x-www-form-urlencoded' };
  const originsiz = await yonetim(`/yonetim/geri-bildirim/${id}`, { method: 'POST', redirect: 'manual', headers: form, body: 'durum=uygulandi' });
  assert.equal(originsiz.status, 403, 'Origin göndermeyen form reddedilir (kaynağı kanıtlanamaz)');
  const capraz = await yonetim(`/yonetim/geri-bildirim/${id}`, { method: 'POST', redirect: 'manual', headers: { ...form, Origin: adres, 'Sec-Fetch-Site': 'cross-site' }, body: 'durum=uygulandi' });
  assert.equal(capraz.status, 403, 'tarayıcı başka siteden geldiğini söylüyorsa reddedilir');
  const bozuk = await yonetim(`/yonetim/geri-bildirim/${id}`, { method: 'POST', redirect: 'manual', headers: { ...form, Origin: 'null' }, body: 'durum=uygulandi' });
  assert.equal(bozuk.status, 403, 'Origin: null (sandbox iframe, dosya) reddedilir, sunucu hata vermez');
  const r = await yonetim(`/yonetim/geri-bildirim/${id}`, {
    method: 'POST', redirect: 'manual', headers: { ...form, Origin: adres, 'Sec-Fetch-Site': 'same-origin' },
    body: new URLSearchParams({ durum: 'uygulandi', not: 'Filtre çubuğu sadeleşti (v1.5)', don: 'https://kotu.com' }).toString(),
  });
  assert.equal(r.status, 303);
  assert.equal(r.headers.get('location'), '/yonetim', 'dış yönlendirme yapılmaz');
  const row = (await db.query('SELECT durum, not_metni FROM geri_bildirim WHERE id = $1', [id])).rows[0];
  assert.deepEqual(row, { durum: 'uygulandi', not_metni: 'Filtre çubuğu sadeleşti (v1.5)' });
  const ozet = await (await yonetim('/yonetim/ozet.json')).json();
  assert.equal(ozet.find((x) => x.proje === 'ivme').geriBildirim, 2);
});

test('istemci kodu sunulur', async () => {
  const r = await fetch(adres + '/olcum.js');
  assert.equal(r.status, 200);
  assert.match(r.headers.get('content-type'), /javascript/);
  assert.match(await r.text(), /window\.olcum/);
});

test('saklama süresi dolan kayıtlar silinir', async () => {
  await db.query("UPDATE olay SET at = now() - interval '200 days' WHERE ad = 'oturum:giris'");
  await temizle(db, 180);
  assert.equal((await db.query("SELECT count(*)::int AS n FROM olay WHERE ad = 'oturum:giris'")).rows[0].n, 0);
  assert.ok((await db.query('SELECT count(*)::int AS n FROM olay')).rows[0].n > 0);
});

test('hız sınırı', async () => {
  const tuz = await kur(db);
  const isle = uygulamaOlustur({ db, tuz, projeler, kokenler: ['https://*.ysfdurak.com'], yonetim: { kullanici: 'y', sifre: SIFRE }, dakikaSiniri: 3 });
  const s = createServer(isle);
  await new Promise((r) => s.listen(0, r));
  const a = `http://127.0.0.1:${s.address().port}`;
  const kodlar = [];
  for (let i = 0; i < 5; i++)
    kodlar.push((await fetch(a + '/v1/olay', { method: 'POST', headers: { Origin: KOKEN }, body: JSON.stringify({ p: 'ivme', z: Z1, o: 'oturum-bir-0001', e: [] }) })).status);
  s.close();
  assert.deepEqual(kodlar, [200, 200, 200, 429, 429]);
});

test('yönetim girişine deneme-yanılma sınırı', async () => {
  const tuz = await kur(db);
  const isle = uygulamaOlustur({ db, tuz, projeler, kokenler: ['https://*.ysfdurak.com'], yonetim: { kullanici: 'yusuf', sifre: SIFRE }, girisDenemeSiniri: 3 });
  const s = createServer(isle);
  await new Promise((r) => s.listen(0, r));
  const a = `http://127.0.0.1:${s.address().port}`;
  const dene = (sifre) => fetch(a + '/yonetim', sifre === undefined ? {} : { headers: { Authorization: 'Basic ' + Buffer.from('yusuf:' + sifre).toString('base64') } });
  const kodlar = [(await dene()).status]; // bilgisiz ilk istek (tarayıcının giriş penceresini açtıran) sayılmaz
  for (let i = 0; i < 3; i++) kodlar.push((await dene('yanlis-' + i)).status);
  kodlar.push((await dene(SIFRE)).status); // sınır dolunca doğru şifre de beklemeli: tahmin edilen şifre doğrulanamaz
  s.close();
  assert.deepEqual(kodlar, [401, 401, 401, 401, 429]);
});

test('geri bildirim için ayrı, sıkı hız sınırı', async () => {
  const tuz = await kur(db);
  const isle = uygulamaOlustur({ db, tuz, projeler, kokenler: ['https://*.ysfdurak.com'], yonetim: { kullanici: 'y', sifre: SIFRE }, dakikaSiniri: 100, geriBildirimSiniri: 2 });
  const s = createServer(isle);
  await new Promise((r) => s.listen(0, r));
  const a = `http://127.0.0.1:${s.address().port}`;
  const fb = async () => (await fetch(a + '/v1/geri-bildirim', { method: 'POST', headers: { Origin: KOKEN }, body: JSON.stringify({ p: 'ivme', z: Z2, o: 'oturum-iki-0002', r: 4, m: 'iyi' }) })).status;
  const olay = async () => (await fetch(a + '/v1/olay', { method: 'POST', headers: { Origin: KOKEN }, body: JSON.stringify({ p: 'ivme', z: Z2, o: 'oturum-iki-0002', e: [] }) })).status;
  const kodlar = [await fb(), await fb(), await fb(), await olay()];
  s.close();
  assert.deepEqual(kodlar, [200, 200, 429, 200], 'geri bildirim sınırı olayları etkilemez');
});

test('Pusula: ziyaret olcum.js\'ten, Claude kullanımı ve geri bildirim uygulamadan; biri okunamazsa öteki kaybolmaz', async () => {
  const bul = async () => (await (await yonetim('/yonetim/ozet.json')).json()).filter((r) => r.proje === 'pusula');
  const bos = await bul();
  assert.equal(bos.length, 1);
  assert.equal(bos[0].ziyaretci, 0, 'uygulamanın sayısı ziyaretçiye karışmaz');
  assert.equal(bos[0].geriBildirim, 1);
  const r = await gonder('/v1/olay', { p: 'pusula', z: 'ziyaretci-pus-0001', o: 'oturum-pus-0001', d: 'tr', c: 'mobil', e: [{ a: 'oturum:basla' }, { a: 'ekran', s: 'giris' }, { a: 'ekran', s: 'mine' }, { a: 'is:created', s: 'mine' }, { a: 'sure', s: 'mine', t: 12000 }] }, 'https://pusula.ysfdurak.com');
  assert.equal(r.status, 200);
  const [dolu] = await bul();
  assert.equal(dolu.ziyaretci, 1);
  assert.equal(dolu.ortPuan, 4);
  const oku = async () => (await yonetim('/yonetim/p/pusula?gun=30')).text();
  const sayfa = await oku();
  for (const x of [/Giriş ekranı/, /Benim panom/, /İş oluşturdu/, /Ziyaretler: kim nereyi gezdi/, /Claude: panom/, /&lt;b&gt;güzel&lt;\/b&gt;/, /Ekran: İş listesi/, /pusula\.ysfdurak\.com\/yonetim\/istatistik/]) assert.match(sayfa, x);
  assert.doesNotMatch(sayfa, /Eski web kaydı|kayıtta adı yok/);
  assert.equal(sayfa.split('<h2>Geri bildirimler</h2>').length, 2, 'geri bildirim tek yerde');
  EK_ACIK = false;
  assert.match(await (await yonetim('/yonetim')).text(), /ek özet okunamadı/);
  const yarim = await oku();
  assert.match(yarim, /Okunamadı: uygulama kapalı olabilir/);
  assert.match(yarim, /Benim panom/, 'ziyaretler yine görünür');
  assert.equal((await bul())[0].ziyaretci, 1);
  EK_ACIK = true;
});

test('ek okuyucu: anahtar yoksa istek atmaz, varsa Bearer ve gün gönderir', async () => {
  const { ekOkuyucu } = await import('../src/ek.js');
  const istekler = [];
  const sahte = async (u, o) => { istekler.push([String(u), o.headers.Authorization]); return { ok: true, json: async () => ({ ziyaretci: 1 }) }; };
  const ayar = { ek: { url: 'http://pusula:8080/ic/istatistik.json', anahtar: 'PA' } };
  assert.equal(await ekOkuyucu({}, { fetchFn: sahte })(ayar, 30), null);
  assert.equal(istekler.length, 0);
  assert.deepEqual(await ekOkuyucu({ PA: 'gizli' }, { fetchFn: sahte })(ayar, 90), { ziyaretci: 1 });
  assert.deepEqual(istekler[0], ['http://pusula:8080/ic/istatistik.json?gun=90', 'Bearer gizli']);
});

test('kurulu uygulama (PWA) oturumları ayrı özetlenir', async () => {
  await gonder('/v1/olay', { p: 'ivme', z: Z2, o: 'oturum-pwa-0003', d: 'tr', c: 'mobil', k: 'pwa', e: [{ a: 'oturum:basla' }, { a: 'ekran', s: 'overview' }, { a: 'sure', s: 'overview', t: 70000 }] });
  const s = await (await yonetim('/yonetim/p/ivme.json?gun=30')).json();
  assert.deepEqual(s.kurulu, { kisi: 1, oturum: 1, toplamDk: 1.2, ortOturumSn: 70 });
  const html = await (await yonetim('/yonetim/p/ivme?gun=30')).text();
  assert.match(html, /Kurulu uygulama/);
  assert.match(html, /1 dk 10 sn/);
});

test('süre yazımı', async () => {
  const { sureYaz } = await import('../src/yonetim.js');
  assert.equal(sureYaz(0), '0 sn');
  assert.equal(sureYaz(45), '45 sn');
  assert.equal(sureYaz(120), '2 dk');
  assert.equal(sureYaz(130), '2 dk 10 sn');
});

test('arama kelimesi: kişisel veri gibi görünen metin saklanmaz, kalan sınırlanır', async () => {
  const { aramaTerimi } = await import('../src/depo.js');
  assert.equal(aramaTerimi('  DÜŞEYARA  '), 'düşeyara');
  assert.equal(aramaTerimi('İSG Risk'), 'isg risk');
  assert.equal(aramaTerimi('a'), null);
  assert.equal(aramaTerimi('ali@firma.com'), null);
  assert.equal(aramaTerimi('www.ornek.com'), null);
  assert.equal(aramaTerimi('0532 123 45 67'), null);
  assert.equal(aramaTerimi('12345678901'), null);
  assert.equal(aramaTerimi('iso 7243'), 'iso 7243');
  assert.equal(aramaTerimi('<script>alert(1)</script>'), 'scriptalert1/script');
  assert.equal(aramaTerimi('x'.repeat(80)).length, 40);
});

test('site özeti: giriş sayfası, geçişler, çıkış, uygulamaya geçiş ve arama', async () => {
  const SITE = 'https://ysfdurak.com';
  // Oturum 1: Google'dan REBA rehberine girdi, Duruş proje sayfasına geçti, Duruş'a tıkladı.
  let r = await gonder('/v1/olay', { p: 'site', z: Z1, o: 'site-oturum-0001', d: 'tr', c: 'masaustu', k: 'google.com', e: [
    { a: 'oturum:basla' }, { a: 'ekran', s: 'r:reba-nasil-hesaplanir' }, { a: 'sure', s: 'r:reba-nasil-hesaplanir', t: 95000 },
    { a: 'ekran', s: 'p:durus-ergonomi-analizi' }, { a: 'gecis:durus', s: 'p:durus-ergonomi-analizi' },
  ] }, SITE);
  assert.equal(r.status, 200);
  // Oturum 2: aynı rehberden girdi, tek sayfada çıktı; arama yaptı (biri e-posta, saklanmamalı).
  await gonder('/v1/olay', { p: 'site', z: Z2, o: 'site-oturum-0002', d: 'tr', c: 'mobil', k: '', e: [
    { a: 'oturum:basla' }, { a: 'ekran', s: 'r:reba-nasil-hesaplanir' },
    { a: 'ara', s: 'r:reba-nasil-hesaplanir', m: 'Forklift', n: 0 }, { a: 'ara', s: 'r:reba-nasil-hesaplanir', m: 'REBA', n: 3 },
    { a: 'ara', s: 'r:reba-nasil-hesaplanir', m: 'ben@ornek.com', n: 0 },
  ] }, SITE);
  // Başka bir projenin adresinden site olayı kabul edilmez.
  r = await gonder('/v1/olay', { p: 'site', z: Z1, o: 'site-oturum-0003', e: [{ a: 'ekran', s: 'tr:ana' }] }, 'https://ivme.ysfdurak.com');
  assert.equal(r.status, 403);

  const s = await (await yonetim('/yonetim/p/site.json?gun=30')).json();
  assert.equal(s.site.oturum, 2);
  assert.deepEqual(s.site.girisler[0], {
    ekran: 'r:reba-nasil-hesaplanir', ad: 'r:reba-nasil-hesaplanir', oturum: 2, tekSayfaYuzde: 50, uygulamaYuzde: 50,
    kaynaklar: [{ kaynak: 'doğrudan', oturum: 1 }, { kaynak: 'google.com', oturum: 1 }],
  });
  assert.deepEqual(s.site.gecisler, [{ nereden: 'r:reba-nasil-hesaplanir', neredenAd: 'r:reba-nasil-hesaplanir', nereye: 'p:durus-ergonomi-analizi', nereyeAd: 'p:durus-ergonomi-analizi', adet: 1, kisi: 1 }]);
  assert.deepEqual(s.site.uygulamaya, [{ ekran: 'p:durus-ergonomi-analizi', ad: 'p:durus-ergonomi-analizi', uygulama: 'durus', oturum: 1, kisi: 1 }]);
  assert.deepEqual(s.site.bulunamayan, [{ terim: 'forklift', adet: 1 }]);
  assert.deepEqual(s.site.aramalar.map((a) => a.terim).sort(), ['forklift', 'reba']);
  assert.equal(s.huni.find((h) => h.adim === 'Bir uygulamaya geçti').kisi, 1);
  // Arama tablosunda kimlik kolonu yok, e-posta hiç yazılmadı.
  const kolonlar = (await db.query("SELECT column_name FROM information_schema.columns WHERE table_name = 'arama'")).rows.map((x) => x.column_name);
  assert.ok(!kolonlar.includes('ziyaretci') && !kolonlar.includes('oturum'));
  assert.equal((await db.query("SELECT count(*)::int AS n FROM arama WHERE terim LIKE '%@%' OR terim LIKE '%ornek%'")).rows[0].n, 0);

  const html = await (await yonetim('/yonetim/p/site?gun=30')).text();
  assert.match(html, /Giriş sayfaları/);
  assert.match(html, /Aranıp bulunamayanlar/);
  assert.match(html, /forklift/);
  // Site olmayan projede bu bölümler yok.
  assert.doesNotMatch(await (await yonetim('/yonetim/p/ivme?gun=30')).text(), /Giriş sayfaları/);

  await db.query("UPDATE arama SET at = now() - interval '200 days'");
  await temizle(db, 180);
  assert.equal((await db.query('SELECT count(*)::int AS n FROM arama')).rows[0].n, 0);
});

test('cihaz payı: kurulu uygulama kendi cihazında sayılır, paylar 100 eder', async () => {
  const P = 'diyalog';
  const KOK = new URL(projeler[P].adres).origin;
  const ilk = await gonder('/v1/olay', { p: P, z: 'cihaz-ziyaretci-01', o: 'cihaz-oturum-0001', d: 'tr', c: 'mobil', k: '', e: [{ a: 'oturum:basla' }, { a: 'ekran', s: 'ana' }, { a: 'sure', s: 'ana', t: 30000 }] }, KOK);
  await gonder('/v1/olay', { p: P, z: 'cihaz-ziyaretci-02', o: 'cihaz-oturum-0002', d: 'tr', c: 'mobil', k: '', e: [{ a: 'oturum:basla' }, { a: 'ekran', s: 'ana' }, { a: 'sure', s: 'ana', t: 90000 }] }, KOK);
  await gonder('/v1/olay', { p: P, z: 'cihaz-ziyaretci-03', o: 'cihaz-oturum-0003', d: 'tr', c: 'masaustu', k: 'google.com', e: [{ a: 'oturum:basla' }, { a: 'ekran', s: 'ana' }, { a: 'sure', s: 'ana', t: 120000 }] }, KOK);
  // Telefona kurulmuş uygulamadan açılan oturum da mobildir; mobilin içinde ayrıca gösterilir.
  await gonder('/v1/olay', { p: P, z: 'cihaz-ziyaretci-01', o: 'cihaz-oturum-0004', d: 'tr', c: 'mobil', k: 'pwa', e: [{ a: 'oturum:basla' }, { a: 'ekran', s: 'ana' }, { a: 'sure', s: 'ana', t: 60000 }] }, KOK);
  assert.equal(ilk.status, 200, await ilk.text());
  const s = await (await yonetim(`/yonetim/p/${P}.json?gun=30`)).json();
  assert.deepEqual(s.kanallar, [
    { kanal: 'mobil', kisi: 2, oturum: 3, ortOturumSn: 60, toplamDk: 3, payYuzde: 75, kurulu: { kisi: 1, oturum: 1, ortOturumSn: 60, toplamDk: 1 } },
    { kanal: 'masaustu', kisi: 1, oturum: 1, ortOturumSn: 120, toplamDk: 2, payYuzde: 25, kurulu: null },
  ]);
  const html = await (await yonetim(`/yonetim/p/${P}?gun=30`)).text();
  assert.match(html, /<td>Mobil<\/td>/);
  assert.match(html, /kurulu uygulamadan olanı/);
  const ana = await (await yonetim('/yonetim?gun=30')).text();
  assert.match(ana, /%75 · %25 · 1 kişi kurulu uygulamadan/);
});

test('ölçümü kapatan tarayıcının geçmiş ziyaretleri silinir (/v1/unut), başkasınınki kalır', async () => {
  const K = 'https://emanet.ysfdurak.com';
  const BEN = 'ziyaretci-ben-0009', O = 'ziyaretci-oteki-0010';
  for (const z of [BEN, O]) {
    assert.equal((await gonder('/v1/olay', { p: 'emanet', z, o: 'oturum-' + z, e: [{ a: 'oturum:basla' }, { a: 'ekran', s: 'risk' }] }, K)).status, 200);
  }
  const say = async () => (await db.query("SELECT count(*)::int AS n FROM olay WHERE proje = 'emanet'")).rows[0].n;
  assert.equal(await say(), 4);
  const r = await gonder('/v1/unut', { p: 'emanet', z: BEN }, K);
  assert.equal(r.status, 200);
  assert.equal((await r.json()).silinen, 2);
  assert.equal(await say(), 2, 'yalnız kapatan tarayıcının kayıtları gider');
  assert.equal((await gonder('/v1/unut', { p: 'emanet', z: 'x' }, K)).status, 400, 'geçersiz kimlik');
  assert.equal((await gonder('/v1/unut', { p: 'emanet', z: O }, 'https://kotu.com')).status, 403, 'izinsiz köken');
});
