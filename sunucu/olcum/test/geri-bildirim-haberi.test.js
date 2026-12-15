// Geri bildirim haberi (15 Aralık 2026: Pusula'ya yazılan görüş kaydedildi ama kimseye haber gitmedi).
import { test, before, after, beforeEach } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur } from '../src/depo.js';
import { uygulamaOlustur } from '../src/uygulama.js';

const oku = (y) => readFileSync(new URL(y, import.meta.url), 'utf8');
const projeler = JSON.parse(oku('../projeler.json'));
const ANAHTAR = 'p'.repeat(64);
const haberler = [];
let db, tuz, acik = [];

async function baslat(ek = {}) {
  const s = createServer(uygulamaOlustur({
    db, tuz, projeler, kokenler: ['https://ysfdurak.com', 'https://*.ysfdurak.com', 'https://ysfdurak.github.io'], yonetim: { kullanici: 'y', sifre: 'test-sifresi-uzun-12' },
    dakikaSiniri: 1000, geriBildirimSiniri: 1000, haberVer: async (m) => { haberler.push(m); }, icAnahtar: () => ANAHTAR, ...ek,
  }));
  await new Promise((r) => s.listen(0, r));
  acik.push(s);
  return `http://127.0.0.1:${s.address().port}`;
}
before(async () => { db = new PGlite(); tuz = await kur(db); });
after(async () => { acik.forEach((s) => s.close()); await db.close(); });
beforeEach(() => { haberler.length = 0; });

const gorus = (adres, govde, ua = 'Mozilla/5.0 Chrome/140', koken = new URL(projeler[govde.p].adres || projeler[projeler[govde.p].kopya].adres).origin) =>
  fetch(adres + '/v1/geri-bildirim', { method: 'POST', headers: { 'Content-Type': 'text/plain', Origin: koken, 'User-Agent': ua }, body: JSON.stringify(govde) });
const ic = (adres, govde, anahtar = ANAHTAR) =>
  fetch(adres + '/ic/geri-bildirim-haberi', { method: 'POST', headers: { Authorization: 'Bearer ' + anahtar }, body: JSON.stringify(govde) });

test('ortak servisi kullanan HER proje haber verir; metin ve e-posta habere girmez', async () => {
  const adres = await baslat({ gbHaberSiniri: 100 });
  const adlar = Object.keys(projeler).filter((p) => !p.startsWith('_') && !projeler[p].dis);
  assert.ok(adlar.length >= 15);
  for (const p of adlar) {
    haberler.length = 0;
    const r = await gorus(adres, { p, z: '', r: 4, m: 'gizli metin', i: 'kisi@ornek.com', s: 'x' });
    assert.equal(r.status, 200, `${p}: ${await r.text()}`);
    assert.equal(haberler.length, 1, p);
    assert.ok(haberler[0].startsWith(`Yeni geri bildirim · ${projeler[p].ad} · 4/5`), haberler[0]);
    assert.match(haberler[0], /cevap bekliyor/);
    assert.doesNotMatch(haberler[0], /gizli|kisi@|ornek/);
  }
});

test('ekran okunur adıyla yazılır; geçersiz görüş ve otomatik tarayıcı haber vermez', async () => {
  const adres = await baslat();
  await gorus(adres, { p: 'kalkan', z: '', m: 'a', s: 'masa' });
  assert.match(haberler[0], /puansız · ekran: Uzman: Masam$/);
  haberler.length = 0;
  assert.equal((await gorus(adres, { p: 'kalkan', z: '' })).status, 400);
  assert.equal((await gorus(adres, { p: 'kalkan', z: '', m: 'ajan' }, 'HeadlessChrome/140')).status, 200);
  assert.deepEqual(haberler, []);
});

test('günlük sınır: kayıt sürer, son haber sınırı söyler', async () => {
  const adres = await baslat({ gbHaberSiniri: 2 });
  const say = async () => (await db.query("SELECT count(*)::int AS n FROM geri_bildirim WHERE proje='zimmet'")).rows[0].n;
  const once = await say();
  for (let i = 0; i < 4; i++) assert.equal((await gorus(adres, { p: 'zimmet', z: '', m: 'x' })).status, 200);
  assert.equal(haberler.length, 2);
  assert.match(haberler[1], /2 haber sınırı doldu/);
  assert.equal(await say(), once + 4);
});

test('Pusula iç ucu: doğru anahtarla haber; yanlış/boş anahtar, başka proje ve bozuk gövde 404', async () => {
  const adres = await baslat();
  assert.equal((await ic(adres, { p: 'pusula', r: 5, s: 'archive', k: 'claude', c: true, m: 'sızmamalı' })).status, 200);
  assert.equal(haberler[0], "Yeni geri bildirim · Pusula · 5/5 · ekran: archive · Claude'dan · cevap bekliyor");
  haberler.length = 0;
  assert.equal((await ic(adres, { p: 'pusula' }, 'y'.repeat(64))).status, 404);
  assert.equal((await ic(adres, { p: 'kalkan' })).status, 404);
  assert.equal((await ic(adres, { p: '__proto__' })).status, 404);
  assert.equal((await fetch(adres + '/ic/geri-bildirim-haberi', { method: 'POST', body: 'x' })).status, 404);
  const kapali = await baslat({ icAnahtar: () => '' });
  assert.equal((await ic(kapali, { p: 'pusula' }, '')).status, 404);
  assert.deepEqual(haberler, []);
});

test('Caddy ölçüm servisinin /ic/ yolunu dışarıya kapatır', () => {
  const blok = oku('../../altyapi/Caddyfile').match(/^olcum\.ysfdurak\.com \{[\s\S]*?^\}/m)[0];
  assert.match(blok, /respond \/ic\/\* 404/);
});
