// Dış kesinti izleme (worker/saglik.js) ve ortak hedef listesi (scripts/saglik-hedefler.mjs) testleri.
// Hata defteri: "Dış sağlık kontrolü bir gün hiç çalışmadı" (15 Aralık 2026).
// Çalıştırma: node --test scripts/saglik-hedefler.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { hedefleriKur, SABIT } from './saglik-hedefler.mjs';
import { izlenecekler, denetle, karar, issueDurumu } from '../worker/saglik.js';
import kok from '../worker/kok.js';

const PROJ = [
  { name: 'Arıza', url: 'https://ariza.ysfdurak.com/', isaret: 'Arıza', health: '/healthz' },
  { name: 'Site', url: 'https://ysfdurak.com/tr/projeler/x/', isaret: 'X' },
];

test('hedef listesi projelerden kurulur, sabit liste değişmez', () => {
  const h = hedefleriKur(PROJ);
  assert.ok(h.some((x) => x.url === 'https://ariza.ysfdurak.com/healthz' && x.icerik === 'ok'));
  assert.equal(SABIT.some((x) => 'host' in x), false, 'SABIT nesneleri kopyalanmadan değiştirilmiş');
});

test('Worker kendi adresini (ysfdurak.com) yoklamaz, sunucudaki uygulamaları yoklar', () => {
  const h = izlenecekler(PROJ);
  assert.equal(h.some((x) => x.host === 'ysfdurak.com'), false);
  assert.ok(h.some((x) => x.host === 'ariza.ysfdurak.com'));
  assert.ok(h.some((x) => x.url === 'https://app.ysfdurak.com/nobetci'), 'nöbetçi kalp atışı da izlenmeli');
});

const yanit = (durum, govde, url) => ({ status: durum, url, text: async () => govde });

test('521 veren adres düşmüş sayılır, tekrar denemede düzelen sayılmaz', async () => {
  const say = {};
  const getir = async (url) => {
    say[url] = (say[url] || 0) + 1;
    if (url.includes('ariza')) return yanit(521, '', url);
    if (url.includes('dalgali') && say[url] === 1) return yanit(502, '', url);
    return yanit(200, '<title>Arıza Dalgalı</title> ok', url);
  };
  const hedef = [
    { ad: 'A', url: 'https://ariza.ysfdurak.com/healthz', host: 'ariza.ysfdurak.com', icerik: 'ok' },
    { ad: 'D', url: 'https://dalgali.ysfdurak.com/', host: 'dalgali.ysfdurak.com', baslik: 'Dalgalı' },
  ];
  const s = await denetle(hedef, getir, async () => {});
  assert.deepEqual(s.filter((x) => !x.ok).map((x) => x.ad), ['A']);
  assert.match(s[0].neden, /521/);
  assert.equal(say['https://ariza.ysfdurak.com/healthz'], 3, 'düşen adres üç kez denenmeli');
});

test('alt istek bütçesi aşılmaz (ücretsiz plan: çalıştırma başına 50)', async () => {
  let n = 0;
  const getir = async (url) => { n++; return yanit(521, '', url); };
  const hedef = Array.from({ length: 30 }, (_, i) => ({ ad: `H${i}`, url: `https://h${i}.ysfdurak.com/`, host: `h${i}.ysfdurak.com` }));
  await denetle(hedef, getir, async () => {});
  assert.ok(n <= 42, `${n} istek`);
});

test('karar: aynı kesinti her 5 dakikada yeniden bildirilmez', () => {
  const govde = (u) => `<!-- dis-izleme:${JSON.stringify(u)} -->\nmetin`;
  assert.equal(karar(['a'], undefined), 'ac');
  assert.equal(karar(['a'], { body: govde(['a']) }), 'yok');
  assert.equal(karar(['b', 'a'], { body: govde(['a', 'b']) }), 'yok', 'sıra fark etmemeli');
  assert.equal(karar(['a', 'b'], { body: govde(['a']) }), 'guncelle');
  assert.equal(karar([], { body: govde(['a']) }), 'kapat');
  assert.equal(karar([], undefined), 'yok');
  assert.deepEqual(issueDurumu(govde(['x'])), ['x']);
  assert.equal(issueDurumu('<!-- saglik:https://x -->'), null, 'GitHub kontrolünün issue\'ları karışmamalı');
});

test('Worker zamanlayıcıya bağlı: scheduled var, wrangler.jsonc 5 dakikalık cron içerir', () => {
  assert.equal(typeof kok.scheduled, 'function');
  const w = readFileSync(new URL('../wrangler.jsonc', import.meta.url), 'utf8');
  assert.match(w, /"crons"\s*:\s*\[\s*"\*\/5 \* \* \* \*"\s*\]/);
});
