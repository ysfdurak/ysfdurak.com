// Dış kesinti izleme, Cloudflare'in zamanlayıcısıyla (wrangler.jsonc → triggers.crons, 5 dakikada bir).
// Neden: GitHub Actions'taki sağlık kontrolü (.github/workflows/saglik-kontrolu.yml) GitHub'ın zamanlayıcısına bağlı;
// 14–15 Aralık 2026'da 18 saat hiç çalışmadı ve beş uygulamanın dışarıdan kapandığı kesinti alarmsız geçti. Sunucudaki
// nöbetçi kapları içeriden yokladığı için Caddy/Cloudflare yolundaki kesintiyi göremez; sunucu tetikçisi de kendi
// düşüşünü bildiremez. Bu kontrol ikisinden de bağımsızdır.
//
// Hedefler GitHub'daki kontrolle aynı listeden gelir (scripts/saglik-hedefler.mjs ← src/data/projects.ts).
// Bildirim:
//   NTFY_URL      (gizli değer) https://ntfy.sh/<konu>: telefona anlık bildirim; nöbetçinin konusu kullanılabilir.
//   GITHUB_TOKEN  (gizli değer) ysfdurak.com'da Issues okuma-yazma izni: durum tek bir "kesinti" issue'sunda tutulur
//                 (aynı alarm her 5 dakikada tekrarlanmasın diye), düzelince kapanır.
// İkisi de yoksa yalnız Workers günlüğüne yazar (zarar vermez). Kurulum: docs/IZLEME.md → "Cloudflare zamanlayıcısı".
import { PROJECTS } from '../src/data/projects.ts';
import { hedefleriKur, tekKontrol } from '../scripts/saglik-hedefler.mjs';

const DEPO = 'ysfdurak/ysfdurak.com';
const ETIKET = 'kesinti';
const ISARET = '<!-- dis-izleme:';
// Ücretsiz planda tek çalıştırmada en çok 50 alt istek: kontrol için en çok 42, kalan GitHub ve ntfy'ye.
const KONTROL_BUTCE = 42;
const TEKRAR_BEKLE_MS = 10_000;

// Bu Worker'ın kendi adresi (ysfdurak.com) dışarıda bırakılır: Worker düşerse zamanlayıcı da çalışmaz; onu GitHub'daki
// kontrol görür. Kendi kendine istek göndermek de gereksiz yük.
export function izlenecekler(projeler = PROJECTS) {
  return hedefleriKur(projeler).filter((h) => h.host !== 'ysfdurak.com');
}

// Önce hepsi bir kez; düşenler bütçe yettiğince iki kez daha (tek seferlik dalgalanma alarm üretmesin).
export async function denetle(hedefler, getir = fetch, bekle = (ms) => new Promise((r) => setTimeout(r, ms))) {
  let harcanan = hedefler.length;
  const sonuc = await Promise.all(hedefler.map(async (h) => ({ ...h, ...(await tekKontrol(h, getir)) })));
  for (let tur = 0; tur < 2; tur++) {
    const dusen = sonuc.filter((s) => !s.ok);
    if (!dusen.length || harcanan + dusen.length > KONTROL_BUTCE) break;
    await bekle(TEKRAR_BEKLE_MS);
    harcanan += dusen.length;
    await Promise.all(dusen.map(async (s) => Object.assign(s, await tekKontrol(s, getir))));
  }
  return sonuc;
}

const isaretli = (urller) => `${ISARET}${JSON.stringify(urller)} -->`;
export function issueDurumu(govde) {
  const i = (govde || '').indexOf(ISARET);
  if (i < 0) return null;
  try { return JSON.parse(govde.slice(i + ISARET.length, govde.indexOf(' -->', i))); } catch { return []; }
}

// Ne yapılacağına karar ver (yan etkisiz, test edilir): ac | guncelle | kapat | yok
export function karar(dusenUrller, acikIssue) {
  const once = acikIssue ? issueDurumu(acikIssue.body) ?? [] : null;
  if (dusenUrller.length && !acikIssue) return 'ac';
  if (!dusenUrller.length && acikIssue) return 'kapat';
  if (acikIssue && JSON.stringify([...once].sort()) !== JSON.stringify([...dusenUrller].sort())) return 'guncelle';
  return 'yok';
}

