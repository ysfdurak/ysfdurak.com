// Portföy otomasyon denetimi: bütün depolarda "elle kalmış iş" kurallarını her gün arar ve tek bir issue'da tutar.
//   1. Yayın iş akışı (kurulum kiti, kurum paketi, sürüm paketi, MCP kaydı) yalnız elle mi çalışıyor?
//   2. server.json olan depoda MCP kaydı server.json değişince kendiliğinden gidiyor mu?
//   3. Proje dokümanı (docs/PROJE.md) var mı, adı standart mı, koddan geride mi? Hâkimiyet kitapçığı dokümanın gerisinde mi?
//   5. Yayın ve paket: ana dal canlıda mı, sonuç düzeltmesi pakette mi (araclar/portfoy/canli.py yazar, CANLI_RAPOR; en çok 10 satır)
//   4. Sitedeki durum bilgisi (Yenilikler, Rota notundaki sürüm, test günü) depoların gerisinde mi?
// Kurallar: scripts/portfoy-otomasyon-kural.mjs. Bulgu olursa "otomasyon-denetimi" etiketli tek issue açılır ya da gövdesi
// güncellenir (yeni bulgu gelince yorumla haber verir); bulgu kalmayınca kapanır.
//
// Yerelde deneme (issue açmaz):  GH_CLI=1 ISSUE_AC=false node scripts/portfoy-otomasyon.mjs
import { readFileSync, existsSync, appendFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { elleKalanYayin, mcpKaydi, dokumanDurumu, kitapcikDurumu, siteEskime, rotaSurumFarki, KOD_DEGIL } from './portfoy-otomasyon-kural.mjs';

const SAHIP = 'ysfdurak';
const TOKEN = process.env.GITHUB_TOKEN;
async function gh(yol, secenek = {}) {
  if (process.env.GH_CLI && !secenek.method) {
    try { return JSON.parse(execFileSync('gh', ['api', yol], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], maxBuffer: 64e6 })); }
    catch (e) { if (/HTTP 404/.test(String(e.stderr))) return null; throw new Error(`gh api ${yol}: ${String(e.stderr).slice(0, 160)}`); }
  }
  const r = await fetch(`https://api.github.com${yol}`, { ...secenek, headers: { accept: 'application/vnd.github+json', 'content-type': 'application/json', ...(TOKEN ? { authorization: `Bearer ${TOKEN}` } : {}) } });
  if (r.status === 404) return null;
  if (!r.ok && r.status !== 422) throw new Error(`GitHub API ${r.status} ${yol}: ${(await r.text()).slice(0, 160)}`);
  return r.status === 204 ? null : r.json();
}
const icerik = async (depo, yol) => { const c = await gh(`/repos/${SAHIP}/${depo}/contents/${yol}`); return c?.content ? Buffer.from(c.content, 'base64').toString('utf8') : null; };
const sonCommit = async (depo, yol) => (await gh(`/repos/${SAHIP}/${depo}/commits?path=${encodeURIComponent(yol)}&per_page=1`))?.[0] || null;

// Proje deposu → Hâkimiyet kitapçığı adı (docs/ogrenme/kitapcik/projeler/<ad>.md). Eşleşme yoksa depo adının ilk parçası.
const KITAPCIK_ADI = { 'ivme-oneri-kaizen': 'ivme', 'durus-ergonomi': 'durus', 'pusula-is-takip': 'pusula', 'termin-olasiligi': 'termin',
  'warehouse-decision-lab': 'wdl', 'destek-merkezi': 'destek', 'video-zaman-etudu': 'zaman-etudu', ShiftFlow: 'shiftflow', shiftflow: 'shiftflow',
  'butce-sapmasi-rapor-otomasyonu': 'butce', 'sentetik-veri-atolyesi': 'sentetik-veri', 'tesvik-laboratuvari': 'tesvik', aday_atolyesi: 'aday',
  'diyalog-atolyesi': 'diyalog', 'ingilizce-ogrenme-atolyesi': 'ingilizce', 'kivilcim-zihin-oyunlari': 'kivilcim' };
// Proje dokümanı beklenmeyen depolar (vitrin ya da yalnız içerik).
const DOKUMANSIZ = new Set(['ysfdurak.github.io']);

const DEPOLAR = readFileSync(new URL('../araclar/guvenlik/depolar.txt', import.meta.url), 'utf8')
  .split('\n').map((s) => s.trim()).filter((s) => s && !s.startsWith('#') && s !== 'ysfdurak.com');

