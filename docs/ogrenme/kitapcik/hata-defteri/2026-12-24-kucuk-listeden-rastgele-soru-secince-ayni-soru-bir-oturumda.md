<!-- bolum: Ürün ve iş mantığı -->
### Küçük listeden rastgele soru seçince aynı soru bir oturumda iki kez geldi
**Etiket:** proje=kivilcim-zihin-oyunlari · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kivilcim-zihin-oyunlari · `new-games.js` (`meaningRound`, `oddRound`, `estimateRound`) (24 Aralık 2026)
**Ne oldu:** Anlam Eşi 1. düzeyde oturumların %84'ünde bir sözcük çiftini ikinci kez sordu. İkinci gelişte cevap hatırlandığı için puan ve düzey şişiyordu. Hangisi Farklı?'da farklı sözcük 40 oturumun 4–12'sinde, Tahmin Ustası'nda işlem 40 oturumun 1–3'ünde tekrarlandı.
**Kök neden:** Her tur `pick(liste)` ile bağımsız seçiliyordu. 30 çiftlik listeden 10 bağımsız seçimde tekrar beklenen sonuçtur. Kelime Avı'nda sorulanları tutan kural vardı ama yeni oyuna taşınmamıştı.
**Nasıl yakalandı:** Denetimde tur üreticisi 200 oturum koşturuldu.
**Düzeltme:** `sorulmamis()` bu oturumda sorulanları dışarıda bırakır; Anlam Eşi son iki oturumun 20 çiftini de atlar (`user.anlamSon`), deneme turu geçmişe yazılmaz.
**Kural:** Listeden soru seçen her oyunda ve sınavda oturum içi tekrar engellenir; pencere, liste büyüklüğü eksi oturum uzunluğunu geçmez.
**Koruma:** `tests/tekrar_test.py` (CI: Kontroller; 4 oyun, 10 düzey, iki dil, düzey başına 40 oturum)
**Türdeş:** Kıvılcım içinde Hangisi Farklı? ve Tahmin Ustası (düzeltildi), Kelime Avı (temizdi). Kasa Başı, Zihinde Döndür ve öbür üretilen oyunlara tekrar için bakılmadı; ürettikleri birleşim sayısı büyük.
**Anahtar:** rastgele, tekrar, pick, soru seçimi, oturum, doğum günü problemi
