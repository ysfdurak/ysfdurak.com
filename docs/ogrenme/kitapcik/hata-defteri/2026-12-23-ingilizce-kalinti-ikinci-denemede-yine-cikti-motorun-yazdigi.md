<!-- bolum: Arayüz -->
### İngilizce kalıntı ikinci denemede yine çıktı: motorun yazdığı adlar taranmıyordu
**Etiket:** proje=ShiftFlow · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow masaüstü, İngilizce arayüz; tablo ekranı, rapor dosyasının adı, sonuç iletisi, mail taslağı (23 Aralık 2026)
**Ne oldu:** İlk denemede bulunan 12 kalıntı düzeltilmişti (#59). Aynı akış düzeltilmiş paketle yeniden yürütülünce üç tane daha çıktı: pivotta "Genel Toplam", dosya adında "Akşam", iletide "84.711 rows".
**Kök neden:** İlk düzeltme görülen metinleri tek tek kapattı. Dil taraması pencere öğelerini okuyor; tablo hücresine, dosya adına ve motorun kurduğu cümleye bakmıyor. Binlik ayracı yedi yerde elle noktaya çevriliyordu.
**Nasıl yakalandı:** Düzeltilmiş paket gerçek Windows'ta, 84.711 satırlık İngiltere verisiyle baştan sona yeniden yürütülünce.
**Düzeltme:** Satır sayısı tek işlevden (`io.count`) geçiyor; vardiyanın gösterilen adı arşiv anahtarından ayrıldı; toplam etiketi yalnız ekranda çevriliyor; mail taslağının hazır metni ve sayıları dile uyuyor (ShiftFlow #60).
**Kural:** Bir dil kalıntısı düzeltilirken metnin üretildiği bütün yerler aranır: tablo hücresi, dosya adı, ileti, mail. Düzeltilen akış aynı veriyle baştan sona bir kez daha yürütülür.
**Koruma:** `ShiftFlow/tests/test_ui_dil.py`: toplam etiketi, dosya adı, mail ve satır sayısı iki dilde; motorda elle nokta ayracı kalırsa kırmızı.
**Türdeş:** Yerel kopyası olan depolarda aynı desen arandı: Bütçe Sapma sayıyı Türkçe yazıp İngilizce raporda çeviriyor (gerçek Excel'de EN bakıldı), Otopano'daki örnekler test verisi üretiyor. Başka düzeltme gerekmedi.
**Anahtar:** İngilizce, kalıntı, Genel Toplam, Grand Total, binlik ayracı, dosya adı, vardiya, mail
