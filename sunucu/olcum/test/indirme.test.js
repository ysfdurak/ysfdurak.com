// İndirmeye gidenler (olcum.js 11, 19 Aralık 2026): GitHub'ın indirme sayacı bizim doğrulama indirmelerimizi ve botları
// da sayar; "indir:<depo>" olayı yalnız sayfada indirme bağlantısına tıklayan kişidir. Hata defteri: "İstatistik arşivi
// kendi toplu indirmelerimizi organik saydı".
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur, indirmeOzeti } from '../src/depo.js';
import { uygulamaOlustur } from '../src/uygulama.js';

const projeler = JSON.parse(readFileSync(new URL('../projeler.json', import.meta.url), 'utf8'));
const SIFRE = 'test-sifresi-uzun-12';
let db, sunucu, adres;

before(async () => {
  db = new PGlite();
  const tuz = await kur(db);
  sunucu = createServer(uygulamaOlustur({
    db, tuz, projeler, kokenler: ['https://ysfdurak.com', 'https://*.ysfdurak.com'],
    yonetim: { kullanici: 'yusuf', sifre: SIFRE }, dakikaSiniri: 1000, disOku: async () => null,
  }));
  await new Promise((r) => sunucu.listen(0, r));
  adres = `http://127.0.0.1:${sunucu.address().port}`;
});
after(async () => { sunucu.close(); await db.close(); });

const gonder = (govde, koken) =>
  fetch(adres + '/v1/olay', { method: 'POST', headers: { 'Content-Type': 'text/plain', Origin: koken }, body: JSON.stringify(govde) });
const yonetim = (yol) => fetch(adres + yol, { headers: { Authorization: 'Basic ' + Buffer.from('yusuf:' + SIFRE).toString('base64') } });

test('indirme özeti: depo başına kişi, tıklama, hangi sayfadan ve oturumun kaynağı', async () => {
  // Google'dan siteye gelen kişi Duruş'un sürüm sayfasına iki kez tıkladı.
  await gonder({ p: 'site', z: 'ziyaretci-bir-0001', o: 'oturum-bir-0001', k: 'google.com', e: [
    { a: 'oturum:basla' }, { a: 'ekran', s: 'p:durus' }, { a: 'indir:durus-ergonomi', s: 'p:durus' }, { a: 'indir:durus-ergonomi', s: 'p:durus' },
  ] }, 'https://ysfdurak.com');
  // Doğrudan gelen başka biri Zaman Etüdü uygulamasının içinden Windows sürümüne tıkladı.
  const r = await gonder({ p: 'is-etudu', z: 'ziyaretci-iki-0002', o: 'oturum-iki-0002', k: '', e: [
    { a: 'oturum:basla' }, { a: 'indir:video-zaman-etudu', s: 'ana' },
  ] }, 'https://zaman-etudu.ysfdurak.com');
  assert.equal(r.status, 200);
  // Aynı kişi (Z1) LinkedIn'den gelen yeni oturumda Sorgu Haritası'nı indirdi.
  await gonder({ p: 'site', z: 'ziyaretci-bir-0001', o: 'oturum-uc-0003', k: 'linkedin.com', e: [
    { a: 'oturum:basla' }, { a: 'indir:sorgu-haritasi', s: 'p:sorgu' },
  ] }, 'https://ysfdurak.com');

  const t = await indirmeOzeti(db, 30);
  assert.equal(t.kisi, 2, 'iki farklı kişi');
  assert.deepEqual(t.hedefler.map((h) => [h.hedef, h.kisi, h.tik]),
    [['durus-ergonomi', 1, 2], ['sorgu-haritasi', 1, 1], ['video-zaman-etudu', 1, 1]]);
  assert.deepEqual(t.hedefler[0].projeler, { site: 1 });
  assert.deepEqual(t.hedefler[0].kaynaklar, { 'google.com': 1 });
  assert.deepEqual(t.hedefler[1].kaynaklar, { 'linkedin.com': 1 });
  assert.deepEqual(t.hedefler[2].projeler, { 'is-etudu': 1 });
  assert.deepEqual(t.hedefler[2].kaynaklar, { 'doğrudan': 1 });

  const json = await (await yonetim('/yonetim/indirme.json?gun=30')).json();
  assert.equal(json.kisi, 2);
  const html = await (await yonetim('/yonetim?gun=30')).text();
  assert.match(html, /İndirmeye gidenler/);
  assert.match(html, /durus-ergonomi/);
});

test('indirme tıklaması "bir işlem yaptı" huni adımını şişirmez', async () => {
  await gonder({ p: 'ivme', z: 'ziyaretci-dort-0004', o: 'oturum-dort-0004', e: [
    { a: 'oturum:basla' }, { a: 'indir:ivme-oneri-kaizen', s: 'ana' },
  ] }, 'https://ivme.ysfdurak.com');
  const s = await (await yonetim('/yonetim/p/ivme.json?gun=30')).json();
  const islem = s.huni.find((h) => h.adim === 'Bir işlem yaptı' || /işlem/i.test(h.adim));
  if (islem) assert.equal(islem.kisi, 0);
});
