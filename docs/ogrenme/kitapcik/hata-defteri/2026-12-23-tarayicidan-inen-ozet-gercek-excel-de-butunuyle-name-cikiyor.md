<!-- bolum: Belge ve içerik doğruluğu -->
### Tarayıcıdan inen özet gerçek Excel'de bütünüyle #NAME? çıkıyordu
**Etiket:** proje=otopano · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Otopano tarayıcı sürümü, `html/src/ozxl.js` (23 Aralık 2026)
**Ne oldu:** Tarayıcıdan indirilen Excel özetinde bütün hesaplı hücreler gerçek Excel'de `#AD?` / `#NAME?` gösterdi. LibreOffice'te aynı dosya doğru açılıyordu.
**Kök neden:** Bir sayfaya ait adlar birbirini sayfa adı olmadan çağırıyordu. LibreOffice bu adı aynı sayfada arayıp buluyor, Excel kitap düzeyinde arıyor ve bulamıyor. Dosya yalnız LibreOffice ile denetlenmişti.
**Nasıl yakalandı:** Dosya kullanıcının bilgisayarındaki gerçek Excel'de açılınca.
**Düzeltme:** Ad tanımlarının içindeki her ad sayfa adıyla yazılıyor (otopano #17). TR ve EN çıktı gerçek Excel'de yeniden açıldı, sayılar bağımsız hesapla aynı.
**Kural:** Formüllü Excel üreten her çıktı en az bir kez gerçek Excel'de açılır; LibreOffice'in doğru göstermesi yeterli kanıt değildir. Ad tanımı başka bir sayfa adını çağırıyorsa sayfa adıyla yazılır.
**Koruma:** `otopano/html/test/ozet_gorunum.js`: üretilen dosyadaki ad tanımlarında sayfa adı olmayan çağrı kalırsa kırmızı.
**Türdeş:** Ad tanımı yazan öteki üretici Bütçe Sapma'nın Power Query şablonu; gerçek Excel'de açıldı, bu hata yok.
**Anahtar:** #NAME?, #AD?, tanımlı ad, sayfa kapsamlı ad, LibreOffice farkı, Excel çıktısı
