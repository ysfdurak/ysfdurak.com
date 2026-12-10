// Derlemenin sonunda dist/_headers'taki CSP'den script-src 'unsafe-inline' kaldırılır, yerine sayfalardaki satır içi
// betiklerin özetleri (sha256) yazılır (Aralık 2026, güvenlik taraması düşük bulgu "csp-satir-ici").
//
// Neden iki CSP: Astro her sayfaya o sayfanın özetlerini taşıyan bir CSP meta etiketi koyar; Cloudflare _headers'taki
// başlık ise bütün sitede aynıdır. Tarayıcı ikisini birlikte uygular (kesişim), yani başlıktaki 'unsafe-inline' zaten
// etkisizdi; ama başlık tek başına okunduğunda (tarama, güvenlik başlığı denetleyicileri) satır içi betiğe izin veriyor
// görünüyordu. Başlığa bütün sayfalardaki özetlerin birleşimi yazılır; meta etiketi sayfaya özel kısıtı sürdürür.
//
// Güvenli varsayılan: public/_headers 'unsafe-inline' ile kalır. Bu adım çalışmazsa site eskisi gibi çalışır;
// çalışırsa dist/_headers özetli olur. scripts/csp-kontrolu.mjs dist/_headers'ta 'unsafe-inline' kalmadığını denetler.
import { readFile, writeFile, readdir, stat } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

export async function ozetleriTopla(kok) {
  const ozet = new Set();
  async function gez(d) {
    for (const a of await readdir(d)) {
      const y = join(d, a);
      if ((await stat(y)).isDirectory()) await gez(y);
      else if (y.endsWith('.html')) {
        const m = (await readFile(y, 'utf8')).match(/<meta http-equiv="content-security-policy" content="([^"]*)"/i);
        for (const h of (m ? m[1] : '').match(/'sha256-[A-Za-z0-9+/=]+'/g) || []) ozet.add(h);
      }
    }
  }
  await gez(kok);
  return [...ozet].sort();
}

export function basligiYaz(headers, ozetler) {
  return headers.replace(/(Content-Security-Policy:[^\n]*script-src )([^;\n]*)/g, (_, bas, deger) =>
    bas + deger.split(/\s+/).filter((x) => x && x !== "'unsafe-inline'").concat(ozetler).filter((x, i, a) => a.indexOf(x) === i).join(' '));
}

export function cspBasliklari() {
  return {
    name: 'csp-basliklari',
    hooks: {
      'astro:build:done': async ({ dir, logger }) => {
        const kok = fileURLToPath(dir);
        const yol = join(kok, '_headers');
        const ozetler = await ozetleriTopla(kok);
        if (!ozetler.length) throw new Error('CSP: sayfalarda özet bulunamadı (meta etiketi yok mu?)');
        await writeFile(yol, basligiYaz(await readFile(yol, 'utf8'), ozetler));
        logger.info(`_headers: script-src'ye ${ozetler.length} özet eklendi`);
      },
    },
  };
}
