// Derlenen sitede arama motoruna görünen alanları denetler (npm run build'den sonra):
//   başlık 30–65, açıklama 110–155 karakter; ikisi de sayfalar arasında tekrarsız; arama.ts'teki her yol gerçekten var;
//   site haritasında lastmod yalnız gerçek tarihli rehberlerde (derleme anı yazılmaz).
// Kaynak: Bing Webmaster Tools uyarısı, 21 Aralık 2026 ("titles / meta descriptions too short").
import { readdirSync, readFileSync, existsSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { ARAMA } from '../src/data/arama.ts';
import { rehberTarihleri } from './rehber-tarihleri.mjs';

export const SINIR = { baslik: [30, 65], aciklama: [110, 155] };
const VARLIK = { '&amp;': '&', '&lt;': '<', '&gt;': '>', '&quot;': '"', '&#34;': '"', '&#38;': '&', '&#39;': "'", '&#x27;': "'" };
const coz = (s) => s.replace(/&(?:amp|lt|gt|quot|#34|#38|#39|#x27);/g, (v) => VARLIK[v]);

export function alanlar(html) {
  if (/<meta[^>]+name="robots"[^>]+noindex/i.test(html) || /http-equiv="refresh"/i.test(html)) return null;
  return {
    baslik: coz(html.match(/<title>([\s\S]*?)<\/title>/)?.[1] ?? ''),
    aciklama: coz(html.match(/<meta name="description" content="([^"]*)"/)?.[1] ?? ''),
  };
}

export function denetle(sayfalar) {
  const sorun = [];
  for (const alan of ['baslik', 'aciklama']) {
    const [az, cok] = SINIR[alan];
    const gorulen = new Map();
    for (const s of sayfalar) {
      const n = [...s[alan]].length;
      if (n < az || n > cok) sorun.push(`${s.yol}: ${alan} ${n} karakter (${az}–${cok} olmalı): ${s[alan]}`);
      if (gorulen.has(s[alan])) sorun.push(`${s.yol}: ${alan} ${gorulen.get(s[alan])} ile aynı`);
      gorulen.set(s[alan], s.yol);
    }
  }
  return sorun;
}

export function haritaDenetle(xml, tarihler) {
  const sorun = [];
  for (const [, blok] of xml.matchAll(/<url>([\s\S]*?)<\/url>/g)) {
    const adres = blok.match(/<loc>([^<]+)/)[1];
    const tarih = blok.match(/<lastmod>([^<]+)/)?.[1]?.slice(0, 10);
    const beklenen = adres.startsWith('https://ysfdurak.com/') ? tarihler.get(new URL(adres).pathname) : undefined;
    if (tarih !== beklenen) sorun.push(`${adres}: site haritasında lastmod ${tarih ?? 'yok'}, gerçek içerik tarihi ${beklenen ?? 'bilinmiyor'}`);
  }
  return sorun;
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  const dist = new URL('../dist/', import.meta.url);
  const sayfalar = readdirSync(dist, { recursive: true })
    .map((f) => String(f).replaceAll('\\', '/'))
    .filter((f) => f.endsWith('.html'))
    .map((f) => ({ yol: '/' + f.replace(/index\.html$/, ''), ...alanlar(readFileSync(new URL(f, dist), 'utf8')) }))
    .filter((s) => s.baslik !== undefined);
  const sorun = denetle(sayfalar);
  for (const yol of Object.keys(ARAMA)) if (!existsSync(new URL(`.${yol}index.html`, dist))) sorun.push(`${yol}: src/data/arama.ts'te var, sitede yok`);
  sorun.push(...haritaDenetle(readFileSync(new URL('sitemap-0.xml', dist), 'utf8'), rehberTarihleri()));
  if (sayfalar.length < 50) sorun.push(`Yalnız ${sayfalar.length} sayfa okundu; derleme eksik olabilir`);
  if (sorun.length) { console.error(sorun.join('\n')); process.exit(1); }
  console.log(`Arama alanları: ${sayfalar.length} sayfa, başlık ve açıklama sınırlar içinde, tekrar yok; lastmod gerçek.`);
}
