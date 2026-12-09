// Ortak çevirmenin kuralları (node --test araclar/ceviri/ceviri.test.mjs). Her vaka gerçek bir projede görülen metindir.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const kod = readFileSync(new URL('./ceviri.js', import.meta.url), 'utf8');
function yukle(sozluk) {
  const g = { CEVIRI_EN: sozluk, location: { search: '?lang=en', href: 'http://x/?lang=en' } };
  g.localStorage = { setItem() {}, getItem() { return null; } };
  g.document = { documentElement: {}, readyState: 'loading', title: '', addEventListener() {} };
  g.MutationObserver = class { observe() {} };
  g.URLSearchParams = URLSearchParams;
  new Function('window', 'document', 'location', 'localStorage', 'MutationObserver', kod)(g, g.document, g.location, g.localStorage, g.MutationObserver);
  return g;
}
const S = {
  'Kaydet': 'Save', '{0}. vardiya': 'shift {0}', '{0} gerekir': '{0} required', 'Kişi': 'Person', 'Çalışan': 'Worker',
  'Konveyör hattı': 'Conveyor line', 'Streç makinesi': 'Stretch wrapper', '{0} için aralık uzatılabilir.': 'The interval for {0} can be extended.',
  '{0} {1}. adımda': '{0} at step {1}', 'Duruş': 'Downtime', '(%{0} az)': '({0}% less)', '{0} → {1}{2}.': '{0} → {1}{2}.',
  'Bakım gecikti.': 'Maintenance overdue.', 'İki cümle. Tek anahtar.': 'Two sentences. One key.', 'Güvenilirlik: {0}. {1}': 'Reliability: {0}. {1}',
  'aşınma': 'wear-out', '@dokunma': ['^[A-ZÇĞİÖŞÜ][a-zçğıöşü]+ [A-ZÇĞİÖŞÜ][a-zçğıöşü]+$'],
};

test('tam eşleşme ve boşluk korunur', () => { assert.equal(yukle(S).T('  Kaydet '), '  Save '); });
test('kişi adı · numara · vardiya: desen bütünü yutmaz', () => {
  assert.equal(yukle(S).T('Ayşe Koç · 10101 · 1. vardiya'), 'Ayşe Koç · 10101 · shift 1');
});
test('sondaki ayırıcı ve parantezli ek', () => {
  const w = yukle(S);
  assert.equal(w.T('Ali Yılmaz (Çalışan)'), 'Ali Yılmaz (Worker)');
  assert.equal(w.T('21.11 10:00 · Kaydet ·'), '21.11 10:00 · Save ·');
});
test('küçük harfli liste ve "ve"', () => {
  assert.equal(yukle(S).T('Forklift, konveyör hattı ve streç makinesi için aralık uzatılabilir.').startsWith('The interval for'), false);
  assert.equal(yukle({ ...S, Forklift: 'Forklift' }).T('Forklift, konveyör hattı ve streç makinesi için aralık uzatılabilir.'),
    'The interval for Forklift, conveyor line and stretch wrapper can be extended.');
});
test('açgözlü desen: çok kelimeli ilk yer tutucu', () => {
  assert.equal(yukle(S).T('Konveyör hattı 2. adımda'), 'Conveyor line at step 2');
});
test('yan yana yer tutucu: sayı + parantezli ek', () => { assert.equal(yukle(S).T('6.7 → 4.3 (%37 az).'), '6.7 → 4.3 (37% less).'); });
test('birimler ve yüzde', () => {
  const w = yukle(S);
  assert.equal(w.T('Duruş: 26 sa'), 'Downtime: 26 h');
  assert.equal(w.T('%99.8'), '99.8%');
});
test('cümle öbekleri: iki cümlelik anahtar bölünmez', () => {
  assert.equal(yukle(S).T('İki cümle. Tek anahtar. Bakım gecikti.'), 'Two sentences. One key. Maintenance overdue.');
});
test('sondaki yer tutucu cümle taşıyabilir', () => {
  assert.equal(yukle(S).T('Güvenilirlik: aşınma. Bakım gecikti.'), 'Reliability: wear-out. Maintenance overdue.');
});
test('çevrilemeyen Türkçe parça deseni geçersiz kılar ve eksik listesine düşer', () => {
  const w = yukle(S);
  assert.equal(w.T('Hız 2. adımda değil'), 'Hız 2. adımda değil');
  assert.ok(w.ceviriEksik().includes('Hız 2. adımda değil'));
  assert.equal(w.T('kaynak 3. adımda'), 'kaynak 3. adımda', 'Türkçe harfsiz kelime de çevrilmeden geçemez');
});
test('Türkçe sayı eki ve sözcük sözcük kısa metin', () => {
  const w = yukle({ ...S, 'Çağrıların {0} {1} çözüyor': '{1} resolves {0} of the calls', Kas: 'Nov' });
  assert.equal(w.T("Çağrıların %97'sini Elif Kaya çözüyor"), 'Elif Kaya resolves 97% of the calls');
  assert.equal(w.T('11 Kas'), '11 Nov');
});
test('tırnak içi kullanıcı metni, İngilizce tarih, &amp; anahtarı', () => {
  const w = yukle({ ...S, 'Vaka #{0}: “{1}” → {2}': 'Case #{0}: “{1}” → {2}', 'Ev &amp; Yaşam': 'Home &amp; Living' });
  assert.equal(w.T('Vaka #5: “Yazıcı bozuk” → Kaydet'), 'Case #5: “Yazıcı bozuk” → Save');
  assert.equal(w.T('Mon 1 Feb'), 'Mon 1 Feb');
  assert.deepEqual(w.ceviriEksik(), []);
  assert.equal(w.T('Ev & Yaşam'), 'Home & Living');
});
test('Türkçe kipte hiçbir şeye dokunmaz', () => {
  const g = { CEVIRI_EN: S, location: { search: '' } };
  g.localStorage = { setItem() {}, getItem() { return null; } };
  g.document = { documentElement: {}, readyState: 'complete', title: '' };
  new Function('window', 'document', 'location', 'localStorage', kod)(g, g.document, g.location, g.localStorage);
  assert.equal(g.DIL, 'tr');
  assert.equal(g.T('Kaydet'), 'Kaydet');
});

