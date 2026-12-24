// Derlenmiş sitedeki (dist/) DIŞ bağlantıları gerçekten açar ve yönlendirmeleri adım adım izler.
// İç bağlantılar baglanti-kontrolu.mjs'te, canlı uygulamaların ayakta olup olmadığı saglik-kontrolu.mjs'te.
// Bu betik ikisinin arasındaki boşluğu kapatır: sayfalardaki her dış adres (Dene düğmeleri ?lang= dahil,
// GitHub depoları, Rehber'deki uygulama bağlantıları, indirme adresleri...) doğru yere varıyor mu?
//
// Sonuç türleri:
//   🔴 kırık      : 4xx/5xx, bağlantı hatası ya da zaman aşımı → betik hata koduyla biter
//   🟠 başka yere : yönlendirme sonunda başka bir alan adına varıldı (ör. alt alan adı → github.io)
//   🟡 yönlendirme: aynı alan adında farklı yola gidildi (genelde zararsız, adres güncellenebilir)
//   ⚪ atlandı    : botları engelleyen siteler (LinkedIn) ya da mailto
//   ⚪ doğrulanamadı: sunucunun sertifika zinciri eksik (ör. kvkk.gov.tr) ya da yurt dışı bağlantıyı kabul etmeyen
//                   kamu sitesi (*.gov.tr, YURT_DISINA_KAPALI). Tarayıcılar eksik halkayı kendisi
//                   tamamlayıp açar, Node açamaz; kırık sayılmaz, raporda elle bakılsın diye görünür.
//                   Otomatik istemciye 403 veren siteler de buradadır (OTOMATIGE_403).
// https://ysfdurak.com/... ile yazılmış mutlak bağlantılar internete gidilmeden dist/ içinde aranır
// (yeni eklenen sayfa henüz yayında olmadığı için canlıda 404 verir).
//
// Kullanım: npm run build && node scripts/dis-baglanti-kontrolu.mjs
import { readFileSync, readdirSync, existsSync, statSync, appendFileSync } from 'node:fs';
import { join, relative } from 'node:path';

