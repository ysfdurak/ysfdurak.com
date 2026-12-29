// Rehber hesaplayıcılarının çekirdeği (public/js/hesaplayicilar.js): rehberlerde yazan örnek sonuçlar ve bilinen tablolar.
// Rehberdeki sayı ya da hesap değişirse burası kırılır. Çalıştırma: node --test scripts/hesaplayicilar.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import vm from 'node:vm';

const ortam = { Math, Number, Infinity }; ortam.globalThis = ortam;
vm.runInNewContext(readFileSync('public/js/hesaplayicilar.js', 'utf8'), ortam);
const H = ortam.YsfHesap;
const yakin = (a, b, h) => assert.ok(Math.abs(a - b) <= h, `${a} ≠ ${b} (±${h})`);
const REBA0 = { govde: 1, govdeEk: 0, boyun: 1, boyunEk: 0, bacak: 1, diz: 0, yuk: 0, ani: 0, ustKol: 1, kolAcik: 0, omuz: 0, destek: 0, onKol: 1, bilek: 1, bilekEk: 0, kavrama: 0, sabit: 0, tekrar: 0, hizli: 0 };

test('REBA: rehber örneği 10, önlem sonrası 5, uçlar', () => {
  const o = H.reba({ ...REBA0, govde: 3, boyun: 2, diz: 1, yuk: 2, ustKol: 3, onKol: 2, bilek: 2, kavrama: 1, tekrar: 1 });
  assert.deepEqual([o.tabloA, o.A, o.tabloB, o.B, o.C, o.skor, o.duzey], [5, 7, 5, 6, 9, 10, 3]);
  const s = H.reba({ ...REBA0, govde: 2, yuk: 2, ustKol: 2, kavrama: 1, tekrar: 1 });
  assert.deepEqual([s.A, s.B, s.C, s.skor], [4, 2, 4, 5]);
  assert.equal(H.reba(REBA0).skor, 1);
  const enk = H.reba({ govde: 4, govdeEk: 1, boyun: 2, boyunEk: 1, bacak: 2, diz: 2, yuk: 2, ani: 1, ustKol: 4, kolAcik: 1, omuz: 1, destek: 0, onKol: 2, bilek: 2, bilekEk: 1, kavrama: 3, sabit: 1, tekrar: 1, hizli: 1 });
  assert.equal(enk.skor, 15);
});

test('NIOSH: rehber örneği RWL 6,5 ve LI 1,84; önlem sonrası 0,92; sınır dışı', () => {
  const r = H.niosh({ kg: 12, H: 40, V: 15, D: 60, A: 30, F: 4, sure: 1, kavrama: 1 });
  yakin(r.rwl, 6.52, 0.01); yakin(r.li, 1.84, 0.005);
  yakin(H.niosh({ kg: 12, H: 30, V: 72, D: 25, A: 0, F: 4, sure: 1, kavrama: 1 }).li, 0.92, 0.01);
  assert.equal(H.niosh({ kg: 12, H: 70, V: 75, D: 25, A: 0, F: 1, sure: 0, kavrama: 0 }).li, Infinity);
  assert.equal(H.niosh({ kg: 5, H: 25, V: 75, D: 25, A: 0, F: 16, sure: 0, kavrama: 0 }).rwl, 0);
  assert.equal(H.niosh({ kg: 23, H: 25, V: 75, D: 25, A: 0, F: 0.2, sure: 0, kavrama: 0 }).li, 1);
});

test('Fine-Kinney: örnekler ve sınıf sınırları', () => {
  assert.deepEqual([H.fk({ O: 3, F: 6, S: 40 }).risk, H.fk({ O: 3, F: 6, S: 40 }).duzey], [720, 4]);
  assert.equal(H.fk({ O: 0.5, F: 6, S: 40 }).risk, 120);
  assert.equal(H.fk({ O: 10, F: 1, S: 40 }).duzey, 4); // tam 400
  assert.equal(H.fk({ O: 0.2, F: 1, S: 100 }).duzey, 1); // tam 20
});

