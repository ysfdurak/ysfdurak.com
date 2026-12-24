<!-- bolum: Ürün ve iş mantığı -->
### Kesit Excel'de tekrar yoktu
**Etiket:** proje=kesit-excel · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-excel `docs/js/durum.js`, `docs/js/sayfalar.js` (24 Aralık 2026)
**Ne oldu:** Çözülen alıştırma bir daha karşına çıkmıyordu; unutulanı bulmanın yolu dersi baştan açmaktı.
**Kök neden:** Tekrar SQL'de yazılmış, sonraki uygulamalara taşınmamış.
**Nasıl yakalandı:** Aile denetiminde özellik karşılaştırması.
**Düzeltme:** 'Tekrar' bölümü. Görev gizli kopya verisiyle de sorulur: sayılar değişir, ezberlenen sonuç tutmaz, formülü yeniden kurmak gerekir. Eski çözülmüşler günde 10'ar dağıtılır.
**Kural:** Bir Kesit'e öğrenme özelliği eklenince öteki dördünde var mı diye bakılır.
**Koruma:** kesit-excel `tests/kayit.test.mjs`, `tests/tarayici_on_test.py`
**Türdeş:** kesit-istatistik'te de yoktu (KIS-03), kesit-python'da yarımdı (KPY-03).
**Anahtar:** aralıklı tekrar, gizli kopya, Excel
