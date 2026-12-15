// Kesit uygulamaları (kesit.ysfdurak.com; Aralık 2026 ortasına kadar ysfdurak.github.io) için ysfdurak.com üzerinden site haritası.
//
// Neden: ysfdurak.github.io mülkünde gönderilen site haritaları Search Console'da haftalarca
// "Getirilemedi" kaldı (26 Kasım - 9 Aralık 2026), dosyalar sağlam olduğu hâlde. ysfdurak.com'un
// haritası ise sorunsuz okunuyor. Google, aynı hesapta doğrulanmış iki site için "çapraz gönderim"e
// izin verir: ysfdurak.com'daki bir harita kesit.ysfdurak.com adreslerini listeleyebilir.
//
// Derlemede canlı Kesit haritaları okunur; okunamazsa src/data/kesit-adresleri.txt yedek listesi
// kullanılır. Çıktı: dist/sitemap-kesit.xml (sitemap-index.xml buna bağlanır, astro.config.mjs).
//
// Yedek listeyi yenilemek: node scripts/kesit-haritasi.mjs --yenile
import { readFile, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';

export const KESIT_HARITALARI = [
  'https://kesit.ysfdurak.com/sitemap-ana.xml',
  'https://kesit.ysfdurak.com/sql/sitemap.xml',
  'https://kesit.ysfdurak.com/python/sitemap.xml',
  'https://kesit.ysfdurak.com/powerbi/sitemap.xml',
  'https://kesit.ysfdurak.com/istatistik/sitemap.xml',
  'https://kesit.ysfdurak.com/excel/sitemap.xml',
];
const YEDEK = new URL('../src/data/kesit-adresleri.txt', import.meta.url);
const ON_EK = 'https://kesit.ysfdurak.com/';

export function adresleriAyikla(xml) {
  return [...xml.matchAll(/<loc>\s*([^<\s]+)\s*<\/loc>/g)]
    .map((m) => m[1])
    .filter((u) => u.startsWith(ON_EK));
}

export function haritaYaz(adresler) {
  const satirlar = adresler.map((u) => `<url><loc>${u.replace(/&/g, '&amp;')}</loc></url>`);
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${satirlar.join('\n')}\n</urlset>\n`;
}

async function canliOku() {
  const hepsi = [];
  for (const h of KESIT_HARITALARI) {
    const r = await fetch(h, { signal: AbortSignal.timeout(10000) });
    if (!r.ok) throw new Error(`${h}: HTTP ${r.status}`);
    const a = adresleriAyikla(await r.text());
    if (!a.length) throw new Error(`${h}: adres yok`);
    hepsi.push(...a);
  }
  return [...new Set(hepsi)];
}

async function yedekOku() {
  const metin = await readFile(YEDEK, 'utf8');
  return metin.split('\n').map((s) => s.trim()).filter((s) => s.startsWith(ON_EK));
}

export async function kesitAdresleri(log = console) {
  try {
    const a = await canliOku();
    log.info?.(`Kesit haritası: canlı ${a.length} adres`);
    return a;
  } catch (e) {
    const a = await yedekOku();
    log.warn?.(`Kesit haritası: canlı okunamadı (${e.message}), yedek liste ${a.length} adres`);
    return a;
  }
}

export function kesitHaritasi() {
  return {
    name: 'kesit-haritasi',
    hooks: {
      'astro:build:done': async ({ dir, logger }) => {
        const adresler = await kesitAdresleri(logger);
        if (adresler.length < 100) throw new Error(`Kesit haritası çok kısa: ${adresler.length} adres`);
        await writeFile(new URL('sitemap-kesit.xml', dir), haritaYaz(adresler));
      },
    },
  };
}

if (process.argv[1] === fileURLToPath(import.meta.url) && process.argv.includes('--yenile')) {
  const a = await canliOku();
  const bas = (await readFile(YEDEK, 'utf8')).split('\n').filter((s) => s.startsWith('#'));
  await writeFile(YEDEK, [...bas, ...a].join('\n') + '\n');
  console.log(`Yedek liste yenilendi: ${a.length} adres`);
}
