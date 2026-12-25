// Sorgu bütçesi: k6 yük senaryosunun (sablonlar/kurum-paketi/yuk/ortak/senaryolar/olcum.js) ve yönetim panelinin uçlarının SQL
// sayısı veriden bağımsızdır ve test/sorgu-butcesi.json'daki bütçeyi aşmaz. Şablon: sablonlar/sorgu-butcesi (aynı depo).
//
// Neden (25 Aralık 2026): Zimmet'te satır başına sorgu PR testlerinden geçip gece 1000 kullanıcıda p95'i 11 → 433 ms yaptı.
// Sorgu sayısı gürültüsüzdür ve PR'da sayılabilir. İki veritabanı (PGlite): 2 ve 10 projede 40'ar oturumluk olay. Sayı
// büyürse ya da bütçeyi aşarsa kırmızı. Bütçeyi güncellemek: SORGU_BUTCESI_YAZ=1 node --test test/sorgu-butcesi.test.js
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur } from '../src/depo.js';
import { uygulamaOlustur } from '../src/uygulama.js';
import { sorguSayaci, butceDenetle, butceOku } from '../../../sablonlar/sorgu-butcesi/sorgu-butcesi.mjs';

const projeler = JSON.parse(readFileSync(new URL('../projeler.json', import.meta.url), 'utf8'));
const KOKEN = 'https://ivme.ysfdurak.com';
const SIFRE = 'test-sifresi-uzun-12';
const ADLAR = Object.keys(projeler).filter((p) => !p.endsWith('-en'));

async function ortam(buyuk, sayac, acik) {
  const ham = new PGlite();
  const tuz = await kur(ham);
  const db = sayac.sar(ham, ['query']); // uygulama yalnız db.query kullanır
  const isle = uygulamaOlustur({ db, tuz, projeler, kokenler: ['https://ysfdurak.com', 'https://*.ysfdurak.com'], yonetim: { kullanici: 'yusuf', sifre: SIFRE }, dakikaSiniri: 100000, disOku: async () => null });
  const sunucu = createServer(isle);
  await new Promise((r) => sunucu.listen(0, r));
  acik.push(async () => { sunucu.close(); await ham.close(); });
  const adres = `http://127.0.0.1:${sunucu.address().port}`;
  const iste = async (yol, govde, koken = KOKEN) => {
    const r = await fetch(adres + yol, govde ? { method: 'POST', headers: { 'Content-Type': 'text/plain', Origin: koken }, body: JSON.stringify(govde) } : { headers: { Authorization: 'Basic ' + Buffer.from('yusuf:' + SIFRE).toString('base64') } });
    const metin = await r.text();
    assert.ok(r.status < 300, `${yol}: ${r.status} ${metin.slice(0, 200)}`);
    return metin;
  };
  // Geçmiş: her projede 40 oturum (giriş, iki ekran, süre, çıkış)
  for (const p of ADLAR.slice(0, buyuk ? 10 : 2)) {
    for (let i = 0; i < 40; i++) {
      await ham.query(`INSERT INTO olay (proje, ziyaretci, oturum, ad, ekran, sure_ms, cihaz, dil) SELECT $1, $2, $3, a, 'ana', s, 'mobil', 'tr'
        FROM (VALUES ('oturum:basla', NULL::int), ('ekran:ana', NULL), ('ekran:liste', NULL), ('sure', 30000), ('oturum:bitis', NULL)) v(a, s)`, [p, `z${i % 25}-${p}`.padEnd(22, 'x'), `o${i}-${p}`]);
    }
  }
  return { iste };
}

const OTURUM = { p: 'ivme', z: 'ziyaretci-bir-0001', o: 'oturum-bir-0001', d: 'tr', c: 'mobil' };
const UCLAR = {
  // Ziyaretçi sayfaları (k6): oturum başı, süre, ekran olayları, geri bildirim
  'POST /v1/olay (oturum başı)': (o) => o.iste('/v1/olay', { ...OTURUM, k: 'linkedin', e: [{ a: 'oturum:basla', s: 'ana' }, { a: 'ekran:ana', s: 'ana' }] }),
  'POST /v1/olay (süre)': (o) => o.iste('/v1/olay', { ...OTURUM, e: [{ a: 'sure', s: 'ana', t: 20000 }] }),
  'POST /v1/geri-bildirim': (o) => o.iste('/v1/geri-bildirim', { ...OTURUM, r: 4, m: 'Yük testi geri bildirimi' }),
  // Yönetim paneli
  'GET /yonetim/ozet.json': (o) => o.iste('/yonetim/ozet.json'),
  'GET /yonetim/p/:proje.json': (o) => o.iste('/yonetim/p/ivme.json?gun=30'),
};

test('olay yazma ve yönetim özeti: sorgu sayısı veriyle büyümez ve bütçede kalır', async (t) => {
  const sayac = sorguSayaci();
  const acik = [];
  t.after(() => Promise.all(acik.map((k) => k())));
  const { olcum, hatalar } = await butceDenetle({ sayac, uclar: UCLAR, butce: butceOku(new URL('./sorgu-butcesi.json', import.meta.url)), kur: (buyuk) => ortam(buyuk, sayac, acik) });
  assert.equal(olcum.length, Object.keys(UCLAR).length);
  assert.deepEqual(hatalar, []);
});
