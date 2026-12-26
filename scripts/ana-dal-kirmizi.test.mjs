import { test } from 'node:test';
import assert from 'node:assert/strict';
import { kirmiziBulgu, satir, sirala } from './ana-dal-kirmizi-kural.mjs';

const SIMDI = Date.parse('2026-12-25T06:00:00Z');
const k = (zaman, conclusion, status = 'completed') => ({ status, conclusion, created_at: `2026-12-${zaman}:00Z`, html_url: zaman });

test('tek gecelik kırmızı ertesi sabah görülür (Aday Atölyesi yük testi, 25 Aralık 2026)', () => {
  const b = kirmiziBulgu([k('25T02:55', 'failure'), k('24T02:55', 'success')], SIMDI);
  assert.deepEqual([b.adet, b.yeni, b.sonraYesil], [1, true, false]);
});

test('asıl işi atlayan yedek koşunun yeşili gece kırmızısını örtmez', () => {
  const b = kirmiziBulgu([k('25T02:16', 'success'), k('24T22:10', 'failure'), k('23T22:10', 'success')], SIMDI);
  assert.equal(b.sonraYesil, true);
  assert.equal(b.url, '24T22:10');
});

test('düzelmiş eski kırmızı ve yeşil iş bulgu değildir', () => {
  assert.equal(kirmiziBulgu([k('25T02:00', 'success'), k('22T02:00', 'failure')], SIMDI), null);
  assert.equal(kirmiziBulgu([k('25T02:00', 'success')], SIMDI), null);
  assert.equal(kirmiziBulgu([], SIMDI), null);
});

test('haftalık iş günler sonra da kırmızıysa listede kalır; iptal, atlanan ve süren koşu sayılmaz', () => {
  const b = kirmiziBulgu([k('25T05:00', null, 'in_progress'), k('24T05:00', 'cancelled'), k('23T05:00', 'skipped'), k('19T05:00', 'timed_out'), k('12T05:00', 'failure'), k('05T05:00', 'success')], SIMDI);
  assert.deepEqual([b.adet, b.yeni, b.url], [2, false, '19T05:00']);
});

test('yeni olan üstte, satırda Türkiye saati ve dal yazar', () => {
  const b = sirala([{ depo: 'a', dal: 'main', ad: 'X', ...kirmiziBulgu([k('19T05:00', 'failure')], SIMDI) },
    { depo: 'kesit-sql', dal: 'kaynak', ad: 'Hoyrat', ...kirmiziBulgu([k('25T02:55', 'failure')], SIMDI) }]).map(satir);
  assert.match(b[0], /^- KIRMIZI kesit-sql@kaynak · Hoyrat · 25\.12.*05:55 \(YENİ\)/);
  assert.match(b[1], /^- KIRMIZI a · X .*\(süren\)/);
});
