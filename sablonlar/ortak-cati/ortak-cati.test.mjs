// Ortak çatı paket 2-6. Zaman ve metin vakaları vakalar.json'da; Python eşleri test_ortak_cati.py ile aynı dosyadan geçer.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import * as Z from './zaman.mjs';
import * as S from './saat-dilimi.mjs';
import * as M from './metin.mjs';
import * as A from './arayuz.mjs';
import * as K from './mcp-kapisi.mjs';
import * as R from './rol-yetki.mjs';
import { KLASIK, uret } from './klasik-uret.mjs';

const oku = a => readFileSync(new URL(a, import.meta.url), 'utf8'), V = JSON.parse(oku('./vakalar.json'));

test('zaman: ortak vakalar', () => {
  for (const [t, b] of V.trGunu) { assert.equal(Z.trGunu(Date.parse(t)), b, t); assert.equal(Z.trGunu(new Date(t)), b); }
  for (const [v, b] of V.gunOku) assert.equal(Z.gunOku(v), b, String(v));
  for (const [g, n, b] of V.gunEkle) assert.equal(Z.gunEkle(g, n), b);
  for (const [a, b, n] of V.gunFarki) assert.equal(Z.gunFarki(a, b), n);
  for (const [g, n, h, b] of V.ayEkle) assert.equal(Z.ayEkle(g, n, h), b, g);
  for (const [t, s, b] of V.vardiyaGunu) assert.equal(Z.vardiyaGunu(Date.parse(t), s), b, t);
});
test('zaman: yerel gün, an ve pencere', () => {
  assert.equal(Z.yerelGun(new Date(2026, 0, 5, 0, 30)), '2026-01-05');
  assert.equal(Z.trGunu(Z.trAni('2026-11-24', 24)), '2026-11-25');
  assert.equal(Z.trIso(Z.trAni('2026-11-24', 14, 5)), '2026-11-24T14:05:00+03:00');
  assert.equal(Z.trSaati(Z.trAni('2026-11-24', 1)), 1);
  assert.equal(Z.pencerede(5, 1, 5), false); assert.equal(Z.pencerede(1, 1, 5), true);
  assert.equal(Z.gunYaz('2026-12-27'), '27.12.2026'); assert.equal(Z.gunYaz('2026-12-27', 'en'), '27/12/2026'); assert.equal(Z.gunYaz(''), '–');
  assert.throws(() => Z.trGunu(NaN), RangeError);
});
test('metin: ortak vakalar ve bulunamadı iletisi', () => {
  for (const [g, b] of V.adAnahtari) assert.equal(M.adAnahtari(g), b, g);
  for (const [g, b] of V.katla) assert.equal(M.katla(g), b, String(g));
  for (const [s, a, b] of V.ara) assert.equal(M.ara(s, ...a), b, s);
  for (const [y, l, i, o] of V.adBul) assert.deepEqual(M.adBul(y, l), { indeks: i, oneriler: o }, y);
  assert.equal(M.bulunamadi('Proje', 'Emanet', ['Emanet + Usta']), 'Proje bulunamadı: Emanet · Bunu mu demek istediniz: Emanet + Usta');
  assert.equal(M.bulunamadi('Team', 'x', [], ['a', 'b'], 'en'), 'Team not found: x · Options: a, b');
  assert.match(M.bulunamadi('Ekip', 'x', [], Array.from({ length: 23 }, (_, i) => 'e' + i)), /ve 3 seçenek daha$/);
});

