<!-- bolum: Ürün ve iş mantığı -->
### Numara bir hane uzayınca kayıt "bulunamadı" oluyordu
**Etiket:** proje=zimmet, kalkan · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Zimmet ve Kalkan `server/app.js`, `server/servis.js`, Kalkan `server/mcp.js` (23 Aralık 2026)
**Ne oldu:** 99.999'dan sonra Z-100000 üretiliyor, ama tutanak ve kayıp kararı adresi tam 5 hane istiyordu. Günde 300 teslimde yaklaşık 11 ay sonra ortaya çıkardı. Kalkan'da sınır 999 risk, 9.999 DÖF, 99.999 bildirimdi.
**Kök neden:** Numarayı üreten kod haneyi uzatıyor, adresi doğrulayan kalıp örnek numaraya bakılarak sabit haneli yazılmıştı.
**Nasıl yakalandı:** 119.215 zimmetlik veriyle zorlanırken üretim kodu ile adres kalıpları karşılaştırıldı.
**Düzeltme:** Kalıplar 9 haneye kadar açıldı (zimmet #71, kalkan #71).
**Kural:** Sıra numarasını doğrulayan kalıba üst hane sınırı örnek numaradan yazılmaz; üretici sayı büyüyünce ne veriyorsa kalıp onu da kabul eder.
**Koruma:** İki depoda `tests/kimlik-hanesi.test.js`, her PR'da: üretilen her numaranın uzayan hâli bütün sunucu kalıplarında denenir.
**Türdeş:** `sonrakiId` ve `padStart` geçen bütün sunucu projeleri tarandı. Destek (`\d+`), İvme ve Nabız'da hane sınırı yok. Ekipman kodu (FL-03) elle verildiği ve iki haneli kaldığı için değişmedi.
**Anahtar:** padStart, kimlik, hane, Z-100000, bulunamadı, Zimmet, Kalkan
