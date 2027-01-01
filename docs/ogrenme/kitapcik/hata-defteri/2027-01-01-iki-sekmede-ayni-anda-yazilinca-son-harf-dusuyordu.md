<!-- bolum: Ürün ve iş mantığı -->
### İki sekmede aynı anda yazılınca son harf düşüyordu
**Etiket:** proje=ysfdurak.com · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** `public/js/kalite-araclari.js` › ortakKayit
**Ne oldu:** Öteki sekme son harfi görmeden yazınca depodaki eski metin ekrana döndü.
**Kök neden:** Yeni yazılan değer hemen ortak taban sayılıyordu; gecikmiş kayıt "öteki değiştirdi" görünüyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ysfdurak.com#897: son 1,5 saniyede yazılan alanın önceki hâli taban kalır; pencere kapanınca eksik kayıt tamamlanır.
**Kural:** Üçlü birleştirmede kendi yazdığın değer, öteki sekme görmüş olana dek taban sayılmaz.
**Koruma:** `ysfdurak.com/scripts/test_sayfa_davranisi.py` (CI)
**Türdeş:** yok: her tuşta kaydedip öteki sekmeyle üçlü birleştiren tek ekran kalite araçları; Duruş aynı birleştirmeyi yalnız Kaydet'e basılınca yapar
**Anahtar:** storage olayı, yarış, üçlü birleştirme