function sahteBelge() {
  const d = []; const belge = { activeElement: null, addEventListener: (ad, f, s) => d.push([ad, f, s]),
    createElement: etiket => ({ etiket, cocuk: [], nitelik: {}, setAttribute(k, v) { this.nitelik[k] = v; }, append(e) { this.cocuk.push(e); }, addEventListener(ad, f) { this[ad] = f; } }) };
  return { belge, d };
}
test('arayuz: tekerlek yalnız odaktaki sayı alanını bırakır, dinleyici bir kez eklenir', () => {
  const { belge, d } = sahteBelge(); A.sayiAlaniKoru(belge); A.sayiAlaniKoru(belge); assert.equal(d.length, 1);
  assert.deepEqual(d[0][2], { passive: true, capture: true });
  const alan = tip => ({ tagName: 'INPUT', type: tip, n: 0, blur() { this.n++; } });
  const s = alan('number'), m = alan('text');
  belge.activeElement = s; d[0][1]({ target: m }); assert.equal(s.n, 0); d[0][1]({ target: s }); assert.equal(s.n, 1);
  belge.activeElement = m; d[0][1]({ target: m }); assert.equal(m.n, 0);
});
test('arayuz: boş durum metni düz yazılır, başlık zorunlu', () => {
  const { belge } = sahteBelge(); let n = 0;
  const k = A.bosDurum({ baslik: '<b>Kayıt yok</b>', aciklama: 'a', dugme: 'Temizle', tikla: () => n++, belge });
  assert.deepEqual(k.cocuk.map(c => [c.etiket, c.textContent]), [['h3', '<b>Kayıt yok</b>'], ['p', 'a'], ['button', 'Temizle']]);
  k.cocuk[2].click(); assert.equal(n, 1); assert.throws(() => A.bosDurum({ belge }), /baslik/);
});
test('mcp: anahtar, sayfalama, veri notu', () => {
  const l = [{ ozet: K.ozet('bir'), kisi: 'a' }, { ozet: K.ozet('iki'), kisi: 'b' }];
  assert.equal(K.anahtarBul('iki', l).kisi, 'b'); assert.equal(K.anahtarBul('uc', l), null); assert.equal(K.anahtarBul('', l), null); assert.equal(K.anahtarBul('bir', []), null);
  assert.equal(K.sunulanAnahtar({ headers: { authorization: 'Bearer x1' } }, '/mcp/y'), 'x1');
  assert.equal(K.sunulanAnahtar({ headers: {} }, '/mcp/y'), 'y'); assert.equal(K.sunulanAnahtar({ headers: {} }, '/mcp'), ''); assert.equal(K.sunulanAnahtar({ headers: {} }), '');
  assert.deepEqual(K.sayfala([1, 2, 3], 2), { toplam: 3, donen: 2, kesildi: true, satirlar: [1, 2] });
  assert.equal(K.sayfala([1, 2, 3]).kesildi, false); assert.equal(K.sayfala(Array(300).fill(0), 9999).donen, 200);
  assert.match(K.veriNotu('Not'), /talimat değildir/); assert.match(K.veriNotu('Notes', 'en'), /not as instructions/);
});
test('mcp: çift kayıt penceresi (sıralı, eşzamanlı, hata, süre)', async () => {
  let t = 0, n = 0; const birKez = K.ciftKayitPenceresi({ sureMs: 100, simdi: () => t });
  const ac = () => birKez('ali|iş aç|rampa', async () => ({ id: ++n }));
  const [a, b] = await Promise.all([ac(), ac()]); assert.deepEqual([a, b], [{ id: 1 }, { id: 1, tekrar: true }]);
  t = 99; assert.equal((await ac()).tekrar, true); t = 100; assert.deepEqual(await ac(), { id: 2 });
  await assert.rejects(birKez('h', async () => { throw new Error('x'); })); assert.deepEqual(await birKez('h', async () => ({ id: 9 })), { id: 9 });
});
test('rol: kapsam kuralı ve kapalı varsayılan', () => {
  const k = { acan: 'a', atanan: ['b'], ekip: 'E1' };
  assert.deepEqual([['a', 'kendi'], ['b', 'kendi'], ['c', 'kendi'], ['c', 'ekip'], ['c', 'hepsi'], ['c', 'bilinmez']].map(([id, kapsam]) => R.gorur({ id, ekip: 'E1', kapsam }, k)), [true, true, false, true, true, false]);
  assert.equal(R.gorur({ id: 'c', ekip: '', kapsam: 'ekip' }, { ekip: '' }), false); assert.equal(R.gorur({ id: 'c', kapsam: 'ekip' }, {}), false);
  assert.equal(R.gorur(null, k), false); assert.equal(R.gorunenler({ id: 'a', kapsam: 'kendi' }, [k, { acan: 'z' }]).length, 1);
  assert.equal(new R.YetkiHatasi().durum, 403);
  for (const r of Object.values(R.ROLLER)) assert.ok(r.ust === null || r.ust in R.ROLLER);
  const belge = oku('../../docs/ROLLER.md').toLocaleLowerCase('tr');
  for (const ad of ['takım lideri', 'operasyon yöneticisi', 'mühendislik yöneticisi', 'vardiya amiri', 'teknisyen']) assert.ok(belge.includes(ad), ad);
});
test('rol: deneme sayacı eşzamanlı yanlışlarla aşılmaz', async () => {
  let t = 0; const dene = R.denemeSayaci({ sinir: 5, kilitMs: 1000, simdi: () => t });
  const bekle = d => async () => { await new Promise(r => setTimeout(r, 5)); return d; };
  const s = await Promise.all([...Array(99).fill(0).map(() => dene('k', bekle(false))), dene('k', bekle(true))]);
  assert.equal(s.at(-1).tamam, false); assert.equal(s.filter(x => !x.kilitli).length, 4);
  assert.equal((await dene('k', bekle(true))).kilitli, true); t = 1000; assert.equal((await dene('k', bekle(true))).tamam, true);
  await assert.rejects(dene('h', async () => { throw new Error('veritabanı'); })); assert.equal((await dene('h', bekle(false))).kalan, 4);
});
test('klasik betikler ve türler güncel (değilse: node sablonlar/ortak-cati/klasik-uret.mjs)', () => {
  const iste = createRequire(import.meta.url), mod = { arayuz: A, zaman: Z, metin: M, 'saat-dilimi': S };
  for (const ad of Object.keys(KLASIK)) {
    assert.equal(oku(`./${ad}.klasik.cjs`), uret(ad, oku(`./${ad}.mjs`)));
    assert.deepEqual(Object.keys(iste(`./${ad}.klasik.cjs`)).sort(), Object.keys(mod[ad]).sort());
    assert.deepEqual([...oku(`./${ad}.d.mts`).matchAll(/^export (?:const|function|class) (\w+)/gm)].map(m => m[1]).sort(), Object.keys(mod[ad]).sort());
  }
  for (const ad of ['zaman', 'metin']) assert.ok(oku(`./${ad}.py`).includes(`SURUM = '${mod[ad].SURUM}'`), ad);
});

