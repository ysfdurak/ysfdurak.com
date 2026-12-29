<!-- bolum: Ürün ve iş mantığı -->
### Test verisindeki yakın tarih günü gelince testi kıracaktı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-29 · ciddiyet=dusuk · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen · `tests/ek-tur-aksiyon.test.ts` ve aksiyon tarihi yazan öteki testler
**Ne oldu:** Testler aksiyon hedefi olarak 30 Aralık 2026 ve 15 Ocak 2027 yazıyordu. Program geçmiş tarihi reddettiği için o günler geçince kod değişmeden testler kırmızı olacaktı.
**Kök neden:** Tarih yazıldığı gün "yeterince ileri" görünmüştü; program ise bugünle karşılaştırıyor.
**Nasıl yakalandı:** Claude testleri saati 90 gün ileri alarak koşturunca.
**Düzeltme:** Tarihler 2099 yapıldı.
**Kural:** Bugünle karşılaştırılan tarih testte ya bugünden hesaplanır ya da çok ileri yazılır.
**Koruma:** Test dosyalarında tarih 2099; ileri tarihle koşu elle yapıldı. ortak: yok: saati ileri alan koşu her projenin test aracına göre ayrı kurulur, otomatikleşmedi.
**Türdeş:** kalkan'da aynı hata vardı, 15 Ocak 2027'de kırılacaktı (kalkan #86). İlk düzeltme 2099 yazdı ve kırmızı oldu, çünkü Kalkan en çok bir yıl ileriyi kabul ediyor; tarih bugünden hesaplandı. zimmet ileri tarihle yeşil. destek-merkezi'nde ileri tarihle iki demo sınırı testi kırmızı, nedeni incelenmedi. termin-olasiligi testleri burada bugünün tarihiyle de kırmızı (ortam), sonuç alınamadı. Öteki depolar koşulmadı (açık iş).
**Anahtar:** test, tarih, hedef tarih, zaman bombası
