// node --test araclar/i18n/i18n.test.mjs — ortak anahtar tabanlı çevirinin kuralları
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const kod = readFileSync(new URL('./i18n.js', import.meta.url), 'utf8');
function yukle(katalog, dil = 'en') {
  const store = {};
  const g = {
    I18N_EN: katalog, URLSearchParams, URL, Intl, Set,
    localStorage: { setItem(k, v) { store[k] = v; }, getItem(k) { return store[k] ?? null; } },
    location: { search: '?lang=' + dil, href: 'http://x/?lang=' + dil },
    document: { documentElement: {}, readyState: 'loading', title: '', addEventListener() {}, querySelectorAll() { return []; } },
  };
  g.window = g;
  new Function('globalThis', 'window', kod.replace(/typeof globalThis !== 'undefined' \? globalThis : this/, 'globalThis'))(g, g);
  return g;
}

test('düz metin ve yer tutucu', () => {
  const g = yukle({ 'Kaydet': 'Save', '{0} ile {1} çakışıyor.': '{0} and {1} overlap.' });
  assert.equal(g.__('Kaydet'), 'Save');
  assert.equal(g.__('{0} ile {1} çakışıyor.', ['Raf', 'Koridor']), 'Raf and Koridor overlap.');
});

test('çoğul: 1 error / 2 errors; # sayı yerine geçer', () => {
  const g = yukle({ '{0} hata': '{0, plural, one {# error} other {# errors}}' });
  assert.equal(g.__('{0} hata', [1]), '1 error');
  assert.equal(g.__('{0} hata', [2]), '2 errors');
  assert.equal(g.__('{0} hata', ['0']), '0 errors');
});

test('Türkçe ondalık virgül İngilizcede noktaya, binlik dokunulmaz', () => {
  const g = yukle({ '{0} dk': '{0} min', '{0} m': '{0} m' });
  assert.equal(g.__('{0} dk', ['6,5']), '6.5 min');
  assert.equal(g.__('{0} m', ['106,909']), '106,909 m');
});

test('bağlam: aynı Türkçe metnin farklı çevirisi', () => {
  const g = yukle({ 'Kat': 'Floor', 'raf|Kat': 'Level' });
  assert.equal(g.__('Kat'), 'Floor');
  assert.equal(g.__c('raf', 'Kat'), 'Level');
});

test('katalogda olmayan metin Türkçe kalır ve eksik listesine düşer; Türkçe kipte katalog kullanılmaz', () => {
  const g = yukle({ 'Kaydet': 'Save' });
  assert.equal(g.__('Bilinmeyen metin'), 'Bilinmeyen metin');
  assert.deepEqual(g.i18nEksik(), ['Bilinmeyen metin']);
  const tr = yukle({ 'Kaydet': 'Save', '{0} adres': '{0} locations' }, 'tr');
  assert.equal(tr.__('Kaydet'), 'Kaydet');
  assert.equal(tr.__('{0} adres', ['6,5']), '6,5 adres');
});

test('nitelik için kaçış', () => {
  const g = yukle({ 'Ad': 'Name "x"' });
  assert.equal(g.__a('Ad'), 'Name &quot;x&quot;');
});

test('select', () => {
  const g = yukle({ 'Durum: {0}': 'Status: {0, select, approved {Approved} other {Draft}}' });
  assert.equal(g.__('Durum: {0}', ['approved']), 'Status: Approved');
  assert.equal(g.__('Durum: {0}', ['x']), 'Status: Draft');
});

test('çoğul # olmadan ve aynı sayı iki kez: "2 errors, 1 warning"', () => {
  const g = yukle({ '{0} hata, {1} uyarı': '{0} {0, plural, one {error} other {errors}}, {1} {1, plural, one {warning} other {warnings}}' });
  assert.equal(g.__('{0} hata, {1} uyarı', [2, 1]), '2 errors, 1 warning');
});

