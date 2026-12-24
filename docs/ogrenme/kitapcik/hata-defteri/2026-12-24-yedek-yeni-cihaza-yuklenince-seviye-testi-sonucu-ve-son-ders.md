<!-- bolum: Ürün ve iş mantığı -->
### Yedek yeni cihaza yüklenince seviye testi sonucu ve son ders kayboluyordu
**Etiket:** proje=kesit-excel · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-excel, `docs/js/durum.js` (`temizle`, `birlestir`) (24 Aralık 2026)
**Ne oldu:** Yedek dosyasında `seviye: m5` vardı, yükleyen cihazda "önerilen modül" boş kaldı. İki sekmede de öbür sekmenin seviyesi alınmıyordu.
**Kök neden:** Dışa aktarma bütün kaydı yazıyor, içe alma yalnız adıyla sayılan alanları geçiriyordu; seviye ve son ders o listede yoktu.
**Nasıl yakalandı:** Denetimde yedek indirildi, temiz tarayıcıya yüklendi, ana sayfa karşılaştırıldı.
**Düzeltme:** İki alan biçimi denetlenerek alınır; cihazda varsa cihazdaki kalır. Açık öbür sekmeden geliyorsa yeni yazılan kazanır.
**Kural:** Kayda yeni alan eklenince dışa aktarma, temizleme ve birleştirme aynı işte güncellenir; test yazılan her alanın geri geldiğine bakar.
**Koruma:** kesit-excel `tests/tarayici_on_test.py` (CI'da `tarayici-on-test`)
**Türdeş:** kesit-istatistik `v9-app.js`: `placement` birleştirmede taşınıyor (kod okundu). kesit-powerbi, sql, python denenmedi.
**Anahtar:** yedek, içe aktarma, seviye testi, alan kaybı, localStorage
