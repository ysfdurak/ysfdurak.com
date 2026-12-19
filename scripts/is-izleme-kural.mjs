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