test('statik öğe: betik sayfa yüklenmeden __() ile yazdıysa ikinci kez çevrilmez', () => {
  const g = yukle({ 'Plan bekleniyor…': 'Waiting for the plan…', 'Hareketi durdur': 'Stop motion' });
  const oge = { textContent: g.__('Plan bekleniyor…'), nit: { 'aria-label': g.__('Hareketi durdur'), 'data-i18n-attr': 'aria-label' },
    hasAttribute(n) { return n === 'data-i18n' || n in this.nit; }, getAttribute(n) { return this.nit[n] ?? null; }, setAttribute(n, v) { this.nit[n] = v; } };
  g.document.querySelectorAll = () => [oge];
  g.i18nStatik(g.document);
  assert.equal(oge.textContent, 'Waiting for the plan…');
  assert.equal(oge.nit['aria-label'], 'Stop motion');
  assert.deepEqual(g.i18nEksik(), []);
});

test('sunucu: dil istek başına (I18N_DIL); katalog sonradan yüklenebilir; __v veri değeri', () => {
  const g = yukle({}, 'tr');
  delete g.window; // sunucuda pencere yok gibi davran: dil kancası belirler
  g.I18N_EN = { 'Kayıt bulunamadı.': 'Record not found.', '{0} kayıt': '{0, plural, one {# record} other {# records}}', 'Forklift arızası': 'Forklift failure' };
  let d = 'tr'; g.I18N_DIL = () => d;
  assert.equal(g.__('Kayıt bulunamadı.'), 'Kayıt bulunamadı.');
  d = 'en';
  assert.equal(g.__('Kayıt bulunamadı.'), 'Record not found.');
  assert.equal(g.__('{0} kayıt', [1]), '1 record');
  assert.equal(g.__('{0} kayıt', ['6,5']), '6.5 records');
  assert.equal(g.__v('Forklift arızası'), 'Forklift failure');
  assert.equal(g.__v('Kullanıcının yazdığı ad'), 'Kullanıcının yazdığı ad');
  assert.deepEqual(g.i18nEksik(), []);
});

test('__d: saklı Türkçe metin katalog deseniyle çevrilir; parçalar ve sayı ekleri de', () => {
  const g = yukle({ 'Roller atandı: {0}': 'Roles assigned: {0}', 'Çağrıların {0} {1} çözüyor': '{1} resolves {0} of calls',
    '{0} kayıt': '{0, plural, one {# record} other {# records}}', 'Yedek yok': 'No backup', '{0} dk': '{0} min' });
  assert.equal(g.__d('Roller atandı: Ali'), 'Roles assigned: Ali');
  assert.equal(g.__d("Çağrıların %67'sini Deniz Aksoy çözüyor"), 'Deniz Aksoy resolves 67% of calls');
  assert.equal(g.__d('Yedek yok'), 'No backup');
  assert.equal(g.__d('Kullanıcının kendi yazdığı çağrı metni'), 'Kullanıcının kendi yazdığı çağrı metni');
  assert.deepEqual(g.i18nSunucuEksik(), ['Kullanıcının kendi yazdığı çağrı metni']);
  assert.equal(g.__d('Already English'), 'Already English');
  assert.equal(g.__d('Yedek yok → Yedek yok (2/3)'), 'No backup → No backup (2/3)');
  assert.equal(g.__d(' Yedek yok'), ' No backup');
  assert.equal(g.__d('Yedek yok 37%'), 'No backup 37%');
  assert.equal(g.__d('Yedek yok ama var'), 'Yedek yok ama var');
  assert.equal(g.__d('2. Yedek yok'), '2. No backup');
  assert.equal(g.__d('Ali Yılmaz (Yedek yok)'), 'Ali Yılmaz (No backup)');
});

test('değer katalogda anahtarsa çevrilir; kelimeye yapışık yer tutucu desen olmaz', () => {
  const g = yukle({ '{0} çözüyor': '{0} resolves it', 'Sorter arızası': 'Sorter failure', '{0} çözüm{1}': '{0} resolutions{1}' });
  assert.equal(g.__('{0} çözüyor', ['Sorter arızası']), 'Sorter failure resolves it');
  assert.equal(g.__d('Konuyu bilen çözümü baştan yazar'), 'Konuyu bilen çözümü baştan yazar');
});

