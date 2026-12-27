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

test('iade raporu: 300 satır, on eksi yazımı; toplam ve iade toplamı pandas ile aynı (K3 eki)', () => {
  const I = JSON.parse(readFileSync(new URL('./iade-raporu.json', import.meta.url), 'utf8'));
  const d = I.satirlar.map(s => P.sayiOku(s[2], 'tr')), top = a => Math.round(a.reduce((x, y) => x + y, 0) * 100) / 100;
  assert.equal(d.filter(x => x === null).length, 0); assert.equal(top(d), I.toplam); assert.equal(top(d.filter(x => x < 0)), I.iade);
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

// ---- 1.2.0: bozuk dosya sessizce okunmaz (ortak kural K4). Beklenen değerler vakalar.json'da elle yazılıdır.

test('ayracSec: üst ve dip satır oylanmaz, ondalık virgül ayraç değil, yakın aday uyarıdır (j)', () => {
  for (const [m, b] of V.sec) { const s = P.ayracSec(m); for (const [k, d] of Object.entries(b)) assert.deepEqual(s[k], d, `${JSON.stringify(m)}: ${k}`); }
  for (const [m, a] of V.ayrac) assert.equal(P.ayracSec(m).ayrac, a);
});

test('alanSayisiDenetle: fazla alan atlanır, sonda eksik doldurulur, türe uymayan atlanır, çoğu kısaysa onay (k, o, K4)', () => {
  for (const v of V.alan) {
    if (v.hata) { const e = hataKodu(() => P.alanSayisiDenetle(v.satirlar, v.baslik)); assert.equal(e.kod, v.hata, v.ad); assert.deepEqual(e.ayrinti, v.ayrinti, v.ad); }
    else assert.deepEqual(P.alanSayisiDenetle(v.satirlar, v.baslik), v.beklenen, v.ad);
  }
});

test('K4: fazla alan, eksik alan ve kapanmayan tırnak; uyarı var ve okunan + atlanan = veri satırı', () => {
  const ad = a => V.tablo.find(v => v.ad.startsWith(a));
  const fazla = P.tabloOku(ad('K4 fazla alan').metin), eksik = P.tabloOku(ad('K4 eksik alan').metin);
  assert.deepEqual([fazla.uyarilar.map(u => u.kod), fazla.atlananlar[0].neden], [['alan-sayisi'], 'alan-fazla']);
  assert.match(P.uyariMetni(fazla.uyarilar[0]), /ilk örnek: satır 3\. Bu satırlar alınmadı: toplamlar eksik olabilir\.$/);
  assert.ok(fazla.satirlar.every(r => r.hucreler.length === 4 && r.hucreler[3] !== ''), 'sütun kaymadı');
  assert.deepEqual([eksik.uyarilar.map(u => u.kod), eksik.doldurulanlar], [['alan-dolduruldu'], [3]]);
  const e = hataKodu(() => P.tabloOku(ad('K4 kapanmayan').metin));
  assert.equal(e.kod, 'kapanmayan-tirnak'); assert.equal(e.ayrinti.dosyaSatiri, 4);
  assert.throws(() => P.satirlariOku('a;b\n"x;1\n'), { kod: 'kapanmayan-tirnak' });
  assert.deepEqual(P.satirlaraAyir('a;b\n"x;1\n').satirlar, [['a', 'b'], ['x;1\n']], 'satirlaraAyir eskisi gibi sessiz (dönüşü değişmedi)');
  for (const v of V.tablo) {
    if (v.hata) continue;
    const t = P.tabloOku(girdi(v), v.secenekler || {});
    assert.equal(t.ozet.okunan + t.ozet.atlanan, t.ozet.veri, v.ad);
    assert.equal(t.ozet.okunan, t.satirlar.length); assert.equal(t.ozet.atlanan, t.atlananlar.length);
  }
});

test('veriSatiriMi, kodlamaSuphesi, uyariMetni (m, n)', () => {
  for (const [h, b] of V.veriSatiri) assert.equal(P.veriSatiriMi(h), b, JSON.stringify(h));
  for (const [hex, b] of V.suphe) assert.equal(P.kodlamaSuphesi(bayt(hex)), b, hex);
  for (const [u, m, dil] of V.uyariMetni) assert.equal(P.uyariMetni(u, dil), m);
});

test('yazmaEngeli: listede olmayanı pasife alan akış atlanan, doldurulan ya da onay bekleyen dosyayla yazmaz (p)', () => {
  for (const v of V.engel) assert.deepEqual(P.yazmaEngeli(P.tabloOku(v.metin)), v.beklenen, v.ad);
});

test('kapanacaklar: listede olmayan kayıt gösterilir, onaysız ve boş anahtarla kapanmaz (r)', () => {
  for (const v of V.kapanacak) {
    const k = P.kapanacaklar(v.mevcut, v.gelen, v.secenekler);
    assert.deepEqual(k, v.beklenen, v.ad);
    if (v.tr !== null) assert.deepEqual([P.kapanacakMetni(k), P.kapanacakMetni(k, 'en')], [v.tr, v.en], v.ad);
  }
  assert.match(P.kapanacakMetni(P.kapanacaklar(Array.from({ length: 300 }, (_, i) => i + 1), Array.from({ length: 299 }, (_, i) => i + 1))), /300 kaydın 1 tanesi \(%<1\)/);
});

test('metinler kipsiz ve iki dilde: her kodun cümlesi var, "siz" ya da "sen" demez', () => {
  assert.deepEqual(Object.keys(P.HATA_METINLERI), Object.keys(P.HATA_METINLERI_EN));
  const uyari = kod => ({ kod, ayrac: ';', diger: ',', sayi: 2, fazla: 1, eksik: 1, ilk: 3, beklenen: 4, veri: 9, satir: 1 });
  const kodlar = ['ayrac-belirsiz', 'alan-sayisi', 'alan-dolduruldu', 'onay-gerekir', 'baslik-yok-gibi', 'kodlama-supheli', 'ters-bolu-kacis', 'cok-satirli-hucre', 'kayma-supheli'];
  for (const dil of ['tr', 'en']) for (const k of kodlar) assert.ok(P.uyariMetni(uyari(k), dil).length > 40 && !P.uyariMetni(uyari(k), dil).includes('undefined'), k);
  const tr = [...Object.values(P.HATA_METINLERI), ...kodlar.map(k => P.uyariMetni(uyari(k)))].join(' ');
  assert.doesNotMatch(tr, /(?<!\p{L})(yükleyin|yükle|bölün|böl|silin|sil|seçin|seç|değiştirin|karşılaştırın)(?!\p{L})|\p{L}n[ıiuü]z(la|le|i|ı)?(?!\p{L})/u);
  assert.equal(P.kodMetni('alan-eksik'), P.HATA_METINLERI['alan-eksik']); assert.equal(P.kodMetni('bos', 'en'), P.HATA_METINLERI_EN.bos);
});

test('uygulamanın yazdığı dosya geri okunur: çok satırlı, ayraçlı, tırnaklı hücreler (gidiş dönüş)', () => {
  const satirlar = [['No', 'Açıklama', 'İşlem', 'Not']];
  for (let i = 1; i <= 200; i++) satirlar.push([String(i), `Bant ${i} durdu;\r\nmotor "M${i}" ısındı`, i % 3 ? 'rulman\ndeğişti' : '12" boru, 3 adet', i % 5 ? '' : 'a;b']);
  for (const ayrac of [';', ',', '\t', '|']) {
    const t = P.tabloOku(P.csvYaz(satirlar, { ayrac }), { ornekDenetimi: false });
    assert.deepEqual([t.basliklar, ...t.satirlar.map(r => r.hucreler)], satirlar, ayrac);
    assert.deepEqual([t.ayrac, t.uyarilar, t.atlananlar], [ayrac, [], []]);
  }
});

test('SURUM ve Python eşi aynı sürümde', () => {
  const py = readFileSync(new URL('./ice_aktarma.py', import.meta.url), 'utf8');
  assert.match(P.SURUM, /^\d+\.\d+\.\d+$/);
  assert.ok(py.includes(`SURUM = '${P.SURUM}'`), 'ice_aktarma.py SURUM farklı');
  assert.deepEqual(Object.keys(P.HATA_METINLERI).sort(), [...py.slice(0, py.indexOf('HATA_METINLERI_EN')).matchAll(/^ {4}'([a-z-]+)': '/gm)].map(m => m[1]).sort());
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
