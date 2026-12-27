<!-- bolum: Ürün ve iş mantığı -->
### Yarışta eski ve yeni sürümün birlikte yanlış yaptığı girdiler kaldı: O'Brien'ın "O"su sessiz, başlıklar "ad olabilir"
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (exactName, analyzeString, pairRe, pieceLog)
**Ne oldu:** Gündelik 300 girdinin 28'inde, zor 200'ün 27'sinde iki sürüm de yanlıştı: "onayladı, D’Arcy, Emily" açık kalıyor ve tek harfi bildirilmiyordu (36 harf); "Bahar Nur Bey" ayrı kişi numarası alıyordu; "Fazla Mesai", "Depo Operasyon Uzmanı" ad diye soruluyordu (172 haksız uyarı); aynı açık parça iki kez sayılıyordu.
**Kök neden:** Önceki turlar yalnız eski sürümle farkı ölçtü; ikisinin ortak yanlışı fark tablosunda görünmez. Kesmeli soyadı iki kısa sözcük sayılıp "iki ilk ad olabilir" kuralına takılıyordu; iki ayrı arama aynı parçayı ayrı ayrı bildiriyordu.
**Nasıl yakalandı:** Yarış hakeminin sürümlerden bağımsız doğru cevabıyla ("ikisi yanlış" sütunu).
**Düzeltme:** sirdas #71: kesmeli soyadı değişmez kural yolundan gizlenir, ilk adlar tek sahibi varsa onun numarasını alır, başlık ve unvan sözlüğü, aynı yerin tek sayımı, düz sayı hücresine hızlı yol.
**Kural:** İki sürümü karşılaştırırken "ikisi de yanlış" ayrı sayılır ve kök nedene göre gruplanır; fark tablosu yetmez.
**Koruma:** sirdas `test/guclendirme.test.js` (CI'da `npm test`) · ortak: yok: kural ürüne özgü
**Türdeş:** Aynı çift sayım tablo yolunda arandı, orada tek arama var; İngilizce başlık ve unvanlar da eklendi.
**Anahtar:** O'Brien, kesme işareti, haksız uyarı, unvan, başlık satırı, kişi bağı, çift sayım, yarış
