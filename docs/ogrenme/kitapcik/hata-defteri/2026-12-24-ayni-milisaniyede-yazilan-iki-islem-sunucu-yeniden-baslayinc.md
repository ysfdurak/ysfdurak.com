<!-- bolum: Ürün ve iş mantığı -->
### Aynı milisaniyede yazılan iki işlem, sunucu yeniden başlayınca yer değiştiriyor
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** destek-merkezi `server/store.mjs` (24 Aralık 2026)
**Ne oldu:** Bellekte yeni işlem üstteyken veritabanından okununca eski işlem üste geçiyordu. Belirti: `tests/talep-ve-eszamanli.test.mjs` arada bir kırmızı.
**Kök neden:** Sıralama yalnız zamana bakıyor. Zaman eşitse sıra okuma sırasından geliyor; bellekte yeni kayıt başa eklenirken veritabanında sona yazılıyordu.
**Nasıl yakalandı:** Bütün testler koşarken bir kez kırmızı; tek başına 45 koşuda çıkmadı. Zamanı eşitleyen küçük bir denemeyle sıra farkı kesin üretildi (testin o seferki kırmızısının nedeni bu olarak değerlendirildi).
**Düzeltme:** Başa eklenen tablolar tersten yazılıp tersten okunur.
**Kural:** Zaman damgasıyla sıralanan listede eşitlik için ikinci ölçüt belirlenir; bellek ve disk aynı sırayı verir. Arada bir kırmızı veren test yeniden koşulup geçilmez, nedeni aranır.
**Koruma:** tests/talep-ve-eszamanli.test.mjs (aynı milisaniyede yazılan iki işlemin sırası)
**Türdeş:** Aynı dosyadaki içe aktarma ve bildirim tabloları da düzeltildi. Başka depoya bakılmadı.
**Anahtar:** sıralama, zaman damgası, eşit milisaniye, kararsız test, önbellek
