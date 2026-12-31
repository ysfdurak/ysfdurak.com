// Ek özet: ortak ölçümün göremediğini uygulamanın kendisinden okur (31 Aralık 2026). Pusula'nın ziyaretçi, ekran ve işlemleri
// olcum.js'ten gelir; Claude'dan (MCP) kullanım tarayıcıdan geçmediği, geri bildirim de Pusula'da durduğu için iç ağdan alınır.
// projeler.json kaydında "ek": { "url": "http://pusula:8080/ic/istatistik.json", "anahtar": "ORTAM_DEGISKENI", "sayfa": "..." }.
// Anahtar ortam değişkeninden okunur (dosyada durmaz). Okunamazsa o bölüm "okunamadı" der, sayfanın gerisi çalışır.

/** @returns {(ayar: object, gun: number) => Promise<object|null>} */
export function ekOkuyucu(ortam = process.env, { zamanAsimi = 3000, fetchFn = fetch } = {}) {
  return async (ayar, gun) => {
    const d = ayar?.ek;
    const anahtar = d?.anahtar ? ortam[d.anahtar] : '';
    if (!d?.url || !anahtar) return null;
    try {
      const u = new URL(d.url);
      u.searchParams.set('gun', String(gun));
      const r = await fetchFn(u, { headers: { Authorization: `Bearer ${anahtar}` }, signal: AbortSignal.timeout(zamanAsimi) });
      if (!r.ok) return null;
      return await r.json();
    } catch {
      return null;
    }
  };
}

/** Ana tablo satırına uygulamada duran geri bildirimi ekler; okunamadıysa satır bunu söyler. Hiç ziyaret yoksa satır açılır. */
export function ekSatir(proje, satir, e) {
  const s = satir || { proje, ziyaretci: 0, oturum: 0, geriDonen: 0, kanallar: [], kuruluKisi: 0, ortOturumSn: 0, yeniGeriBildirim: 0, hata: { adet: 0, tur: 0 } };
  return { ...s, ekOkunamadi: !e, geriBildirim: e?.geriBildirim?.adet ?? 0, ortPuan: e?.geriBildirim?.ortalamaPuan ?? null };
}