test('WBGT: rampa örneği ve referans değerler', () => {
  const r = H.wbgt({ gunes: 0, tnw: 26, tg: 38, ta: 33, M: 415, alisik: 1 });
  yakin(r.wbgt, 29.6, 0.001); yakin(r.ref, 26, 0.001); assert.equal(r.duzey, 4);
  yakin(H.wbgt({ gunes: 1, tnw: 26, tg: 38, ta: 33, M: 300, alisik: 0 }).wbgt, 29.1, 0.001);
  yakin(H.wbgt({ gunes: 0, tnw: 26, tg: 38, ta: 33, M: 300, alisik: 0 }).ref, 25.0, 0.05);
  yakin(H.wbgt({ gunes: 0, tnw: 26, tg: 38, ta: 33, M: 520, alisik: 0 }).ref, 20, 0.001);   // denklem 21,6; tablo 20: düşük olan
});

test('Takt: 14 sn, 4 kişi; tam bölünen iş bir kişi fazla göstermez', () => {
  const r = H.takt({ vardiya: 8, durus: 60, talep: 1800, is: 50 });
  assert.equal(r.takt, 14); assert.equal(r.kisiTam, 4);
  assert.equal(H.takt({ vardiya: 8, durus: 60, talep: 1800, is: 42 }).kisiTam, 3);
});

test('Standart süre: t değerleri, örnek ve gerekli gözlem sayısı', () => {
  for (const [p, v, t] of [[0.95, 1, 12.706], [0.95, 2, 4.303], [0.95, 9, 2.262], [0.95, 30, 2.042], [0.95, 120, 1.980], [0.9, 10, 1.812], [0.99, 5, 4.032]]) yakin(H.tDeger(p, v), t, 0.001);
  const x = [12.4, 11.8, 13.1, 12.0, 12.7, 11.5, 12.9, 13.4, 12.2, 11.9];
  const r = H.sure({ gozlem: x, tempo: 105, tolerans: 12, guven: 0.95, hedef: 0.05 });
  yakin(r.ort, 12.39, 0.001); yakin(r.s, 0.62, 0.005); yakin(r.hata, 0.036, 0.0005); yakin(r.normal, 13.01, 0.005); yakin(r.standart, 14.78, 0.005); assert.ok(r.yeter);
  assert.equal(H.sure({ gozlem: x, tempo: 100, tolerans: 0, guven: 0.95, hedef: 0.02 }).gerek, 27);
  const d = H.sure({ gozlem: [12.4, 15.8, 10.1, 13.0], tempo: 100, tolerans: 0, guven: 0.95, hedef: 0.05 });
  yakin(d.hata, 0.29, 0.005); yakin(d.gerek, 54, 1); assert.ok(!d.yeter);
});

test('Hat dengeleme: %55 → %86, en az 4 istasyon, 164 → 257 koli/saat', () => {
  const a = H.hat({ yuk: [13, 22, 5, 8], takt: 14 }), b = H.hat({ yuk: [13, 13, 14, 8], takt: 14 });
  yakin(a.verim, 0.55, 0.005); yakin(b.verim, 0.86, 0.005); assert.equal(a.enAz, 4); assert.equal(a.sira, 2); assert.equal(a.taktUstu, 1); assert.equal(b.taktUstu, 0);
  assert.equal(Math.round(a.saatlik), 164); assert.equal(Math.round(b.saatlik), 257);
});

test('Dikim hattı vakası: %35 → %89, günde 69 → 228; rehberdeki sayılarla aynı', () => {
  const a = H.hat({ yuk: [199, 113, 61, 38, 84, 41, 111, 263, 61, 97, 389, 93, 219], takt: 122.7 }), b = H.hat({ yuk: [99, 99, 113, 99, 118, 118, 108, 108, 108, 97, 103, 103, 103, 103, 93, 110, 110], takt: 122.7 });
  yakin(a.verim, 0.35, 0.005); yakin(b.verim, 0.89, 0.01); assert.equal(a.enAz, 15); assert.equal(a.sira, 11); assert.equal(a.taktUstu, 4); assert.equal(b.taktUstu, 0);
  assert.equal(Math.floor(a.saatlik * 7.5), 69); yakin(b.saatlik * 7.5, 228, 1.5);
});

