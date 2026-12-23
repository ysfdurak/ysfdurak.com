// Hâkimiyet kitabındaki sorular konuyu bilmeden çözülemesin (23 Aralık 2026). Şans %25.
// Çeldiriciler tools/ogrenme-kitap.py'de seçilir; kırmızıysa sınır değil o seçim düzeltilir.
const assert = require('node:assert/strict'), path = require('node:path');
const { topla } = require('../sablonlar/soru-denetimi/topla.cjs'), { olc, yaz } = require('../sablonlar/soru-denetimi/kor-cozucu.cjs');
const S = topla([path.join(__dirname, '../docs/ogrenme/kitap/projeler.json')]);
assert(S.length >= 2500, 'yalnız ' + S.length + ' soru bulundu, denetim geçersiz');
const r = olc(S);
console.log(yaz('Hâkimiyet', r));
assert(r.kor <= 0.42, 'şıklar cevabı ele veriyor');
assert(r.enUzun <= 0.35 && r.enKisa <= 0.35, 'doğru şık boyundan anlaşılıyor');
