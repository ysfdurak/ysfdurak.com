// Zamanlanmış iş izleme: bütün portföy depolarındaki zamanlanmış iş akışları gerçekten çalışıyor mu?
// Neden: GitHub, 60 gün etkinlik olmayan depoda zamanlanmış iş akışlarını sessizce kapatır (disabled_inactivity);
// sağlık kontrolü, yük testi ya da güvenlik taraması haber vermeden durabilir (hata defteri: "Zamanlanmış iş akışları
// sessizce duruyordu"). Bu betik her gün bakar; duran iş için "durdu" etiketli issue açar, düzelince kapatır.
//
// Yerelde deneme (issue açmaz, gh CLI ile okur):  GH_CLI=1 ISSUE_AC=false node scripts/is-izleme.mjs
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { dosyaBul, ustUsteSorunu, takvimOku, takvimdeYok, arsivBayatGun } from './is-izleme-kural.mjs';

const SAHIP = 'ysfdurak';
const TOKEN = process.env.GITHUB_TOKEN;
// Gizli depolar (envanterde tur "gizli", ör. istatistik) iş akışının kendi jetonuyla okunamaz. IZLEME_TOKEN (Actions read,
// yalnız okuma) gizli anahtarı varsa onlar da izlenir; yoksa raporda "bakılamadı" diye adlarıyla yazılır, sessiz geçilmez.
const OKUMA_TOKEN = process.env.IZLEME_TOKEN || TOKEN;
const GIZLI = Object.entries(JSON.parse(readFileSync(new URL('../araclar/portfoy/envanter.json', import.meta.url), 'utf8')).depolar)
  .filter(([, v]) => (v.tur || []).includes('gizli')).map(([k]) => k);
const DEPOLAR = ['ysfdurak.com', ...readFileSync(new URL('../araclar/guvenlik/depolar.txt', import.meta.url), 'utf8')
  .split('\n').map((s) => s.trim()).filter((s) => s && !s.startsWith('#') && s !== 'ysfdurak.com'),
  ...(process.env.IZLEME_TOKEN || process.env.GH_CLI ? GIZLI : [])];

const TAKVIM = takvimOku(readFileSync(new URL('../sunucu/tetik/takvim.txt', import.meta.url), 'utf8'));

// Dönüş: null = yok (404), undefined = okunamadı (403: yetki ya da istek sınırı).
const gh = async (yol, secenek = {}) => {
  if (process.env.GH_CLI && !secenek.method) {
    try { return JSON.parse(execFileSync('gh', ['api', yol], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] })); } catch (e) { return /HTTP 404/.test(String(e.stderr)) ? null : undefined; }
  }
  const r = await fetch(`https://api.github.com${yol}`, {
    ...secenek,
    headers: { ...((secenek.method ? TOKEN : OKUMA_TOKEN) ? { authorization: `Bearer ${secenek.method ? TOKEN : OKUMA_TOKEN}` } : {}), accept: 'application/vnd.github+json', 'content-type': 'application/json' },
  });
  if (r.status === 404) return null;
  // Okuma isteğinde 403: jeton o depoya ya da yola yetkili değil (19 Aralık 2026: IZLEME_TOKEN yalnız Actions read ile
  // oluşturulunca iş akışı dosyasını okuyamadı ve bütün izleme çöktü). Depo "bakılamayan" sayılır, öteki depolar sürer.
  if (r.status === 403 && !secenek.method) return undefined;
  if (!r.ok && r.status !== 422) throw new Error(`GitHub API ${r.status} ${yol}: ${(await r.text()).slice(0, 200)}`);
  return r.status === 204 ? null : r.json();
};

// cron ifadesinden "en geç kaç günde bir çalışmalı" (pay ile)
function azamiGun(cron) {
  const [, , gun, , haftaGunu] = cron.trim().split(/\s+/);
  if (gun && gun !== '*' && !gun.startsWith('*/')) return 32;   // ayda bir
  // haftada bir: 10 gün. GitHub zamanlanmış çalışmayı saatlerce geciktirebiliyor ya da hiç başlatmıyor (7 Aralık 2026'da dış
  // bağlantı kontrolü atlandı); 8 günlük eşik tek kaçan çalışmada alarm veriyordu. İki hafta üst üste kaçarsa yine yakalanır.
  if (haftaGunu && haftaGunu !== '*') return 10;
  return 2;                                                      // günlük ya da daha sık
}