const bulgular = [];   // { depo, tur, not }
const bakilamayan = [];
const oku = (yol) => readFileSync(new URL(`../${yol}`, import.meta.url), 'utf8');
const rota = JSON.parse(oku('src/data/rota.json'));
const rotaNotu = new Map(rota.projeler.filter((k) => k.yayinda && k.repo).map((k) => [k.repo.split('/')[1], k.durum_notu?.tr]));
for (const not of siteEskime({ sonTarama: rota.son_tarama, testGunu: oku('src/data/guvence.ts').match(/TEST_GUNU = '([\d-]+)'/)?.[1] })) bulgular.push({ depo: 'ysfdurak.com', tur: 'site', not });
for (const depo of DEPOLAR) {
  try {
    const bilgi = await gh(`/repos/${SAHIP}/${depo}`);
    if (!bilgi) { bakilamayan.push(depo); continue; }
    const agac = await gh(`/repos/${SAHIP}/${depo}/git/trees/${bilgi.default_branch}?recursive=1`);
    const dosyalar = (agac?.tree || []).filter((t) => t.type === 'blob').map((t) => t.path);

    for (const f of dosyalar.filter((x) => x.startsWith('.github/workflows/'))) {
      const ad = f.split('/').pop();
      const n = elleKalanYayin(ad, (await icerik(depo, f)) || '');
      if (n) bulgular.push({ depo, tur: 'yayın', not: n });
    }
    const mcp = dosyalar.includes('server.json') ? await icerik(depo, '.github/workflows/mcp-kayit.yml') : '';
    const m = mcpKaydi(dosyalar, mcp);
    if (m) bulgular.push({ depo, tur: 'MCP', not: m });

    const sf = rotaNotu.has(depo) && dosyalar.includes('DURUM.md') ? rotaSurumFarki(rotaNotu.get(depo), await icerik(depo, 'DURUM.md')) : null;
    if (sf) bulgular.push({ depo, tur: 'site', not: sf });

    if (DOKUMANSIZ.has(depo)) continue;
    const durum0 = dokumanDurumu({ dosyalar, dokumanTarihi: null, kodDegisen: 0, commitSayisi: 0 });
    let dokTarih = null;
    if (durum0.ad) {
      const c = await sonCommit(depo, durum0.ad);
      dokTarih = c?.commit?.committer?.date || null;
      const fark = c ? await gh(`/repos/${SAHIP}/${depo}/compare/${c.sha}...${bilgi.default_branch}`) : null;
      const kodDegisen = (fark?.files || []).filter((x) => !KOD_DEGIL.test(x.filename)).length;
      const d = dokumanDurumu({ dosyalar, dokumanTarihi: dokTarih, kodDegisen, commitSayisi: fark?.ahead_by || 0 });
      if (d.not) bulgular.push({ depo, tur: 'doküman', not: d.not });
    } else bulgular.push({ depo, tur: 'doküman', not: durum0.not });

    const kAd = KITAPCIK_ADI[depo] || depo;
    const kYol = `docs/ogrenme/kitapcik/projeler/${kAd}.md`;
    let kTarih = null;
    if (existsSync(new URL(`../${kYol}`, import.meta.url))) kTarih = (await sonCommit('ysfdurak.com', kYol))?.commit?.committer?.date || '1970-01-01';
    const k = kitapcikDurumu(kTarih, dokTarih);
    if (k) bulgular.push({ depo, tur: 'kitapçık', not: k });
  } catch (e) { console.log(`! ${depo}: ${e.message}`); bakilamayan.push(depo); }
}

// Rapor beklenip yazılmadıysa denetim çökmüştür: "sorun yok" sayılmaz.
let canli = null;
if (process.env.CANLI_RAPOR) {
  try { canli = JSON.parse(readFileSync(process.env.CANLI_RAPOR, 'utf8')); }
  catch { canli = { ozet: 'canlı: denetim koşmadı', satirlar: [{ depo: 'canlı sürüm denetimi', not: 'rapor yazılamadı; iş günlüğüne bakılmalı' }] }; }
  for (const s of canli.satirlar) bulgular.push({ depo: s.depo, tur: 'canlı', not: s.not });
}

