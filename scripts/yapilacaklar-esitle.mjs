// docs/YAPILACAKLAR.md'yi GitHub'la eşitler: açık PR bloğunu baştan üretir, işaretli maddelerden bitenleri siler.
// Kurallar ve işaret biçimi: scripts/yapilacaklar-kural.mjs. Commit'i iş akışı atar (.github/workflows/yapilacaklar-esitle.yml).
//
// Yerelde deneme (dosyayı yazar, commit atmaz):  GH_CLI=1 node scripts/yapilacaklar-esitle.mjs
// Yalnız göster (dosyaya dokunmaz):               GH_CLI=1 KURU=1 node scripts/yapilacaklar-esitle.mjs
import { readFileSync, writeFileSync, appendFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { bitenleriCikar, prBlogu, blokYerlestir } from './yapilacaklar-kural.mjs';

const SAHIP = 'ysfdurak';
const DOSYA = new URL('../docs/YAPILACAKLAR.md', import.meta.url);
const BASARILI = new Set(['success']);

// Açık depolar iş akışının kendi jetonuyla okunur; IZLEME_TOKEN yalnız gizli depolara (izinleri dar, PR izni olmayabilir).
const envanter = JSON.parse(readFileSync(new URL('../araclar/portfoy/envanter.json', import.meta.url), 'utf8')).depolar;
const GIZLI = Object.entries(envanter).filter(([, v]) => (v.tur || []).includes('gizli')).map(([k]) => k);
const jeton = (yol) => (GIZLI.some((d) => yol.startsWith(`/repos/${SAHIP}/${d}/`)) && process.env.IZLEME_TOKEN) || process.env.GITHUB_TOKEN;

// null: bulunamadı (404). Diğer hatalar fırlatılır; tek depoda hata bütün işi düşürmesin diye çağıran yakalar.
async function gh(yol) {
  if (process.env.GH_CLI) {
    try { return JSON.parse(execFileSync('gh', ['api', yol], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] })); }
    catch (e) { if (/HTTP 404/.test(String(e.stderr))) return null; throw new Error(`gh api ${yol}: ${String(e.stderr).slice(0, 160)}`); }
  }
  const r = await fetch(`https://api.github.com${yol}`, { headers: { accept: 'application/vnd.github+json', ...(jeton(yol) ? { authorization: `Bearer ${jeton(yol)}` } : {}) } });
  if (r.status === 404) return null;
  if (!r.ok) throw new Error(`GitHub API ${r.status} ${yol}: ${(await r.text()).slice(0, 160)}`);
  return r.json();
}

const DEPOLAR = [...new Set(['ysfdurak.com', ...readFileSync(new URL('../araclar/guvenlik/depolar.txt', import.meta.url), 'utf8')
  .split('\n').map((s) => s.trim()).filter((s) => s && !s.startsWith('#')),
  ...GIZLI])];

// 1. Açık PR'lar
const prler = [];
const bakilamayanDepo = [];
for (const depo of DEPOLAR) {
  try {
    const liste = await gh(`/repos/${SAHIP}/${depo}/pulls?state=open&per_page=100`);
    if (!liste) { bakilamayanDepo.push(depo); continue; }
    for (const p of liste) prler.push({ depo, no: p.number, baslik: p.title, url: p.html_url, acildi: p.created_at, yazar: p.user?.login || '', taslak: !!p.draft });
  } catch (e) { console.log(`! ${depo}: ${e.message}`); bakilamayanDepo.push(depo); }
}

// 2. İşaretli maddeler
async function bittiMi(i) {
  try {
    if (i.tur === 'depo') return !!(await gh(`/repos/${i.sahip}/${i.depo}`));
    if (i.tur === 'pr') {
      const p = await gh(`/repos/${i.sahip}/${i.depo}/pulls/${i.no}`);
      return p ? p.state === 'closed' : null;
    }
    const r = await gh(`/repos/${i.sahip}/${i.depo}/actions/workflows/${i.akis}/runs?status=completed&per_page=20`);
    if (!r) return null;
    const sinir = i.sonra ? new Date(`${i.sonra}T00:00:00Z`) : new Date(0);
    return (r.workflow_runs || []).some((w) => BASARILI.has(w.conclusion) && new Date(w.created_at) >= sinir);
  } catch (e) { console.log(`! ${i.tur} ${i.depo}: ${e.message}`); return null; }
}

const eski = readFileSync(DOSYA, 'utf8');
const { metin: ara, silinen, bakilamayan } = await bitenleriCikar(eski, bittiMi);
const yeni = blokYerlestir(ara, prBlogu(prler, bakilamayanDepo));

const rapor = [
  `${DEPOLAR.length} depo tarandı: ${prler.length} açık PR${bakilamayanDepo.length ? `, bakılamayan: ${bakilamayanDepo.join(', ')}` : ''}.`,
  ...silinen.map((s) => `✔ Bitti, listeden çıktı: ${s}`),
  ...bakilamayan.map((s) => `? Bakılamadı, madde kaldı: ${s}`),
  yeni === eski ? 'Liste zaten güncel.' : 'Liste güncellendi.',
].join('\n');
console.log(rapor);
if (process.env.GITHUB_STEP_SUMMARY) appendFileSync(process.env.GITHUB_STEP_SUMMARY, `### Yapılacaklar eşitleme\n\n${rapor.replace(/\n/g, '\n\n')}\n`);
// Commit mesajı için: iş akışı bu dosyayı okur.
if (process.env.MESAJ_DOSYASI) writeFileSync(process.env.MESAJ_DOSYASI, ['Yapılacaklar: GitHub ile eşitlendi', '', ...silinen.map((s) => `- bitti: ${s}`), `- açık PR: ${prler.length}`].join('\n') + '\n');
if (!process.env.KURU && yeni !== eski) writeFileSync(DOSYA, yeni);