const sorunlar = [];
const bakilamayan = [];
let bakilan = 0;
for (const depo of DEPOLAR) {
  const liste = await gh(`/repos/${SAHIP}/${depo}/actions/workflows?per_page=100`);
  if (!liste) { bakilamayan.push(depo); continue; }
  for (const wf of liste.workflows || []) {
    if (!wf.path?.startsWith('.github/workflows/')) continue;
    const { yer, takvimAdi, icerik } = await dosyaBul((d, y, dal) => gh(`/repos/${SAHIP}/${d}/contents/${y}${dal ? `?ref=${dal}` : ''}`), depo, wf.path);
    if (yer === 'okunamadi') { if (!bakilamayan.includes(depo)) bakilamayan.push(depo); continue; }
    if (yer === 'yok') continue;   // silinmiş ya da eski deneme dalında kalmış: zamanlaması yok
    const metin = icerik?.content ? Buffer.from(icerik.content, 'base64').toString('utf8') : '';
    const cronlar = [...metin.matchAll(/^\s*-\s*cron:\s*['"]([^'"]+)['"]/gm)].map((m) => m[1]);
    if (!cronlar.length) continue;
    bakilan++;
    const ad = `${depo} · ${wf.name}`;
    if (takvimdeYok(TAKVIM, takvimAdi, wf.path)) sorunlar.push({ ad: `${ad} · takvimde yok`, url: wf.html_url, baslik: `⏰ Takvimde yok: ${ad}`,
      neden: `zamanlanmış ama sunucu/tetik/takvim.txt'te satırı yok; GitHub'ın saatlerce geciken zamanlayıcısına kalıyor. Takvime "dakika saat gün ay haftagünü ${takvimAdi} ${wf.path.split('/').pop()}" satırını ekle, sunucuda bash ~/ysfdurak.com/sunucu/kurulum-tetik.sh çalıştır.` });
    if (wf.state !== 'active') {
      sorunlar.push({ ad, url: wf.html_url, neden: wf.state === 'disabled_inactivity' ? '60 gün etkinlik olmadığı için GitHub kapattı' : `durum: ${wf.state}` });
      continue;
    }
    const sinir = Math.min(...cronlar.map(azamiGun));
    // Takvimdeki işi iki yol başlatır: GitHub'ın zamanlayıcısı (schedule) ve sunucudaki tetikçi (workflow_dispatch,
    // sunucu/tetik, 10 Aralık 2026). İkisinden en yenisi sayılır; yalnız schedule'a bakmak tetikçi çalışırken
    // GitHub'ın gecikmesini "durdu" diye raporlardı. Elle başlatılan çalışma da sayılır: iş çalışıyor demektir.
    const [zam, tet] = await Promise.all(['schedule', 'workflow_dispatch'].map((olay) =>
      gh(`/repos/${SAHIP}/${depo}/actions/workflows/${wf.id}/runs?event=${olay}&per_page=1`)));
    const run = [zam?.workflow_runs?.[0], tet?.workflow_runs?.[0]].filter(Boolean)
      .sort((a, b) => new Date(b.created_at) - new Date(a.created_at))[0];
    const gun = run ? (Date.now() - new Date(run.created_at).getTime()) / 864e5 : Infinity;
    const yeni = (Date.now() - new Date(wf.updated_at || wf.created_at).getTime()) / 864e5 < sinir; // yeni eklenen ya da zamanlaması yeni değişen iş
    // Üst üste başarısız (19 Aralık 2026): iş çalışıyor ama her seferinde kırmızı bitiyor (istatistik arşivi dört gece).
    const son = await gh(`/repos/${SAHIP}/${depo}/actions/workflows/${wf.id}/runs?status=completed&exclude_pull_requests=true&per_page=10`);
    const kirmizi = ustUsteSorunu(depo, wf.path, son?.workflow_runs);
    if (kirmizi) sorunlar.push({ ad: `${ad} · üst üste başarısız`, url: kirmizi.url, baslik: `🔴 Üst üste ${kirmizi.adet} başarısız: ${ad}`,
      neden: `son ${kirmizi.adet} çalışmanın hepsi başarısız (${kirmizi.ilk.slice(0, 10)} – ${kirmizi.son.slice(0, 10)}). Son çalışmanın günlüğünü aç; gizli anahtar, izin ya da bağımlılık eksikliği en sık neden.` });
    if (gun > sinir && !yeni) sorunlar.push({ ad, url: wf.html_url, neden: run ? `son çalışma (zamanlanmış ya da tetikçi) ${Math.floor(gun)} gün önce (beklenen en çok ${sinir} gün)` : 'hiç zamanlanmış çalışma yok' });
  }
}