test('art arda eklenmiş cümleler ayrı ayrı çevrilir (Emanet: atama nedeni)', () => {
  const g = yukle({ 'İş yükü: {0} üzerinde {1} açık çağrı var; sıra beklemesin diye {2} seçildi.': 'Workload: {0} has {1} open calls; {2} was chosen.',
    'En benzer {0} geçmiş çağrının {1} tanesini o çözmüş.': '{1} of the {0} most similar past calls were resolved by them.' });
  g.dilSec && g.dilSec('en');
  assert.equal(g.__d('İş yükü: Selin Koç üzerinde 3 açık çağrı var; sıra beklemesin diye Onur Yıldız seçildi. En benzer 15 geçmiş çağrının 3 tanesini o çözmüş.'),
    'Workload: Selin Koç has 3 open calls; Onur Yıldız was chosen. 3 of the 15 most similar past calls were resolved by them.');
  assert.equal(g.__d('Kullanıcının yazdığı not. İkinci cümle.'), 'Kullanıcının yazdığı not. İkinci cümle.');
});

// Süre denemelerinin metinleri katalogdan üretilir: her kalıbın sabit sözleri istenen uzunluğa kadar yinelenir.
function* uzunMetinler(kat, n) {
  for (const k of Object.keys(kat)) {
    const P = k.split(/\{\d+\}/), tam = (s) => s.repeat(Math.ceil(n / s.length)).slice(0, n);
    for (const u of [...new Set(P.filter((x) => x.trim())), P.join('5')]) for (const [bas, son] of [['', ''], ['5', ''], ['', '5'], [P[0] + '5', P.at(-1)]]) yield bas + tam(u) + son;
    let ic = '5';
    while (ic.length < n) ic = P[0] + ic + P.slice(1).join('5') + (P.length < 2 ? ' ' : '');
    yield ic;
  }
}
const SURE_KAT = { '{0}: {1} ara {2} bul {3} cam {4} dur {5} ek.': '{5}: {4} ara {3} bul {2} cam {1} dur {0} ek.', '{0}. satır: {1}': 'Row {0}: {1}', '{0} saat': '{0} hours', 'Devir: {0}': 'Handover: {0}',
  '{0} ile {1} arasında olmalı.': '{0} must be between {1}.', '{0} · {1} için {2} gün': '{2} days for {0} · {1}', 'Seçilen kişi ({0})': 'Selected person ({0})', 'Dosya okunamadı.': 'Could not read the file.' };

test('__d: süre metnin uzunluğuyla patlamaz; tek satırda ve çok satırda', () => {
  const g = yukle(SURE_KAT), bas = performance.now();
  assert.equal(g.__d('1: 2 ara 3 bul 4 cam 5 dur 6 ek.'), '6: 5 ara 4 bul 3 cam 2 dur 1 ek.');
  for (const n of [400, 1900, 1e5]) for (const m of uzunMetinler(SURE_KAT, n)) for (const metin of [m, m.replace(/(.{60})/g, '$1\n')]) {
    const t = performance.now(); g.__d(metin);
    const d = performance.now() - t; assert.ok(d < 250, `${d.toFixed()} ms: ${n} harf`);
  }
  assert.ok(performance.now() - bas < 10_000);
});

test('__d: 2.000 harften uzun satır olduğu gibi döner; eksik listeleri sınırlıdır', () => {
  const g = yukle(SURE_KAT), [uzun] = uzunMetinler({ 'Devir: ş {0}': '' }, 2100);
  assert.equal(g.__d(uzun), uzun);
  g.__(uzun);
  for (let i = 0; i < 5200; i++) { g.__d('kullanıcı notu ' + i); g.__('kullanıcı notu ' + i); }
  assert.deepEqual([g.i18nSunucuEksik().length, g.i18nEksik().length], [5000, 5000]);
  assert.ok(!g.i18nEksik().includes(uzun));
});

test('__d: bir satırın toplam işi sınırlı; aşan satır çevrilmeden ve hep aynı biçimde döner', () => {
  const g = yukle(SURE_KAT), ic = (n) => { let m = '7'; for (let i = 0; i < n; i++) m += ' saat'; return m; };
  assert.equal(g.__d(ic(2)), '7 hours hours');
  assert.equal(g.__d(ic(300)), ic(300));
  g.__d(ic(20));
  assert.equal(g.__d(ic(300)), ic(300));
  // aşan satır öbürlerini etkilemez
  assert.equal(g.__d(`Dosya okunamadı.\n1. satır: ${ic(300)}\n2. satır: ${ic(1)}`), `Could not read the file.\n1. satır: ${ic(300)}\nRow 2: 7 hours`);
});

