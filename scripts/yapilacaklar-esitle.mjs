// Açık işler listesini GitHub'la eşitler: açık PR bloğunu baştan üretir, işaretli maddelerden bitenleri düşer ve
// sonucu canlı liste issue'suna yazar. Kurallar ve işaret biçimi: scripts/yapilacaklar-kural.mjs.
//
// Liste bu depoda DURMAZ (26 Aralık 2026): kaynak dosya (YAPILACAKLAR.md) ve canlı issue gizli depodadır
// (YAPILACAKLAR_DEPO, varsayılan ysfdurak/yapilacaklar). Bu betik açık depoda koşar çünkü gizli depoda Actions
// dakikası ödeme sınırına takılıyor (hata defteri 24 ve 25 Aralık); gizli depoya YAPILACAKLAR_TOKEN ile uzanır.
// Açık deponun iş günlüğü ve özeti herkese açıktır: liste metni günlüğe YAZILMAZ, yalnız sayılar (raporMetni).
//
// Yerelde deneme (listeyi yerel dosyadan okur, issue'ya dokunmaz):
//   GH_CLI=1 LISTE_DOSYASI=../yapilacaklar/YAPILACAKLAR.md ISSUE_AC=false node scripts/yapilacaklar-esitle.mjs
import { readFileSync, appendFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { bitenleriCikar, prBlogu, blokYerlestir, raporMetni, bekleyenKapanir, erisimBolumu, yeniErisimsiz } from './yapilacaklar-kural.mjs';

const SAHIP = 'ysfdurak';
const LISTE_DEPO = process.env.YAPILACAKLAR_DEPO || `${SAHIP}/yapilacaklar`;
const LISTE_YOL = 'YAPILACAKLAR.md';
const LISTE_JETON = process.env.YAPILACAKLAR_TOKEN;
const BASARILI = new Set(['success']);
if (!process.env.LISTE_DOSYASI && !LISTE_JETON) {
  console.log(`::error::YAPILACAKLAR_TOKEN yok: liste ${LISTE_DEPO} deposundan okunamaz. Jetonun süresi dolduysa yenile (docs/kararlar.md, 26 Aralık 2026).`);
  process.exit(1);
}

// Açık depolar iş akışının kendi jetonuyla okunur; IZLEME_TOKEN yalnız gizli depolara (izinleri dar, PR izni olmayabilir).
const envanter = JSON.parse(readFileSync(new URL('../araclar/portfoy/envanter.json', import.meta.url), 'utf8')).depolar;
const GIZLI = Object.entries(envanter).filter(([, v]) => (v.tur || []).includes('gizli')).map(([k]) => k);
const jeton = (yol) => (yol.startsWith(`/repos/${LISTE_DEPO}/`) && LISTE_JETON)
  || (GIZLI.some((d) => yol.startsWith(`/repos/${SAHIP}/${d}/`)) && process.env.IZLEME_TOKEN) || process.env.GITHUB_TOKEN;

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
    for (const p of liste) prler.push({ depo, no: p.number, baslik: p.title, url: p.html_url, acildi: p.created_at, yazar: p.user?.login || '', taslak: !!p.draft, dal: p.head?.ref || '', sha: p.head?.sha || '' });
  } catch (e) {
    // Gizli deponun adı ve adresi açık deponun iş günlüğüne yazılmaz (28 Aralık 2026: 403 satırı üç gizli depo adını herkese açık
    // günlükte gösteriyordu); adlar gizli depodaki bekleyen PR issue'sunda.
    console.log(GIZLI.includes(depo) ? `! gizli bir depo okunamadı (${(e.message.match(/API (\d{3})/) || [])[1] || 'hata'})` : `! ${depo}: ${e.message}`);
    bakilamayanDepo.push(depo);
  }
}

// 1b. Her PR'ın test durumu (grup satırında "7 yeşil, 1 kırmızı" görünsün; toplu onay buna bakarak verilir).
for (const p of prler) {
  try {
    const r = await gh(`/repos/${SAHIP}/${p.depo}/commits/${p.sha}/check-runs?per_page=100`);
    const kosular = r?.check_runs || [];
    if (!kosular.length) continue;
    if (kosular.some((k) => k.status !== 'completed')) p.durum = 'bekliyor';
    else p.durum = kosular.every((k) => ['success', 'skipped', 'neutral'].includes(k.conclusion)) ? 'yesil' : 'kirmizi';
  } catch { /* durum bilinmiyor: satırda gösterilmez */ }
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
  } catch { console.log(`! ${i.tur} işaretine bakılamadı`); return null; }
}

