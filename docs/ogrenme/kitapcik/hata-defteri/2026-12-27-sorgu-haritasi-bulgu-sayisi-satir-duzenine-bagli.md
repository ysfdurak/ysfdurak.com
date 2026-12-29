<!-- bolum: Ürün ve iş mantığı -->
### Aynı sorgu tek satıra yazılınca bulgu sayısı ve puan değişiyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/rules.js`
**Ne oldu:** İki UNION'lu sorgu tek satırda 1, üç satırda 2 bulgu verdi; TPC sorgularının 116'sından 7'sinde puan değişti (ör. TPC-H 22: 86, tek satırda 93).
**Kök neden:** Yinelenen bulgu satır numarasıyla ayıklanıyordu; aynı satırdaki iki ayrı yer aynı sayılıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): sorguların boşlukları teke indirilip iki sonuç karşılaştırıldı.
**Düzeltme:** sorgu-haritasi #77: ayıklama anahtarı karakter konumu oldu.
**Kural:** Tekilleştirme anahtarı kaydın gerçek kimliğidir (konum, id); gösterim için kullanılan yuvarlak bir değer (satır, gün, ad) değildir.
**Koruma:** sorgu-haritasi `tests/gercek-soz-dizimi.test.mjs` (CI'da `cd mcp && npm test`) · ortak: yok: kural bu okuyucuya özgü.
**Türdeş:** Bütün kurallar aynı ayıklamadan geçer; belirsiz sütun ve kullanılmayan CTE bulgularına da konum verildi.
**Anahtar:** tekilleştirme, satır numarası, puan, tek satır, başkalaşım testi
