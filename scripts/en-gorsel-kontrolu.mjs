// İngilizce sayfada Türkçe görsel kalmasın (hata defteri: "İngilizce sitede Türkçe kart görselleri").
// Yalnız Türkçe olmayan (turkishOnly işaretsiz) her proje için:
//  1. Kart görseli: X-en.webp, X-tr.webp'nin bayt kopyası olamaz.
//  2. Ekran görüntüsü: srcEn ya da trOnly (İngilizce sayfada gizli) olmalı.
//  3. Video: srcEn olmalı; döngü videosunda srcEn yoksa İngilizce sayfada döngü gösterilmez (bilgi).
import { readFileSync, existsSync } from 'node:fs';
import { PROJECTS } from '../src/data/projects.ts';

const hatalar = [];
const oku = (p) => (existsSync(p) ? readFileSync(p) : null);
for (const p of PROJECTS) {
  if (p.turkishOnly) continue;
  const en = oku(`public/img/kart/${p.slug}-en.webp`);
  const tr = oku(`public/img/kart/${p.slug}-tr.webp`);
  if (!en) hatalar.push(`${p.slug}: kart/${p.slug}-en.webp yok`);
  else if (tr && en.equals(tr)) hatalar.push(`${p.slug}: kart -en görseli -tr'nin aynısı (Türkçe ekran)`);
  for (const sh of p.shots ?? []) {
    if (!sh.srcEn && !sh.trOnly) hatalar.push(`${p.slug}: ${sh.src} için srcEn ya da trOnly yok`);
    if (sh.srcEn && !existsSync(`public${sh.srcEn}`)) hatalar.push(`${p.slug}: ${sh.srcEn} dosyası yok`);
  }
  if (p.video && !p.video.srcEn) hatalar.push(`${p.slug}: tanıtım videosunun İngilizcesi (srcEn) yok`);
}
if (hatalar.length) {
  console.error('İngilizce sayfada Türkçe görsel:\n- ' + hatalar.join('\n- '));
  process.exit(1);
}
console.log(`İngilizce görseller tamam (${PROJECTS.filter((p) => !p.turkishOnly).length} proje).`);