// Erişim sorunu "açık PR yok" diye yazılmasın: depoların yarısından fazlasına bakılamadıysa dosyaya dokunmadan kırmızı biter.
if (bakilamayanDepo.length * 2 > DEPOLAR.length) { console.log(`::error::${bakilamayanDepo.length}/${DEPOLAR.length} depoya bakılamadı; liste değiştirilmedi.`); process.exit(1); }
// Liste gizli depodan okunur (yerel denemede LISTE_DOSYASI). 404 ya da yetki hatası "boş liste" sayılmaz: kırmızı biter.
async function listeOku() {
  if (process.env.LISTE_DOSYASI) return readFileSync(process.env.LISTE_DOSYASI, 'utf8');
  const r = await fetch(`https://api.github.com/repos/${LISTE_DEPO}/contents/${LISTE_YOL}`, { headers: { accept: 'application/vnd.github.raw+json', authorization: `Bearer ${LISTE_JETON}` } });
  if (!r.ok) { console.log(`::error::Liste okunamadı: ${LISTE_DEPO}/${LISTE_YOL} → HTTP ${r.status}. 401: jetonun süresi dolmuş; 404: jetonun bu depoya Contents: Read izni yok ya da dosya yok.`); process.exit(1); }
  return r.text();
}
const eski = await listeOku();
const { metin: ara, silinen, bakilamayan } = await bitenleriCikar(eski, bittiMi);
const yeni = blokYerlestir(ara, prBlogu(prler, bakilamayanDepo));

// Günlük ve özet herkese açık: madde metni değil yalnız sayılar yazılır (raporMetni bunu testle korur).
const rapor = raporMetni({ depo: DEPOLAR.length, pr: prler.length, bakilamayanDepo, silinen, bakilamayan, degisti: yeni !== eski });
console.log(rapor);
if (process.env.GITHUB_STEP_SUMMARY) appendFileSync(process.env.GITHUB_STEP_SUMMARY, `### Yapılacaklar eşitleme\n\n${rapor.replace(/\n/g, '\n\n')}\n`);

