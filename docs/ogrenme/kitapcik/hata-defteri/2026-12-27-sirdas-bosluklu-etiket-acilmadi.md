<!-- bolum: Ürün ve iş mantığı -->
### Boşlukla yazılan sütun etiketi geri açılmadı, uyarı da çıkmadı
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (bracketParts)
**Ne oldu:** "Müşteri Adı" sütununun etiketi yanıtta "[Müşteri Adı_1]" diye yazılınca açılmadı ve bildirilmedi; main 39 biçimin 39'unu, dal 9'unu açıyordu (sirdas-7-01). Yayına çıkmadan yakalandı.
**Kök neden:** "[AD_1_SON AD_1_ILK]" açılsın diye köşeli ayracın içi boşluktan bölündü; bölme, bütününü aramadan önce yapıldı. Deneme yalnız tek sözcüklü AD etiketleriyle yapılmıştı.
**Nasıl yakalandı:** Zor veri turu, yedinci tur (27 Aralık 2026): denetçi çok sözcüklü başlıklarla main ve dalı karşılaştırdı.
**Düzeltme:** sirdas #71: önce bütünü aranır; boşluktan ancak iki yan da açılıyorsa bölünür; açılamayan bildirilir.
**Kural:** Okuma kuralı gevşetilirken önce eski okuma denenir, yenisi yalnız eskisinin okuyamadığı yerde devreye girer; eskisinin okuduğu her biçim karşılaştırılır.
**Koruma:** sirdas `test/virgullu-tablo.test.js` (CI: `npm test`). ortak: yok: etiket biçimi Sırdaş'a özgü.
**Türdeş:** Metin, hücre, JSON, tarayıcı, eklenti ve MCP yollarında 6.550 biçim karşılaştırıldı, main'den eksik 0.
**Anahtar:** sırdaş, etiket, boşluk, sütun adı, geri açma, köşeli ayraç
