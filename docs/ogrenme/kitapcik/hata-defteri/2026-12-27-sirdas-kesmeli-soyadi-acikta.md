<!-- bolum: Güvenlik ve gizlilik -->
### Kesme işaretli soyadı ters yazılınca ad bütünüyle açıkta kaldı
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (makeFinder)
**Ne oldu:** "Sean O'Brien" gizliyken "O'Brien, Sean" ve kesmesi kıvrık yazılmış "Sean O’Brien" açık gitti, uyarı çıkmadı (sirdas-4-02).
**Kök neden:** Ad kuralı her sözcüğün en az iki harf olmasını istiyordu; "O'Brien" ikiye bölününce "O" yüzünden ad sayılmadı. İki kesme işareti de ayrı karakter olarak karşılaştırılıyordu.
**Nasıl yakalandı:** Zor veri turu, dördüncü tur (27 Aralık 2026): denetçi kesmeli, tireli ve rakamlı değerleri elle denedi.
**Düzeltme:** sirdas #71: kesmeli ve tireli soyadı tek birim sayılır, kesme işaretinin türü önemsizdir.
**Kural:** Ad arayan kural O'Brien, D’Arcy, Er-Yurt gibi yazılışlarla ve iki kesme işaretiyle (' ve ’) denenir.
**Koruma:** sirdas `test/ters-ad.test.js`, `test/acikta-parca.test.js` (CI: `npm test`). ortak: yok: ad arama yalnız Sırdaş'ta var.
**Türdeş:** Düz, ters ve büyük harfli yazılış bütün yollarda denendi; virgülsüz "O'BRIEN Sean" gizlenmez, bildirilir.
**Anahtar:** sırdaş, kesme işareti, apostrof, O'Brien, D'Arcy, tireli soyadı
