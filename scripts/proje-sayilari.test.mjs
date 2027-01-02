// node --test scripts/proje-sayilari.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { aciklamaFarki, birlestir, dosyaMetni, oku, supheli } from './proje-sayilari.mjs';
import { PROJE_SAYILARI } from '../src/data/proje-sayilari.mjs';
import { PROJECTS } from '../src/data/projects.ts';

test('artan sayı alınır; düşen ve %20 üstü artan eldekinde kalır, uyarı verir', () => {
  const e = { a: { kural: 100 } };
  assert.deepEqual(birlestir(e, { a: { kural: 120 } }).sonuc, { a: { kural: 120 } });
  for (const kotu of [99, 121, 0, '110', null, undefined, 110.5]) {
    const r = birlestir(e, { a: { kural: kotu } });
    assert.deepEqual(r.sonuc, e, String(kotu)); assert.equal(r.uyarilar.length, 1, String(kotu));
  }
});

test('--onayla şüpheli sayıyı geçirir ama sayı olmayanı geçirmez', () => {
  assert.equal(birlestir({ a: { k: 100 } }, { a: { k: 50 } }, { onayla: true }).sonuc.a.k, 50);
  assert.equal(birlestir({ a: { k: 100 } }, { a: { k: 'x' } }, { onayla: true }).sonuc.a.k, 100);
  assert.equal(supheli(8, 8), null);
});

test('okunamayan depo ötekileri etkilemez, sitede istenmeyen alan alınmaz', async () => {
  const gelen = await oku(['a', 'b', 'c'], async (u) => {
    if (u.includes('/a/')) return { ok: true, json: async () => ({ k: 11, fazla: 3 }) };
    if (u.includes('/b/')) return { ok: false };
    throw new Error('ağ');
  });
  const r = birlestir({ a: { k: 10 }, b: { k: 5 }, c: { k: 7 } }, gelen);
  assert.deepEqual(r.sonuc, { a: { k: 11 }, b: { k: 5 }, c: { k: 7 } });
  assert.equal(r.uyarilar.length, 2);
});

test('dosya üretilmiş biçimde; sitedeki metin sayıyı buradan alıyor, elle yazılmıyor', () => {
  assert.equal(readFileSync(new URL('../src/data/proje-sayilari.mjs', import.meta.url), 'utf8'), dosyaMetni(PROJE_SAYILARI));
  const sh = PROJECTS.find((p) => p.slug === 'sorgu-haritasi'), n = PROJE_SAYILARI['sorgu-haritasi'].sqlKural;
  assert.ok(sh.tr.solution.some((s) => s.startsWith(`${n} risk kuralı:`)));
  assert.ok(sh.en.solution.some((s) => s.startsWith(`${n} risk rules:`)));
  assert.doesNotMatch(readFileSync(new URL('../src/data/projects.ts', import.meta.url), 'utf8'), /\d+ risk (kuralı|rules):/);
});

test('GitHub açıklamasındaki eski ya da kaybolan sayı söylenir', () => {
  assert.equal(aciklamaFarki('sorgu-haritasi', 'lineage, 109 risk rules.', { sqlKural: 109 }), null);
  assert.match(aciklamaFarki('sorgu-haritasi', 'lineage, 38 risk rules.', { sqlKural: 109 }), /38 yazıyor, doğrusu 109/);
  for (const y of ['+100', '100+']) {
    for (const n of [100, 116, 199]) assert.equal(aciklamaFarki('sorgu-haritasi', `lineage, ${y} risk rules.`, { sqlKural: n }), null, `${y} ${n}`);
    for (const n of [99, 200]) assert.match(aciklamaFarki('sorgu-haritasi', `lineage, ${y} risk rules.`, { sqlKural: n }), /doğrusu/, `${y} ${n}`);
  }
  assert.match(aciklamaFarki('sorgu-haritasi', null, { sqlKural: 109 }), /bulunamadı/);
});

test('üretilen her sayı sitede kullanılıyor, Kesit ve Kıvılcım satırında elle sayı yok', () => {
  const ham = readFileSync(new URL('../src/data/projects.ts', import.meta.url), 'utf8');
  for (const [depo, alanlar] of Object.entries(PROJE_SAYILARI)) for (const alan of Object.keys(alanlar))
    assert.ok(ham.includes(`'${depo}', '${alan}'`) || ham.includes(`PROJE_SAYILARI['${depo}'].${alan}`), `${depo}.${alan} sitede geçmiyor`);
  assert.doesNotMatch(ham, /Kesit [\p{L} ]+: [\d.,]+ (ders|lessons|modülde)|\d+ (ders|lessons) (ve|and) \d/u);
  const metin = JSON.stringify(PROJECTS), s = PROJE_SAYILARI['kesit-sql'];
  assert.ok(metin.includes(`Kesit SQL: ${s.ders} ders ve ${s.alistirma.toLocaleString('tr-TR')} alıştırma`));
  assert.ok(metin.includes(`Kesit SQL: ${s.ders} lessons and ${s.alistirma.toLocaleString('en-US')} exercises`));
});
