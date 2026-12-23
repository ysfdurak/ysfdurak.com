<!-- bolum: Arayüz -->
### Yönetici özeti sayı listesiydi, grafikte değer okunmuyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu,otopano · tarih=2026-12-23 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** Bütçe Sapma (Python raporu, Power Query şablonu, makro) ve Otopano (tarayıcı çıktısı, Excel eklentisi) yönetici özeti sayfaları (23 Aralık 2026)
**Ne oldu:** Özet sayfaları alt alta gösterge listesi ve kalıp cümlelerdi; grafiklerde değer yazmıyordu. Kullanıcı "çok yapay duruyor, görsel olarak da iyi değil, veri etiketleri de olmalı" dedi.
**Kök neden:** Sayfa, eldeki bütün göstergeleri göstermek için yazılmıştı; okuyanın ilk sorusundan (sonuç ne, neden, nereye bakmalıyım) başlanmamıştı. Testler sayıların doğruluğuna bakıyordu, okunurluğa bakmıyordu.
**Nasıl yakalandı:** Kullanıcı gerçek Excel'de açılan özete bakınca.
**Düzeltme:** Üstte sonucu söyleyen cümle, kartlar, değer etiketli grafikler, en çok ayrılan kalemler; bütün göstergeler altta. Beş üretici de aynı düzene geçti ve gerçek Excel'de TR ve EN açılıp bakıldı (Bütçe #68, otopano #17 ve #18).
**Kural:** Yönetici özeti sonuç cümlesiyle başlar, grafiğin değeri grafiğin üstünde okunur. Yeni çıktı sayfası bitmiş sayılmadan önce gerçek programda açılıp gözle bakılır.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/python/tests/test_analiz.py` ve `otopano/html/test/ozet_gorunum.js`: her grafikte değer etiketi, kartların yeri ve ızgara çizgisinin kapalı olması. Metnin yapay durup durmadığı otomatik denetlenemiyor; gözle bakılır.
**Türdeş:** Excel özeti üreten öteki proje ShiftFlow; onda ayrı bir yönetici özeti sayfası yok.
**Anahtar:** yönetici özeti, veri etiketi, grafik etiketi, yapay metin, Excel raporu, okunurluk