test('__d: çok satırlı hata iletisi satır satır, tam çevrilir; girinti ve boş satır korunur', () => {
  const g = yukle(SURE_KAT), satir = (n, f) => Array.from({ length: n }, (_, i) => f(i + 1)).join('\n');
  for (const n of [1, 20, 50, 150]) {
    assert.equal(g.__d('Dosya okunamadı.\n' + satir(n, (i) => `${i}. satır: Ali ile ${i} saat arasında olmalı.`)), 'Could not read the file.\n' + satir(n, (i) => `Row ${i}: Ali must be between ${i} hours.`), `${n} satır`);
  }
  assert.equal(g.__d('  Dosya okunamadı.\r\n\n\t5 saat\nserbest not'), '  Could not read the file.\r\n\n\t5 hours\nserbest not');
  // 200 satırdan sonrası ve toplam iş aşılınca kalanı özgün kalır, çevrilen satırlar kaybolmaz
  const l = g.__d(satir(260, (i) => `${i} saat`)).split('\n');
  assert.deepEqual([l.length, l[0], l[199], l[200], l[259]], [260, '1 hours', '200 hours', '201 saat', '260 saat']);
  const agir = satir(150, (i) => `${i}. satır: ${i}${' saat'.repeat(10)}`), c = g.__d(agir).split('\n');
  assert.match(c[0], /^Row 1: 1 hours/); assert.equal(c[149], agir.split('\n')[149]); assert.equal(c.length, 150);
});

test('__d: iki satırlı katalog iletisi bölünmez; başka iletinin içinde ve satır listesinde de', () => {
  const g = yukle({ ...SURE_KAT, 'Hesap açıldı\nŞifre gönderildi': 'Account unlocked\nPassword sent', 'Kişi bekledi.\n    {0}': 'The person waited.\n    {0}', 'Şifre gönderildi': 'WRONG' });
  assert.equal(g.__d('Hesap açıldı\nŞifre gönderildi'), 'Account unlocked\nPassword sent');
  assert.equal(g.__d('Kişi bekledi.\n    5 saat'), 'The person waited.\n    5 hours');
  assert.equal(g.__d('Devir: Hesap açıldı\nŞifre gönderildi\n3. satır: 5 saat'), 'Handover: Account unlocked\nPassword sent\nRow 3: 5 hours');
});

// 1 Ocak 2027: uzun kalıp önce denenince satır öneki ad sanılıyordu: "Shift Row 7: Q1: times …" (Arıza Defteri, Nabız, Emanet, Depo Karar Lab.)
const ONEK = { '{0}. satır: {1}': 'Row {0}: {1}', 'Satır {0}: {1}': 'Row {0}: {1}', '{0}. vardiya: saat SS:DD biçiminde olmalı.': 'Shift {0}: times must be HH:MM.',
  '{0} için geçersiz değer: {1}': 'Invalid value for {0}: {1}', '# Devir dosyası: {0}': '# Handover file: {0}', '#{0} numaralı çağrınız için: {1}': 'About your call #{0}: {1}',
  '{0} ile {1} arasında olmalı.': '{0} must be between {1}.', 'Konveyör': 'Conveyor', 'kayıt yok': 'no record' };
test('__d: satır öneki ad sanılmaz, iki noktalı ileti içeride de tam çevrilir', () => {
  const g = yukle(ONEK);
  assert.equal(g.__d('7. satır: Q1. vardiya: saat SS:DD biçiminde olmalı.'), 'Row 7: Shift Q1: times must be HH:MM.');
  assert.equal(g.__d('Satır 7: Ali için geçersiz değer: 55'), 'Row 7: Invalid value for Ali: 55');
  assert.equal(g.__d('# Devir dosyası: #12 numaralı çağrınız için: kayıt yok'), '# Handover file: About your call #12: no record');
  assert.equal(g.__d('Satır 2: Ali için geçersiz değer: 3. vardiya: saat SS:DD biçiminde olmalı.'), 'Row 2: Invalid value for Ali: Shift 3: times must be HH:MM.');
});
test('__d: eklenen değer bölünüp çevrilmez', () => {
  const g = yukle(ONEK);
  assert.equal(g.__d('Satır A: Hat 2: Konveyör'), 'Row A: Hat 2: Konveyör');
});
