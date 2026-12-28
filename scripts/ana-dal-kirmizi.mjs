// Bütün portföy depolarının ana dalında kırmızı duran işler. Sabah görevi her gün çalıştırır; elle: node scripts/ana-dal-kirmizi.mjs
// Neden: sabah kontrolü yalnız ortak yük testi ile Pusula'ya bakıyordu, is-izleme.mjs ise üst üste ÜÇ kırmızıda uyarır.
// Aday Atölyesi'nin gece yük testi 25 Aralık 2026'da %17 hatayla kırmızı bitti ve akşama kadar kimse görmedi.
// gh CLI ile okur, hiçbir şey yazmaz. Çıkış kodu: bulgu olsa da 0; hiçbir depo okunamadıysa 1.
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { readFileSync } from 'node:fs';
import { kirmiziBulgu, satir, sirala } from './ana-dal-kirmizi-kural.mjs';

const SAHIP = 'ysfdurak';
const kos = promisify(execFile);
const envanter = JSON.parse(readFileSync(new URL('../araclar/portfoy/envanter.json', import.meta.url), 'utf8')).depolar;
const depolar = Object.entries(envanter).filter(([, v]) => !(v.tur || []).includes('belge')).map(([d]) => d);
// Kendi kırmızısı başka işlerin sorununu tekrarlar; ayrıntısı "durdu" etiketli issue'larda.
const ATLA = new Set(['ysfdurak.com .github/workflows/is-izleme.yml']);

async function gh(yol) {
  for (let i = 0; ; i++) {
    try { return JSON.parse((await kos('gh', ['api', yol], { maxBuffer: 64 << 20 })).stdout); }
    catch (e) {
      if (/HTTP 404/.test(String(e.stderr))) return null;
      if (i === 2 || /HTTP 40[13]/.test(String(e.stderr))) throw e;
      await new Promise((r) => setTimeout(r, 2000 * (i + 1)));
    }
  }
}

const bulgular = [], okunamayan = [];
let bakilan = 0;
async function depoyaBak(depo) {
  try {
    const akislar = (await gh(`repos/${SAHIP}/${depo}/actions/workflows?per_page=100`))?.workflows;
    if (!akislar) throw new Error('iş akışları okunamadı');
    // Kesit depolarının kaynağı ayrı dalda koşar
    const dallar = ['main', ...((await gh(`repos/${SAHIP}/${depo}/branches/kaynak`)) ? ['kaynak'] : [])];
    for (const wf of akislar) {
      if (wf.state !== 'active' || ATLA.has(`${depo} ${wf.path}`)) continue;
      for (const dal of dallar) {
        const r = await gh(`repos/${SAHIP}/${depo}/actions/workflows/${wf.id}/runs?branch=${dal}&status=completed&exclude_pull_requests=true&per_page=20`);
        if (!r?.workflow_runs?.length) continue;
        bakilan++;
        const b = kirmiziBulgu(r.workflow_runs);
        if (b) bulgular.push({ depo, dal, ad: wf.name, ...b });
      }
    }
  } catch (e) { okunamayan.push(/not enabled for this session|HTTP 40[13]/.test(String(e.stderr)) ? `${depo} (erişim yok)` : `${depo} (${String(e.stderr || e.message).trim().split('\n').pop().slice(0, 80)})`); }
}

const sira = [...depolar];
await Promise.all(Array.from({ length: 6 }, async () => { while (sira.length) await depoyaBak(sira.shift()); }));

console.log(`## Ana dalda kırmızı işler\n${depolar.length - okunamayan.length}/${depolar.length} depoda ${bakilan} iş akışına bakıldı: ${bulgular.length} kırmızı, ${bulgular.filter((b) => b.yeni).length} yeni (son 24 saat).`);
for (const b of sirala(bulgular)) console.log(satir(b));
if (okunamayan.length) console.log(`OKUNAMADI (temiz sayma): ${okunamayan.join(', ')}`);
process.exit(okunamayan.length === depolar.length ? 1 : 0);
