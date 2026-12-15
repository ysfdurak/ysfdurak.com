// "Haber ver" kanalları: yeni kurum kurulumu, yeni tarayıcı hatası ve yeni geri bildirim. Her kanal isteğe bağlı ve
// birbirinden bağımsız; biri hata verirse diğeri yine gönderilir. ntfy dış servistir: habere geri bildirimin metni ve
// e-posta adresi yazılmaz (yalnız proje, puan, ekran); tamamı yönetim sayfasında okunur.
//
//  ntfy (anlık telefon bildirimi): KURULUM_HABER_URL=https://ntfy.sh/<konu>
//  E-posta (Cloudflare Email Service, REST API; Worker gerekmez):
//    CF_HESAP_ID            Cloudflare hesap kimliği
//    CF_EPOSTA_ANAHTAR      yalnız e-posta gönderme izni olan API anahtarı (token)
//    KURULUM_EPOSTA_KIMDEN  gönderen; Email Service'e eklenmiş alan adında olmalı (ör. bildirim@ysfdurak.com)
//    KURULUM_EPOSTA_KIME    alıcı
//  Dört değişkenden biri eksikse e-posta kanalı kapalıdır (sessizce).

const EPOSTA = /^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$/;

/** @returns {{ kanallar: string[], haberVer: (metin: string) => Promise<void> }} */
export function haberci(ortam, { getir = fetch, gunluk = console } = {}) {
  const gorevler = [];
  if (/^https:\/\//.test(ortam.KURULUM_HABER_URL || '')) {
    gorevler.push(['ntfy', async (metin) => {
      const r = await getir(ortam.KURULUM_HABER_URL, { method: 'POST', body: metin, signal: AbortSignal.timeout(5000) });
      if (!r.ok) throw Error(`ntfy ${r.status}`);
    }]);
  }
  const { CF_HESAP_ID: hesap, CF_EPOSTA_ANAHTAR: anahtar, KURULUM_EPOSTA_KIMDEN: kimden, KURULUM_EPOSTA_KIME: kime } = ortam;
  if (/^[0-9a-f]{32}$/.test(hesap || '') && anahtar && EPOSTA.test(kimden || '') && EPOSTA.test(kime || '')) {
    gorevler.push(['eposta', async (metin) => {
      const r = await getir(`https://api.cloudflare.com/client/v4/accounts/${hesap}/email/sending/send`, {
        method: 'POST',
        headers: { Authorization: `Bearer ${anahtar}`, 'Content-Type': 'application/json' },
        body: JSON.stringify({
          from: kimden,
          to: kime,
          subject: metin.slice(0, 150),
          text: `${metin}\n\nAyrıntı: https://olcum.ysfdurak.com/yonetim\n`,
        }),
        signal: AbortSignal.timeout(8000),
      });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || j.success === false) throw Error(`e-posta ${r.status} ${(j.errors || []).map((e) => e.code).join(',')}`);
    }]);
  }
  return {
    kanallar: gorevler.map(([ad]) => ad),
    haberVer: async (metin) => {
      const s = await Promise.allSettled(gorevler.map(([, f]) => f(metin)));
      s.forEach((x, i) => { if (x.status === 'rejected') gunluk.error(`Haber (${gorevler[i][0]}) gönderilemedi:`, x.reason?.message); });
    },
  };
}
