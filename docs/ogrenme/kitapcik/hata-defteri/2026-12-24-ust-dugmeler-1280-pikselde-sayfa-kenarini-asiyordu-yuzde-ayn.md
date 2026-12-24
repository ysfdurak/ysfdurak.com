<!-- bolum: Arayüz -->
### Üst düğmeler 1280 pikselde sayfa kenarını aşıyordu, yüzde aynı ekranda iki türlü yazılıyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** butce-sapmasi-rapor-otomasyonu, `python/web/style.css`, `python/web/app.js`, `python/web/dosyalar.js` (24 Aralık 2026)
**Ne oldu:** "Rapor oluştur" düğmesi içerik sınırını 29 piksel aşıyordu. Aynı sayfada "(%20,54)" ile "-0,25%" yan yanaydı.
**Kök neden:** 1280 ve üstünde düğme sırasına `flex: none` verilmişti ama başlık satırı alta inmeye izin vermiyordu. Yüzde yazan yardımcı fonksiyon sayıyı dile göre biçimliyor, işareti her dilde sona koyuyordu; cümle kuran satırlar işareti elle başa yazıyordu.
**Nasıl yakalandı:** Görsel tasarım gözüyle 1280 piksel ekran görüntüsü.
**Düzeltme:** Sığmayan sıra bütün hâlinde başlığın altına iner. Yüzde işareti tek yerden ve dile göre. Telefonda düğmeler sola hizalı, başlık altındaki boşluk azaldı.
**Kural:** `flex: none` verilen sıranın kabı `flex-wrap` almalı. Dile göre değişen işaret (yüzde, para) sayıyı yazan tek fonksiyonda durur.
**Koruma:** `python/tests/test_arayuz_grafik.py` › YuzdeVeDugmeTest (önce 3 kırmızı)
**Türdeş:** Dosya önizlemesi eksi yüzdeyi "%-0,25" yazıyordu, birlikte düzeldi. Rapor sayfaları (`analiz.py`) işareti zaten başa yazıyor.
**Anahtar:** flex-wrap, taşma, yüzde işareti, yerelleştirme
