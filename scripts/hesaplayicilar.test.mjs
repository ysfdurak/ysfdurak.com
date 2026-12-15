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
  yakin(r.wbgt, 29.6, 0.001); yakin(r.ref, 26.6, 0.05); assert.equal(r.duzey, 4);
  yakin(H.wbgt({ gunes: 1, tnw: 26, tg: 38, ta: 33, M: 300, alisik: 0 }).wbgt, 29.1, 0.001);
  yakin(H.wbgt({ gunes: 0, tnw: 26, tg: 38, ta: 33, M: 300, alisik: 0 }).ref, 25.0, 0.05);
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
