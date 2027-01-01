<!-- bolum: Ürün ve iş mantığı -->
### ALTER TABLE ile eklenen sütun için şemada yok deniyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/project.js` (şema toplama)
**Ne oldu:** Klasör taramasında şema yalnız `CREATE TABLE`'dan toplanıyordu. Başka dosyada `ALTER TABLE … ADD` ile eklenen sütun "şemada olmayan sütun" diye bildiriliyordu; 522 dosyalık bir klasörde 910 uyarı vardı.
**Kök neden:** Klasörün tek kurulum betiği olduğu varsayılmıştı; gerçek klasörlerde tablo zamanla büyür ve aynı ad iki yerde ayrı kurulabilir.
**Nasıl yakalandı:** Tablo matrisi gerçek bir klasörle denenirken bulgu sayısı 3.796 görününce.
**Düzeltme:** Sonradan eklenen sütunlar ve çakışan tanımlar birleştirilir; geçiş klasöründe uyarı bilgi notudur (sorgu-haritasi PR #112).
**Kural:** "Yok" diyen kural, bilginin eksik toplanmış olabileceği her yolu (sonradan ekleme, ikinci tanım, eski dosya) sayar.
**Koruma:** `sorgu-haritasi/tests/proje-tekrar.test.mjs` (her PR'da). ortak: yok: SQL şemasını yalnız bu proje toplar
**Türdeş:** `git grep -E "ALTER TABLE"`: ysfdurak.com@ca965499ac: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@38b6d2d79a: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 1 dosya eşleşti (web/js/disa.js) · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 22 dosya eşleşti (dialect.js, cx.js, c10.js …) · kesit-python@6178d0cbdf: 8 dosya eşleşti (kaynak/v2/x3/sqlalchemy-orm.js, x_2.js, kaynak/v2/i5/django-giris.js …) · kesit-powerbi@682cdc6630: 5 dosya eşleşti (app/bank.js, app/c12.js, app/c17.js …) · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@04d41ebeee: 0 dosya eşleşti · Değerlendirme: eşleşmeler Kesit'in ders sorguları ve sentetik veri aracının ürettiği SQL'dir; şema toplayan başka proje yok
**Anahtar:** ALTER TABLE, şema, olmayan sütun, migration
