<!-- bolum: Ürün ve iş mantığı -->
### Aynı kişi farklı yazılışta ayrı numara aldı, yapay zekâ onu iki kişi sanabilirdi
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (piece, tokenIndex, placeReversed)
**Ne oldu:** "Elif Demir" gizliyken "DEMİR, ELİF" satırı `[AD_2], [AD_3]`, "Elif Demir" satırı `[AD_1]` oldu. 1.200 kişilik listede 2.400 numara çıktı; kişi sayısı ve kişi toplamı yanlış hesaplanabilirdi (sirdas-6-01). Yayına çıkmadan yakalandı.
**Kök neden:** Virgüllü tablo düzeltmesi her parçanın yazılışını korumak için farklı yazılışa yeni numara veriyordu. Numara hem kişiyi hem yazılışı anlatmaya zorlandı; yazılış ölçüldü, kişi sayısı ölçülmedi.
**Nasıl yakalandı:** Zor veri turu, altıncı tur (27 Aralık 2026): denetçi listedeki numara sayısını gerçek kişi sayısıyla karşılaştırdı.
**Düzeltme:** sirdas #71: numara kişiyi, sondaki küçük ek yazılışı anlatır (`[AD_1_SON_2]`); ek kısaltılırsa asıl yazılış açılır.
**Kural:** Bir takma ad iki bilgi taşıyacaksa (kim, nasıl yazılmış) ikisi ayrı alanda durur; testte takma ad sayısı gerçek kişi sayısına eşitlenir.
**Koruma:** sirdas `test/virgullu-tablo.test.js` (CI: `npm test`; 300 kişi, dört yazılış). ortak: yok: takma ad yalnız Sırdaş'ta var.
**Türdeş:** Aynı soyadlı kişilerin alt alta listesinde soyadının önceki, adın sonraki kişiye bağlandığı ve yalnız ı/i farkı olan iki kişinin tek numara aldığı bulundu, birlikte düzeltildi.
**Anahtar:** sırdaş, kişi numarası, takma ad, yazılış, büyük harf, kişi sayısı, ı i farkı
