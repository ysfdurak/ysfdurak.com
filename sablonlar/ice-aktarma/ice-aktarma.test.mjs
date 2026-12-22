// İçe aktarma paketi: ortak vakalar (vakalar.json). Python eşi test_ice_aktarma.py aynı dosyayı okur; iki uygulama aynı sonucu verir.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as P from './ice-aktarma.mjs';
import { uret } from './klasik-uret.mjs';

const V = JSON.parse(readFileSync(new URL('./vakalar.json', import.meta.url), 'utf8'));
const bayt = hex => Uint8Array.from(hex.match(/../g) || [], h => parseInt(h, 16));
const girdi = v => ('hex' in v ? bayt(v.hex) : v.metin);
const hataKodu = f => { try { f(); } catch (e) { assert.ok(e instanceof P.IceAktarmaHatasi, String(e)); return e; } assert.fail('hata bekleniyordu'); };

test('metinCoz: kodlama sırası ve metin olmayan dosya (a)', () => {
  for (const v of V.metin) {
    if (v.hata) assert.equal(hataKodu(() => P.metinCoz(bayt(v.hex))).kod, v.hata, v.ad);
    else assert.deepEqual(P.metinCoz(bayt(v.hex)), { metin: v.metin, kodlama: v.kodlama }, v.ad);
  }
});

test('sayiCoz: dilin yazımı, belirsiz tahmin edilmez (c)', () => {
  for (const [v, dil, beklenen] of V.sayi) {
    assert.deepEqual(P.sayiCoz(v, dil), beklenen, `${JSON.stringify(v)} ${dil}`);
    assert.equal(P.sayiOku(v, dil), beklenen.durum === 'sayi' ? beklenen.deger : null);
  }
});

test('sutunuCoz: belirsiz hücre sütunun kanıtıyla çözülür, çelişkide belirsiz kalır', () => {
  for (const [d, dil, beklenen] of V.sutun) assert.deepEqual(P.sutunuCoz(d, dil), beklenen, JSON.stringify(d));
});

test('baslikAnahtari: EMAIL, ID, İ, I, BOM (b)', () => {
  for (const [g, b] of V.baslik) assert.equal(P.baslikAnahtari(g), b, JSON.stringify(g));
});

test('basliklariEsle', () => {
  for (const v of V.esle) assert.deepEqual(P.basliklariEsle(v.basliklar, v.alanlar), v.beklenen);
});

test('ayracBul: bir kez, bütün tablodan (f)', () => {
  for (const [m, a] of V.ayrac) assert.equal(P.ayracBul(m), a, JSON.stringify(m));
});

test('satirlaraAyir: başlık seçmeden bütün satırlar, sep= bildirimi', () => {
  for (const [m, satirlar, ayrac] of V.ayir) assert.deepEqual(P.satirlaraAyir(m), { satirlar, ayrac }, JSON.stringify(m));
});

test('csvAyristir: hücre ortasındaki tırnak düz metin', () => {
  for (const [m, a, beklenen] of V.csv) assert.deepEqual(P.csvAyristir(m, a), beklenen, JSON.stringify(m));
});

test('ornekSatirMi (e)', () => {
  for (const [h, b] of V.ornek) assert.equal(P.ornekSatirMi(h), b, JSON.stringify(h));
});

test('csvHucre: formül koruması, sayı metni korunmaz (i)', () => {
  for (const [v, s, b] of V.csvHucre) assert.equal(P.csvHucre(v, s), b, JSON.stringify(v));
});

test('gidiş-dönüş: csvYaz ile yazılan tabloOku ile aynen okunur (i, g)', () => {
  for (const v of V.gidisDonus) {
    const metin = P.csvYaz(v.satirlar, v.secenekler);
    for (const g of [metin, new TextEncoder().encode(metin)]) {
      const t = P.tabloOku(g, { ornekDenetimi: false });
      assert.deepEqual(t.basliklar, v.satirlar[0]);
      assert.deepEqual(t.satirlar.map(r => r.hucreler), v.satirlar.slice(1));
      assert.equal(t.ayrac, v.secenekler.ayrac || ';');
    }
  }
});

test('tabloOku: sessiz atma yok, satır numarası Excel satırı (d, g, h)', () => {
  for (const v of V.tablo) {
    if (v.hata) {
      const e = hataKodu(() => P.tabloOku(girdi(v), v.secenekler || {}));
      assert.equal(e.kod, v.hata, v.ad);
      if (v.ayrinti) assert.deepEqual(e.ayrinti, v.ayrinti, v.ad);
      continue;
    }
    const t = P.tabloOku(girdi(v), v.secenekler || {});
    for (const [k, b] of Object.entries(v.beklenen)) assert.deepEqual(t[k], b, `${v.ad}: ${k}`);
  }
});

test('SURUM ve Python eşi aynı sürümde', () => {
  const py = readFileSync(new URL('./ice_aktarma.py', import.meta.url), 'utf8');
  assert.match(P.SURUM, /^\d+\.\d+\.\d+$/);
  assert.ok(py.includes(`SURUM = '${P.SURUM}'`), 'ice_aktarma.py SURUM farklı');
  assert.deepEqual(Object.keys(P.HATA_METINLERI).sort(), [...py.matchAll(/^ {4}'([a-z-]+)': '/gm)].map(m => m[1]).sort());
});

test('tür dosyası bütün dışa aktarılanları yazar', () => {
  const d = readFileSync(new URL('./ice-aktarma.d.mts', import.meta.url), 'utf8');
  assert.deepEqual([...d.matchAll(/^export (?:const|function|class) (\w+)/gm)].map(m => m[1]).sort(), Object.keys(P).sort());
});

test('klasik betik güncel ve aynı işlevleri verir (değilse: node sablonlar/ice-aktarma/klasik-uret.mjs)', async () => {
  const oku = a => readFileSync(new URL(a, import.meta.url), 'utf8');
  assert.equal(oku('./ice-aktarma.klasik.cjs'), uret(oku('./ice-aktarma.mjs')));
  const { createRequire } = await import('node:module');
  const K = createRequire(import.meta.url)('./ice-aktarma.klasik.cjs');
  assert.deepEqual(Object.keys(K).sort(), Object.keys(P).sort());
  for (const [m, satirlar, ayrac] of V.ayir) assert.deepEqual(K.satirlaraAyir(m), { satirlar, ayrac });
});