test('Rehberde basılı REBA tabloları ve form bağlantıları koddaki gibi', () => {
  for (const f of ['src/pages/tr/rehber/reba-nasil-hesaplanir.md', 'src/pages/en/guides/reba-assessment.md']) {
    const m = readFileSync(f, 'utf8');
    const oku = (id) => [...m.match(new RegExp(`<table id="${id}">([\\s\\S]*?)</table>`))[1].matchAll(/<td[^>]*>(?:<strong>)?(\d+)/g)].map((x) => +x[1]);
    const A = []; for (let t = 0; t < 5; t++) for (let n = 0; n < 3; n++) A.push(...H.REBA_A[n][t]);
    const B = []; for (let u = 0; u < 6; u++) for (let l = 0; l < 2; l++) B.push(...H.REBA_B[l][u]);
    assert.deepEqual(oku('tablo-a'), A, f); assert.deepEqual(oku('tablo-b'), B, f); assert.deepEqual(oku('tablo-c'), [...H.REBA_C.flat()], f);
  }
  for (const f of ['tr/rehber/reba-nasil-hesaplanir', 'tr/rehber/niosh-kaldirma-denklemi', 'tr/rehber/fine-kinney-risk-analizi', 'en/guides/reba-assessment', 'en/guides/niosh-lifting-equation']) {
    const b = [...readFileSync(`src/pages/${f}.md`, 'utf8').matchAll(/href="(\/dosya\/[^"]+)"/g)].map((x) => x[1]);
    assert.ok(b.length >= 2, f); for (const x of b) assert.ok(existsSync('public' + x), x);
  }
});

test('Sayı okuma: Türkçede 1.800 binliktir, İngilizcede 13,5 sayı değildir (sessizce başka sayı olmaz)', () => {
  const tr = { '1.800': 1800, '1.234.567,5': 1234567.5, '12,4': 12.4, '1.5': 1.5, '0.125': 0.125, '−3': -3, ' 42 ': 42 };
  for (const [m, v] of Object.entries(tr)) assert.equal(H.sayiOku(m, false), v, m);
  for (const m of ['', 'abc', '1e5', '0x10', '1,2,3', 'Infinity', '1.80,5,']) assert.ok(Number.isNaN(H.sayiOku(m, false)), m);
  for (const [m, v] of Object.entries({ '1,800': 1800, '13.5': 13.5, '1,234.5': 1234.5 })) assert.equal(H.sayiOku(m, true), v, m);
  for (const m of ['13,5', '1,5', '1,80']) assert.ok(Number.isNaN(H.sayiOku(m, true)), m);
  assert.ok(H.binlikMi('1.800', false) && !H.binlikMi('1.5', false) && !H.binlikMi('0.125', false));
  assert.equal(H.takt({ vardiya: 8, durus: 60, talep: H.sayiOku('1.800', false), is: 50 }).takt, 14);
});

test('Çok değerli alan: bitişik virgül ayırıcı sayılmaz, virgül + boşluk sayılır', () => {
  const l = (m, en) => JSON.parse(JSON.stringify(H.liste(m, en)));
  assert.deepEqual(l('1.200 1.350', false).deger, [1200, 1350]);
  assert.deepEqual(l('1.200 1.350', false).binlik[0], ['1.200', 1200]);
  assert.deepEqual(l('12,4, 11,8, 13,1', false).deger, [12.4, 11.8, 13.1]);
  assert.equal(l('12,4,11,8,13,1', false).hata.neden, 'virgul');
  assert.equal(l('13,5 12,5 14 8', true).hata.neden, 'virgul'); // eskiden 6 istasyon okunuyordu
  assert.deepEqual(l('13.5, 12.5; 14\n8', true).deger, [13.5, 12.5, 14, 8]);
  assert.equal(l('12 x', false).hata.neden, 'sayi');
});

test('Yuvarlama: ekrandaki sayı sınırın doğru tarafında görünür', () => {
  const li = (kg) => H.niosh({ kg, H: 40, V: 15, D: 60, A: 30, F: 4, sure: 1, kavrama: 1 });
  for (const [kg, s] of [[6.54, 1], [13.06, 2]]) { const r = li(kg); assert.ok(Number(r.li.toFixed(H.basamak(r.li, [1, 2, 3], 2))) > s, String(r.li)); }
  assert.equal(H.basamak(1.84, [1, 2, 3], 2), 2);
  const w = H.wbgt({ gunes: 0, tnw: 24, tg: 30.7, ta: 0, M: 415, alisik: 1 }); assert.equal(w.duzey, 3);
  assert.ok(Number(w.fark.toFixed(H.basamak(w.fark, [0, -2, 2], 1))) > 0);
  assert.equal(H.basamak(99.86, [100], 0), 1);
});

