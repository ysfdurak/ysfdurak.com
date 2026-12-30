// Uygulamayı cihazına kuran kişi (30 Aralık 2026): kurulu uygulamanın açılışı görünüyor, kurulum anı görünmüyordu.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { PGlite } from '@electric-sql/pglite';
import { kur, olaylariYaz, projeOzeti, genelOzet, paylar } from '../src/depo.js';
import { anaSayfa } from '../src/yonetim.js';

test('kurulum adıyla görünür, kişi sayılır, "Bir işlem yaptı" adımına girmez', async () => {
  const db = new PGlite();
  const tuz = await kur(db);
  const gonder = (z, o, e) => olaylariYaz(db, tuz, { p: 'x', z, o, c: 'masaustu', d: 'tr', k: '', e });
  await gonder('ziyaretci-1', 'oturum-1', [{ a: 'oturum:basla' }, { a: 'ekran', s: 'ana' }, { a: 'pwa:kuruldu', s: 'ana' }]);
  await gonder('ziyaretci-1', 'oturum-2', [{ a: 'oturum:basla' }, { a: 'pwa:kuruldu' }]);
  await gonder('ziyaretci-2', 'oturum-3', [{ a: 'oturum:basla' }]);
  const s = await projeOzeti(db, 'x', 7, {});
  assert.deepEqual(s.olaylar, [{ olay: 'pwa:kuruldu', ad: 'Uygulamayı cihazına kurdu', kisi: 1, adet: 2 }]);
  assert.equal(s.huni.find((h) => h.adim === 'Bir işlem yaptı').kisi, 0);
  const g = await genelOzet(db, 7);
  assert.equal(g[0].kuran, 1);
  assert.match(anaSayfa({ x: { ad: 'X' } }, g, 7), />1 yeni kurulum</);
  assert.doesNotMatch(anaSayfa({ x: { ad: 'X' } }, [{ ...g[0], kuran: 0 }], 7), / yeni kurulum</);
  // Aynı kişinin üç açılışı ana listede bir kişidir.
  for (const o of ['k-1', 'k-2', 'k-3']) await olaylariYaz(db, tuz, { p: 'x', z: 'ziyaretci-9', o: 'oturum-' + o, c: 'mobil', d: 'tr', k: 'pwa', e: [{ a: 'oturum:basla' }] });
  assert.match(anaSayfa({ x: { ad: 'X' } }, await genelOzet(db, 7), 7), / · 1 kişi kurulu uygulamadan/);
  await db.close();
});

test('yalnız kurulu uygulamadan gelinen projede pay %0 · %0 değildir; paylar hep 100 eder', async () => {
  const db = new PGlite();
  const tuz = await kur(db);
  // Aynı kişi kurulu uygulamayı dar ve geniş pencerede açar: iki cihaz satırı, ama ana listede bir kişi.
  for (const [o, c] of [['o-1', 'masaustu'], ['o-2', 'masaustu'], ['o-3', 'mobil']]) {
    await olaylariYaz(db, tuz, { p: 'x', z: 'ziyaretci-1', o: 'oturum-' + o, c, d: 'tr', k: 'pwa', e: [{ a: 'oturum:basla' }] });
  }
  const g = await genelOzet(db, 7);
  assert.deepEqual(g[0].kanallar.map((k) => [k.kanal, k.payYuzde, k.kurulu.oturum]), [['mobil', 33, 1], ['masaustu', 67, 2]]);
  assert.match(anaSayfa({ x: { ad: 'X' } }, g, 7), /%33 · %67 · 1 kişi kurulu uygulamadan/);
  await db.close();
  for (const d of [[1, 7], [1, 1, 1], [3, 0], [5, 3, 200], [1, 199]]) assert.equal(paylar(d).reduce((t, n) => t + n, 0), 100, String(d));
  assert.deepEqual(paylar([0, 0]), [0, 0]);
});
