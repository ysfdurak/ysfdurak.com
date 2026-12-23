<!-- bolum: Sunucu, yük ve yayın -->
### Büyük bütçede ve büyük İK verisinde süre satır sayısının karesiyle artıyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu, sentetik-veri-atolyesi, sorgu-haritasi · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Bütçe `python/sonuc.py`, Sentetik `web/js/senaryolar/ik.js`, Sorgu Haritası `web/js/analyze.js` (23 Aralık 2026)
**Ne oldu:** 33.000 kişilik İK verisi 85 saniye, 50.000 satırlık INSERT 15 saniye sürdü. Bütçe raporunda 2,2 milyon formülün hesabı 74 saniyeydi. Sentetik'te ayrıca herkes ilk uygun yöneticiye bağlanıyordu: 2.000 kişide bir yöneticinin 209 bağlısı vardı.
**Kök neden:** Döngünün içinde bütün listeyi baştan tarayan arama (`filter`, `includes`, her SUMIFS'te bütün satırlar). Küçük örnekte fark edilmiyor.
**Nasıl yakalandı:** Her üretici ve hesap en büyük izin verilen boyutla çalıştırılıp süre iki katı veriyle karşılaştırıldı.
**Düzeltme:** Dizin ve küme: 85 → 8 sn (sentetik-veri-atolyesi #44), 15 → 0,3 sn (sorgu-haritasi #61), 74 → 21 sn (butce #70). Yöneticiye 15 kişi bağlanınca sıradaki alır.
**Kural:** Boyutu kullanıcı seçen işlem en büyük boyutta denenir. Veri iki katına çıkınca süre dört katına çıkıyorsa kök nedeni aranır.
**Koruma:** `sentetik-veri-atolyesi/tests/buyuk-ik.test.mjs`, `sorgu-haritasi/tests/buyuk-sorgu.test.mjs`, `butce-sapmasi-rapor-otomasyonu/python/tests/test_buyuk_rapor.py`: süre sınırı ve bağımsız sonuç, her PR'da.
**Türdeş:** ShiftFlow (254 bin satır, 20 işlem), Kıyas, Ölçü Eleği (15.000 ölçü), Termin (500 iş), Teşvik (300 bin satır) ve WDL büyük veriyle ölçüldü; karesel artış yok.
**Anahtar:** karesel, süre, SUMIFS, dizin, en büyük boyut, performans
