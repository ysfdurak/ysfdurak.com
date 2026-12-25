<!-- bolum: Arayüz -->
### SQL Atölyesi yedek geri yüklenince yanlış bölümü açtı
**Etiket:** proje=ortak · tarih=2026-12-25 · ciddiyet=dusuk · bulan=claude · uygulanir=statik
**Nerede:** SQL Atölyesi · ana sayfa, “İlerlemeyi yedekle ya da geri yükle”
**Ne oldu:** Ana sayfaya “Uygulama olarak kur” satırı eklenince, yedek geri yüklendikten sonra yedek bölümü yerine kurulum bölümü açılıyordu; “geri yüklendi” iletisi görünmüyordu. Yayına çıkmadan düzeldi.
**Kök neden:** Kod sayfadaki ilk açılır bölümü seçiyordu; yeni satır onun önüne geçti.
**Nasıl yakalandı:** Çevrimdışı kullanım testi, geri yükleme iletisini göremeyince durdu.
**Düzeltme:** Bölüm artık yedek kutusunun kendisinden bulunuyor.
**Kural:** Bir öğe sayfadaki sırasıyla değil, kendi kimliğiyle ya da içindeki öğeden bulunur.
**Koruma:** Gizli sql-atolyesi deposunda `tests/cevrimdisi_test.py` geri yükleme iletisini denetler; tarayıcı istediği için Cloudflare derlemesinde koşmaz, göndermeden önce elle çalıştırılır.
**Türdeş:** Yalnız bu uygulamada böyle bir bölüm var.
**Anahtar:** SQL Atölyesi, yedek, details, seçici