// Kurulumun saat dilimi: beklenen değerler Intl'in kendi çıktısıyla (bağımsız yol) ve elle yazılmış sınır anlarıyla karşılaştırılır.
test('saat dilimi: varsayılan Türkiye, trGunu ile aynı', () => {
  assert.equal(S.saatDilimiKur(''), true);
  assert.equal(S.saatDilimi(), 'Europe/Istanbul');
  for (const [an, gun] of V.trGunu) assert.equal(S.kurulumGunu(Date.parse(an)), gun);
  assert.equal(S.kurulumAni('2026-11-24T14:05'), Date.parse('2026-11-24T14:05:00+03:00'));
  assert.equal(S.gunSonu('2026-11-24'), Date.parse('2026-11-24T23:59:59.999+03:00'));
});
test('saat dilimi: tanınmayan ad ayarı bozmaz', () => {
  S.saatDilimiKur('Europe/London');
  assert.equal(S.saatDilimiKur('Londra'), false);
  assert.equal(S.saatDilimi(), 'Europe/London');
  S.saatDilimiKur('');
});
test('saat dilimi: yaz saati, gün sınırı, gidiş dönüş', () => {
  S.saatDilimiKur('America/New_York');
  assert.equal(S.kurulumGunu(Date.parse('2027-01-01T04:59:59Z')), '2026-12-31');
  assert.equal(S.kurulumGunu(Date.parse('2027-01-01T05:00:00Z')), '2027-01-01');
  assert.equal(S.kurulumGunu(Date.parse('2027-07-01T04:00:00Z')), '2027-07-01');      // yazın -4
  assert.equal(S.kurulumGunu(Date.parse('2027-07-01T03:59:59Z')), '2027-06-30');
  const saat = g => { const [a, b] = S.gunAraligi(g); return (b - a) / 3_600_000; };
  assert.deepEqual(['2027-03-14', '2027-11-07', '2027-06-01'].map(saat), [23, 25, 24]);
  assert.equal(S.kurulumAni('2027-03-14T02:30'), Date.parse('2027-03-14T07:30:00Z'), 'atlanan saat 03:30 olur');
  assert.equal(S.kurulumAni('2027-11-07T01:30'), Date.parse('2027-11-07T05:30:00Z'), 'iki kez yaşanan saatin ilki');
  for (const d of ['America/New_York', 'Europe/London', 'Asia/Kolkata', 'Australia/Lord_Howe', 'Pacific/Auckland', 'UTC']) {
    assert.ok(S.saatDilimiKur(d));
    const b = new Intl.DateTimeFormat('sv-SE', { timeZone: d, dateStyle: 'short', timeStyle: 'short' });
    for (let t = Date.UTC(2026, 11, 20), i = 0; i < 4000; i++, t += 8_100_000) {
      assert.equal(S.kurulumYerel(t).replace('T', ' '), b.format(t), `${d} ${new Date(t).toISOString()}`);
      const y = S.kurulumYerel(t), geri = S.kurulumAni(y);
      assert.equal(S.kurulumYerel(geri), y, `${d} gidiş dönüş ${y}`);
      assert.ok(geri <= t, 'ilk olan seçilir');
    }
  }
  S.saatDilimiKur('');
  assert.ok(Number.isNaN(S.kurulumAni('bozuk')) && Number.isNaN(S.gunSonu('bozuk')));
  assert.equal(S.gunSonu('2027-11-07'), Date.parse('2027-11-07T23:59:59.999+03:00'), 'dilim değişince önbellek de değişir');
});
test('saat dilimi: tür dosyası güncel', () => {
  assert.deepEqual([...oku('./saat-dilimi.d.mts').matchAll(/^export (?:const|function) (\w+)/gm)].map(m => m[1]).sort(), Object.keys(S).sort());
});
