import { test } from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import { mkdtempSync, mkdirSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { kaynak, farkli, koruma, PARCALAR } from './esitle.mjs';

class Kota extends Error { constructor() { super('dolu'); this.name = 'QuotaExceededError'; } }
function depoKur(sinir = Infinity) { const m = new Map(); return { m, sinir, getItem(k) { return m.has(k) ? m.get(k) : null; }, setItem(k, v) { let t = v.length; for (const [a, b] of m) if (a !== k) t += b.length; if (t > this.sinir) throw new Kota(); m.set(k, String(v)); } }; }
function pencere(depo, ek = {}) { const d = {}; const W = { localStorage: depo, addEventListener: (t, f) => { d[t] = f; }, Date, JSON, setTimeout, console, ...ek }; W.window = W; vm.createContext(W); vm.runInContext(kaynak('kesit-kayit.js') + kaynak('kesit-tekrar.js'), W); W.d = d; return W; }
const kur = (depo, ek) => { const W = pencere(depo, ek), uyari = []; return { W, uyari, k: W.KESIT_KAYIT.kur({ uygulama: 'x', anahtar: 'x-v1', uyar: (m, s) => uyari.push([m, s.neden]) }) }; };
const T = pencere(depoKur()).KESIT_TEKRAR, duz = (x) => JSON.parse(JSON.stringify(x));

test('kayıt: yazılan aynen durur, sonuç döner, uyarı çıkmaz', () => {
  const depo = depoKur(), { k, uyari } = kur(depo); const s = k.yaz('{"a":1}');
  assert.equal(s.tamam, true); assert.equal(depo.getItem('x-v1'), '{"a":1}'); assert.deepEqual(uyari, []); assert.equal(k.sorunlu(), false);
});
test('dolu depo: önce taslaklar bırakılır, ilerleme yazılır ve söylenir', () => {
  const depo = depoKur(200), { k, uyari } = kur(depo); const s = k.yaz(() => 'x'.repeat(500), () => 'ilerleme');
  assert.equal(s.tamam, true); assert.equal(s.taslaksiz, true); assert.equal(depo.getItem('x-v1'), 'ilerleme'); assert.match(uyari[0][0], /taslakların kaydedilmedi/); assert.equal(uyari.length, 1);
  k.yaz(() => 'x'.repeat(500), () => 'ilerleme2'); assert.equal(uyari.length, 1, 'aynı uyarı her kayıtta yinelenmez');
});
test('taslaksız da sığmazsa eski kayıt bozulmaz, kullanıcıya söylenir, yer açılınca düzelir', () => {
  const depo = depoKur(60), { k, uyari } = kur(depo); k.yaz('eski'); const s = k.yaz('x'.repeat(500), 'y'.repeat(400));
  assert.equal(s.tamam, false); assert.equal(s.neden, 'dolu'); assert.equal(depo.getItem('x-v1'), 'eski'); assert.equal(uyari.length, 1); assert.equal(k.sorunlu(), true);
  k.yaz('x'.repeat(500)); assert.equal(uyari.length, 1); depo.sinir = Infinity; assert.equal(k.yaz('yeni').tamam, true); assert.equal(k.sorunlu(), false);
  depo.sinir = 10; k.yaz('x'.repeat(500)); assert.equal(uyari.length, 2, 'yeniden bozulunca yeniden söylenir');
});
test('kapalı depo, okunamayan alan ve kilitli kayıt ayrı ayrı bildirilir', () => {
  const at = (e) => ({ getItem: () => null, setItem() { throw e; } });
  const g = new Error('x'); g.name = 'SecurityError'; assert.equal(kur(at(g)).k.yaz('a').neden, 'kapali');
  const h = kur(at(new Error('XP alanı okunamıyor.'))); assert.equal(h.k.yaz('a').neden, 'hata'); assert.match(h.uyari[0][0], /XP alanı/);
  const c = kur({ getItem: () => null, setItem: () => false }); assert.equal(c.k.yaz('a').neden, 'kilitli'); assert.equal(c.uyari.length, 0, 'kurtarma ekranı zaten açık');
});
test('öbür sekme: yalnız kendi anahtarı ve okunabilen kayıt gelir', () => {
  const { W, k } = kur(depoKur()), gelen = []; k.dinle((o) => gelen.push(o));
  for (const e of [{ key: 'y', newValue: '{"a":1}' }, { key: 'x-v1', newValue: 'bozuk{' }, { key: 'x-v1', newValue: '[1]' }, { key: 'x-v1', newValue: null }, { key: 'x-v1', newValue: '{"a":2}' }]) W.d.storage(e);
  assert.deepEqual(duz(gelen), [{ a: 2 }]);
});
test('kalıcı saklama yalnız kullanıcı dokununca ve bir kez istenir', async () => {
  let n = 0; const olay = {}, ek = { navigator: { storage: { persisted: async () => false, persist: async () => { n++; return true; } } }, document: { addEventListener: (t, f) => { olay[t] = f; } } };
  const { k } = kur(depoKur(), ek); k.yaz('a'); await 0; assert.equal(n, 0); olay.keydown(); olay.pointerup(); k.yaz('b'); await new Promise((r) => setTimeout(r, 5)); assert.equal(n, 1);
});
test('yedek hatırlatması: 30 gün dolunca, yedek alınınca ve ertelenince susar', () => {
  const depo = depoKur(), { k } = kur(depo), G = 864e5, t = Date.now(); assert.equal(k.gecikme(t), 0, 'kayıt yokken hatırlatma yok');
  k.yaz('a'); assert.equal(k.gecikme(t + 29 * G), 0); assert.equal(k.gecikme(t + 31 * G) >= 30, true);
  depo.setItem('kesit.yedek.x', JSON.stringify({ ilk: t, son: t + 20 * G })); assert.equal(k.gecikme(t + 45 * G), 0); assert.ok(k.gecikme(t + 51 * G));
  depo.setItem('kesit.yedek.x', JSON.stringify({ ilk: t, sus: t + 31 * G })); assert.equal(k.gecikme(t + 40 * G), 0); assert.ok(k.gecikme(t + 62 * G));
});
test('tekrar: 1-3-7-16-35, yanlış başa döner, son aralık sürer', () => {
  const rv = {}; assert.equal(T.ilk(rv, 'a', '2026-12-24'), true); assert.equal(rv.a.d, '2026-12-25'); assert.equal(T.ilk(rv, 'a', '2026-12-30'), false, 'ikinci çözüm tarihi değiştirmez');
  assert.deepEqual([1, 2, 3, 4, 5].map(() => T.isaretle(rv, 'a', true, '2026-12-25')), [3, 7, 16, 35, 35]); assert.equal(rv.a.d, '2027-01-29');
  assert.equal(T.isaretle(rv, 'a', false, '2027-01-29'), 1); assert.equal(rv.a.b, 0); assert.equal(rv.a.d, '2027-01-30'); assert.ok(rv.a.s > 1.7e12);
  assert.deepEqual(duz(T.bekleyen(rv, null, '2027-01-29')), []); assert.deepEqual(duz(T.bekleyen(rv, null, '2027-01-30')), ['a']); assert.deepEqual(duz(T.bekleyen(rv, () => false, '2027-01-30')), []);
});
test('gün yerel saate göre: Türkiye gece 01.00 UTC’de dündür; yaz saati geçişinde gün atlamaz', () => {
  const calis = (tz, js) => execFileSync(process.execPath, ['-e', kaynak('kesit-tekrar.js') + ';console.log(' + js + ')'], { env: { ...process.env, TZ: tz }, encoding: 'utf8' }).trim();
  assert.equal(calis('Europe/Istanbul', "KESIT_TEKRAR.gun(new Date('2026-12-24T22:00:00Z'))"), '2026-12-25');
  for (const tz of ['Europe/Berlin', 'America/New_York', 'Pacific/Auckland', 'America/Sao_Paulo']) assert.equal(calis(tz, "(()=>{let d='2026-01-01';for(let i=0;i<365;i++)d=KESIT_TEKRAR.ekle(d,1);return d})()"), '2027-01-01', tz);
});
test('önceden çözülmüş görevler günde ona bölünür; birleştirme son tekrarı seçer; bozuk kayıt girmez', () => {
  const rv = { k0: { b: 2, d: '2027-01-05' } }; assert.equal(T.dagit(rv, Array.from({ length: 25 }, (_, i) => 'k' + i), 10, '2026-12-24'), 24); assert.equal(rv.k0.b, 2); assert.equal(rv.k24.d, '2026-12-27');
  const a = { x: { b: 0, d: '2027-03-01' } }, b = { x: { b: 3, d: '2027-01-15', s: 5 }, y: { b: 0, d: '2026-12-26' } };
  assert.deepEqual(duz(T.birlestir(a, b)), duz(b)); assert.deepEqual(duz(T.birlestir(b, a)), duz(b));
  assert.deepEqual(duz(T.temizle({ x: { b: 99, d: '2026-12-30', z: 1 }, y: { b: 1, d: 'dün' }, w: { b: 1, d: '2026-12-30', s: 7 }, z: 5 })), { x: { b: 4, d: '2026-12-30' }, w: { b: 1, d: '2026-12-30', s: 7 } }); assert.deepEqual(duz(T.temizle([1])), {});
});
test('eşitleme: kopya aynıysa geçer, elle değişirse deponun testi durur', () => {
  const d = mkdtempSync(join(tmpdir(), 'kesit-')); mkdirSync(join(d, 'docs')); mkdirSync(join(d, 'tests'));
  assert.deepEqual(farkli(join(d, 'docs')), PARCALAR); for (const f of PARCALAR) writeFileSync(join(d, 'docs', f), kaynak(f)); writeFileSync(join(d, 'tests', 'k.cjs'), koruma('../docs'));
  assert.match(execFileSync(process.execPath, [join(d, 'tests', 'k.cjs')], { encoding: 'utf8' }), /aynı/); writeFileSync(join(d, 'docs', 'kesit-tekrar.js'), kaynak('kesit-tekrar.js').replace('16', '15'));
  assert.throws(() => execFileSync(process.execPath, [join(d, 'tests', 'k.cjs')], { stdio: 'pipe' })); assert.deepEqual(farkli(join(d, 'docs')), ['kesit-tekrar.js']);
});
