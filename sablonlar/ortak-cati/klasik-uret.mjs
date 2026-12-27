// arayuz.mjs, zaman.mjs, metin.mjs, saat-dilimi.mjs → *.klasik.cjs: modül yükleyemeyen sayfalar için aynı kodun klasik betik hali.
// Tarayıcıda OrtakArayuz, OrtakZaman, OrtakMetin, OrtakSaat; Node'da ayrıca require(). Kullanım: node sablonlar/ortak-cati/klasik-uret.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

export const KLASIK = { arayuz: 'OrtakArayuz', zaman: 'OrtakZaman', metin: 'OrtakMetin', 'saat-dilimi': 'OrtakSaat' };
export function uret(ad, kod) {
  const adlar = [...kod.matchAll(/^export (?:const|function|class) ([A-Za-z_]\w*)/gm)].map(m => m[1]);
  const govde = kod.replace(/^export (?=(?:const|function|class) )/gm, '').replace(`sablonlar/ortak-cati/${ad}.mjs`, `sablonlar/ortak-cati/${ad}.klasik.cjs`);
  if (!adlar.length || /^\s*(export|import)\b/m.test(govde)) throw new Error(`${ad}: beklenmeyen export/import biçimi; üreticiyi güncelle`);
  const [ilk, ...kalan] = govde.split('\n');
  return `${ilk}\n// ÜRETİLMİŞ DOSYA: klasik-uret.mjs, ${ad}.mjs'ten üretir; tek fark "export" yerine sondaki ${KLASIK[ad]} nesnesi.\n` +
    `(function (kok) {\n'use strict';\n${kalan.join('\n').trimEnd()}\n\nconst api = { ${adlar.join(', ')} };\nkok.${KLASIK[ad]} = api;\n` +
    `if (typeof module === 'object' && module.exports) module.exports = api;\n})(globalThis);\n`;
}
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  for (const ad of Object.keys(KLASIK)) writeFileSync(new URL(`./${ad}.klasik.cjs`, import.meta.url), uret(ad, readFileSync(new URL(`./${ad}.mjs`, import.meta.url), 'utf8')));
}
