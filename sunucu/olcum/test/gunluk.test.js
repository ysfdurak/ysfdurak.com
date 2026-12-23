// Sabah özeti (src/gunluk.js): gün sınırı, ortalama, tekrar göndermeme, kanal düşünce yeniden deneme.
import { test, before, after, beforeEach } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur, projeOzeti } from '../src/depo.js';
import { haberci } from '../src/haber.js';
import { gunlukVeri, ozetMetni, gunlukTuru, trZaman } from '../src/gunluk.js';

const projeler = JSON.parse(readFileSync(new URL('../projeler.json', import.meta.url), 'utf8'));
let db;
before(async () => { db = new PGlite(); await kur(db); });
after(() => db.close());
beforeEach(async () => { for (const t of ['olay', 'geri_bildirim', 'hata', 'sentetik']) await db.query(`DELETE FROM ${t}`); await db.query("DELETE FROM ayar WHERE anahtar = 'gunluk_ozet'"); });

// "Bugün" uygulamanın saat dilimiyle: `gun` gün önce, Türkiye saatiyle `saat`.
const trAn = `((date_trunc('day', now() AT TIME ZONE 'Europe/Istanbul') - ($1 || ' days')::interval + $2::interval) AT TIME ZONE 'Europe/Istanbul')`;
const olay = (gunOnce, saat, proje, kisi, ekran = 'tr:ana') =>
  db.query(`INSERT INTO olay (at, proje, ziyaretci, oturum, ad, ekran) VALUES (${trAn}, $3, $4, $4, 'ekran', $5)`, [String(gunOnce), saat, proje, kisi, ekran]);
const gunOnce = (n) => new Date(Date.parse(trZaman().gun + 'T00:00:00Z') - n * 86400e3).toISOString().slice(0, 10);
const bul = (v, p) => v.projeler.find((x) => x.proje === p);
const SABAH = new Date('2026-12-24T05:10:00Z'); // 08:10 TR

test('dün 00:00–23:59 TR sayılır; bugün ve önceki gün karışmaz; aynı kişi bir kez', async () => {
  await olay(1, '00:00:01', 'site', 'a'); await olay(1, '23:59:59', 'site', 'b'); await olay(1, '12:00', 'site', 'a', 'tr:rota');
  await olay(0, '00:00:00', 'site', 'c'); await olay(2, '23:59:59', 'site', 'd');
  const v = await gunlukVeri(db, projeler);
  assert.equal(v.gun, gunOnce(1));
  assert.equal(bul(v, 'site').dun, 2);
  assert.equal(bul(v, 'site').ortalama, 1 / 7);
  assert.deepEqual(v.sayfa, { ekran: 'tr:ana', kisi: 2 });
  // Panelin günlük çubuğuyla aynı sayı.
  const panel = await projeOzeti(db, 'site', 7, projeler.site);
  assert.equal(panel.gunluk.find((d) => d.gun === v.gun).ziyaretci, 2);
});

test('ortalama dünden önceki 7 günü kapsar; 8. gün girmez, dün de girmez', async () => {
  for (let g = 2; g <= 8; g++) for (const k of ['a', 'b']) await olay(g, '10:00', 'site', k);
  await olay(9, '23:00', 'site', 'eski'); await olay(1, '10:00', 'site', 'x');
  assert.equal(bul(await gunlukVeri(db, projeler), 'site').ortalama, 2);
});

test('Pusula kendi özetinden okunur, bugünü sayılmaz; okunamazsa sıfır değil "okunamadı" yazar', async () => {
  const gunluk = [{ gun: gunOnce(0), ziyaretci: 50 }, { gun: gunOnce(1), ziyaretci: 3 }, { gun: gunOnce(2), ziyaretci: 7 }];
  const v = await gunlukVeri(db, projeler, async () => ({ gunluk }));
  assert.deepEqual(bul(v, 'pusula'), { proje: 'pusula', dun: 3, ortalama: 1 });
  const m = ozetMetni(await gunlukVeri(db, projeler, async () => null), projeler);
  assert.match(m, /Okunamadı: Pusula/);
});

