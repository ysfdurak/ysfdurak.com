<!-- bolum: Ürün ve iş mantığı -->
### Açık kalan sekme öbüründe yapılan tekrarı geri alıyordu
**Etiket:** proje=kesit-sql,kesit-powerbi,kesit-python · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-sql `mergeP`, kesit-powerbi `app/sync.js` `merge`, kesit-python `mergeProgress` (24 Aralık 2026)
**Ne oldu:** İki sekme açıkken birinde tekrarı yapılan görev, öbür sekme kaydedince eski gününe dönüyor ve yeniden soruluyordu.
**Kök neden:** Birleştirme 'bendeki kazanır' diyordu; tekrar kaydında hangisinin yeni olduğu yazılı değildi.
**Nasıl yakalandı:** Ortak birleştirme kuralının testi yazılırken.
**Düzeltme:** Tekrar kaydına son tekrarın zamanı (`s`) eklendi; yeni olan kazanır. Zamansız eski kayıtlarda kural değişmedi.
**Kural:** İki kopyası olabilen ve geri de gidebilen değer (tekrar günü, aralık) zaman damgası taşır; büyük olan ya da bendeki kazanır denmez.
**Koruma:** kesit-sql, kesit-powerbi, kesit-python `tests/kayit_test.py` 4. adım; ysfdurak.com `sablonlar/kesit-cekirdek/kesit-cekirdek.test.mjs`
**Türdeş:** kesit-excel ve kesit-istatistik tekrarı baştan bu kuralla aldı.
**Anahtar:** iki sekme, birleştirme, zaman damgası, last write wins