const DIST = new URL('../dist/', import.meta.url).pathname;
const SITE = 'ysfdurak.com';
const UA = 'ysfdurak-saglik-kontrolu/1.0 (+https://github.com/ysfdurak/ysfdurak.com)';
const ATLA = [/(^|\.)linkedin\.com$/];
// Bilinen, kasıtlı alan adı değişimleri (kaynak host → varış host). Örn. GitHub'ın kendi yönlendirmeleri.
// Bilinen, zararsız aynı-alan yönlendirmeleri (kaynak yol deseni → varış yol deseni).
const BEKLENEN = [
  [/\/releases\/latest$/, /\/releases\/tag\//], // GitHub "son sürüm" kısa yolu
  [/^https:\/\/aday\.ysfdurak\.com\/$/, /\/workspace$/], // Aday Atölyesi kök adresi çalışma alanına açılır
];
const SERTIFIKA = /CERT|SIGNATURE|ISSUER|SELF_SIGNED/;
// Yurt dışındaki veri merkezlerinden gelen bağlantıyı kabul etmeyen Türk kamu siteleri (GitHub makineleri ABD'de).
// Bu sitelerde bağlantı kurulamaması (zaman aşımı, bağlantı reddi) sayfa kırık demek değildir: "doğrulanamadı" olur ve
// raporda elle bakılsın diye görünür. 4xx/5xx yanıtı gelirse yine kırıktır. (10 Aralık 2026: kvkk.gov.tr iki koşuda
// UND_ERR_CONNECT_TIMEOUT verdi; 30 Kasım'da sertifika nedeniyle "doğrulanamadı"ydı.)
const YURT_DISINA_KAPALI = [/(^|\.)gov\.tr$/];
const BAGLANTI = /CONNECT_TIMEOUT|ECONNREFUSED|ECONNRESET|ETIMEDOUT|EAI_AGAIN|zaman aşımı|UND_ERR_SOCKET/; // EAI_AGAIN: geçici DNS hatası (18 Aralık 2026, kvkk.gov.tr)
// Otomatik istemciye 403 veren ama tarayıcıda açılan siteler: yalnız 403 "doğrulanamadı" olur; 404/410/5xx yine kırıktır.
// lean.org 401 döner (24 Aralık 2026; sayfa duruyor).
// (17 Aralık 2026: BAuA'nın KIM sayfası açılıyor, denetime 403 dönüyor.)
const OTOMATIGE_403 = [/(^|\.)baua\.de$/, /(^|\.)sagepub\.com$/, /(^|\.)lean\.org$/]; // sagepub: Motmans 2012 makalesi tarayıcıda açılıyor (18 Aralık 2026)
// Otomatik istemciye 404 veren ama tarayıcıda açılan siteler: yalnız 404 "doğrulanamadı" olur, raporda elle bakılsın diye görünür.
// (18 Aralık 2026: HSE'nin titreşim risk değerlendirmesi sayfası tarayıcıda ve arama motorunda açık, denetime 404 dönüyor.)
const OTOMATIGE_404 = [/(^|\.)hse\.gov\.uk$/];
const IZINLI_GECIS = [
  [/^github\.com$/, /^(codeload\.github\.com|objects\.githubusercontent\.com|release-assets\.githubusercontent\.com)$/],
];

if (!existsSync(DIST)) {
  console.error('dist/ yok: önce npm run build');
  process.exit(1);
}

const sayfalar = [];
(function gez(d) {
  for (const f of readdirSync(d)) {
    const p = join(d, f);
    if (statSync(p).isDirectory()) gez(p);
    else if (f.endsWith('.html')) sayfalar.push(p);
  }
})(DIST);

/** adres → bulunduğu sayfalar */
const adresler = new Map();
const yerelHatalar = [];
for (const sayfa of sayfalar) {
  const html = readFileSync(sayfa, 'utf8');
  for (const m of html.matchAll(/\s(?:href|src|poster)="(https?:\/\/[^"]+)"/g)) {
    const adres = m[1].replace(/&amp;/g, '&');
    const yer = '/' + relative(DIST, sayfa).replace(/index\.html$/, '');
    let u;
    try { u = new URL(adres); } catch { yerelHatalar.push(`${yer} → ${adres} (geçersiz adres)`); continue; }
    if (u.hostname === SITE || u.hostname === 'www.' + SITE) {
      const yol = decodeURIComponent(u.pathname).replace(/^\//, '');
      const var_ = [yol, join(yol, 'index.html'), yol + '.html'].some((a) => existsSync(join(DIST, a)) && statSync(join(DIST, a)).isFile());
      if (!var_ && u.pathname !== '/') yerelHatalar.push(`${yer} → ${adres} (sitede böyle bir sayfa yok)`);
      continue;
    }
    if (!adresler.has(adres)) adresler.set(adres, new Set());
    adresler.get(adres).add(yer);
  }
}

const bekle = (ms) => new Promise((r) => setTimeout(r, ms));

async function izle(adres) {
  const zincir = [];
  let su = adres;
  for (let adim = 0; adim < 8; adim++) {
    let r;
    for (let deneme = 1; ; deneme++) {
      try {
        // Bazı sunucular HEAD'i desteklemez; doğrudan GET, gövde okunmadan kapatılır.
        r = await fetch(su, { redirect: 'manual', headers: { 'user-agent': UA, accept: 'text/html,*/*' }, signal: AbortSignal.timeout(20000) });
        break;
      } catch (e) {
        if (deneme >= 3) return { zincir, hata: e.name === 'TimeoutError' ? 'zaman aşımı' : (e.cause?.code ?? e.message) };
        await bekle(3000 * deneme);
      }
    }
    try { await r.body?.cancel(); } catch {}
    zincir.push({ adres: su, durum: r.status });
    if (r.status >= 300 && r.status < 400 && r.headers.get('location')) {
      su = new URL(r.headers.get('location'), su).href;
      continue;
    }
    // 429/5xx bir kez daha denenir (anlık yoğunluk)
    if (r.status === 429 || r.status >= 500) {
      await bekle(5000);
      try {
        const r2 = await fetch(su, { redirect: 'manual', headers: { 'user-agent': UA }, signal: AbortSignal.timeout(20000) });
        try { await r2.body?.cancel(); } catch {}
        zincir[zincir.length - 1].durum = r2.status;
      } catch {}
    }
    return { zincir };
  }
  return { zincir, hata: 'çok fazla yönlendirme' };
}

const normal = (h) => h.replace(/^www\./, '');
function sinifla(adres, sonuc) {
  const ilk = new URL(adres);
  if (ATLA.some((r) => r.test(ilk.hostname))) return 'atlandi';
  if (sonuc.hata) return SERTIFIKA.test(sonuc.hata) || (YURT_DISINA_KAPALI.some((r) => r.test(ilk.hostname)) && BAGLANTI.test(sonuc.hata)) ? 'dogrulanamadi' : 'kirik';
  const son = sonuc.zincir.at(-1);
  if ((son.durum === 403 || son.durum === 401) && OTOMATIGE_403.some((r) => r.test(new URL(son.adres).hostname))) return 'dogrulanamadi';
  if (son.durum === 404 && OTOMATIGE_404.some((r) => r.test(new URL(son.adres).hostname))) return 'dogrulanamadi';
  if (son.durum >= 400) return 'kirik';
  const varis = new URL(son.adres);
  if (normal(varis.hostname) !== normal(ilk.hostname)) {
    const izinli = IZINLI_GECIS.some(([a, b]) => a.test(ilk.hostname) && b.test(varis.hostname));
    return izinli ? 'tamam' : 'baska';
  }
  // Yalnız http→https, sondaki eğik çizgi ya da dil parametresinin temizlenmesi gibi farklar "tamam" sayılır.
  const sade = (u) => { const x = new URL(u); x.protocol = 'https:'; x.searchParams.delete('lang'); return normal(x.hostname) + x.pathname.replace(/\/$/, '') + x.search; };
  if (sade(son.adres) === sade(adres)) return 'tamam';
  return BEKLENEN.some(([a, b]) => a.test(adres) && b.test(son.adres)) ? 'tamam' : 'yonlendirme';
}

const liste = [...adresler.keys()].sort();
const sonuclar = new Map();
let i = 0;
async function isci() {
  while (i < liste.length) {
    const adres = liste[i++];
    const ilk = new URL(adres);
    if (ATLA.some((r) => r.test(ilk.hostname))) { sonuclar.set(adres, { zincir: [], tur: 'atlandi' }); continue; }
    const s = await izle(adres);
    s.tur = sinifla(adres, s);
    sonuclar.set(adres, s);
  }
}
await Promise.all(Array.from({ length: 6 }, isci));

const ETIKET = { kirik: '🔴 kırık', baska: '🟠 başka yere', yonlendirme: '🟡 yönlendirme', dogrulanamadi: '⚪ doğrulanamadı', atlandi: '⚪ atlandı', tamam: '🟢 tamam' };
const satir = (adres) => {
  const s = sonuclar.get(adres);
  const zincir = s.zincir.map((z) => `${z.durum}`).join(' → ') + (s.hata ? ` ✗ ${s.hata}` : '');
  const varis = s.zincir.at(-1)?.adres ?? '';
  const yerler = [...adresler.get(adres)].slice(0, 3).join(', ') + (adresler.get(adres).size > 3 ? ` +${adresler.get(adres).size - 3}` : '');
  return `| ${ETIKET[s.tur]} | ${adres} | ${zincir} | ${varis !== adres ? varis : ''} | ${yerler} |`;
};

const sayim = {};
for (const s of sonuclar.values()) sayim[s.tur] = (sayim[s.tur] ?? 0) + 1;
const SIRA = ['kirik', 'baska', 'yonlendirme', 'dogrulanamadi'];
const sorunlu = liste.filter((a) => SIRA.includes(sonuclar.get(a).tur))
  .sort((a, b) => SIRA.indexOf(sonuclar.get(a).tur) - SIRA.indexOf(sonuclar.get(b).tur));

let rapor = `## Dış bağlantı kontrolü\n\n${sayfalar.length} sayfada ${liste.length} farklı dış adres. `
  + Object.entries(sayim).map(([k, v]) => `${ETIKET[k]}: ${v}`).join(' · ') + '\n\n';
if (yerelHatalar.length) rapor += `### Sitenin kendi adresiyle yazılmış kırık bağlantılar\n\n${[...new Set(yerelHatalar)].map((h) => `- ${h}`).join('\n')}\n\n`;
if (sorunlu.length) {
  rapor += '### İncelenecekler\n\n| Durum | Adres | HTTP zinciri | Varılan adres | Geçtiği sayfalar |\n|---|---|---|---|---|\n' + sorunlu.map(satir).join('\n') + '\n\n';
}
rapor += '<details><summary>Tüm adresler</summary>\n\n| Durum | Adres | HTTP zinciri | Varılan adres | Geçtiği sayfalar |\n|---|---|---|---|---|\n'
  + liste.map(satir).join('\n') + '\n\n</details>\n';

console.log(rapor);
if (process.env.GITHUB_STEP_SUMMARY) appendFileSync(process.env.GITHUB_STEP_SUMMARY, rapor);
// Yalnız kesin kırıklar işi kırmızı yapar; "başka yere" ve "yönlendirme" raporda uyarı olarak kalır.
if ((sayim.kirik ?? 0) > 0 || yerelHatalar.length) process.exit(1);
