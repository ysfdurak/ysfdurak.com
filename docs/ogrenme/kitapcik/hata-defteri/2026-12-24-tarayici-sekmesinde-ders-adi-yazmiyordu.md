<!-- bolum: Ürün ve iş mantığı -->
### Tarayıcı sekmesinde ders adı yazmıyordu
**Etiket:** proje=kesit-sql · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-sql · `index.html` (document.title hiç değişmiyordu); kesit-python · `kaynak/app.js` › `render` (24 Aralık 2026)
**Ne oldu:** Birkaç sekme açan kişi hangisinin hangi ders olduğunu göremiyordu; geçmişte hep aynı ad vardı.
**Kök neden:** Tek sayfalı uygulamada ekran değişince sayfa başlığı kendiliğinden değişmez; ad yalnız ölçüm kaydına gidiyordu.
**Nasıl yakalandı:** Beş uygulamanın sekme adını yan yana koyarak.
**Düzeltme:** SQL'de `sekmeAdi()` her çizimde başlığı yazar. Python'da ders, yol ve pratik görevinin adı eklendi (menü adı vardı, ders adı yoktu).
**Kural:** Tek sayfalı uygulamada her ekran geçişi sayfa başlığını da günceller; ekran testi buna bakar.
**Koruma:** `tests/tarayici_on_test.py` (iki depoda, iki dalda)
**Türdeş:** Excel, İstatistik ve Power BI kodunda başlık yazan satır var. Bulgu "öteki dördünde var" diyordu; Python'da ders adı yoktu.
**Anahtar:** document.title, sekme adı, tek sayfalı uygulama
