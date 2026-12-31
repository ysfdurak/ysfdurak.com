<!-- bolum: Ürün ve iş mantığı -->
### İç içe birleşimde dış birleşimin türü ve koşulu haritadan sessizce düştü
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/analyze.js` ve `web/js/parser.js`
**Ne oldu:** `a LEFT JOIN (b JOIN c ON k1) ON k2` yazımında haritada yalnız k1 vardı, LEFT JOIN ve k2 görünmüyordu; `a JOIN b JOIN c ON k1 ON k2` yazımında ikinci ON okunmuyordu.
**Kök neden:** Sağ taraf tek tablo değil birleşim olunca etiket ve koşul alt çağrıya geçirilmiyordu.
**Nasıl yakalandı:** Sürüm yarışı (27 Aralık 2026): bağ sayısı elle yazılmış beklenen sayıyla karşılaştırıldı; iki sürüm de yanlıştı.
**Düzeltme:** sorgu-haritasi #77: dış koşul parantezin ilk kaynağının bağına yazılır; ikinci ON, koşulu yazılmamış en yakın birleşime bağlanır.
**Kural:** Ağaç gezen işlev bir düğümü alt çağrıya devrederken taşıdığı bilgiyi de devreder; testte tablo listesiyle birlikte bağ ve koşul sayısı da denetlenir.
**Koruma:** sorgu-haritasi `tests/yaris-kalanlari.test.mjs` (CI'da `cd mcp && npm test`). ortak: yok: kural bu okuyucuya özgü.
**Türdeş:** 40 yeni iç içe örnekte (iki yazım) bağ sayısı doğru; öteki birleşim yazımları ayrıca taranmadı.
**Anahtar:** iç içe join, parantezli birleşim, ON ON, düşen koşul, kenar
