<!-- bolum: Ürün ve iş mantığı -->
### Tek bozuk hücre tutar sütununu kod yaptı, tutar özetten düştü
**Etiket:** proje=otopano · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano #35, `html/src/data.js` (buildColumn), `excel/src/Otopano.vba` (ConvertColumn)
**Ne oldu:** Kuruşsuz milyonluk `Net` sütununda tek `1.250.00` bütün sütunu kod yaptı; 51 başlığın 30'unda. İlk ekranda söylenmiyordu.
**Kök neden:** "Uymayan bir değer varsa kod" kuralı oranı sormuyordu ve yalnız kod sütunlarıyla sınanmıştı; bozuk hücreli tutar sütunu yalnız ölçü sayılan başlıkla denenmişti.
**Nasıl yakalandı:** Dördüncü yarış, 51 tutar başlığı ile.
**Düzeltme:** Başlık kod demiyorsa ve değerlerin %95'i geçerli binlikse sayı; arada kalan ilk ekranda soruluyor.
**Kural:** Sütunun türünü değiştiren kural oranla karar verir; karşı tür (kod, tutar) birçok başlıkla sınanır. Belirsiz karar ilk ekranda görünür.
**Koruma:** otopano `html/test/eslesme.js` ve `excel/test/ar/eslesme.py` (ortak `kod_sutunu.json`; CI) ortak: yok: kural bu ürünün eşleşme ve okuma koduna özgü.
**Türdeş:** Web ve eklenti birlikte düzeldi. Sütun türünü değerden çıkaran ShiftFlow bu gözle ayrıca denenmedi.
**Anahtar:** sütun türü, bozuk hücre, binlik, oran
