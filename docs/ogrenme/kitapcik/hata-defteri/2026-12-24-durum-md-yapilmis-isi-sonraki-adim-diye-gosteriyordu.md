<!-- bolum: Belge ve içerik doğruluğu -->
### DURUM.md yapılmış işi "sonraki adım" diye gösteriyordu
**Etiket:** proje=kalkan,nabiz-analiz · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kalkan, zimmet, ariza-defteri, nabiz, nabiz-analiz · DURUM.md (24 Aralık 2026)
**Ne oldu:** Sürüm 0.6.8 iken "0.3.0'ı yayına al", yayın "elle docker compose" yazıyordu; oysa kurulum 21 Aralık'tan beri kendiliğinden.
**Kök neden:** Durum denetimi yalnız "Sürüm" alanını karşılaştırıyor, öteki alanların eskimesine bakmıyor.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: belge depoyla yan yana okundu.
**Düzeltme:** Satırlar güncellendi; "sonraki adım"daki sürüm depodakinden eskiyse test kırmızı.
**Kural:** Belgede sürüm geçen her cümle depodaki sürümle karşılaştırılır.
**Koruma:** aynı depolarda `tests/durum-belgesi.test.js` (nabiz-analiz: `tests/test_denetim_24.py`)
**Türdeş:** beş depoda da vardı, beşi de düzeltildi. Kural ortak şablona (sablonlar/durum) henüz girmedi.
**Anahtar:** DURUM.md, sonraki adım, eski belge, ysf-guncelle
