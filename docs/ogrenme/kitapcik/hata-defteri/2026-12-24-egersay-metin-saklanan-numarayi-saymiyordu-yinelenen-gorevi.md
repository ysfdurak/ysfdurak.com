<!-- bolum: Ürün ve iş mantığı -->
### EĞERSAY metin saklanan numarayı saymıyordu; "Yinelenen" görevi hep boş dönüyordu
**Etiket:** proje=kesit-excel · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-excel, `docs/motor/islevler.js` (`olcut`), Ders 9.2 (m9-d2/a1) (24 Aralık 2026)
**Ne oldu:** Müşteri numaraları metin ("102"). Ölçüt metin olunca sayıya çevriliyor, metin hücreler eşleşmiyordu: iki kez geçen 102 bulunmadı, çözüm altı satırda da boş verdi, yanlış formüller geçti. Ders metni ise "İkinci 102 işaretlenir" diyordu.
**Kök neden:** Sayıya benzeyen ölçütte yalnız sayı türündeki hücreler karşılaştırılıyordu. Çözüm kendisiyle karşılaştırıldığı için test yeşildi.
**Nasıl yakalandı:** KEX-03 testi ters yönde bozulan `>=1` formülünü kabul edince sonuç yazdırıldı.
**Düzeltme:** `=` ve `<>` ölçütünde metin saklanan sayı da sayıya çevrilip karşılaştırılır. LibreOffice'te aynı veriyle aynı sonuç görüldü (2 metin + 1 sayı = 3).
**Kural:** Bütün satırlarda aynı ya da boş sonuç veren çözüm şüphelidir; ders metnindeki iddia testte yazılı olmalı.
**Koruma:** kesit-excel `tests/esik.test.mjs` ("metin saklanan numara…")
**Türdeş:** Aynı `olcut` işlevini kullanan ÇOKETOPLA, EĞERORTALAMA ailesi birlikte düzeldi. Sayı türü ölçütte (102, tırnaksız) metin hücre sayılmıyor: LibreOffice de böyle, gerçek Excel'de doğrulanmadı.
**Anahtar:** EĞERSAY, metin sayı, barkod, müşteri no, yinelenen, boş sonuç