// Basit öğe taklidi: tagName, nitelikler, ebeveyn
function oge(tagName, nitelikler = {}, ebeveyn = null) {
  const n = { ...nitelikler };
  return { nodeType: 1, tagName, parentNode: ebeveyn, isContentEditable: false, type: n.type || '',
    getAttribute: (k) => (k in n ? n[k] : null), setAttribute: (k, v) => { n[k] = v; }, nit: n };
}
test('metin kutusu: içerik atlanır, kendi placeholder ve aria-label metni çevrilir (Diyalog, Aralık 2026)', () => {
  const w = yukle({ 'Sorunu yaz…': 'Type your question…', 'Soru': 'Question' });
  const govde = oge('BODY');
  const kutu = oge('TEXTAREA', { placeholder: 'Sorunu yaz…', 'aria-label': 'Soru' }, govde);
  w.__ceviriDom.oge(kutu);
  assert.equal(kutu.nit.placeholder, 'Type your question…');
  assert.equal(kutu.nit['aria-label'], 'Question');
  assert.equal(w.__ceviriDom.atla(kutu), true, 'kutunun içeriği (kullanıcı metni) yine atlanır');
  const kapali = oge('TEXTAREA', { placeholder: 'Sorunu yaz…' }, oge('DIV', { translate: 'no' }, govde));
  w.__ceviriDom.oge(kapali);
  assert.equal(kapali.nit.placeholder, 'Sorunu yaz…', 'translate="no" ata öğede hâlâ geçerli');
});
test('noscript içi çevrilmez ve eksik listesine düşmez (betik açıkken ham HTML metnidir)', () => {
  const w = yukle({});
  const ns = oge('NOSCRIPT', {}, oge('BODY'));
  const metin = { nodeType: 3, parentNode: ns, nodeValue: '<p class="x">JavaScript açık olmalı.</p>' };
  w.__ceviriDom.metinDugumu(metin);
  assert.equal(metin.nodeValue, '<p class="x">JavaScript açık olmalı.</p>');
  assert.deepEqual(w.ceviriEksik(), []);
});

test('çevirmenin ürettiği metin başka metnin içinde çevrilmiş sayılır (WDL senaryo adı, Aralık 2026)', () => {
  const g = yukle({ 'Artımlı {0} hareket': 'Incremental {0} moves', 'Senaryo: {0}': 'Scenario: {0}', 'Senaryo kaydedildi: {0}.': 'Scenario saved: {0}.' });
  const ad = g.T('Artımlı 50 hareket');
  assert.equal(ad, 'Incremental 50 moves');
  assert.equal(g.T('Senaryo: ' + ad), 'Scenario: Incremental 50 moves');
  assert.equal(g.T('Senaryo kaydedildi: ' + ad + '.'), 'Scenario saved: Incremental 50 moves.');
  assert.deepEqual(g.ceviriEksik(), []);
});

test('birimden önce Türkçe ondalık virgül noktaya döner; binlik ayırıcıya dokunulmaz (WDL, Aralık 2026)', () => {
  const g = yukle({});
  assert.equal(g.T('6,5 dk'), '6.5 min');
  assert.equal(g.T('1,25 sa'), '1.25 h');
  assert.equal(g.T('%12,5'), '12.5%');
  assert.equal(g.T('106,909 m'), '106,909 m');
});
