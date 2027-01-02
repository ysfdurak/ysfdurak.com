<!-- bolum: Arayüz -->
### Silme sonucu ekranın görünmeyen yerinde kaldı
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=dusuk · bulan=claude · uygulanir=claude-ortami
**Nerede:** `web/js/app.js` (onay kutusu ve silme sonucu)
**Ne oldu:** Yayından önce yakalandı (1.13.0). Onay açılınca odak alttaki düğmeye gittiği için kırmızı başlık yukarı kaydı. Silme bitince panel aşağıda kaldığı için "19 öğe silindi, sayılar aynı" kutusu görünmedi.
**Kök neden:** Odak, düğmeyi görünür kılmak için paneli kaydırdı. Panel yeniden çizilirken kaydırma yeri korundu. Ekran testi metnin sayfada olduğuna bakıyordu, görünür olduğuna bakmıyordu.
**Nasıl yakalandı:** Gerçek Power BI Desktop'ta 1280 × 820 pencerede elle deneme.
**Düzeltme:** Odak kaydırmadan verilir, kutunun başı görünür yere getirilir. İşlem bitince panel başa döner.
**Kural:** Onay ve sonuç kutusunun sayfada olması yetmez, görünür alanda olması gerekir; ekran testi yerini ölçer.
**Koruma:** measure-sieve `tests/ekran/desktop_dugmesi_testi.py` DD-12 (başlık görünür yerde) ve DD-13 (sonuç panelin başında).
**Türdeş:** Aynı pencerede düzeltme ve geri alma da panelin başına döner. Öteki projelerde kaydırmalı yan panelde silme onayı yok.
**Anahtar:** scrollIntoView, preventScroll, odak, görünür alan, Measure Sieve
