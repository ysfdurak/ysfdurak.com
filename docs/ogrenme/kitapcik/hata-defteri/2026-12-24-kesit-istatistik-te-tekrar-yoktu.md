<!-- bolum: Ürün ve iş mantığı -->
### Kesit İstatistik'te tekrar yoktu
**Etiket:** proje=kesit-istatistik · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-istatistik `docs/app.js` (24 Aralık 2026)
**Ne oldu:** Doğru cevaplanan ders sorusu bir daha sorulmuyordu.
**Kök neden:** KEX-05 ile aynı.
**Nasıl yakalandı:** Aile denetiminde özellik karşılaştırması.
**Düzeltme:** 'Tekrar' bölümü ve ana sayfada bekleyen tekrar kartı. Yalnız ilk deneme sayılır; tekrarda yanlış yapmak dersin tamamlandı işaretini geri almaz.
**Kural:** KEX-05'teki kural.
**Koruma:** kesit-istatistik `tests/kayit_test.py` (3. ve 6. adım)
**Türdeş:** Ders içi 'Uygula' görevleri (V10) ve atölye alıştırmaları tekrara girmiyor; yalnız derslerin üç sorusu giriyor.
**Anahtar:** aralıklı tekrar, istatistik
