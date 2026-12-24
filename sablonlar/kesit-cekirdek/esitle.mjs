// Kesit ortak parçalarını uygulama deposuna kopyalar ve kopyayı koruyan testi yazar.
//   node esitle.mjs <parçaların duracağı klasör> <testin duracağı klasör>   örn. node esitle.mjs ../kesit-excel/docs ../kesit-excel/tests
//   node esitle.mjs --denetle <parçaların durduğu klasör…>                  kaynakla aynı mı (fark varsa çıkış 1)
// Depodaki test (kesit-cekirdek.cjs) kopyanın özetini bilir: biri kopyayı elle değiştirirse o deponun CI'ı durur.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, dirname, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const burasi = dirname(fileURLToPath(import.meta.url));
export const PARCALAR = ['kesit-kayit.js', 'kesit-tekrar.js'];
export const kaynak = (f) => readFileSync(join(burasi, f), 'utf8');
const ozet = (s) => createHash('sha256').update(s).digest('hex');
export const farkli = (klasor) => PARCALAR.filter((f) => !existsSync(join(klasor, f)) || readFileSync(join(klasor, f), 'utf8') !== kaynak(f));
export function koruma(yol) {
  return `// Kesit ortak parçaları (kesit-kayit.js, kesit-tekrar.js) beş depoda aynıdır. Bu dosyayı esitle.mjs yazar; elle değişmez.
// Kopya farklıysa: değişikliği ysfdurak.com/sablonlar/kesit-cekirdek/ içinde yap, sonra esitle.mjs'yi beş depoda çalıştır.
const { createHash } = require('node:crypto'), { readFileSync } = require('node:fs'), { join } = require('node:path');
const OZET = ${JSON.stringify(Object.fromEntries(PARCALAR.map((f) => [f, ozet(kaynak(f))])), null, 2)};
for (const [f, o] of Object.entries(OZET)) {
  const s = createHash('sha256').update(readFileSync(join(__dirname, ${JSON.stringify(yol)}, f))).digest('hex');
  if (s !== o) { console.error(f + ' ortak kaynaktan farklı: elle değiştirme, ysfdurak.com/sablonlar/kesit-cekirdek/ içinde değiştir.'); process.exit(1); }
}
console.log('Kesit ortak parçaları kaynakla aynı.');
`;
}
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const a = process.argv.slice(2);
  if (a[0] === '--denetle' && a.length > 1) {
    let hata = 0; for (const k of a.slice(1)) { const f = farkli(k); if (f.length) { hata = 1; console.error(`${k}: ${f.join(', ')} kaynaktan farklı`); } else console.log(`${k}: aynı`); }
    process.exit(hata);
  }
  if (a.length !== 2 || a[0].startsWith('--')) { console.error('Kullanım: node esitle.mjs <parça klasörü> <test klasörü>  |  --denetle <klasör…>'); process.exit(2); }
  for (const f of PARCALAR) writeFileSync(join(a[0], f), kaynak(f));
  writeFileSync(join(a[1], 'kesit-cekirdek.cjs'), koruma(relative(a[1], a[0]) || '.'));
  console.log(`${a[0]}: ${PARCALAR.join(', ')} yazıldı`);
}