function govdeYaz(dusen) {
  const satir = dusen.map((s) => `- **${s.ad}** · ${s.url} · ${s.neden}`).join('\n');
  return `${isaretli(dusen.map((s) => s.url).sort())}\nCloudflare zamanlayıcısındaki dış kontrol (worker/saglik.js, 5 dakikada bir) şu adreslere dışarıdan ulaşamadı:\n\n${satir}\n\nSon kontrol: ${new Date().toISOString()}. Hepsi düzelince bu kayıt kendiliğinden kapanır.\n\nİlk bakılacaklar: \`sudo docker ps\`, içeriden \`curl -sk --resolve <alan>:443:127.0.0.1 https://<alan>/healthz\` (içeride 200, dışarıda 521 ise Caddy/Cloudflare yolu: \`cd ~/ysfdurak.com/sunucu/altyapi && sudo docker compose restart caddy\`).`;
}

async function github(env, yol, secenek = {}) {
  const r = await fetch(`https://api.github.com/repos/${DEPO}${yol}`, {
    ...secenek,
    headers: {
      authorization: `Bearer ${env.GITHUB_TOKEN}`,
      accept: 'application/vnd.github+json',
      'content-type': 'application/json',
      'user-agent': 'ysfdurak-dis-izleme',
    },
  });
  if (!r.ok) throw new Error(`GitHub ${r.status}: ${(await r.text()).slice(0, 200)}`);
  return r.status === 204 ? null : r.json();
}

async function ntfy(env, baslik, mesaj, oncelik) {
  if (!env.NTFY_URL) return;
  const u = new URL(env.NTFY_URL);
  // JSON ile: başlıktaki Türkçe harfler HTTP başlığında bozuluyordu (sunucu/nobetci.sh ile aynı yol).
  await fetch(u.origin, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ topic: u.pathname.slice(1), title: baslik, message: mesaj, priority: oncelik, tags: [oncelik >= 4 ? 'rotating_light' : 'white_check_mark'] }),
  }).catch((e) => console.log('ntfy gönderilemedi:', e.message));
}

export async function zamanlanmis(env) {
  const sonuc = await denetle(izlenecekler());
  const dusen = sonuc.filter((s) => !s.ok);
  console.log(`dış izleme: ${sonuc.length - dusen.length}/${sonuc.length} çalışıyor${dusen.length ? ` · düşen: ${dusen.map((s) => `${s.ad} (${s.neden})`).join(', ')}` : ''}`);
  if (!env.GITHUB_TOKEN) {
    if (dusen.length) console.log('GITHUB_TOKEN yok: durum tutulamıyor, bildirim gönderilmedi (docs/IZLEME.md).');
    return;
  }
  const acik = (await github(env, `/issues?state=open&labels=${ETIKET}&per_page=50`)).find((i) => issueDurumu(i.body) !== null);
  const yap = karar(dusen.map((s) => s.url), acik);
  const ozet = dusen.map((s) => s.ad).join(', ');
  if (yap === 'ac') {
    const i = await github(env, '/issues', { method: 'POST', body: JSON.stringify({ title: `🔴 Kesinti (dış izleme): ${dusen.length} adres`, labels: [ETIKET], body: govdeYaz(dusen) }) });
    await ntfy(env, `Kesinti: ${dusen.length} adres dışarıdan kapalı`, `${ozet}\n${i.html_url}`, 5);
  } else if (yap === 'guncelle') {
    await github(env, `/issues/${acik.number}`, { method: 'PATCH', body: JSON.stringify({ title: `🔴 Kesinti (dış izleme): ${dusen.length} adres`, body: govdeYaz(dusen) }) });
    await ntfy(env, `Kesinti değişti: ${dusen.length} adres kapalı`, `${ozet}\n${acik.html_url}`, 4);
  } else if (yap === 'kapat') {
    const dk = Math.round((Date.now() - new Date(acik.created_at).getTime()) / 60000);
    await github(env, `/issues/${acik.number}/comments`, { method: 'POST', body: JSON.stringify({ body: `🟢 Hepsi dışarıdan yeniden açık. Kesinti yaklaşık **${dk} dakika** sürdü.` }) });
    await github(env, `/issues/${acik.number}`, { method: 'PATCH', body: JSON.stringify({ state: 'closed', state_reason: 'completed' }) });
    await ntfy(env, 'Kesinti bitti', `Bütün adresler dışarıdan açık (yaklaşık ${dk} dk sürdü).`, 3);
  }
}
