// Hâkimiyet kitabındaki sorular konuyu bilmeden çözülemesin (23 Aralık 2026). Şans %25.
// Çeldiriciler tools/ogrenme-kitap.py'de seçilir; kırmızıysa sınır değil o seçim düzeltilir.
const assert = require('node:assert/strict'), path = require('node:path');
const { topla } = require('../sablonlar/soru-denetimi/topla.cjs'), { olc, yaz } = require('../sablonlar/soru-denetimi/kor-cozucu.cjs');
const S = topla([path.join(__dirname, '../docs/ogrenme/kitap/projeler.json')]);
assert(S.length >= 2500, 'yalnız ' + S.length + ' soru bulundu, denetim geçersiz');
const r = olc(S);
console.log(yaz('Hâkimiyet', r));
assert(r.kor <= 0.34, 'şıklar cevabı ele veriyor');
assert(r.enUzun <= 0.35 && r.enKisa <= 0.35, 'doğru şık boyundan anlaşılıyor');
// Yanlışlar doğruyla aynı türden olmalı ve bir cevap çok kez kullanılmamalı (23 Aralık 2026: "ne olmuştu?" sorusunda tanım şıkkı vardı).
const oldu = t => /^Ne oldu/.test(t), say = {};
const karisik = S.filter(x => x.o.some(t => oldu(t) !== oldu(x.o[x.a])));
assert.equal(karisik.length, 0, 'türü karışık şıklar: ' + karisik.slice(0, 5).map(x => x.q.slice(0, 60)).join(' | '));
for (const x of S) x.o.forEach((t, i) => { if (i !== x.a) say[t] = (say[t] || 0) + 1; });
const cok = Object.entries(say).filter(([, n]) => n > 8 * 1.5);
assert.equal(cok.length, 0, 'çok kullanılan yanlış: ' + cok.slice(0, 3).map(([t, n]) => n + ' × ' + t.slice(0, 60)).join(' | '));
assert(!S.some(x => x.o.includes('(komut bloğu)')), 'boş komut bloğu şık olarak görünüyor');
