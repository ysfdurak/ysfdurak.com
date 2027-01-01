<!-- bolum: Arayüz -->
### Geçmiş tablosunda tarih 46385,49 gibi sayı görünüyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-29 · ciddiyet=dusuk · bulan=claude · uygulanir=masaustu
**Nerede:** Bütçe Sapması Excel makrosu, Çalıştırma Geçmişi ve Eşleştirme Kaydı sayfaları.
**Ne oldu:** Rapor üretilen saat sütunda `46385,49` yazıyordu. Hesap doğruydu, ama kullanıcı hangi satırın ne zaman koşulduğunu okuyamıyordu.
**Kök neden:** Satır yazan ortak yordam değerleri `Value2` ile yazar; bu yol tarihi sayıya çevirir ve hücreye tarih biçimi vermez. Aynı dosyada test sayfası biçimi elle veriyordu, bu iki sayfa vermiyordu.
**Nasıl yakalandı:** `Kurulum.vbs` gerçek Excel'de baştan sona denenirken geçmiş sayfası açıldı. Önceki denemelerde yalnız raporlara bakılmıştı.
**Düzeltme:** İki sütuna tarih biçimi ve genişlik verildi (makro 5.11.8, butce-sapmasi-rapor-otomasyonu #82).
**Kural:** Hücreye `Now` yazan her sütunun biçimi aynı modülde verilir. Deneme yalnız rapora değil, kayıt ve geçmiş sayfalarına da bakar.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/tools/test_vba_araclari.py` (CI: `test.yml`): `RowValues` ile yazılan her `Now` için sütun biçimi arar; eski kodda kırmızı görüldü.
**Türdeş:** Otopano'nun ve öteki depoların VBA kaynaklarında biçimsiz `Now` arandı, bulunmadı.
**Anahtar:** VBA, Value2, Now, NumberFormat, tarih seri numarası, 46385, Çalıştırma Geçmişi
