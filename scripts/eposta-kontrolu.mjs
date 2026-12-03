// Derlenmiş sitede e-posta adresi düz yazıyla geçiyor mu? Geçiyorsa CI durur.
// Neden: adres toplayan botlar (ör. "yeni site" listeleri) HTML'deki düz adresi alıp spam gönderiyor.
// Adresler src/components/Eposta.astro ile gizlenir; yeni bir sayfada mailto: elle yazılırsa bu kontrol yakalar.
// Kullanım: npm run build && node scripts/eposta-kontrolu.mjs
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const KOK = 'dist';
const DESEN = /[a-z0-9._%+-]+@ysfdurak\.com/gi;
const bulgular = [];

const gez = (klasor) => {
  for (const ad of readdirSync(klasor, { withFileTypes: true })) {
    const yol = join(klasor, ad.name);
    if (ad.isDirectory()) gez(yol);
    else if (/\.(html|xml|json|txt)$/.test(ad.name)) {
      const eslesen = readFileSync(yol, 'utf8').match(DESEN);
      if (eslesen) bulgular.push(`${yol}: ${[...new Set(eslesen)].join(', ')}`);
    }
  }
};
gez(KOK);

if (bulgular.length) {
  console.error('Düz e-posta adresi bulundu (Eposta.astro bileşenini kullanın):');
  for (const b of bulgular) console.error(`  ${b}`);
  process.exit(1);
}
console.log('E-posta kontrolü: derlenmiş sayfalarda düz adres yok.');
