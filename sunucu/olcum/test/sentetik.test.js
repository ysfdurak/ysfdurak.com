// Ölçüm sağlığı testi (src/sentetik.js): anahtar, çalışma geçerliliği, sayımlara karışmama, bekçi ve panel.
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur, genelOzet } from '../src/depo.js';
import { uygulamaOlustur } from '../src/uygulama.js';
import { bekci, bekciDurumu, BEKCI_SAAT } from '../src/sentetik.js';
import { saglikHucre } from '../src/yonetim.js';

const projeler = JSON.parse(readFileSync(new URL('../projeler.json', import.meta.url), 'utf8'));
const ANAHTAR = 'a'.repeat(64);
const SIFRE = 'test-sifresi-uzun-12';
const KOKEN = 'https://ivme.ysfdurak.com';
let db, sunucu, adres;

before(async () => {
  db = new PGlite();
  const tuz = await kur(db);
  sunucu = createServer(uygulamaOlustur({
    db, tuz, projeler, kokenler: ['https://ysfdurak.com', 'https://*.ysfdurak.com'],
    yonetim: { kullanici: 'yusuf', sifre: SIFRE }, dakikaSiniri: 1000, sentetikAnahtar: ANAHTAR,
  }));
  await new Promise((r) => sunucu.listen(0, r));
  adres = `http://127.0.0.1:${sunucu.address().port}`;
});
after(async () => { sunucu.close(); await db.close(); });

const yetkili = (yol, ek = {}, anahtar = ANAHTAR) => fetch(adres + yol, { ...ek, headers: { Authorization: `Bearer ${anahtar}` } });
const tarayicidan = (govde, koken = KOKEN) => fetch(adres + '/v1/sentetik', {
  method: 'POST', body: JSON.stringify(govde),
  headers: { 'Content-Type': 'text/plain', Origin: koken, 'User-Agent': 'Mozilla/5.0 HeadlessChrome/150' },
});
const sonucAl = async (c) => (await (await yetkili(`/v1/sentetik/sonuc?c=${c}`)).json()).kayitlar;

test('anahtarsız ya da yanlış anahtarla uçlar yok gibi davranır', async () => {
  assert.equal((await fetch(adres + '/v1/sentetik/baslat', { method: 'POST' })).status, 404);
  assert.equal((await yetkili('/v1/sentetik/baslat', { method: 'POST' }, 'b'.repeat(64))).status, 404);
  assert.equal((await yetkili('/v1/sentetik/sonuc?c=' + '0'.repeat(32), {}, 'yanlis')).status, 404);
});

test('anahtar tanımlı değilse uç kapalı', async () => {
  const kapali = createServer(uygulamaOlustur({ db, tuz: 'x', projeler, kokenler: [], yonetim: { kullanici: 'y', sifre: SIFRE } }));
  await new Promise((r) => kapali.listen(0, r));
  const r = await fetch(`http://127.0.0.1:${kapali.address().port}/v1/sentetik/baslat`, { method: 'POST', headers: { Authorization: 'Bearer ' } });
  kapali.close();
  assert.equal(r.status, 404);
});

test('açılan çalışmaya tarayıcıdan gelen kayıt yazılır; otomatik tarayıcı engellenmez; sayımlara girmez', async () => {
  const { calisma } = await (await yetkili('/v1/sentetik/baslat', { method: 'POST' })).json();
  assert.match(calisma, /^[a-f0-9]{32}$/);
  const once = await genelOzet(db, 30);
  assert.equal((await tarayicidan({ p: 'ivme', c: calisma, s: 'giris', v: '10' })).status, 200);
  await tarayicidan({ p: 'ivme', c: calisma, s: 'giris', v: '10' }); // sayfa yenilendi: ikinci kayıt yazılmaz
  const k = await sonucAl(calisma);
  assert.deepEqual(k.map((x) => [x.proje, x.ekran, x.surum]), [['ivme', 'giris', '10']]);
  assert.deepEqual(await genelOzet(db, 30), once, 'sentetik kayıt ziyaretçi sayısına karışmamalı');
  const { rows } = await db.query('SELECT count(*)::int AS n FROM olay');
  assert.equal(rows[0].n, 0);
});

test('açılmamış ya da süresi geçmiş çalışmanın kaydı atılır (sahte kayıt kesintiyi gizleyemez)', async () => {
  const uydurma = 'f'.repeat(32);
  assert.equal((await tarayicidan({ p: 'ivme', c: uydurma })).status, 200);
  assert.deepEqual(await sonucAl(uydurma), []);
  const { calisma } = await (await yetkili('/v1/sentetik/baslat', { method: 'POST' })).json();
  await db.query("UPDATE sentetik_calisma SET at = now() - interval '16 minutes' WHERE no = $1", [calisma]);
  await tarayicidan({ p: 'ivme', c: calisma });
  assert.deepEqual(await sonucAl(calisma), []);
});

test('proje kendi adresinden gelmeli; tanınmayan proje reddedilir', async () => {
  const { calisma } = await (await yetkili('/v1/sentetik/baslat', { method: 'POST' })).json();
  assert.equal((await tarayicidan({ p: 'ivme', c: calisma }, 'https://kalkan.ysfdurak.com')).status, 403);
  assert.equal((await tarayicidan({ p: 'yok-boyle', c: calisma })).status, 400);
  assert.deepEqual(await sonucAl(calisma), []);
});

test('bekçi: kayıt yokken sessiz, 26 saati geçince günde bir kez haber', async () => {
  const bos = new PGlite();
  await kur(bos);
  const haberler = [];
  const ver = async (m) => { haberler.push(m); };
  assert.equal(await bekciDurumu(bos), null);
  assert.equal(await bekci(bos, ver, 0), 0);
  await bos.query("INSERT INTO sentetik (calisma, proje, at) VALUES ($1, 'ivme', now() - interval '1 hour')", ['1'.repeat(32)]);
  assert.equal((await bekciDurumu(bos)).kesinti, false);
  await bos.query(`UPDATE sentetik SET at = now() - interval '${BEKCI_SAAT + 2} hours'`);
  const t = await bekci(bos, ver, 0);
  assert.equal(haberler.length, 1);
  assert.match(haberler[0], /Ölçüm testi 28 saattir gelmiyor/);
  await bekci(bos, ver, t); // aynı gün ikinci haber yok
  assert.equal(haberler.length, 1);
  await bos.close();
});

test('panel: Ölçüm testi sütunu ve kesinti notu', async () => {
  const r = await fetch(adres + '/yonetim', { headers: { Authorization: 'Basic ' + Buffer.from('yusuf:' + SIFRE).toString('base64') } });
  const html = await r.text();
  assert.match(html, /Ölçüm testi<\/th>/);
  assert.match(html, /✓ az önce/);
  assert.match(saglikHucre({}, new Date(Date.now() - 30 * 3600e3).toISOString()), /✗ 30 sa önce/);
  assert.match(saglikHucre({ dis: {} }, null, { ulasilamadi: false }), /✓ özet okunuyor/);
  assert.match(saglikHucre({ dis: {} }, null, { ulasilamadi: true }), /✗ okunamıyor/);
});
