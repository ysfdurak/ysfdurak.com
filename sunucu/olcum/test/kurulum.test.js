// Kurum kurulumu bildirimi ve sürüm kontrolü uçları (src/kurulum.js): doğrulama, tekrar bildirimde tek kayıt,
// sürüm sayımında IP ve kimlik tutulmaması, güvenlik işareti, hız sınırı ve yönetim sayfasında kaçışlama.
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur } from '../src/depo.js';
import { uygulamaOlustur } from '../src/uygulama.js';
import { yeniMi } from '../src/kurulum.js';

const projeler = JSON.parse(readFileSync(new URL('../projeler.json', import.meta.url), 'utf8'));
const SIFRE = 'test-sifresi-uzun-12';
const surumler = { ivme: { surum: '1.2.0', tarih: '2026-12-01', adres: 'https://github.com/ysfdurak/ivme-oneri-kaizen/releases/tag/v1.2.0', guvenlik: true } };
const haberler = [];
let db, sunucu, adres;

before(async () => {
  db = new PGlite();
  const tuz = await kur(db);
  const isle = uygulamaOlustur({
    db, tuz, projeler, kokenler: ['https://*.ysfdurak.com'], yonetim: { kullanici: 'yusuf', sifre: SIFRE },
    surumler, haberVer: async (m) => { haberler.push(m); }, kurulumSiniri: 9,
  });
  sunucu = createServer(isle);
  await new Promise((r) => sunucu.listen(0, r));
  adres = `http://127.0.0.1:${sunucu.address().port}`;
});
after(async () => { sunucu.close(); await db.close(); });

const KIMLIK = '3f2b8c1e-5d4a-4c7b-9e1f-0a2b3c4d5e6f';
const bildir = (govde) => fetch(adres + '/kurulum/v1/bildir', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(govde) });
const yonetim = (yol) => fetch(adres + yol, { headers: { Authorization: 'Basic ' + Buffer.from('yusuf:' + SIFRE).toString('base64') } });

test('sağlık: /healthz ortak adres, /saglik geri uyum', async () => {
  for (const yol of ['/healthz', '/saglik']) {
    const r = await fetch(adres + yol);
    assert.equal(r.status, 200);
    assert.deepEqual(await r.json(), { ok: true });
  }
});

test('sürüm karşılaştırma', () => {
  assert.equal(yeniMi('1.10.0', '1.9.9'), true);
  assert.equal(yeniMi('1.0.0', '1.0.0'), false);
  assert.equal(yeniMi('0.9.0', '1.0.0'), false);
});

test('bildirim doğrulanır, aynı kurulum tek kayıt olur, haber yalnız ilkinde gider', async () => {
  const iyi = { p: 'ivme', surum: '1.0.0', kimlik: KIMLIK, kurum: 'Örnek <b>Lojistik</b>', iletisim: 'bt@ornek.test', not: 'Pilot', dil: 'tr' };
  assert.equal((await bildir({ ...iyi, p: 'yok' })).status, 400);
  assert.equal((await bildir({ ...iyi, kimlik: 'x' })).status, 400);
  assert.equal((await bildir({ ...iyi, kurum: 'a' })).status, 400);
  assert.equal((await bildir({ ...iyi, iletisim: 'yanlis' })).status, 400);
  assert.equal((await fetch(adres + '/kurulum/v1/bildir', { method: 'POST', body: '{bozuk' })).status, 400);
  assert.equal((await fetch(adres + '/kurulum/v1/bildir')).status, 405);
  let r = await bildir(iyi);
  assert.equal(r.status, 200);
  r = await bildir({ ...iyi, surum: '1.1.0', not: 'Güncelledik' });
  assert.equal(r.status, 200);
  const { rows } = await db.query('SELECT * FROM kurulum');
  assert.equal(rows.length, 1);
  assert.equal(rows[0].adet, 2);
  assert.equal(rows[0].surum, '1.1.0');
  assert.deepEqual(haberler, ['Yeni kurulum: Örnek <b>Lojistik</b> · İvme 1.0.0'].map((m) => m.replace('İvme', projeler.ivme.ad || 'ivme')));
  assert.ok(!haberler[0].includes('bt@ornek.test'), 'haberde e-posta yok');
});

