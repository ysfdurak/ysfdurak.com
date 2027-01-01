<!-- bolum: Sunucu, yük ve yayın -->
### Komut satırı her bulguda bütün dosyayı yeniden arıyordu, büyük modelde bitmiyordu
**Etiket:** proje=measure-sieve · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve `mcp/cli.mjs` (bulgunun dosyadaki satırını bulan `yer` işlevi)
**Ne oldu:** 3.000 ölçülü, 20 MB'lık gerçek bir Power BI projesinde komut satırı 200 saniyede bitmedi. GitHub eylemini kullanan biri denetimi takılmış görecekti.
**Kök neden:** Her bulgu için bütün dosyanın bütün satırları baştan, satır başına yeni bir düzenli ifadeyle aranıyordu. Süre bulgu sayısı × satır sayısı ile büyüyordu; denenen projeler küçük olduğu için görünmedi.
**Nasıl yakalandı:** Ücretsiz bir rakip araçla 296 gerçek projede yan yana koşulup süreler karşılaştırıldı; tek bir proje bizde bitmedi.
**Düzeltme:** Tablo, ölçü ve sütun başlıkları bir kez okunup dizine yazılır, bulgu dizinden bulunur. Aynı proje 1,7 saniye; öteki 293 projede bulgular birebir aynı. measure-sieve #81.
**Kural:** Bulgu başına dosyayı baştan arama yapılmaz; önce dizin kurulur. Dosya okuyan her komut, binlerce öğeli bir girdiyle ve süre sınırıyla sınanır.
**Koruma:** `measure-sieve/tests/rapor-kurallari.test.mjs` (3.000 ölçülü model, süre sınırı ve satır doğruluğu). ortak: yok: girdi biçimi projeye özgü, her projenin büyük dosya testi kendi deposunda
**Türdeş:** sorgu-haritasi: aynı işi yapan komut satırı 3.000 yordamlık dosyada denendi, 1,9 saniye. · ysfdurak.com, ysfdurak.github.io, aday_atolyesi, ivme-oneri-kaizen, pusula-is-takip, destek-merkezi, diyalog-atolyesi, termin-olasiligi, nabiz, zimmet, kalkan, emanet, ariza-defteri, nabiz-analiz, kiyas, sentetik-veri-atolyesi, tesvik-laboratuvari, sirdas, durus-ergonomi, video-zaman-etudu, butce-sapmasi-rapor-otomasyonu, kivilcim-zihin-oyunlari, kesit-sql, kesit-python, kesit-powerbi, kesit-istatistik, kesit-excel, ingilizce-ogrenme-atolyesi, ShiftFlow, unite-atolyesi, warehouse-decision-lab, otopano, sorter-studio: bulgunun dosyadaki satırını sonradan arayan komut satırı yok. Arama      1 satır  sorgu-haritasi:web/js/ortak/core.js
**Anahtar:** komut satırı, yavaş, büyük model, satır arama, dizin, süre sınırı, 3.000 ölçü