// Tetikçi canlı mı? is-izleme.yml takvimde her gün var (sunucu/tetik/takvim.txt); sunucu onu her gün workflow_dispatch
// ile başlatmalı. 2 günden eski ya da hiç yoksa tetikçi kurulmamış ya da durmuştur: işler GitHub'ın saatlerce geciken
// zamanlayıcısına kalır (14 Aralık 2026: kurulum-tetik.sh hiç çalıştırılmamıştı, dört gün fark edilmedi).
{
  const tet = await gh(`/repos/${SAHIP}/ysfdurak.com/actions/workflows/is-izleme.yml/runs?event=workflow_dispatch&per_page=1`);
  const son = tet?.workflow_runs?.[0];
  const gun = son ? (Date.now() - new Date(son.created_at).getTime()) / 864e5 : Infinity;
  if (gun > 2) sorunlar.push({ ad: 'Sunucu · Tetikçi (ysf-tetik)', url: `https://github.com/${SAHIP}/ysfdurak.com/blob/main/sunucu/kurulum-tetik.sh`,
    neden: (son ? `tetikçinin başlattığı son iş ${Math.floor(gun)} gün önce` : 'tetikçinin başlattığı iş hiç yok') +
      '. Sunucuda: `sudo /usr/local/bin/ysf-tetik durum` ve `tail /var/log/ysf-tetik.log`; kurulu değilse `bash ~/ysfdurak.com/sunucu/kurulum-tetik.sh`.' });
}

// İstatistik arşivi sunucuda (ysf-istatistik): son commit 2 günden eskiyse zamanlayıcı kurulmamış ya da durmuştur.
if (DEPOLAR.includes('istatistik')) {
  const c = await gh(`/repos/${SAHIP}/istatistik/commits?per_page=1`);
  const gun = c === undefined ? 0 : arsivBayatGun(c?.[0]?.commit?.committer?.date);
  if (gun) sorunlar.push({ ad: 'Sunucu · İstatistik arşivi (ysf-istatistik)', url: `https://github.com/${SAHIP}/ysfdurak.com/blob/main/sunucu/kurulum-istatistik.sh`,
    neden: (Number.isFinite(gun) ? `arşive son yazım ${Math.floor(gun)} gün önce` : 'arşivde hiç commit yok') +
      '. Sunucuda: `systemctl list-timers ysf-istatistik.timer` ve `journalctl -u ysf-istatistik -n 50`; kurulu değilse `bash ~/ysfdurak.com/sunucu/kurulum-istatistik.sh`.' });
}

console.log(`${DEPOLAR.length} depoda ${bakilan} zamanlanmış iş akışına bakıldı; ${sorunlar.length} sorun.`);
const gizliBakilmadi = GIZLI.filter((d) => !DEPOLAR.includes(d));
if (bakilamayan.length || gizliBakilmadi.length) {
  console.log(`Bakılamayan depolar: ${[...bakilamayan, ...gizliBakilmadi].join(', ')}` + (bakilamayan.length || gizliBakilmadi.length ? ' (gizli depolar için IZLEME_TOKEN gizli anahtarı gerekir: Actions read ve Contents read)' : ''));
}
for (const s of sorunlar) console.log(`- ${s.ad}: ${s.neden}`);

const REPO = process.env.GITHUB_REPOSITORY;
if (!TOKEN || !REPO || process.env.ISSUE_AC === 'false') process.exit(sorunlar.length ? 1 : 0);

const ETIKET = 'durdu';
const isaret = (s) => `<!-- is-izleme:${s.ad} -->`;
await gh(`/repos/${REPO}/labels`, { method: 'POST', body: JSON.stringify({ name: ETIKET, color: 'fbca04', description: 'Zamanlanmış iş çalışmıyor' }) });
const acik = (await gh(`/repos/${REPO}/issues?state=open&labels=${ETIKET}&per_page=100`)) || [];
for (const s of sorunlar) {
  if (acik.some((i) => i.body?.includes(isaret(s)))) continue;
  await gh(`/repos/${REPO}/issues`, { method: 'POST', body: JSON.stringify({
    title: s.baslik || `⏸ Durdu: ${s.ad}`, labels: [ETIKET],
    body: `${isaret(s)}\n**İş akışı:** ${s.url}\n**Neden:** ${s.neden}\n\n` + (s.baslik ? 'Nedeni giderip **Run workflow** ile bir kez çalıştır; başarılı bitince bu kayıt kendiliğinden kapanır.'
      : 'Yeniden açmak: iş akışı sayfasında **Enable workflow**, sonra **Run workflow**. Düzelince bu kayıt kendiliğinden kapanır.'),
  }) });
  console.log(`Issue açıldı: ${s.ad}`);
}
for (const i of acik) {
  if (sorunlar.some((s) => i.body?.includes(isaret(s)))) continue;
  await gh(`/repos/${REPO}/issues/${i.number}/comments`, { method: 'POST', body: JSON.stringify({ body: '🟢 Yeniden çalışıyor.' }) });
  await gh(`/repos/${REPO}/issues/${i.number}`, { method: 'PATCH', body: JSON.stringify({ state: 'closed', state_reason: 'completed' }) });
  console.log(`Issue kapandı: ${i.title}`);
}
process.exit(sorunlar.length ? 1 : 0);
