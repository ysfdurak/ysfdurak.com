<!-- bolum: Ürün ve iş mantığı -->
### Ekran testi, içinde kırmızı hata kutusu olan boş ekranı yeşil geçiyordu
**Etiket:** proje=ariza-defteri · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri · `tests/ekran/ekran.json` "tanimlar" (24 Aralık 2026)
**Ne oldu:** Tanımlar ekranı "OrtakMetin is not defined" kutusuyla boş açılırken test 0 bulgu verdi, hata ana dala girdi.
**Kök neden:** Test taşma, dil ve düzene bakıyordu; ekranın işini yapıp yapmadığına bakan koşul yoktu. Hata yakalanıp kutuya yazıldığı için sayfa hatası da oluşmuyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi. Düzeltmeden sonra aynı bozukluk geri konarak denendi: eski ayar 0 bulgu, yeni ayar 1 bulgu.
**Düzeltme:** Pano ve Tanımlar'da hata kutusu görünürse, Tanımlar'ın sekmelerinde satır sayısı API'dekine uymazsa test kırmızı olur.
**Kural:** Bir ekranın düzen testi önce "hata kutusu görünmüyor ve beklenen liste dolu" koşulunu denetler.
**Koruma:** ariza-defteri `tests/ekran/ekran.json` (test.yml → Ekran testleri); ysfdurak.com `sablonlar/ekran-testleri/test_duzen.py`
**Türdeş:** Ortak şablon `sablonlar/ekran-testleri` da kutuya bakmıyordu; kural `duzen` bölümüne eklendi (ysfdurak.com #660). Depolardaki kopyalar ayrıca güncellenecek.
**Anahtar:** ekran testi, hata kutusu, boş liste, yeşil test
