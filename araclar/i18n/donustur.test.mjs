// node --test araclar/i18n/donustur.test.mjs — geçiş araçları (donustur.mjs, birlestir.mjs) geçici bir projede
// Önkoşul: (cd araclar/i18n && npm ci)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const BURA = path.dirname(new URL(import.meta.url).pathname);

function proje(kod, katalog = {}) {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), 'i18n-'));
  fs.mkdirSync(path.join(d, 'web'));
  fs.writeFileSync(path.join(d, 'web', 'app.js'), kod);
  fs.writeFileSync(path.join(d, 'web', 'i18n-en.js'), 'window.I18N_EN = ' + JSON.stringify(katalog) + ';\n');
  fs.writeFileSync(path.join(d, 'i18n.json'), JSON.stringify({ kaynaklar: ['web/app.js'], katalog: 'web/i18n-en.js', dokunma: ['SKU'] }));
  return d;
}
const calistir = (arac, d) => execFileSync(process.execPath, [path.join(BURA, arac), d], { encoding: 'utf8' });
const oku = (d) => fs.readFileSync(path.join(d, 'web', 'app.js'), 'utf8');
const katalog = (d) => { const t = fs.readFileSync(path.join(d, 'web', 'i18n-en.js'), 'utf8'); return JSON.parse(t.slice(t.indexOf('{'), t.lastIndexOf('}') + 1)); };

test('birleşen metin tek ileti; kod dizelerine dokunulmaz', () => {
  const d = proje(`var x = 'Toplam ' + n + ' adres seçildi';
if (mod === 'Kaydedilecek kayıt yok') y();
document.querySelector('.kart-baslik');
var o = { 'Plan adı girin': 1 };`);
  calistir('donustur.mjs', d);
  const k = oku(d);
  assert.match(k, /__\('Toplam \{0\} adres seçildi', \[n\]\)/);
  assert.match(k, /mod === 'Kaydedilecek kayıt yok'/);
  assert.match(k, /querySelector\('\.kart-baslik'\)/);
  assert.match(k, /\{ 'Plan adı girin': 1 \}/);
});

test('HTML dizesi: etiket kalır, metin ve nitelik sarılır; hücredeki tek kelime metindir, kısaltma değil', () => {
  const d = proje(`h = '<tr><th>Ad</th><th>SKU</th></tr><input placeholder="Plan adını yazın">';`);
  calistir('donustur.mjs', d);
  const k = oku(d);
  assert.match(k, /<th>' \+ __\('Ad'\) \+ '<\/th><th>SKU<\/th>/);
  assert.match(k, /placeholder="' \+ __a\('Plan adını yazın'\) \+ '"/);
});

test('katalog hiçbir zaman küçülmez; koddaki her ileti listelenir', () => {
  const d = proje(`x = __('Kaydet');`, { 'Kaydet': 'Save', 'Eski ileti': 'Old message' });
  calistir('donustur.mjs', d);
  const kat = katalog(d);
  assert.equal(kat['Kaydet'], 'Save');
  assert.equal(kat['Eski ileti'], 'Old message');
});

test('birleştirici: vurguyla bölünmüş cümle tek ileti, karşılık parçalardan kurulur', () => {
  const d = proje(`h = '<p>' + __('Önce') + ' <b>' + __('Kaydet') + '</b> ' + __('düğmesine basın.') + '</p>';`,
    { 'Önce': 'First press', 'Kaydet': 'Save', 'düğmesine basın.': '.' });
  calistir('birlestir.mjs', d);
  assert.match(oku(d), /__\('Önce \{0\}Kaydet\{1\} düğmesine basın\.', \['<b>', '<\/b>'\]\)/);
  assert.equal(katalog(d)['Önce {0}Kaydet{1} düğmesine basın.'], 'First press {0}Save{1} .');
});

test('sunucu dosyası: modül düzeyi metin __n() ile işaretlenir, işlev içindeki __()', () => {
  const d = proje(`const DURUM = 'Kayıt bekliyor';
function f(n) { return 'Toplam ' + n + ' kayıt bulundu'; }`);
  const a = JSON.parse(fs.readFileSync(path.join(d, 'i18n.json'), 'utf8')); a.sunucu_kaynaklar = ['web/app.js'];
  fs.writeFileSync(path.join(d, 'i18n.json'), JSON.stringify(a));
  calistir('donustur.mjs', d);
  const k = oku(d);
  assert.match(k, /const DURUM = __n\('Kayıt bekliyor'\)/);
  assert.match(k, /__\('Toplam \{0\} kayıt bulundu', \[n\]\)/);
});

test('return\'Metin\': sarılan ifade önündeki anahtar sözcüğe yapışmaz (Kıvılcım, 15 Aralık 2026)', () => {
  const d = proje(`function f(id){if(id==='a')return'{n} şerit · hız'.replace('{n}',3);return'Kısa tur 60 saniye'}`);
  calistir('donustur.mjs', d);
  const k = oku(d);
  assert.doesNotMatch(k, /return__/);
  assert.match(k, /return __\('Kısa tur 60 saniye'\)/);
  new Function(k);   // sözdizimi bozulmadı
});
