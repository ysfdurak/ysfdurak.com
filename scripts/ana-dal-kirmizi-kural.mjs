// Ana dalda kırmızı işler: saf kurallar (scripts/ana-dal-kirmizi.mjs kullanır).
const KIRMIZI = new Set(['failure', 'timed_out', 'startup_failure']);
const GUN = 864e5;

/**
 * Bir iş akışının aynı daldaki bitmiş koşularından bulgu çıkarır; yoksa null.
 * - Son koşu kırmızıysa bulgudur (kaç koşudur sürdüğüyle).
 * - Son koşu yeşil ama son 24 saatte kırmızı varsa yine bulgudur ("sonra yeşil"): gece testinin yedek zamanlanmış koşusu asıl
 *   işi atlayıp "success" bitiyor ve gerçek kırmızıyı örtüyordu (ortak yük testi, 26 Aralık 2026).
 * İptal edilen, atlanan ve süren koşu sayılmaz.
 */
export function kirmiziBulgu(kosular, simdi = Date.now()) {
  const l = (kosular || []).filter((k) => k.status === 'completed' && (KIRMIZI.has(k.conclusion) || k.conclusion === 'success'))
    .sort((a, b) => Date.parse(b.created_at) - Date.parse(a.created_at));
  const ilk = l.findIndex((k) => KIRMIZI.has(k.conclusion));
  if (ilk < 0) return null;
  const k = l[ilk], yeni = simdi - Date.parse(k.created_at) < GUN;
  if (ilk > 0 && !yeni) return null;
  let adet = 0;
  while (l[ilk + adet] && KIRMIZI.has(l[ilk + adet].conclusion)) adet++;
  return { url: k.html_url, zaman: k.created_at, adet, yeni, sonraYesil: ilk > 0 };
}

/** Yeni kırmızılar üstte, sonra en son koşan. */
export const sirala = (b) => [...b].sort((x, y) => y.yeni - x.yeni || Date.parse(y.zaman) - Date.parse(x.zaman));

export function satir(b) {
  const [, ay, gun, sa] = new Date(Date.parse(b.zaman) + 3 * 36e5).toISOString().match(/-(\d\d)-(\d\d)T(\d\d:\d\d)/);   // Türkiye UTC+3
  const saat = `${gun}.${ay} ${sa}`;
  const ek = [b.yeni ? 'YENİ' : 'süren', b.adet > 1 ? `üst üste ${b.adet}` : '', b.sonraYesil ? 'sonraki koşu yeşil' : ''].filter(Boolean).join(', ');
  return `- KIRMIZI ${b.depo}${b.dal === 'main' ? '' : '@' + b.dal} · ${b.ad} · ${saat} (${ek}) ${b.url}`;
}
