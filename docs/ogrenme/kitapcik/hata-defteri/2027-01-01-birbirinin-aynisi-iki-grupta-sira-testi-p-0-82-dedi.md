<!-- bolum: Ürün ve iş mantığı -->
### Birbirinin aynısı iki grupta sıra testi p=0,82 dedi
**Etiket:** proje=kesit-istatistik · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Kesit İstatistik · docs/analysis-engine.js mannWhitney
**Ne oldu:** Doğrusu 1.
**Kök neden:** Süreklilik düzeltmesi U tam ortadayken z'yi eksiye düşürüyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-istatistik#59: z en az 0.
**Kural:** Her test "iki grup aynı" durumuyla da sınanır: p=1 beklenir.
**Koruma:** kesit-istatistik verify-engine.cjs
**Türdeş:** yok: Mann-Whitney sıra testini hesaplayan tek proje
**Anahtar:** süreklilik düzeltmesi, Mann-Whitney
