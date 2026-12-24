import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { KENDISI, ustUsteBasarisiz, ustUsteSorunu } from './is-izleme-kural.mjs';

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

test('izleme kendi kırmızı geçmişini bulgu saymaz, öteki işlerinkini sayar (23 Aralık 2026)', () => {
  const kirmizi = [c(23, 'failure'), c(22, 'failure'), c(21, 'failure')];
  assert.equal(ustUsteSorunu('ysfdurak.com', '.github/workflows/is-izleme.yml', kirmizi), null);
  assert.equal(ustUsteSorunu('ysfdurak.com', '.github/workflows/guvenlik-taramasi.yml', kirmizi).adet, 3);
  assert.equal(ustUsteSorunu('zimmet', '.github/workflows/is-izleme.yml', kirmizi).adet, 3);
  // Dosya adı değişirse istisna boşa düşer ve kilit geri gelir.
  assert.ok(existsSync(new URL(`../.github/workflows/${KENDISI.split(' ')[1]}`, import.meta.url)));
  // Betik istisnayı atlayan eski kuralı doğrudan çağırmaz.
  assert.doesNotMatch(readFileSync(new URL('./is-izleme.mjs', import.meta.url), 'utf8'), /ustUsteBasarisiz/);
});

test('ana dalda olmayan dosya "okunamadı" sayılmaz, kaynak dalındaki zamanlama görülür (23 Aralık 2026)', async () => {
  const { dosyaBul, takvimOku, takvimdeYok } = await import('./is-izleme-kural.mjs');
  const oku = (ana, kaynak) => async (_d, _y, dal) => (dal ? kaynak : ana);
  const y = '.github/workflows/durum.yml';
  assert.equal((await dosyaBul(oku({ a: 1 }, null), 'kalkan', y)).takvimAdi, 'kalkan');
  assert.equal((await dosyaBul(oku(null, null), 'durus-ergonomi', y)).yer, 'yok');
  assert.equal((await dosyaBul(oku(undefined, null), 'unite-atolyesi', y)).yer, 'okunamadi');
  assert.equal((await dosyaBul(oku(null, undefined), 'kesit-sql', y)).yer, 'okunamadi');
  const k = await dosyaBul(oku(null, { a: 1 }), 'kesit-sql', y);
  assert.equal(k.takvimAdi, 'kesit-sql@kaynak');
  // Ana daldaki satır kaynak dalındaki işi karşılamaz.
  assert.equal(takvimdeYok(takvimOku('23 9 1 * * kesit-sql durum.yml'), k.takvimAdi, y), true);
  assert.equal(takvimdeYok(takvimOku('23 9 1 * * kesit-sql@kaynak durum.yml'), k.takvimAdi, y), false);
});

test('takvimde olmayan zamanlanmış iş bulunur, sağlık kontrolü bilerek dışarıda (21 Aralık 2026)', async () => {
  const { takvimOku, takvimdeYok } = await import('./is-izleme-kural.mjs');
  const t = takvimOku('# yorum\n43 0 * * *    istatistik  arsiv.yml   # gizli depo\n23 9 1 * *  kalkan durum.yml\n');
  assert.equal(takvimdeYok(t, 'istatistik', '.github/workflows/arsiv.yml'), false);
  assert.equal(takvimdeYok(t, 'zimmet', '.github/workflows/durum.yml'), true);
  assert.equal(takvimdeYok(t, 'ysfdurak.com', '.github/workflows/saglik-kontrolu.yml'), false);
});

test('gerçek takvim okunur; istatistik arşivi takvimde değil, sunucuda koşar (24 Aralık 2026)', async () => {
  const { readFileSync } = await import('node:fs');
  const { takvimOku } = await import('./is-izleme-kural.mjs');
  const t = takvimOku(readFileSync(new URL('../sunucu/tetik/takvim.txt', import.meta.url), 'utf8'));
  assert.ok(!t.has('istatistik arsiv.yml'));
  assert.ok(t.has('zimmet durum.yml'));
});

test('sunucudaki istatistik arşivi 2 günden eskiyse sorun (24 Aralık 2026)', async () => {
  const { arsivBayatGun } = await import('./is-izleme-kural.mjs');
  const simdi = Date.parse('2026-12-26T09:00:00Z');
  assert.equal(arsivBayatGun('2026-12-25T21:50:00Z', simdi), 0);
  assert.ok(arsivBayatGun('2026-12-23T21:50:00Z', simdi) > 2);
  assert.equal(arsivBayatGun(undefined, simdi), Infinity);
});
