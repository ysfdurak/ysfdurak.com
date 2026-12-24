// Zamanlanmış iş izlemenin saf kuralları (scripts/is-izleme.mjs kullanır, scripts/is-izleme.test.mjs dener).

// Üst üste başarısız: işin son `n` bitmiş çalışmasının hepsi başarısız (failure, timed_out, startup_failure).
// Neden (19 Aralık 2026): istatistik arşivi gizli anahtar eksik olduğu için 15 Aralık'tan beri her gece başarısız
// bitti; iş "çalışıyor" göründüğü için (son çalışma taze) 60 gün ve gecikme denetimi bunu görmedi.
// İptal edilen (cancelled) ve atlanan (skipped) çalışma sayılmaz: başarısızlık da başarı da değildir.
export const BASARISIZ = new Set(['failure', 'timed_out', 'startup_failure']);

export function ustUsteBasarisiz(calismalar, n = 3) {
  const biten = (calismalar || []).filter((r) => r.status === 'completed' && !['cancelled', 'skipped'].includes(r.conclusion))
    .sort((a, b) => new Date(b.created_at) - new Date(a.created_at)).slice(0, n);
  if (biten.length < n || !biten.every((r) => BASARISIZ.has(r.conclusion))) return null;
  return { adet: n, ilk: biten[n - 1].created_at, son: biten[0].created_at, url: biten[0].html_url };
}

// İzlemenin kendisi bu denetime girmez (23 Aralık 2026): bulgu varken bilerek kırmızı biter, yani kendi geçmişi "üst üste
// başarısız" görünür. Bunu bulgu sayınca yine kırmızı bitiyor ve tek bulgusu kendisi olduğu hâlde bir daha yeşile dönemiyordu.
// Çökerse GitHub e-postası haber verir; kendi çöküşünü zaten kendisi bildiremez.
export const KENDISI = 'ysfdurak.com is-izleme.yml';

export function ustUsteSorunu(depo, yol, calismalar) {
  return `${depo} ${yol.split('/').pop()}` === KENDISI ? null : ustUsteBasarisiz(calismalar);
}

// Takvim dışı zamanlama (21 Aralık 2026): zamanlanmış işler sunucudaki tetikçiyle başlar (sunucu/tetik/takvim.txt).
// Takvime yazılmamış iş GitHub'ın zamanlayıcısına kalır ve saatlerce geç koşar; istatistik arşivi bu yüzden günün
// kaydını ertesi güne yazdı, Zimmet'in aylık durum.yml'si de takvimde yoktu. Çalıştığı için gecikme denetimi görmez.
// Takvim satırı: dakika saat gün ay haftagünü depo akış [girdiler] — biz yalnız (depo, akış) çiftine bakarız.
export function takvimOku(metin) {
  const ciftler = new Set();
  for (const ham of metin.split('\n')) {
    const p = ham.split('#')[0].trim().split(/\s+/);
    if (p.length >= 7) ciftler.add(`${p[5]} ${p[6]}`);
  }
  return ciftler;
}

// İş akışı dosyası nerede (23 Aralık 2026)? GitHub, silinmiş ya da yalnız bir dalda duran iş akışlarını da listeler. Ana
// dalda dosyanın bulunmaması (404 → null) "okuyamadım" değildir; yalnız yetki ya da sınır hatası (403 → undefined) öyledir.
// Ayrım yokken altı açık depo her gün "bakılamadı" diye yazıldı, Kesit'in `kaynak` dalındaki aylık işlerinin hiç
// başlamadığı da görülmedi. Ana dalda yoksa `kaynak` dalına bakılır; orada da yoksa iş zamanlanmış değildir (yer: 'yok').
export const EK_DAL = 'kaynak';

export async function dosyaBul(oku, depo, yol) {
  const ana = await oku(depo, yol, '');
  if (ana) return { yer: 'ana', takvimAdi: depo, icerik: ana };
  if (ana === undefined) return { yer: 'okunamadi' };
  const ek = await oku(depo, yol, EK_DAL);
  if (ek) return { yer: EK_DAL, takvimAdi: `${depo}@${EK_DAL}`, icerik: ek };
  return { yer: ek === undefined ? 'okunamadi' : 'yok' };
}

// saglik-kontrolu.yml bilerek takvimde yok: sunucuyu dışarıdan izler, sunucu düşerse tetiklenemezdi.
export const TAKVIM_DISI = new Set(['ysfdurak.com saglik-kontrolu.yml']);

export function takvimdeYok(takvim, depo, yol) {
  const anahtar = `${depo} ${yol.split('/').pop()}`;
  return !takvim.has(anahtar) && !TAKVIM_DISI.has(anahtar);
}

// İstatistik arşivi sunucuda koşar (24 Aralık 2026, sunucu/istatistik): Actions'ta değil, o yüzden yukarıdaki
// zamanlanmış iş denetimi onu görmez. Sunucu düşen koşuyu kendisi bildirir; hiç koşmuyorsa (kurulmamış, zamanlayıcı
// durmuş) bildiremez. Gece yazılan son commit 2 günden eskiyse sorun sayılır.
export function arsivBayatGun(sonCommitIso, simdi = Date.now()) {
  if (!sonCommitIso) return Infinity;
  const gun = (simdi - new Date(sonCommitIso).getTime()) / 864e5;
  return gun > 2 ? gun : 0;
}