// 2b. Canlı liste issue'su (20 Aralık 2026; 26 Aralık'ta gizli depoya taşındı). Dosya elle tutulan kaynak olarak kalır;
// Claude listeyi aktarırken bu issue'yu okur, dosyayı düzenlerken biten maddeleri siler.
const CANLI_REPO = LISTE_DEPO;
const CANLI_JETON = LISTE_JETON;
if (CANLI_JETON && process.env.ISSUE_AC !== 'false') {
  const api = async (yol, method = 'GET', govde) => {
    const r = await fetch(`https://api.github.com${yol}`, { method, headers: { authorization: `Bearer ${CANLI_JETON}`, accept: 'application/vnd.github+json', 'content-type': 'application/json' }, body: govde && JSON.stringify(govde) });
    if (!r.ok && r.status !== 422) throw new Error(`GitHub API ${r.status} ${method} ${yol.replace(/\?.*/, '')}`);
    return r.status === 204 ? null : r.json();
  };
  const ETIKET = 'yapilacaklar';
  await api(`/repos/${CANLI_REPO}/labels`, 'POST', { name: ETIKET, color: '0e8a16', description: 'Açık işlerin canlı listesi' });
  // Listeyi değiştiren ama birleşmemiş PR'lar (20 Aralık 2026: sunucu bölümünü boşaltan #458 açık beklerken liste
  // "güncel" diye aktarıldı). Okuyan kişi ve Claude, dosyanın henüz bu PR'ları içermediğini başta görsün.
  const listePrleri = [];
  for (const p of prler.filter((x) => `${SAHIP}/${x.depo}` === CANLI_REPO)) {
    const dosyalar = (await api(`/repos/${CANLI_REPO}/pulls/${p.no}/files?per_page=100`)) || [];
    if (dosyalar.some((f) => f.filename === LISTE_YOL)) listePrleri.push(`[#${p.no}](${p.url}) ${p.baslik.replace(/[[\]]/g, '')}`);
  }
  const ust = [
    '<!-- yapilacaklar-canli -->',
    ...(listePrleri.length ? [`> ⚠️ **Bekleyen liste güncellemesi:** ${listePrleri.join(' · ')}. Bu PR'lar birleşmeden aşağıdaki liste eksik ya da eski olabilir.`, '>'] : []),
    `> Canlı liste: \`${LISTE_YOL}\` (bu depo) + GitHub'dan üretilen PR listesi. Her eşitlemede yenilenir (son: ${new Date().toLocaleString('tr-TR', { timeZone: 'Europe/Istanbul' })}). Elle düzenleme dosyada yapılır.`,
    ...(silinen.length ? ['>', '> **Kendiliğinden biten, dosyadan silinecek:** ' + silinen.join(' · ')] : []),
    '',
  ].join('\n');
  const govde = (ust + yeni.replace(/^# [^\n]*\n/, '')).slice(0, 65000);
  const acik = ((await api(`/repos/${CANLI_REPO}/issues?state=open&labels=${ETIKET}&per_page=5`)) || [])[0];
  if (acik) await api(`/repos/${CANLI_REPO}/issues/${acik.number}`, 'PATCH', { body: govde });
  else await api(`/repos/${CANLI_REPO}/issues`, 'POST', { title: '📋 Yapılacaklar (canlı liste)', labels: [ETIKET], body: govde });
  console.log(`Canlı liste issue'su ${acik ? 'güncellendi' : 'açıldı'} (gizli depo).`);
}

// 3. Bekleyen onay bildirimi (19 Aralık 2026): 3 günü geçen PR'lar "bekleyen-pr" etiketli tek issue'da toplanır.
// GitHub issue açılınca ve yoruma e-posta atar: ilk kez eşik geçilince issue açılır, sonra listeye yeni PR girdikçe yorum
// düşer (her çalışmada değil); hiç bekleyen kalmayınca kapanır. Eşik: BEKLEME_GUN (varsayılan 3).
// 26 Aralık 2026: bu issue da gizli depoda; gizli depoların PR başlıkları açık depoya düşmesin.
const REPO = LISTE_DEPO;
const YAZ = LISTE_JETON;
if (YAZ && process.env.ISSUE_AC !== 'false') {
  const { bekleyenler } = await import('./portfoy-otomasyon-kural.mjs');
  const yaz = async (yol, method, govde) => {
    const r = await fetch(`https://api.github.com${yol}`, { method, headers: { authorization: `Bearer ${YAZ}`, accept: 'application/vnd.github+json', 'content-type': 'application/json' }, body: govde && JSON.stringify(govde) });
    if (!r.ok && r.status !== 422) throw new Error(`GitHub API ${r.status} ${method} ${yol}`);
    return r.status === 204 ? null : r.json();
  };
  const ETIKET = 'bekleyen-pr';
  const esik = Number(process.env.BEKLEME_GUN || 3);
  const liste = bekleyenler(prler, esik);
  const satir = (p) => `- [${p.depo} #${p.no}](${p.url}) · ${p.baslik.replace(/[[\]]/g, '')} · ${Math.floor((Date.now() - new Date(p.acildi)) / 864e5)} gün`;
  await yaz(`/repos/${REPO}/labels`, 'POST', { name: ETIKET, color: 'd93f0b', description: `${esik} günü geçen açık PR` });
  const acik = ((await yaz(`/repos/${REPO}/issues?state=open&labels=${ETIKET}&per_page=5`, 'GET')) || [])[0];
  const govde = `<!-- bekleyen-pr -->\n${esik} günü geçen ${liste.length} açık PR var. Birleştir ya da kapat; liste her eşitlemede yenilenir.\n\n${liste.map(satir).join('\n')}\n`;
  const govdeTam = govde + erisimBolumu(bakilamayanDepo);
  const isVar = liste.length + bakilamayanDepo.length;
  if (acik && !bakilamayanDepo.length && bekleyenKapanir(liste.length, acik.body, bakilamayanDepo, SAHIP)) {
    await yaz(`/repos/${REPO}/issues/${acik.number}/comments`, 'POST', { body: '🟢 Bekleyen PR kalmadı.' });
    await yaz(`/repos/${REPO}/issues/${acik.number}`, 'PATCH', { state: 'closed', state_reason: 'completed' });
  } else if (isVar && !acik) {
    await yaz(`/repos/${REPO}/issues`, 'POST', { title: `⏳ ${esik} günü geçen açık PR'lar`, labels: [ETIKET], body: govdeTam });
  } else if (isVar) {
    const yeni = liste.filter((p) => !(acik.body || '').includes(p.url));
    const yeniDepo = yeniErisimsiz(bakilamayanDepo, acik.body);
    await yaz(`/repos/${REPO}/issues/${acik.number}`, 'PATCH', { body: govdeTam });
    if (yeni.length) await yaz(`/repos/${REPO}/issues/${acik.number}/comments`, 'POST', { body: `Bekleyenlere eklenen:\n${yeni.map(satir).join('\n')}` });
    if (yeniDepo.length) await yaz(`/repos/${REPO}/issues/${acik.number}/comments`, 'POST', { body: `Okunamayan depo (jeton erişimi yok; PR'ları uyarı vermez): ${yeniDepo.map((d) => `\`${d}\``).join(', ')}` });
  }
  console.log(`Bekleyen PR (${esik}+ gün): ${liste.length}; bakılamayan depo: ${bakilamayanDepo.length}`);
  if (bakilamayanDepo.length) console.log(`::warning::${bakilamayanDepo.length} depoya bakılamadı (jeton erişimi); bekleyen PR issue'sunda listelendi.`);
}
