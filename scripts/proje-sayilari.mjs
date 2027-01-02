// Projelerin sitede yazan sayıları (ör. kural sayısı) projenin kendi deposundaki sayilar.json'dan gelir; o dosyayı projede kod üretir.
// Neden: Sorgu Haritası 109 kurala çıktığında sitede 95, GitHub profilinde 49 yazıyordu (1 Ocak 2027). Ayrıntı: docs/SAYILAR.md
//
//   node scripts/proje-sayilari.mjs --derleme   `npm run build` öncesi: CI'da (Cloudflare dahil) güncel sayıyı yazar, yerelde dokunmaz.
//                                               Ulaşılamayan ya da şüpheli sayıda eldeki kalır; derleme hiçbir durumda durmaz.
//   node scripts/proje-sayilari.mjs --yaz       src/data/proje-sayilari.mjs'i günceller (şüpheli sayı için --onayla)
//   node scripts/proje-sayilari.mjs --denetle   günlük iş: canlı site geride mi? Şüpheli ya da okunamayan sayıda kırmızı.
import { appendFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { PROJE_SAYILARI } from '../src/data/proje-sayilari.mjs';

const DOSYA = fileURLToPath(new URL('../src/data/proje-sayilari.mjs', import.meta.url));
const CANLI = 'https://ysfdurak.com/sayilar.json';
export const EN_COK_ARTIS = 0.2;

/** Düşen ya da %20'den çok artan sayı kendiliğinden yayınlanmaz: çoğunlukla sayma biçimi değişmiştir, insan bakar. */
export function supheli(eski, yeni) {
  if (!Number.isInteger(yeni) || yeni < 1) return 'sayı değil';
  if (yeni < eski) return `${eski} → ${yeni}: düştü`;
  if (yeni > eski * (1 + EN_COK_ARTIS)) return `${eski} → ${yeni}: %20'den çok arttı`;
  return null;
}

/** eldeki: {depo: {alan: sayı}}; gelen: aynı biçim, okunamayan depo null. Yalnız eldeki alanlar alınır. */
export function birlestir(eldeki, gelen, { onayla = false } = {}) {
  const sonuc = {}, uyarilar = [], degisen = [];
  for (const [depo, alanlar] of Object.entries(eldeki)) {
    sonuc[depo] = { ...alanlar };
    if (!gelen[depo]) { uyarilar.push(`${depo}: sayilar.json okunamadı, eldeki sayı kaldı`); continue; }
    for (const [alan, eski] of Object.entries(alanlar)) {
      const yeni = gelen[depo][alan];
      if (yeni === eski) continue;
      const neden = supheli(eski, yeni);
      if (neden === 'sayı değil' || (neden && !onayla)) { uyarilar.push(`${depo}.${alan}: ${neden}, eldeki sayı kaldı`); continue; }
      sonuc[depo][alan] = yeni;
      degisen.push(`${depo}.${alan}: ${eski} → ${yeni}`);
    }
  }
  return { sonuc, uyarilar, degisen };
}

export async function oku(depolar, getir = fetch) {
  const cift = await Promise.all(depolar.map(async (depo) => {
    try {
      const r = await getir(`https://raw.githubusercontent.com/ysfdurak/${depo}/main/sayilar.json`, { signal: AbortSignal.timeout(10_000) });
      const d = r.ok ? await r.json() : null;
      return [depo, d && typeof d === 'object' ? d : null];
    } catch { return [depo, null]; }
  }));
  return Object.fromEntries(cift);
}

export const dosyaMetni = (s) => `// ÜRETİLİR: node scripts/proje-sayilari.mjs --yaz. Elle değiştirme; kaynak her projenin sayilar.json'ı (docs/SAYILAR.md).
// Buradaki değer son bilinen sayıdır: Cloudflare derlemeden önce günceller, kaynağa ulaşamazsa bunu yayınlar.
export const PROJE_SAYILARI = ${JSON.stringify(s, null, 2)};
`;

// Deponun GitHub'daki kısa açıklaması dosya değil ayardır: iş akışı yazamaz, yalnız eskidiğini söyler (2 Ocak 2027: 109 iken 38 yazıyordu).
// "+100" ya da "100+" yuvarlak yazımdır: sayı 100'ün altına inmedikçe ve 200'e varmadıkça doğrudur, her sürümde elle değişmez.
export const ACIKLAMA = { 'sorgu-haritasi': { desen: /(\+?)(\d+)(\+?) risk rules/, alan: 'sqlKural' } };
export function aciklamaFarki(depo, metin, sayilar) {
  const { desen, alan } = ACIKLAMA[depo], m = desen.exec(metin ?? ''), sayi = sayilar[alan];
  if (!m) return `${depo}: GitHub açıklamasında sayı bulunamadı`;
  const yazan = Number(m[2]), yuvarlak = Boolean(m[1] || m[3]);
  const dogru = yuvarlak ? sayi >= yazan && sayi < yazan * 2 : sayi === yazan;
  return dogru ? null : `${depo}: GitHub açıklamasında ${m[1]}${yazan}${m[3]} yazıyor, doğrusu ${sayi} (depo sayfası → About → dişli)`;
}

async function calistir(kip) {
  const { sonuc, uyarilar, degisen } = birlestir(PROJE_SAYILARI, await oku(Object.keys(PROJE_SAYILARI)), { onayla: process.argv.includes('--onayla') });
  for (const d of degisen) console.log(`proje sayısı: ${d}`);
  for (const u of uyarilar) console.log(`::warning::${u}`);
  if (kip === 'denetle') {
    const r = await fetch(CANLI, { signal: AbortSignal.timeout(15_000) }).catch(() => null);
    const canli = r?.ok ? await r.json().catch(() => null) : null;
    if (!canli) console.log('::warning::canlı sayilar.json okunamadı');
    const geride = JSON.stringify(canli) !== JSON.stringify(sonuc);
    console.log(geride ? 'Canlı site geride: yeniden derlenmeli.' : 'Canlı site güncel.');
    if (process.env.GITHUB_OUTPUT) appendFileSync(process.env.GITHUB_OUTPUT, `geride=${geride}\n`);
    for (const depo of Object.keys(ACIKLAMA)) {
      const headers = process.env.GITHUB_TOKEN ? { authorization: `Bearer ${process.env.GITHUB_TOKEN}` } : {};
      const d = await fetch(`https://api.github.com/repos/ysfdurak/${depo}`, { headers, signal: AbortSignal.timeout(15_000) }).then((x) => (x.ok ? x.json() : null)).catch(() => null);
      const fark = d ? aciklamaFarki(depo, d.description, sonuc[depo]) : `${depo}: GitHub açıklaması okunamadı`;
      if (fark) { console.log(`::error::${fark}`); process.exitCode = 1; }
    }
    if (uyarilar.length) process.exitCode = 1;
  } else if (degisen.length) writeFileSync(DOSYA, dosyaMetni(sonuc));
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  if (process.argv.includes('--denetle')) await calistir('denetle');
  else if (process.argv.includes('--yaz') || (process.argv.includes('--derleme') && process.env.CI)) {
    // Derleme bu adım yüzünden durmasın: site eldeki sayıyla yayınlanır
    await calistir('yaz').catch((e) => { console.log(`::warning::proje sayıları güncellenemedi: ${e.message}`); if (!process.argv.includes('--derleme')) process.exitCode = 1; });
  }
}
