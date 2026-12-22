// ice-aktarma.mjs → ice-aktarma.klasik.cjs: modül yükleyemeyen sayfalar için aynı kodun klasik betik hali
// (çift tıklamayla açılan dosya, importScripts, tek dosyaya gömme). Tarayıcıda `IceAktarma`, Node'da ayrıca require().
// Kullanım: node sablonlar/ice-aktarma/klasik-uret.mjs   (paket değişince; test güncelliğini denetler)
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

export function uret(kod) {
  const adlar = [...kod.matchAll(/^export (?:const|function|class) ([A-Za-z_]\w*)/gm)].map(m => m[1]);
  const govde = kod.replace(/^export (?=(?:const|function|class) )/gm, '').replace('sablonlar/ice-aktarma/ice-aktarma.mjs', 'sablonlar/ice-aktarma/ice-aktarma.klasik.cjs');
  if (!adlar.length || /^\s*(export|import)\b/m.test(govde)) throw new Error('beklenmeyen export/import biçimi; üreticiyi güncelle');
  const [ilk, ...kalan] = govde.split('\n');
  return `${ilk}\n// ÜRETİLMİŞ DOSYA: klasik-uret.mjs, ice-aktarma.mjs'ten üretir; tek fark "export" yerine sondaki IceAktarma nesnesi.\n` +
    `(function (kok) {\n'use strict';\n${kalan.join('\n').trimEnd()}\n\nconst api = { ${adlar.join(', ')} };\nkok.IceAktarma = api;\n` +
    `if (typeof module === 'object' && module.exports) module.exports = api;\n})(globalThis);\n`;
}
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const y = a => new URL(a, import.meta.url);
  writeFileSync(y('./ice-aktarma.klasik.cjs'), uret(readFileSync(y('./ice-aktarma.mjs'), 'utf8')));
}
