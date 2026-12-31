<!-- bolum: Ürün ve iş mantığı -->
### Kurulu uygulama üçüncü cihaz türü sayıldı, mobil ve masaüstü payları saptı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-31 · ciddiyet=orta · bulan=kullanici · uygulanir=vps
**Nerede:** `sunucu/olcum/src/depo.js` (`kanalSql`, `kanallar`), `sunucu/olcum/src/yonetim.js` (`kanalSatirlari`, `kanalKisa`)
**Ne oldu:** Telefona kurulu uygulamadan (PWA) giren kişi mobil sayılmıyordu; mobil ve masaüstü payları 100'e tamamlanmıyordu. Yalnız kurulu uygulamadan gelinen projede ana liste "%0 · %0" yazıyordu.
**Kök neden:** İki ayrı soru (hangi cihaz, nasıl açtı) tek sınıflamaya konmuştu. Eski test bu davranışı doğru diye sabitliyordu ("mobil sayılmaz").
**Nasıl yakalandı:** Kullanıcı panelde oranların saptığını fark etti.
**Düzeltme:** Her oturum kendi cihazında sayılır, paylar her zaman 100 eder. Kurulu uygulama cihaz satırının altında ayrıca gösterilir. Hesap sorgu anında yapıldığı için geçmiş dönemler de düzelir.
**Kural:** Pay gösteren tablonun satırları tek soruya cevap verir ve toplamı 100 eder; ikinci soru ayrı satır ya da ayrı tablo olur.
**Koruma:** `sunucu/olcum/test/pwa-kurulum.test.js` ve `sunucu/olcum/test/olcum.test.js` cihaz payı denemeleri (site kontrolü iş akışı)
**Türdeş:** Ortak panel bütün projeleri gösterir, hepsinde birlikte düzelir. Kendi panelinde cihaz payı hesaplayan başka proje arandı: `git grep -E "payYuzde|kaynak = 'pwa'|['"]pwa['"]|cihaz.{0,30}(oran|pay|yuzde)"`: pusula-is-takip@31356fbed8: 0 dosya eşleşti · destek-merkezi@ceb8222382: 0 dosya eşleşti · diyalog-atolyesi@45a9ae4613: 0 dosya eşleşti · termin-olasiligi@f51e0f175f: 0 dosya eşleşti · nabiz@bd8db1296a: 0 dosya eşleşti · zimmet@ef13bda4b8: 0 dosya eşleşti · kalkan@e3d5bde1db: 2 dosya eşleşti (server/app.js, web/app.js), ikisi de ilgisiz: giriş deneme sınırı ve ortak tablet işareti, pay hesabı yok · emanet@3dddd0b3cd: 0 dosya eşleşti · ariza-defteri@ac057e93a0: 0 dosya eşleşti · nabiz-analiz@03f1f142f3: 0 dosya eşleşti
**Anahtar:** cihaz payı, mobil, masaüstü, kurulu uygulama, PWA, yüzde, kanallar, GROUPING SETS