const SIRA = { 'canlı': -1, 'yayın': 0, MCP: 1, site: 2, 'doküman': 3, 'kitapçık': 4 };
bulgular.sort((a, b) => SIRA[a.tur] - SIRA[b.tur] || a.depo.localeCompare(b.depo));
const say = (t) => bulgular.filter((b) => b.tur === t).length;
const ozet = `${DEPOLAR.length} depo: yayın ${say('yayın')}, MCP ${say('MCP')}, site ${say('site')}, doküman ${say('doküman')}, kitapçık ${say('kitapçık')}` + (bakilamayan.length ? `; bakılamayan: ${bakilamayan.join(', ')}` : '') + (canli ? `; ${canli.ozet}` : '');
console.log(ozet);
for (const b of bulgular) console.log(`- [${b.tur}] ${b.depo}: ${b.not}`);
if (process.env.GITHUB_STEP_SUMMARY) appendFileSync(process.env.GITHUB_STEP_SUMMARY, `### Portföy otomasyon denetimi\n\n${ozet}\n\n${bulgular.map((b) => `- **${b.tur}** ${b.depo}: ${b.not}`).join('\n')}\n`);

// Erişim sorunu "bulgu yok" sayılmaz: depoların yarısından fazlasına bakılamadıysa iş kırmızı biter (is-izleme yakalar),
// bir kısmına bakılamadıysa issue kapatılmaz.
if (bakilamayan.length * 2 > DEPOLAR.length) { console.log('::error::Depoların çoğuna bakılamadı; issue güncellenmedi.'); process.exit(1); }
const REPO = process.env.GITHUB_REPOSITORY;
if (!TOKEN || !REPO || process.env.ISSUE_AC === 'false') process.exit(0);

// Tek issue: yayın ve MCP bulguları "elle kalmış iş"tir; doküman ve kitapçık bulguları kör testte kapanır (karar 19 Aralık 2026).
const ETIKET = 'otomasyon-denetimi';
const satir = (b) => `- [ ] **${b.depo}** (${b.tur}): ${b.not}`;
const govde = [
  '<!-- portfoy-otomasyon -->',
  `Her gün \`portfoy-otomasyon.yml\` günceller; bulgu kalmayınca kendiliğinden kapanır. ${ozet}.`,
  ...(canli?.satirlar.length ? ['', '### Yayın ve paket', ...bulgular.filter((b) => b.tur === 'canlı').map(satir)] : []),
  '', '### Elle kalmış yayın ve kayıt işleri', ...(bulgular.filter((b) => ['yayın', 'MCP'].includes(b.tur)).map(satir)), '',
  '### Sitede eskiyen durum bilgisi ("durumları güncelle")', ...(bulgular.filter((b) => b.tur === 'site').map(satir)), '',
  '### Proje dokümanı ve Hâkimiyet kitapçığı (her projenin kör testinde kapanır)', ...(bulgular.filter((b) => ['doküman', 'kitapçık'].includes(b.tur)).map(satir)),
].join('\n');
await gh(`/repos/${REPO}/labels`, { method: 'POST', body: JSON.stringify({ name: ETIKET, color: '5319e7', description: 'Portföyde elle kalmış iş ya da eskimiş doküman' }) });
const acik = ((await gh(`/repos/${REPO}/issues?state=open&labels=${ETIKET}&per_page=10`)) || [])[0];
if (!bulgular.length) {
  if (acik && !bakilamayan.length) {
    await gh(`/repos/${REPO}/issues/${acik.number}/comments`, { method: 'POST', body: JSON.stringify({ body: '🟢 Bulgu kalmadı.' }) });
    await gh(`/repos/${REPO}/issues/${acik.number}`, { method: 'PATCH', body: JSON.stringify({ state: 'closed', state_reason: 'completed' }) });
  }
  process.exit(0);
}
if (!acik) {
  await gh(`/repos/${REPO}/issues`, { method: 'POST', body: JSON.stringify({ title: '🧰 Portföy otomasyon denetimi', labels: [ETIKET], body: govde }) });
  process.exit(0);
}
const eskiSatirlar = new Set((acik.body || '').split('\n'));
const yeni = bulgular.map(satir).filter((s) => !eskiSatirlar.has(s) && !eskiSatirlar.has(s.replace('- [ ]', '- [x]')));
await gh(`/repos/${REPO}/issues/${acik.number}`, { method: 'PATCH', body: JSON.stringify({ body: govde }) });
if (yeni.length) await gh(`/repos/${REPO}/issues/${acik.number}/comments`, { method: 'POST', body: JSON.stringify({ body: `Yeni bulgu:\n${yeni.join('\n')}` }) });