test('metin: ilk satırda site; okunur adlar; en çok 5 uygulama; görüş metni ve e-posta yok', async () => {
  const v = { gun: '2026-12-23', projeler: [{ proje: 'site', dun: 12, ortalama: 8.43 }, ...['ivme', 'diyalog', 'kivilcim', 'emanet', 'kalkan', 'zimmet'].map((proje, i) => ({ proje, dun: 9 - i, ortalama: 1 }))], sayfa: { ekran: 'tr:rota', kisi: 5 }, geriBildirim: 1, hata: 2, ulasilamayan: [], kesinti: true };
  const s = ozetMetni(v, projeler).split('\n');
  assert.equal(s[0], 'Dün siteye 12 kişi geldi (önceki 7 gün ort. 8,4) · 23 Aralık Çarşamba');
  assert.equal(s[1], 'En çok açılan: Rota (5 kişi)');
  assert.match(s[2], /^Uygulamalar: İvme \(TR\) 9 \(ort\. 1\), .* ve 1 uygulama daha$/);
  assert.equal(s[3], '1 geri bildirim · 2 tür tarayıcı hatası');
  assert.match(s[4], /DİKKAT/);
  await db.query("INSERT INTO geri_bildirim (at, proje, ziyaretci, metin, iletisim) VALUES (now() - interval '1 day', 'site', 'z', 'gizli metin', 'kisi@ornek.com')");
  assert.doesNotMatch(ozetMetni(await gunlukVeri(db, projeler), projeler), /gizli|ornek/);
});

test('boş günde de gider', async () => {
  const giden = [];
  assert.equal(await gunlukTuru(db, projeler, { haberVer: async (m) => giden.push(m), an: SABAH }), true);
  assert.match(giden[0], /^Dün siteye 0 kişi geldi/);
  assert.match(giden[0], /dün açan olmadı/);
});

test('günde bir kez; yalnız 08:00–12:00 TR; ertesi gün yeniden', async () => {
  const giden = [];
  const tur = (an) => gunlukTuru(db, projeler, { haberVer: async (m) => giden.push(m), an: new Date(an) });
  assert.equal(await tur('2026-12-24T04:59:00Z'), false); // 07:59
  assert.equal(await tur('2026-12-24T09:00:00Z'), false); // 12:00
  const s = await Promise.all([tur('2026-12-24T05:00:00Z'), tur('2026-12-24T05:00:00Z')]);
  assert.equal(s.filter(Boolean).length, 1);
  assert.equal(await tur('2026-12-24T06:00:00Z'), false);
  assert.equal(await tur('2026-12-25T05:00:00Z'), true);
  assert.equal(giden.length, 2);
});

test('hiçbir kanal almazsa ya da hata olursa sonraki turda yeniden denenir', async () => {
  assert.equal(await gunlukTuru(db, projeler, { haberVer: async () => 0, an: SABAH }), false);
  await assert.rejects(gunlukTuru(db, projeler, { haberVer: async () => { throw Error('koptu'); }, an: SABAH }));
  assert.equal(await gunlukTuru(db, projeler, { haberVer: async () => 1, an: SABAH }), true);
});

test('kanal: ntfy dokunma adresi, ulaşılan kanal sayısı, e-posta konusu tek satır', async () => {
  const cagri = [];
  const getir = async (url, o) => { cagri.push(o); return { ok: !/bozuk/.test(url), status: 500, json: async () => ({ success: true }) }; };
  const ortam = { KURULUM_HABER_URL: 'https://ntfy.sh/konu', CF_HESAP_ID: 'a'.repeat(32), CF_EPOSTA_ANAHTAR: 'g', KURULUM_EPOSTA_KIMDEN: 'a@b.co', KURULUM_EPOSTA_KIME: 'c@d.co' };
  assert.equal(await haberci(ortam, { getir }).haberVer('bir\niki', { tikla: 'https://x.y/z' }), 2);
  assert.equal(cagri[0].headers.Click, 'https://x.y/z');
  assert.equal(JSON.parse(cagri[1].body).subject, 'bir');
  assert.equal(await haberci({ KURULUM_HABER_URL: 'https://bozuk.sh/k' }, { getir, gunluk: { error() {} } }).haberVer('x'), 0);
});
