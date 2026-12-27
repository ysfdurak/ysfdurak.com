<!-- bolum: Ürün ve iş mantığı -->
### Modelin tanınmayan parçası sessizce atlandı, araç yine de silme önerdi
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`bimUnread`, `modelFromTmdl`, `analyze`), `web/js/pbix.js`, `web/js/clean.js`
**Ne oldu:** Dört ayrı bulguda (01, 02, 05, D1) okuyucu bilmediği özelliği ya da dosyayı atladı ve hiçbir uyarı vermeden "kullanılmıyor" dedi. Raporun okunamayan parçası için aynı koruma 18 Aralık'ta yazılmıştı, model tarafı için yoktu.
**Kök neden:** Okuyucu "bildiklerimi okurum" diye yazılmıştı; bilmediğiyle karşılaştığını kaydeden bir yer yoktu. Model biçimi (TMDL, TMSL) yeni özellik aldıkça her yenisi sessiz bir yanlış "kullanılmıyor" kaynağı oluyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): dört bulgunun kök nedeni karşılaştırılınca.
**Düzeltme:** measure-sieve #59: tanınmayan nesne ya da ifade `model.unread` listesine yazılır; liste doluyken hiçbir öğe aday olmaz, uyarı neyin tanınmadığını söyler, temiz kopya hiçbir şey silmez.
**Kural:** K5: silme öneren araç "bildiğim her şeyi okudum" ile yetinmez, "bilmediğim bir şey var mı" diye de bakar ve varsa öneriyi durdurur.
**Koruma:** measure-sieve `tests/okunmayan-model-parcasi.test.mjs` (CI'da `npm test`): TMDL'de 6, model.bim'de 4, PBIX'te 1 tanınmayan parça durumu ve yanlış alarm denetimi. ortak: yok: araca özgü; öteki projelerde K5 kendi okuyucusunda uygulanır.
**Türdeş:** Rapor tarafındaki koruma (`reportPartUnreadable`) duruyor. 78 TMDL ve 15 model.bim gerçek modelde yanlış alarm 0. Sorgu Haritası'ndaki ortak okuyucu kopyası eşitlenmedi.
**Anahtar:** K5, okunamayan parça, tanınmayan özellik, model.unread, temiz kopya, sessiz atlama
