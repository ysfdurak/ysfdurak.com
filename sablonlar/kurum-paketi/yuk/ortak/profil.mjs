// node --cpu-prof çıktısını (.cpuprofile) okunur özete çevirir: kendi süresi en çok olan 25 fonksiyon ve dosyaları.
//   node profil.mjs <klasör>
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const klasor = process.argv[2];
const toplam = new Map();
let hepsi = 0;
for (const f of readdirSync(klasor).filter((x) => x.endsWith('.cpuprofile'))) {
  const p = JSON.parse(readFileSync(join(klasor, f), 'utf8'));
  const dugum = new Map(p.nodes.map((n) => [n.id, n]));
  const aralik = p.timeDeltas || [];
  for (let i = 0; i < p.samples.length; i++) {
    const n = dugum.get(p.samples[i]);
    const ms = (aralik[i] || 0) / 1000;
    const cf = n.callFrame;
    if (cf.functionName === '(idle)' || cf.functionName === '(program)') continue;
    const ad = `${cf.functionName || '(anonim)'} ${cf.url.replace(/^.*\/(server|src|node_modules)\//, '$1/')}:${cf.lineNumber + 1}`;
    toplam.set(ad, (toplam.get(ad) || 0) + ms);
    hepsi += ms;
  }
}
console.log(`İşlemci profili: toplam meşgul ${Math.round(hepsi)} ms`);
for (const [ad, ms] of [...toplam].sort((a, b) => b[1] - a[1]).slice(0, 25)) console.log(`${String(Math.round(ms)).padStart(8)} ms  %${((ms / hepsi) * 100).toFixed(1).padStart(4)}  ${ad}`);
