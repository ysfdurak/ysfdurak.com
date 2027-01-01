<!-- bolum: Sunucu, yük ve yayın -->
### Sayfaya eklenen bağlantı tek dosyalık paketin derlemesini durdurdu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `ssms/build.mjs`, `web/index.html`
**Ne oldu:** Alt bilgiye "Kurallar" bağlantısı eklenince SSMS'in tek dosyalık paketi derlenmedi; PR'ın test işi kırmızı kaldı ve bu hemen görülmedi.
**Kök neden:** Paket, sayfada bilmediği bir yerel dosya görünce bilerek durur. Yeni bağlantı eklenirken bu paket yerelde yeniden derlenmedi.
**Nasıl yakalandı:** Yerelde SSMS ekran testi "derleme klasörü yok" deyince CI sonucuna bakıldı.
**Düzeltme:** Tek dosyalık sayfada bağlantı site adresine gider (sorgu-haritasi PR #113).
**Kural:** Paketlenen bir ürünün testi önce paketi yeniden derler. Her gönderimden sonra PR'ın bütün işlerine bakılır.
**Koruma:** `sorgu-haritasi/ssms/build.mjs` (bilinmeyen dosyada durur) ve `sorgu-haritasi/tests/ekran/ssms_testi.py` (bağlantı adresi; CI her PR'da önce derler). ortak: yok: tek dosyalık paket yalnız bu projede
**Türdeş:** `git grep -E "beklenmeyen dış dosya"`: ysfdurak.com@ad777a990e: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@38b6d2d79a: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@04d41ebeee: 0 dosya eşleşti · Değerlendirme: tek dosyaya gömülen sayfa paketi başka projede yok
**Anahtar:** SSMS, tek dosya, paket, derleme, bağlantı