test('yönetim sayfası kurulumu kaçışlayarak gösterir', async () => {
  const html = await (await yonetim('/yonetim')).text();
  assert.match(html, /Kurum kurulumları/);
  assert.match(html, /Örnek &lt;b&gt;Lojistik&lt;\/b&gt;/);
  assert.ok(!html.includes('<b>Lojistik</b>'));
  const j = await (await yonetim('/yonetim/kurulumlar.json')).json();
  assert.equal(j[0].kurum, 'Örnek <b>Lojistik</b>');
  assert.equal((await fetch(adres + '/yonetim/kurulumlar.json')).status, 401, 'şifresiz açılmaz');
});

test('sürüm kontrolü: yanıt, güvenlik işareti, yalnız gün-proje-sürüm sayımı', async () => {
  let b = await (await fetch(adres + '/kurulum/v1/surum?p=ivme&s=1.0.0')).json();
  assert.deepEqual(b, { surum: '1.2.0', tarih: '2026-12-01', adres: surumler.ivme.adres, guvenlik: true });
  b = await (await fetch(adres + '/kurulum/v1/surum?p=ivme&s=1.2.0')).json();
  assert.equal(b.guvenlik, false, 'güncel kuruluma güvenlik uyarısı yok');
  await fetch(adres + '/kurulum/v1/surum?p=ivme&s=1.0.0');
  await fetch(adres + '/kurulum/v1/surum?p=ivme&s=<script>');
  assert.equal((await fetch(adres + '/kurulum/v1/surum?p=_aciklama&s=1.0.0')).status, 404);
  assert.equal((await fetch(adres + '/kurulum/v1/surum?p=yok&s=1.0.0')).status, 404);
  const { rows } = await db.query('SELECT * FROM surum_sayim ORDER BY surum');
  assert.deepEqual(rows.map((r) => [r.proje, r.surum, r.adet]), [['ivme', '1.0.0', 2], ['ivme', '1.2.0', 1]]);
  assert.deepEqual(Object.keys(rows[0]).sort(), ['adet', 'gun', 'proje', 'surum'], 'IP ya da kimlik sütunu yok');
  const html = await (await yonetim('/yonetim')).text();
  assert.match(html, /Sürüm kontrolleri/);
});

test('bildirim hız sınırı', async () => {
  let son;
  for (let i = 0; i < 3; i++) son = await bildir({ p: 'ivme' });
  assert.equal(son.status, 429);
});

test('çevrilemeyen adres ("//") servisi düşürmez; nesne alanı adları proje sayılmaz', async () => {
  // fetch adresi düzeltir; bozuk istek satırı ancak ham soketle gider. 17 Aralık 2026'ya kadar bu tek istek süreci kapatıyordu.
  const { connect } = await import('node:net');
  const ilkSatir = await new Promise((ok, hata) => {
    const s = connect(sunucu.address().port, '127.0.0.1', () => s.write('GET // HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n'));
    s.once('data', (d) => ok(String(d).split('\r\n')[0]));
    s.once('error', hata);
  });
  assert.match(ilkSatir, / 400 /);
  assert.equal((await fetch(adres + '/healthz')).status, 200, 'servis ayakta');
  for (const p of ['constructor', 'toString', '__proto__']) {
    const r = await fetch(adres + '/v1/geri-bildirim', { method: 'POST', headers: { Origin: 'https://ivme.ysfdurak.com', 'Content-Type': 'application/json' }, body: JSON.stringify({ p, z: '', r: 5, m: 'deneme' }) });
    assert.equal(r.status, 400, p);
  }
});
