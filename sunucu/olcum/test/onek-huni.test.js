// Huni önek adımı (21 Aralık 2026, Kesit): ders kimlikleri yüzlerce; "ekran:ders:*" ve "ders-bitti:*" önekle sayılır.
// % ve _ harfiyen aranır: "ders_*" adımı "dersX" ekranını saymamalı.
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur, projeOzeti } from '../src/depo.js';
import { uygulamaOlustur } from '../src/uygulama.js';

const projeler = JSON.parse(readFileSync(new URL('../projeler.json', import.meta.url), 'utf8'));
let db, sunucu, adres;

before(async () => {
  db = new PGlite();
  const tuz = await kur(db);
  sunucu = createServer(uygulamaOlustur({
    db, tuz, projeler, kokenler: ['https://*.ysfdurak.com'],
    yonetim: { kullanici: 'yusuf', sifre: 'test-sifresi-uzun-12' }, dakikaSiniri: 1000,
  }));
  await new Promise((r) => sunucu.listen(0, r));
  adres = `http://127.0.0.1:${sunucu.address().port}`;
});
after(async () => { sunucu.close(); await db.close(); });

const gonder = (govde) => fetch(adres + '/v1/olay', {
  method: 'POST', headers: { 'Content-Type': 'text/plain', Origin: 'https://kesit.ysfdurak.com' }, body: JSON.stringify(govde),
});

test('Kesit SQL olayları kabul edilir, ders önekli huni adımları sayılır', async () => {
  const r1 = await gonder({ p: 'kesit-sql', z: 'ziyaretci-bir-0001', o: 'oturum-bir-0001', e: [
    { a: 'oturum:basla' }, { a: 'ekran', s: 'home' }, { a: 'ekran', s: 'ders:acid' }, { a: 'ders-bitti:acid', s: 'ders:acid' },
  ] });
  assert.equal(r1.status, 200);
  await gonder({ p: 'kesit-sql', z: 'ziyaretci-iki-0002', o: 'oturum-iki-0002', e: [
    { a: 'oturum:basla' }, { a: 'ekran', s: 'dersx' }, { a: 'ekran', s: 'yol:veri-analisti' },
  ] });
  const ayar = projeler['kesit-sql'];
  const s = await projeOzeti(db, 'kesit-sql', 30, ayar);
  const kisi = Object.fromEntries(s.huni.map((h) => [h.adim, h.kisi]));
  assert.equal(kisi['Uygulamayı ya da ders sayfasını açtı'], 2);
  assert.equal(kisi['Bir ders açtı'], 1, '"dersx" ders sayılmaz, yalnız "ders:" öneki');
  assert.equal(kisi['Bir dersi bitirdi'], 1);
  assert.equal(kisi['Seviye testini bitirdi'], 0);
});

test('başka adresten Kesit adına gelen olay reddedilir', async () => {
  const r = await fetch(adres + '/v1/olay', { method: 'POST', headers: { 'Content-Type': 'text/plain', Origin: 'https://ivme.ysfdurak.com' },
    body: JSON.stringify({ p: 'kesit-sql', z: 'ziyaretci-uc-00003', o: 'oturum-uc-000003', e: [{ a: 'oturum:basla' }] }) });
  assert.equal(r.status, 403);
});

test('Kesit yolculuk özeti: son ekran "nerede bıraktı" olarak sayılır, site bölümleri çıkmaz', async () => {
  await gonder({ p: 'kesit-sql', z: 'ziyaretci-dort-004', o: 'oturum-dort-00004', e: [
    { a: 'oturum:basla' }, { a: 'ekran', s: 'home' }, { a: 'ekran', s: 'ders:join' },
  ] });
  const r = await fetch(adres + '/yonetim/p/kesit-sql', { headers: { Authorization: 'Basic ' + Buffer.from('yusuf:test-sifresi-uzun-12').toString('base64') } });
  const html = await r.text();
  assert.equal(r.status, 200);
  assert.match(html, /Nerede bıraktılar\?/);
  assert.match(html, /ders:join/);
  assert.doesNotMatch(html, /Site içi arama/);
});

test('özet, giriş, geçiş ve bırakma bölümleri her projede açık (1 Ocak 2027)', async () => {
  for (const p of Object.keys(projeler).filter((k) => !k.startsWith('_'))) {
    const r = await fetch(adres + '/yonetim/p/' + p, { headers: { Authorization: 'Basic ' + Buffer.from('yusuf:test-sifresi-uzun-12').toString('base64') } });
    assert.equal(r.status, 200, p);
    const html = await r.text();
    for (const b of [/Giriş (ekranları|sayfaları)/, /(Ekran|Sayfa) geçişleri/, /Nerede bıraktılar|Çıkış sayfaları/]) assert.match(html, b, p);
  }
});

test('Kesit ana sayfası: uygulamaya geçiş yolculuk görünümünde tablo olarak çıkar', async () => {
  await gonder({ p: 'kesit', z: 'ziyaretci-bes-0005', o: 'oturum-bes-000005', e: [
    { a: 'oturum:basla' }, { a: 'ekran', s: 'ana' }, { a: 'gecis:sql', s: 'ana' },
  ] });
  const ayar = projeler.kesit;
  const s = await projeOzeti(db, 'kesit', 30, ayar);
  assert.equal(Object.fromEntries(s.huni.map((h) => [h.adim, h.kisi]))['Bir uygulamaya geçti'], 1);
  const r = await fetch(adres + '/yonetim/p/kesit', { headers: { Authorization: 'Basic ' + Buffer.from('yusuf:test-sifresi-uzun-12').toString('base64') } });
  const html = await r.text();
  assert.match(html, /Başka bir uygulamaya geçiş/);
  assert.match(html, /→ sql/);
});

test('Kesit Power BI ders okuma sayfası olayları kabul edilir ve huniye girer', async () => {
  const r = await gonder({ p: 'kesit-powerbi', z: 'ziyaretci-alti-006', o: 'oturum-alti-00006', e: [
    { a: 'oturum:basla' }, { a: 'ekran', s: 'sayfa:calculate' }, { a: 'uygulamaya-gecti', s: 'sayfa:calculate' }, { a: 'ekran', s: 'ders:calculate' },
  ] });
  assert.equal(r.status, 200);
  const s = await projeOzeti(db, 'kesit-powerbi', 30, projeler['kesit-powerbi']);
  const kisi = Object.fromEntries(s.huni.map((h) => [h.adim, h.kisi]));
  assert.equal(kisi['Ders okuma sayfasına geldi'], 1);
  assert.equal(kisi['Ders sayfasından uygulamaya geçti'], 1);
  assert.equal(kisi['Uygulamada bir ders açtı'], 1);
});
