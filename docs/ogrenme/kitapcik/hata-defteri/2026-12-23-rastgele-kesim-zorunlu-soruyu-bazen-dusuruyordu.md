<!-- bolum: Ürün ve iş mantığı -->
### Rastgele kesim zorunlu soruyu bazen düşürüyordu
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=orta · bulan=on-kontrol · uygulanir=hepsi
**Nerede:** `app.js` → `unTestQs` (23 Aralık 2026)
**Ne oldu:** Ünite testinde en az bir sesli soru sözü veriliyordu; on iki denemenin beşinde bir iki ünitede hiç sesli soru kalmıyordu. PR'ın testi ilk koşusunda şansla geçmişti.
**Kök neden:** Türlerin kontenjan toplamı 23'e çıkıyor, liste karıştırılıp 20'ye kesiliyordu. Kesim, türün zorunlu olup olmadığına bakmıyordu.
**Nasıl yakalandı:** Ana dalla birleştirme sonrası test kırıldı; aynı seçim on iki kez çalıştırılınca rastgele olduğu görüldü.
**Düzeltme:** Kesimden sonra sesli soru kalmadıysa biri geri konuyor.
**Kural:** Rastgele seçim yapan işlevin testi seçimi bir kez değil, en az on kez dener. Zorunlu öğe kesimden sonra denetlenir.
**Koruma:** `tests/uretim_test.py`: bütün üniteler 15 kez.
**Türdeş:** Dokuz soru projesinde karıştırıp kesen satırlar tarandı; Aday Atölyesi doğru cevabı kesimden sonra zaten geri koyuyor, öbürlerinde zorunlu öğe kesilmiyor.
**Anahtar:** rastgelelik, kararsız test, kontenjan, dinleme sorusu
