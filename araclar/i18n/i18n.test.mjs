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
test('__d: çok bölünüşlü uzun metin süreyi patlatmaz', () => {
  const g = yukle(ONEK), t = Date.now();
  g.__d('Satır 2: '.repeat(200) + 'ışık'); g.__d('a ile b için geçersiz değer: '.repeat(60) + 'ç');
  assert.ok(Date.now() - t < 2000, `${Date.now() - t} ms`);
});
