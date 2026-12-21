import { test } from 'node:test';
import assert from 'node:assert/strict';
import { ustUsteBasarisiz } from './is-izleme-kural.mjs';

const c = (gun, conclusion, status = 'completed') => ({ status, conclusion, created_at: `2026-12-${String(gun).padStart(2, '0')}T03:00:00Z`, html_url: `u${gun}` });

test('son üç çalışma başarısızsa uyarı verir (istatistik arşivi, 15-18 Aralık)', () => {
  const s = ustUsteBasarisiz([c(16, 'failure'), c(18, 'failure'), c(17, 'timed_out'), c(15, 'success')]);
  assert.equal(s.adet, 3);
  assert.equal(s.son, '2026-12-18T03:00:00Z');
  assert.equal(s.url, 'u18');
});

test('aradaki bir başarı ya da üçten az çalışma uyarı vermez', () => {
  assert.equal(ustUsteBasarisiz([c(18, 'failure'), c(17, 'success'), c(16, 'failure'), c(15, 'failure')]), null);
  assert.equal(ustUsteBasarisiz([c(18, 'failure'), c(17, 'failure')]), null);
  assert.equal(ustUsteBasarisiz([]), null);
});

test('iptal edilen, atlanan ve süren çalışma sayılmaz', () => {
  const s = ustUsteBasarisiz([c(19, null, 'in_progress'), c(18, 'cancelled'), c(17, 'failure'), c(16, 'skipped'), c(15, 'failure'), c(14, 'failure')]);
  assert.equal(s.ilk, '2026-12-14T03:00:00Z');
});

test('takvimde olmayan zamanlanmış iş bulunur, sağlık kontrolü bilerek dışarıda (21 Aralık 2026)', async () => {
  const { takvimOku, takvimdeYok } = await import('./is-izleme-kural.mjs');
  const t = takvimOku('# yorum\n43 0 * * *    istatistik  arsiv.yml   # gizli depo\n23 9 1 * *  kalkan durum.yml\n');
  assert.equal(takvimdeYok(t, 'istatistik', '.github/workflows/arsiv.yml'), false);
  assert.equal(takvimdeYok(t, 'zimmet', '.github/workflows/durum.yml'), true);
  assert.equal(takvimdeYok(t, 'ysfdurak.com', '.github/workflows/saglik-kontrolu.yml'), false);
});

test('gerçek takvim okunur ve istatistik arşivini içerir', async () => {
  const { readFileSync } = await import('node:fs');
  const { takvimOku } = await import('./is-izleme-kural.mjs');
  const t = takvimOku(readFileSync(new URL('../sunucu/tetik/takvim.txt', import.meta.url), 'utf8'));
  assert.ok(t.has('istatistik arsiv.yml'));
  assert.ok(t.has('zimmet durum.yml'));
});
