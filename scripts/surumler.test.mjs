// node --test scripts/surumler.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { birlestir, dosyaMetni, kaynaklar, kiyasla, oku, OZEL, SURUMSUZ } from './surumler.mjs';
import { SURUMLER } from '../src/data/surumler.mjs';

const rota = JSON.parse(readFileSync(new URL('../src/data/rota.json', import.meta.url), 'utf8')).projeler;
const durum = (x) => `# Durum\n| **Sürüm** | ${x} |\n| **Test** | 9.9.9 |\n`;
const ver = (dosyalar) => async (u) => { const k = Object.keys(dosyalar).find((x) => u.includes(x)); return k ? { ok: true, text: async () => dosyalar[k] } : { ok: false, status: 404 }; };
const tek = async (id, repo, dosyalar) => (await oku(kaynaklar([{ id, repo: `ysfdurak/${repo}`, yayinda: true }]), ver(dosyalar)))[id];

test('DURUM.md satırının bilinen biçimleri okunur', async () => {
  for (const [metin, beklenen] of [['1.11.0', '1.11.0'], ['0.6.0. 0.6.0: kurumun saat dilimi', '0.6.0'], ['0.5.1 (29 Aralık 2026, CSV)', '0.5.1'], ['sürüm numarası yok, 2026.12.17', null]])
    assert.deepEqual(await tek('x', 'x', { '/x/': durum(metin) }), [{ surum: beklenen }], metin);
  assert.deepEqual(await tek('video-zaman-etudu', 'v', { '/v/': durum('tarayıcı 1.16.0 · 2.11.0 (Windows)') }), [{ ad: OZEL['video-zaman-etudu'][0].ad, surum: '1.16.0' }, { ad: OZEL['video-zaman-etudu'][1].ad, surum: '2.11.0' }]);
  assert.equal((await tek('durus', 'd', { '/d/HEAD/RELEASE_NOTES.md': '# Duruş\n\n# 2027-01-01 (web ve masaüstü 2.0.35) · x\n# 2026 (web ve masaüstü 2.0.34)' }))[0].surum, '2.0.35');
  assert.deepEqual((await tek('tpm-ariza-defteri', 'nabiz', { '/nabiz/': durum('0.6.0'), '/ariza-defteri/': durum('0.9.0') })).map((x) => x.surum), ['0.6.0', '0.9.0']);
});

test('düşen ya da okunamayan sürümde eldeki kalır ve uyarı verir; ilerleyen alınır', () => {
  const e = { a: [{ surum: '1.9.0' }] };
  assert.deepEqual(birlestir(e, { a: [{ surum: '1.10.0' }] }).sonuc, { a: [{ surum: '1.10.0' }] });
  for (const s of ['1.8.9', null]) { const r = birlestir(e, { a: [{ surum: s }] }); assert.deepEqual(r.sonuc, e); assert.equal(r.uyarilar.length, 1); }
  assert.equal(birlestir(e, { a: [{ surum: '1.8.9' }] }, { onayla: true }).sonuc.a[0].surum, '1.8.9');
  assert.ok(kiyasla('1.10.0', '1.9.9') > 0); assert.equal(kiyasla('1.2', '1.2.0'), 0);
});

test('ağ hatası derlemeyi durdurmaz: okunamayan kaynak null döner', async () => {
  const r = await oku(kaynaklar([{ id: 'a', repo: 'ysfdurak/a', yayinda: true }]), async () => { throw new Error('ağ'); });
  assert.deepEqual(r, { a: [{ surum: null }] });
});

test('gizli kayıt ve deposu yazılmamış pilot yayınlanmaz; her görünür açık depolu kaydın sürümü var', () => {
  assert.deepEqual(kaynaklar([{ id: 'a', repo: 'ysfdurak/a', yayinda: false }, { id: 'b', yayinda: true }]), {});
  for (const p of rota.filter((x) => x.yayinda && x.repo && !SURUMSUZ.includes(x.id))) assert.ok(SURUMLER[p.id]?.length, p.id);
  for (const id of Object.keys(SURUMLER)) assert.ok(rota.some((p) => p.id === id && p.yayinda), id);
});

test('dosya üretilmiş biçimde; notlarda elle yazılmış sürüm yok', () => {
  assert.equal(readFileSync(new URL('../src/data/surumler.mjs', import.meta.url), 'utf8'), dosyaMetni(SURUMLER));
  for (const p of rota) for (const l of ['tr', 'en']) assert.doesNotMatch(p.durum_notu[l], /(?<![\d.])\d+\.\d+\.\d+/, `${p.id}.${l}: sürümü "not_surumu"na yaz`);
});
