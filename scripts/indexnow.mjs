// IndexNow: yayından sonra yalnız içeriği değişen sayfaları arama motorlarına bildirir (Bing, Yandex, Seznam, Naver…; Google kullanmaz).
// Çalıştıran: .github/workflows/indexnow.yml (Cloudflare derlemesi main'de başarılı olunca).
// Nasıl: canlı site haritasındaki sayfalar okunur; başlık, açıklama ve <main> metninin özeti önceki yayının
// özetiyle karşılaştırılır. Farklı, yeni ve kalkan adresler tek istekte gönderilir. Özet dosyası yalnız başarılı
// gönderimden sonra yazılır: gönderim düşerse aynı sayfalar bir sonraki yayında yeniden denenir.
// Crawler Hints'ten farkı: o, önbellek kaydından tahmin eder; bu, gerçekten değişen metne bakar.
// Anahtar gizli değildir: protokol gereği sitenin kökünde herkese açık durur (public/<anahtar>.txt).
//   node scripts/indexnow.mjs --durum indexnow.json [--kuru] [--hepsi]
import { createHash } from 'node:crypto';
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

export const SITE = 'https://ysfdurak.com';
export const ANAHTAR = 'e8ed212ec4a1cdf35fba5044cc4090f4';
const UC = 'https://api.indexnow.org/indexnow';

export function ozet(html) {
  const baslik = html.match(/<title>([\s\S]*?)<\/title>/)?.[1] ?? '';
  const aciklama = html.match(/<meta name="description" content="([^"]*)"/)?.[1] ?? '';
  const govde = (html.match(/<main[\s\S]*<\/main>/)?.[0] ?? '')
    .replace(/<(script|style)[\s\S]*?<\/\1>/g, ' ')
    .replace(/<[^>]+>/g, ' ');
  // <main> yoksa beklenmeyen bir yanıttır (hata ya da doğrulama sayfası): değişiklik sayma
  if (!baslik || !govde.trim()) return null;
  return createHash('sha256').update([baslik, aciklama, govde].join('\n').replace(/\s+/g, ' ')).digest('hex').slice(0, 16);
}

export function adresler(xml) {
  return [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]).filter((u) => u.startsWith(`${SITE}/`));
}

/** once/simdi: { adres: özet }. simdi'de null = okunamadı: bildirilmez, eski özeti korunur. */
export function karsilastir(once, simdi, hepsi = false) {
  const degisen = Object.keys(simdi).filter((u) => simdi[u] && (hepsi || simdi[u] !== once[u]));
  const kalkan = Object.keys(once).filter((u) => !(u in simdi));
  const yeni = Object.fromEntries(Object.keys(simdi).map((u) => [u, simdi[u] ?? once[u]]).filter(([, o]) => o));
  return { bildir: [...degisen, ...kalkan], yeni };
}

async function metin(u, getir) {
  const r = await getir(u, { headers: { 'cache-control': 'no-cache', 'user-agent': 'ysfdurak-indexnow (bot)' }, signal: AbortSignal.timeout(20000) });
  if (!r.ok) throw new Error(`${u}: HTTP ${r.status}`);
  return r.text();
}

export async function calistir({ once, hepsi = false, kuru = false, getir = fetch, log = console.log }) {
  if ((await metin(`${SITE}/${ANAHTAR}.txt`, getir)).trim() !== ANAHTAR) throw new Error('Anahtar dosyası canlıda yok ya da farklı');
  const liste = adresler(await metin(`${SITE}/sitemap-0.xml`, getir));
  if (!liste.length) throw new Error('Site haritası boş');
  const simdi = {};
  const kuyruk = [...liste];
  await Promise.all(Array.from({ length: 6 }, async () => {
    for (let u; (u = kuyruk.shift()); ) {
      try { simdi[u] = ozet(await metin(u, getir)); } catch (e) { simdi[u] = null; log(`Okunamadı: ${e.message}`); }
    }
  }));
  const okunamayan = liste.filter((u) => !simdi[u]).length;
  if (okunamayan > liste.length / 10) throw new Error(`${liste.length} sayfanın ${okunamayan} tanesi okunamadı; bildirim gönderilmedi`);
  const { bildir, yeni } = karsilastir(once, simdi, hepsi);
  log(`${liste.length} sayfa okundu, ${bildir.length} adres bildirilecek${bildir.length ? ':\n' + bildir.join('\n') : ''}`);
  if (bildir.length && !kuru) {
    const r = await getir(UC, {
      method: 'POST',
      headers: { 'content-type': 'application/json; charset=utf-8' },
      body: JSON.stringify({ host: new URL(SITE).host, key: ANAHTAR, keyLocation: `${SITE}/${ANAHTAR}.txt`, urlList: bildir }),
      signal: AbortSignal.timeout(30000),
    });
    // 200 alındı, 202 alındı ve anahtar doğrulanıyor; diğerleri reddedildi
    if (r.status !== 200 && r.status !== 202) throw new Error(`IndexNow HTTP ${r.status}: ${(await r.text()).slice(0, 300)}`);
    log(`IndexNow HTTP ${r.status}`);
  }
  return { bildir, yeni };
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  const arg = process.argv.slice(2);
  const dosya = arg[arg.indexOf('--durum') + 1];
  if (!arg.includes('--durum') || !dosya) { console.error('Kullanım: node scripts/indexnow.mjs --durum <dosya> [--kuru] [--hepsi]'); process.exit(2); }
  const once = existsSync(dosya) ? JSON.parse(readFileSync(dosya, 'utf8')) : {};
  const kuru = arg.includes('--kuru');
  const { yeni } = await calistir({ once, kuru, hepsi: arg.includes('--hepsi') });
  if (!kuru) writeFileSync(dosya, JSON.stringify(yeni, null, 1));
}