test('WBGT: yaş termometre glob değerinin üstündeyse ölçüm şüphelidir; kuru değer yalnız güneşte bakılır', () => {
  const t = { M: 300, alisik: 1 };
  assert.ok(H.wbgt({ ...t, gunes: 0, tnw: 40, tg: 20, ta: 30 }).supheli);
  assert.ok(!H.wbgt({ ...t, gunes: 0, tnw: 26, tg: 38, ta: 0 }).supheli);
  assert.ok(H.wbgt({ ...t, gunes: 1, tnw: 31, tg: 38, ta: 30 }).supheli);
});

test('NIOSH: ikinci örnek (üst rafa yerleştirme) başlangıç 0,52, varış 1,09, önlem sonrası 0,61; iki dilde aynı sayılar', () => {
  const ortak = { kg: 8, A: 0, F: 2, sure: 0, kavrama: 0 };
  const bas = H.niosh({ ...ortak, H: 30, V: 75, D: 70 }), varis = H.niosh({ ...ortak, H: 50, V: 145, D: 70 }), sonra = H.niosh({ ...ortak, H: 35, V: 105, D: 30 });
  const iki = (x) => x.toFixed(2), bir = (x) => x.toFixed(1);
  assert.deepEqual([bir(bas.rwl), iki(bas.li), bir(varis.rwl), iki(varis.li), bir(sonra.rwl), iki(sonra.li)], ['15.4', '0.52', '7.3', '1.09', '13.2', '0.61']);
  assert.deepEqual([iki(bas.m.HM), iki(bas.m.DM), iki(varis.m.VM), iki(sonra.m.HM), iki(sonra.m.VM), iki(sonra.m.DM), iki(bas.m.FM)], ['0.83', '0.88', '0.79', '0.71', '0.91', '0.97', '0.91']);
  const tr = readFileSync('src/pages/tr/rehber/niosh-kaldirma-denklemi.md', 'utf8'), en = readFileSync('src/pages/en/guides/niosh-lifting-equation.md', 'utf8');
  for (const s of ['**15,4 kg**', '**7,3 kg**', '**0,52**', '**1,09**', 'RWL 13,2 kg', '**LI 0,61**']) assert.ok(tr.includes(s), `TR: ${s}`);
  for (const s of ['**15.4 kg**', '**7.3 kg**', '**0.52**', '**1.09**', 'RWL rises to 13.2 kg', 'LI falls to 0.61']) assert.ok(en.includes(s), `EN: ${s}`);
});

test('NIOSH: D sınırı 175 cm; dört NIOSH metni sınırı ve toparlanmayı yazar', () => {
  const g = { kg: 10, H: 30, V: 20, A: 0, F: 1, sure: 0, kavrama: 0 };
  assert.ok(H.niosh({ ...g, D: 175 }).rwl > 0); assert.equal(H.niosh({ ...g, D: 176 }).rwl, 0);
  const tr = readFileSync('src/pages/tr/rehber/niosh-kaldirma-denklemi.md', 'utf8'), en = readFileSync('src/pages/en/guides/niosh-lifting-equation.md', 'utf8');
  assert.match(tr, /D 175 cm/); assert.match(en, /D over 175 cm/); assert.match(tr, /1,2 katı toparlanma/); assert.match(en, /1\.2 times/);
  for (const m of [tr, en]) assert.ok(!/üçünü birden|three of them at once/.test(m));
  assert.ok(!/0,93/.test(tr + readFileSync('src/pages/tr/rehber/fine-kinney-risk-analizi.md', 'utf8')), 'iyileştirilmiş örnek her yerde 0,92');
});

test('REBA: arkaya eğilen boyun 2 puan (Hignett ve McAtamney 2000), orta ve yüksek riskin eylemi ayrı', () => {
  const tr = readFileSync('src/pages/tr/rehber/reba-nasil-hesaplanir.md', 'utf8'), en = readFileSync('src/pages/en/guides/reba-assessment.md', 'utf8'), js = readFileSync('public/js/hesaplayicilar.js', 'utf8');
  for (const m of [tr, js]) assert.match(m, /fazla öne ya da arkaya herhangi bir eğilme/);
  assert.match(en, /any extension/); assert.match(en, /\| 4–7 \| Medium \| Investigate; change needed \|/);
});

