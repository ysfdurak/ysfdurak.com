// Kesinti izlemenin ortak parçaları: hedef listesi ve tek adres kontrolü.
// İki yerden kullanılır: scripts/saglik-kontrolu.mjs (GitHub Actions, kesinti issue'ları) ve worker/saglik.js
// (Cloudflare'in zamanlayıcısı, 5 dakikada bir; GitHub'ın zamanlayıcısı saatlerce gecikebildiği için, hata defteri
// "Dış sağlık kontrolü bir gün hiç çalışmadı"). Test: node --test scripts/saglik-hedefler.test.mjs
import { kalpYasi } from './kalp.mjs';

// ── Kontrol edilecek adresler ────────────────────────────────────────
// Her hedef için:
//   host     yönlendirmelerden sonra varılması gereken alan adı (varsayılan: url'in kendi alan adı).
//            Başka bir siteye yönlendirme 200 dönse bile sorun sayılır.
//   baslik   sayfanın <title> etiketinde aranacak metin (proje için projects.ts → isaret).
//   icerik   sayfa gövdesinde aranacak metin (başlığı olmayan adresler için: site haritası, /healthz).
export const SABIT = [
  { ad: 'ysfdurak.com (TR)', url: 'https://ysfdurak.com/tr/', baslik: 'Yusuf Durak' },
  { ad: 'ysfdurak.com (EN)', url: 'https://ysfdurak.com/en/', baslik: 'Yusuf Durak' },
  { ad: 'Site haritası', url: 'https://ysfdurak.com/sitemap-index.xml', icerik: '<sitemap' },
  { ad: 'Sunucu (VPS)', url: 'https://app.ysfdurak.com/', icerik: 'çalışıyor' },
  // Nöbetçi her 10 dakikada kalp atışı yazar; 30 dakikadan eskiyse nöbetçi (ya da cron) durmuştur ve sunucu sorunları
  // telefona gitmez (hata defteri: "Nöbetçi kurulu sanılıyordu, hiç kurulmamıştı").
  { ad: 'Nöbetçi (sunucu izleme) kalp atışı', url: 'https://app.ysfdurak.com/nobetci', icerik: 'nobetci ', kalpDk: 30 },
  // Canlı olup henüz projects.ts'te kartı olmayan uygulamalar
  { ad: 'Diyalog Atölyesi', url: 'https://diyalog.ysfdurak.com/', baslik: 'Diyalog' },
  { ad: 'Diyalog Atölyesi · sağlık', url: 'https://diyalog.ysfdurak.com/healthz', icerik: '"ok":true' },
  { ad: 'Kıvılcım', url: 'https://ysfdurak.github.io/kivilcim-zihin-oyunlari/', baslik: 'Kıvılcım' },
];

export function hedefleriKur(PROJECTS) {
  const hedefler = SABIT.map((h) => ({ ...h }));
  for (const p of PROJECTS) {
    if (p.url) hedefler.push({ ad: p.name, url: p.url, baslik: p.isaret });
    if (p.tryUrl) hedefler.push({ ad: `${p.name} · girişsiz demo`, url: p.tryUrl, baslik: p.isaret });
    if (p.urlEn && p.urlEn !== p.url) hedefler.push({ ad: `${p.name} (EN)`, url: p.urlEn, baslik: p.isaret });
    // Sunucuda çalışan uygulamalarda /healthz: uygulama ayakta ve isteğe cevap veriyor mu? (gövde "ok" içermeli)
    if (p.health) hedefler.push({ ad: `${p.name} · sağlık`, url: new URL(p.health, p.url).href, icerik: 'ok' });
  }
  for (const h of hedefler) h.host ??= new URL(h.url).host;
  return hedefler;
}

// ── Tek adres kontrolü ───────────────────────────────────────────────
export const DENEME = 3; // tek seferlik ağ dalgalanması alarm üretmesin
export const BEKLE_MS = 15_000;
export const ZAMAN_ASIMI_MS = 15_000;
export const YAVAS_MS = 5_000;
export const uyu = (ms) => new Promise((r) => setTimeout(r, ms));

export async function tekKontrol(h, getir = fetch) {
  const t0 = Date.now();
  try {
    const r = await getir(h.url, {
      redirect: 'follow',
      signal: AbortSignal.timeout(ZAMAN_ASIMI_MS),
      headers: { 'user-agent': 'ysfdurak-saglik-kontrolu/1.0 (+https://github.com/ysfdurak/ysfdurak.com)' },
    });
    const ms = Date.now() - t0;
    if (r.status >= 400) return { ok: false, ms, neden: `HTTP ${r.status}` };
    const varis = new URL(r.url);
    if (varis.host !== h.host) {
      return { ok: false, ms, neden: `Başka adrese yönlendirildi: ${varis.host}${varis.pathname} (beklenen ${h.host})` };
    }
    const govde = h.baslik || h.icerik ? await r.text() : '';
    if (h.baslik) {
      const baslik = (govde.match(/<title[^>]*>([\s\S]*?)<\/title>/i)?.[1] ?? '').replace(/\s+/g, ' ').trim();
      if (!baslik.includes(h.baslik)) {
        return { ok: false, ms, neden: `Sayfa açıldı ama başlık beklenen gibi değil (“${baslik.slice(0, 80) || 'başlık yok'}”, aranan “${h.baslik}”)` };
      }
    }
    if (h.icerik && !govde.includes(h.icerik)) return { ok: false, ms, neden: `Sayfa açıldı ama beklenen içerik yok (“${h.icerik}”)` };
    if (h.kalpDk) {
      const yas = kalpYasi(govde);
      if (yas == null) return { ok: false, ms, neden: 'Kalp atışı okunamadı' };
      if (yas > h.kalpDk) return { ok: false, ms, neden: `Son kalp atışı ${yas} dakika önce (sınır ${h.kalpDk} dk): nöbetçi ya da cron durmuş olabilir` };
      return { ok: true, ms, neden: `Kalp atışı ${yas} dk önce` };
    }
    return { ok: true, ms, neden: `HTTP ${r.status}${r.redirected ? ` → ${varis.pathname}` : ''}` };
  } catch (e) {
    const ms = Date.now() - t0;
    const neden = e?.name === 'TimeoutError' ? `${ZAMAN_ASIMI_MS / 1000} sn içinde cevap yok` : `Bağlanılamadı (${e?.cause?.code || e?.message || e})`;
    return { ok: false, ms, neden };
  }
}

