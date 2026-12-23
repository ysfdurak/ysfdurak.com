<!-- bolum: Ürün ve iş mantığı -->
### Geri açınca saat bir dakika geri gitti, kodların türü ve yazılışı değişti
**Etiket:** proje=sirdas · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Sırdaş 1.3.8 çekirdeği ve Excel okuması (23 Aralık 2026)
**Ne oldu:** 09:14, 09:13:59,999 oldu (84.711 satırın 22.616'sı). Sayı olan 16014 metne, `85049G` `85049g`'ye döndü; bazı değerlerin sonundaki boşluk silindi.
**Kök neden:** SheetJS kesirli günü tarihe çevirirken milisaniye kaybediyor. Aynı değer tek etiket aldığı için hangi hücrede nasıl yazıldığı saklanmıyordu.
**Nasıl yakalandı:** Gerçek satış verisinde her hücre değer ve tür olarak asılla karşılaştırılınca.
**Düzeltme:** Tarih tam saniyeye yuvarlanır; farklı yazılan hücrelerin yeri ve başlığı anahtara yazılır (sirdas #60).
**Kural:** Gidiş dönüş testi değeri, türü, boşluğu ve saati birlikte karşılaştırır.
**Koruma:** `sirdas/mcp/buyuk-veri.test.mjs`, her PR'da.
**Türdeş:** Excel okuyan Otopano, Kıyas, Destek Merkezi ve ortak içe aktarma paketine bakıldı: `cellDates` kullanmıyorlar, seri sayıyı kendileri yuvarlıyorlar.
**Anahtar:** SheetJS, cellDates, milisaniye, tür, büyük küçük harf, boşluk, gidiş dönüş
