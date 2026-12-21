// Rehber yazılarının gerçek güncellenme tarihi: src/pages/{tr/rehber,en/guides}/*.md ön bilgisindeki "updated".
// Site haritasının <lastmod> alanı buradan gelir (astro.config.mjs).
import { readdirSync, readFileSync } from 'node:fs';

export function rehberTarihleri(kok = new URL('../src/pages/', import.meta.url)) {
  const sonuc = new Map();
  for (const klasor of ['tr/rehber/', 'en/guides/']) {
    for (const ad of readdirSync(new URL(klasor, kok)).filter((f) => f.endsWith('.md'))) {
      const m = readFileSync(new URL(klasor + ad, kok), 'utf8').match(/^updated:\s*["']?(\d{4}-\d{2}-\d{2})/m);
      if (m) sonuc.set(`/${klasor}${ad.slice(0, -3)}/`, m[1]);
    }
  }
  return sonuc;
}
