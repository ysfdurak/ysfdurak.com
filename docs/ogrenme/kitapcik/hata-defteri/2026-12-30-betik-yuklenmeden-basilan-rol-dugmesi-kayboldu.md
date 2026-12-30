<!-- bolum: Arayüz -->
### Betik yüklenmeden basılan rol düğmesi kayboldu
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-30 · ciddiyet=orta · bulan=canli-izleme · uygulanir=worker
**Nerede:** `app/uygulama.tsx` → demo giriş ekranı, rol düğmeleri
**Ne oldu:** Yavaş ağda ziyaretçi rol seçiyor, hiçbir şey olmuyordu; hata iletisi de yoktu. İkinci basışta giriyordu.
**Kök neden:** 20 Aralık'ta açılışı hızlandırmak için giriş ekranı HTML'de hazır gelmeye başladı. Düğme görünüyor ama işlevini sonradan yüklenen betik veriyor; arada basılırsa tıklama hiçbir yere gitmiyor.
**Nasıl yakalandı:** Canlı testte rol düğmesine basıldı, sunucuya hiç giriş isteği gitmedi. Aynı test önce bir kez zaman aşımına uğramış, nedeni bulunamamıştı; testin giriş isteklerini yazdırması nedeni gösterdi. İlk yerel deneme yanlış "sorun yok" dedi: gecikmeyi veren kod testi de durdurduğu için tıklama betikten sonraya kalmıştı.
**Düzeltme:** Erken basış küçük bir satır içi betikle saklanır, sayfa hazır olunca giriş yapılır; beklerken liste soluklaşır.
**Kural:** HTML'de hazır gelen düğme ya betiksiz de çalışır (gerçek bağlantı ya da form) ya da erken basışı saklar. Betik gecikmesi denenirken betikler tutulur, basılır, sonra bırakılır; bekleme (`sleep`) tıklamayı da geciktirir.
**Koruma:** `tests/ekran/kayma_testi.py` 3b betikleri tutup basar; her PR'da ve canlı testte koşar. Düzeltmesiz sürümde kırmızı olduğu görüldü. ortak: yok: yalnız ilk ekranı HTML'de hazır gelen projeyi ilgilendirir.
**Türdeş:** Aday Atölyesi'nin ilk ekranı da hazır gelir; ana düğmeleri `#start` gibi gerçek bağlantı olduğundan erken basış kaybolmaz (kod okunarak bakıldı). VPS projelerinin HTML'inde hazır rol düğmesi bulunmadı.
**Anahtar:** hidrasyon, erken tıklama, hazır HTML, ilk ekran, rol düğmesi
