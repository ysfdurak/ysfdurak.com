// Proje durum kartları (denetim GH-037): her projenin durumu var mı, doğrulama tarihi eskimiş mi, kanıt adresi düzgün mü?
// Kullanım: node scripts/durum-kontrolu.mjs [--gun 120]
import { readFileSync } from 'node:fs';
const gunSiniri = Number(process.argv[process.argv.indexOf('--gun') + 1]) || 120;
const projeler = readFileSync('src/data/projects.ts', 'utf8');
const durum = readFileSync('src/data/durum.ts', 'utf8');
const guvence = readFileSync('src/data/guvence.ts', 'utf8');
const sluglar = [...projeler.matchAll(/^    slug: '([^']+)'/gm)].map((m) => m[1]);
const tarih = durum.match(/const DENETIM = '(\d{4}-\d{2}-\d{2})'/)?.[1];
const hata = [];
for (const s of sluglar) {
  const re = new RegExp(`^  (?:'${s}'|${s}): \\{(.*)$`, 'm');
  const satir = durum.match(re)?.[1];
  if (!new RegExp(`^  (?:'${s}'|${s}): \\{$`, 'm').test(guvence)) hata.push(`${s}: güvence kaydı yok (src/data/guvence.ts)`);
  if (!satir) { hata.push(`${s}: durum kaydı yok (src/data/durum.ts)`); continue; }
  const d = satir.match(/dogrulama: (?:'(\d{4}-\d{2}-\d{2})'|DENETIM)/);
  const gun = d ? d[1] || tarih : null;
  if (!gun) hata.push(`${s}: dogrulama tarihi yok`);
  else {
    const yas = (Date.now() - Date.parse(gun + 'T00:00:00Z')) / 864e5;
    if (yas > gunSiniri) hata.push(`${s}: son doğrulama ${gun} (${Math.round(yas)} gün önce) > ${gunSiniri} gün: yeniden doğrula, tarihi güncelle`);
    if (yas < -1) hata.push(`${s}: doğrulama tarihi gelecekte (${gun})`);
  }
  if (!/sinir: \{ tr: '.{10,}/.test(satir)) hata.push(`${s}: bilinen sınır metni yok ya da çok kısa`);
  if (!/kanit: (?:CI\('[^']+'\)|\{ url: (?:GH \+ |')https?:?)/.test(satir) && !/kanit: \{ url: GH \+/.test(satir)) hata.push(`${s}: kanıt bağlantısı yok`);
}
console.log(`${sluglar.length} proje durum kartı denetlendi (eşik ${gunSiniri} gün).`);
for (const h of hata) console.log('HATA:', h);
process.exit(hata.length ? 1 : 0);
