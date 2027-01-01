<!-- bolum: Ürün ve iş mantığı -->
### Hesaplanamayan değer 0 yazıldı: en kesin risk en önemsiz göründü
**Etiket:** proje=termin-olasiligi,ariza-defteri · tarih=2027-01-01 · ciddiyet=kritik · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** termin-olasiligi `src/cekirdek/simulasyon.ts`; ariza-defteri `src/cekirdek/analiz.js`
**Ne oldu:** Termin'de %100 olasılıklı riskin etkisi 0 yazdı ve listenin sonuna düştü. Arıza Defteri'nde planlı süresi olmayan ekipmanın MTBF değeri "0 sa" göründü.
**Kök neden:** Etki, riskin gerçekleştiği ve gerçekleşmediği turların farkıydı; gerçekleşmeyen tur yokken fark 0 kabul edildi. MTBF'de bölen denetlenmiş, bölünenin tanımsızlığı denetlenmemişti.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** termin-olasiligi#78: aynı turlar risksiz yeniden hesaplanır, etki oradan gelir. ariza-defteri#89: planlı süre yoksa MTBF boş kalır.
**Kural:** Karşılaştırma grubu ya da payda boşsa sonuç 0 değildir; ya başka yoldan hesaplanır ya "yok" yazılır. Olasılık ve oran 0, 1 ve tek kayıtla denenir.
**Koruma:** `termin-olasiligi/tests/risk-ve-liste.test.ts`; `ariza-defteri/tests/sayilar-ocak-2027.test.js`, ariza-defteri `tests/bozma.json` mtbf-planli-sifir
**Türdeş:** yok: iki hesap da (risk etkisi, MTBF) yalnız bu iki projede; aynı MTBF'yi gösteren Nabız değeri Arıza Defteri'nden hazır alır
**Anahtar:** yüzde 100 risk, etki 0, MTBF 0, boş payda, hesaplanamayan, en önemli risk
