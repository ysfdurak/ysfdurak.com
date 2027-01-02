// Rota ve Yenilikler'de yazan sürüm numarası projenin kendi deposundan gelir; rota.json'a elle sürüm yazılmaz.
// Neden: 2 Ocak 2027'de 14 kaydın 13'ünde eski sürüm yazıyordu (Measure Sieve 1.4.4, gerçekte 1.11.0). Ayrıntı: docs/SAYILAR.md
// Kaynak: deponun DURUM.md dosyasındaki "Sürüm" satırı (projenin kendi testi sürümle aynı olmasını denetler). İstisnalar OZEL'de.
//
//   node scripts/surumler.mjs --derleme   `npm run build` öncesi: CI'da (Cloudflare dahil) günceller, yerelde dokunmaz; derlemeyi durdurmaz.
//   node scripts/surumler.mjs --yaz       src/data/surumler.mjs'i günceller (düşen sürüm için --onayla)
//   node scripts/surumler.mjs --denetle   günlük iş: canlı site geride mi? Düşen ya da okunamayan sürümde kırmızı.
import { appendFileSync, readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { SURUMLER } from '../src/data/surumler.mjs';

const DOSYA = fileURLToPath(new URL('../src/data/surumler.mjs', import.meta.url));
const CANLI = 'https://ysfdurak.com/surumler.json';
const SAYI = String.raw`(\d+\.\d+(?:\.\d+)?)`;
const DURUM_SATIRI = new RegExp(String.raw`^\|\s*\*\*Sürüm\*\*\s*\|\s*v?${SAYI}`, 'm');
const ayni = (ad) => ({ tr: ad, en: ad });

/** Tek satırdan okunmayan kayıtlar. */
export const OZEL = {
  'video-zaman-etudu': [
    { ad: { tr: 'Tarayıcı', en: 'Browser' }, desen: new RegExp(String.raw`^\|\s*\*\*Sürüm\*\*.*?tarayıcı ${SAYI}`, 'm') },
    { ad: ayni('Windows'), desen: new RegExp(String.raw`^\|\s*\*\*Sürüm\*\*.*?${SAYI} \(Windows\)`, 'm') },
  ],
  durus: [{ ad: ayni('Windows'), dosya: 'RELEASE_NOTES.md', desen: new RegExp(String.raw`^#+ .*masaüstü ${SAYI}`, 'm') }],
  'tpm-ariza-defteri': [{ ad: ayni('Nabız') }, { ad: ayni('Arıza Defteri'), depo: 'ariza-defteri' }],
};
/** Sürüm numarası taşımayan depolar: yayın tarihiyle anılır. */
export const SURUMSUZ = ['kesit', 'ingilizce-atolyesi', 'kivilcim'];

/** rota.json kayıtlarından okunacak yerler: { id: [{ depo, dosya, desen, ad }] } */
export function kaynaklar(kayitlar) {
  const k = {};
  for (const p of kayitlar) {
    if (!p.yayinda || !p.repo || SURUMSUZ.includes(p.id)) continue;
    k[p.id] = (OZEL[p.id] ?? [{}]).map((x) => ({ depo: p.repo.split('/')[1], dosya: 'DURUM.md', desen: DURUM_SATIRI, ...x }));
  }
  return k;
}

export const kiyasla = (a, b) => {
  const [x, y] = [a, b].map((s) => s.split('.').map(Number));
  for (let i = 0; i < 3; i++) if ((x[i] ?? 0) !== (y[i] ?? 0)) return (x[i] ?? 0) - (y[i] ?? 0);
  return 0;
};

/** gelen: { id: [{ ad?, surum | null }] }. Okunamayan ya da düşen sürümde eldeki kalır ve uyarı verilir. */
export function birlestir(eldeki, gelen, { onayla = false } = {}) {
  const sonuc = {}, uyarilar = [], degisen = [];
  for (const [id, liste] of Object.entries(gelen)) {
    const yeni = [];
    for (const g of liste) {
      const eski = eldeki[id]?.find((e) => e.ad?.tr === g.ad?.tr)?.surum;
      const etiket = g.ad ? `${id} (${g.ad.tr})` : id;
      let surum = g.surum;
      if (!surum) { uyarilar.push(`${etiket}: sürüm okunamadı${eski ? `, eldeki ${eski} kaldı` : ''}`); surum = eski; }
      else if (eski && kiyasla(surum, eski) < 0 && !onayla) { uyarilar.push(`${etiket}: ${eski} → ${surum} düştü, eldeki kaldı`); surum = eski; }
      if (!surum) continue;
      if (surum !== eski) degisen.push(`${etiket}: ${eski ?? 'yok'} → ${surum}`);
      yeni.push(g.ad ? { ad: g.ad, surum } : { surum });
    }
    if (yeni.length) sonuc[id] = yeni;
  }
  return { sonuc, uyarilar, degisen };
}

export async function oku(k, getir = fetch) {
  const dosyalar = new Map();
  const dosya = (depo, yol) => {
    const u = `https://raw.githubusercontent.com/ysfdurak/${depo}/HEAD/${yol}`;
    if (!dosyalar.has(u)) dosyalar.set(u, (async () => {
      for (let i = 0; i < 3; i++) {
        try { const r = await getir(u, { signal: AbortSignal.timeout(10_000) }); if (r.ok) return await r.text(); if (r.status === 404) return null; } catch { /* yeniden dene */ }
      }
      return null;
    })());
    return dosyalar.get(u);
  };
  return Object.fromEntries(await Promise.all(Object.entries(k).map(async ([id, yerler]) => [id, await Promise.all(yerler.map(async (y) => ({
    ...(y.ad ? { ad: y.ad } : {}), surum: (await dosya(y.depo, y.dosya))?.match(y.desen)?.[1] ?? null,
  })))])));
}

export const dosyaMetni = (s) => `// ÜRETİLİR: node scripts/surumler.mjs --yaz. Elle değiştirme; kaynak her projenin DURUM.md dosyası (docs/SAYILAR.md).
// Buradaki değer son bilinen sürümdür: Cloudflare derlemeden önce günceller, kaynağa ulaşamazsa bunu yayınlar.
export const SURUMLER = ${JSON.stringify(s, null, 2)};
`;

async function calistir(kip) {
  const rota = JSON.parse(readFileSync(new URL('../src/data/rota.json', import.meta.url), 'utf8'));
  const { sonuc, uyarilar, degisen } = birlestir(SURUMLER, await oku(kaynaklar(rota.projeler)), { onayla: process.argv.includes('--onayla') });
  for (const d of degisen) console.log(`sürüm: ${d}`);
  for (const u of uyarilar) console.log(`::warning::${u}`);
  if (kip === 'denetle') {
    const r = await fetch(CANLI, { signal: AbortSignal.timeout(15_000) }).catch(() => null);
    const canli = r?.ok ? await r.json().catch(() => null) : null;
    if (!canli) console.log('::warning::canlı surumler.json okunamadı');
    const geride = JSON.stringify(canli) !== JSON.stringify(sonuc);
    console.log(geride ? 'Canlı sitede sürümler geride: yeniden derlenmeli.' : 'Canlı sitede sürümler güncel.');
    if (process.env.GITHUB_OUTPUT) appendFileSync(process.env.GITHUB_OUTPUT, `geride=${geride}\n`);
    if (uyarilar.length) process.exitCode = 1;
  } else if (dosyaMetni(sonuc) !== readFileSync(DOSYA, 'utf8')) writeFileSync(DOSYA, dosyaMetni(sonuc));
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  if (process.argv.includes('--denetle')) await calistir('denetle');
  else if (process.argv.includes('--yaz') || (process.argv.includes('--derleme') && process.env.CI)) {
    await calistir('yaz').catch((e) => { console.log(`::warning::sürümler güncellenemedi: ${e.message}`); if (!process.argv.includes('--derleme')) process.exitCode = 1; });
  }
}