test('OEE ve FMEA rehberleri: örneklerin çarpımı tutar, aynı kontrol aynı puanı alır', () => {
  const oee = readFileSync('src/pages/tr/rehber/makine-durus-analizi-oee.md', 'utf8');
  assert.match(oee, /390 ÷ 450 = \*\*%86,7/); assert.match(oee, /320 ÷ 390 = \*\*%82,1/); yakin(390 / 450 * 320 / 390 * 156 / 160, 0.6933, 0.0001);
  const fmea = readFileSync('src/pages/tr/rehber/fmea-nedir.md', 'utf8'), puan = {};
  const satir = [...fmea.matchAll(/^\| [^|]+ \| [^|]+\((\d+)\) \| [^|]+\((\d+)\) \| ([^|(]+)\((\d+)\) \| \*\*(\d+)\*\* \|$/gm)];
  assert.equal(satir.length, 4);
  for (const [, s, o, k, d, rpn] of satir) { assert.equal(s * o * d, +rpn); assert.ok(!(k in puan) || puan[k] === d, k); puan[k] = d; }
  const arac = readFileSync('public/js/kalite-araclari.js', 'utf8');
  for (const [, , , k, d] of satir) assert.ok(arac.includes(`kontrol: '${k.trim()}', d: ${d}`), `araçtaki örnek rehberden farklı: ${k}`);
  for (const [, s, o, d, rpn] of fmea.matchAll(/\| (\d+) · (\d+) · (\d+) \| \*\*(\d+)\*\* \|/g)) assert.equal(s * o * d, +rpn);
});

test('Standart iş örneği: makine çalışırken paletin yanında iş yok, çevrim son adımda biter', () => {
  const m = readFileSync('src/pages/tr/rehber/standart-is-kombinasyon-tablosu.md', 'utf8').split('**Yeni düzen:**');
  const adim = (x) => [...x.matchAll(/^\| ([^|]+) \| (El işi|Yürüme|Makine|Bekleme) \| (\d+) \| (\d+) \|$/gm)].map((a) => ({ ad: a[1], tur: a[2], b: +a[3], s: +a[4] }));
  for (const [x, cevrim] of [[m[0], 107], [m[1], 82]]) {
    const a = adim(x), makine = a.find((y) => y.tur === 'Makine');
    assert.equal(Math.max(...a.map((y) => y.s)), cevrim); assert.ok(x.includes(`**${cevrim} sn**`));
    for (const y of a) if (/yapıştırma|çıkarma/.test(y.ad)) assert.ok(y.b >= makine.s, y.ad);
    assert.ok(a.some((y) => /çıkarma/.test(y.ad)));
  }
});

test('Aydınlatma: rehber örneği %88 ve U₀ 0,73; önlem sonrası yeterli; düzgünlük ve sınırlar', () => {
  const r = H.isik({ alan: 9, ort: 660, enaz: 480 });
  assert.equal(r.ref, 750); yakin(r.oran, 0.88, 0.001); yakin(r.u, 0.727, 0.001); assert.equal(r.uDusuk, false); assert.equal(r.duzey, 2);
  const s = H.isik({ alan: 9, ort: 790, enaz: 590 }); assert.equal(s.duzey, 1); yakin(s.u, 0.747, 0.001);
  assert.equal(H.isik({ alan: 9, ort: 750, enaz: 525 }).duzey, 1);         // tam sınır: %100 ve U₀ 0,70
  assert.equal(H.isik({ alan: 9, ort: 800, enaz: 400 }).duzey, 2);         // düzey yeterli, düzgünlük düşük
  assert.equal(H.isik({ alan: 4, ort: 140, enaz: 0 }).duzey, 4);          // 300 lx'in %47'si, en düşük girilmedi
  assert.equal(H.isik({ alan: 4, ort: 140, enaz: 0 }).u, null);
  assert.ok(H.isik({ alan: 8, ort: 400, enaz: 450 }).supheli);
  assert.equal(JSON.stringify(H.ISIK), "[[100,0.4],[100,0.4],[150,0.5],[200,0.4],[300,0.5],[200,0.4],[200,0.6],[300,0.6],[500,0.6],[750,0.7],[1000,0.7]]");
});
