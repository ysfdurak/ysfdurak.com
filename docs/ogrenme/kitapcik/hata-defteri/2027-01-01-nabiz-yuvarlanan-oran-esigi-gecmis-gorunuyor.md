<!-- bolum: Ürün ve iş mantığı -->
### Nabız: 7 adımda yuvarlanan oran hedefe eşit görünüyor ama adım geçilmemiş
**Etiket:** proje=nabiz · tarih=2027-01-01 · ciddiyet=orta · bulan=kor-test-saha · uygulanir=vps
**Nerede:** `src/cekirdek/olgunluk.js` › `olgunluk` (kanıt metinleri), `src/cekirdek/bicim.js` › `yuzde`
**Ne oldu:** Reach truck için "Kontrol uyumu %85 (71/84 vardiya; hedef en az %85)" yazıyor, adım ise geçilmemiş görünüyor. Gerçek oran %84,5.
**Kök neden:** Karar ham oranla veriliyor, ekrana tam sayıya yuvarlanmış oran yazılıyor. Eşiğin hemen altındaki değer ekranda eşiğe eşit çıkıyor ve karar yanlış sanılıyor.
**Nasıl yakalandı:** Kullanıcı kör testte ekranın doğruluğundan emin olamadı; rakamlar tek tek hesaplanınca çıktı.
**Düzeltme:** Henüz yok. Kör test sürerken programa yalnız acil düzeltme girer; sıradaki sürüme alınacak.
**Kural:** Eşikle karşılaştırılan oran, yuvarlanınca eşiğe eşit görünüyorsa bir ondalık basamakla yazılır; ekrandaki sayı ile karar çelişmez.
**Koruma:** yok: düzeltmeyle birlikte eşiğin hemen altı ve üstü için metin ile kararın uyuştuğunu deneyen birim testi eklenecek.
**Türdeş:** `git grep -E "(hedef|eşik|esik|en az)[^\n]{0,80}(%|yuzde|pct)"`: ysfdurak.com@ca965499ac: 5 dosya eşleşti (dosya okuma kuralları ve ölçüm betiği, kullanıcıya geçti ya da kaldı demiyor) · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · destek-merkezi@95b5b77901: 1 dosya eşleşti (ortak okuma paketinin kopyası) · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 2 dosya eşleşti (hata yok: tampon metni hedefi yazıyor, geçti ya da kaldı demiyor; kalanı ortak paket) · zimmet@6404e5b0d4: 2 dosya eşleşti (pil maddesinin metni, hesap yok) · kalkan@32759aa76d: 1 dosya eşleşti (ortak okuma paketinin kopyası) · emanet@e890263feb: 5 dosya eşleşti (kod açıklamaları ve çözüm sayısı; ekranda yüzde eşiği yok) · ariza-defteri@a643a6732e: 3 dosya eşleşti (kod açıklaması ve ortak paket) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** Nabız, 7 adım, olgunluk, yuvarlama, eşik, yüzde, kontrol uyumu
