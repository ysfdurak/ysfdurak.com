<!-- bolum: Ürün ve iş mantığı -->
### Silme betiği, silemediği öğeyi "gidiyor" saydı; tablonun formülü bozuldu
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Ölçü Eleği · `web/js/core.js` `teScript`, `unitUsers`
**Ne oldu:** Elle bir ölçü ile onu formülünde kullanan hesaplanmış tablonun sütunu birlikte seçilince betik ölçüyü sildi, sütun için yalnız "Atlandı" yazdı. Tablo, silinmiş ölçüyü çağıran formülle kaldı. Rapor ölçüsünün kullandığı ölçüde, alan parametresinde ve sıralama sütununda da aynısı vardı.
MCP'de elle seçim de gerekmiyordu: tablo kapsamı istenmeden hazırlanan plan aynı hatayı yapıyordu (bağımsız ölçüm buldu).
**Kök neden:** "Kullananı da siliniyor" kararı seçime bakıyordu, gerçekten silinebilene değil. Ayrıca formülün sahibi tablo değil, sütunları sayılıyordu.
**Nasıl yakalandı:** Sürekli kontrol: modelin öğelerinin yarısı elle seçilip betikten sonra kalan formüller denetlendi.
**Düzeltme:** measure-sieve PR 63. Silinemeyen öğe önce ayrılır, kullandıkları da kalır, neden betikte yazar.
**Kural:** Zincirleme silmede "kullananı da gidiyor" ancak kullanan gerçekten silinebiliyorsa doğrudur. Atlanan her öğe, kullandıklarını da korur.
**Koruma:** `measure-sieve/tests/betik-kalan-kullanan.test.mjs` (betik, Power Query, temiz kopya, MCP); `tests/altin` içinde `elleKirilan` alanı (PR 62). ortak: yok: silme kuralı bu uygulamaya özgü.
**Türdeş:** hesaplama grubu zaten korunuyordu. Çekirdeğin Sorgu Haritası'ndaki kopyası denetlenmedi; PR 63 birleşince eşitlenmeli.
**Anahtar:** Ölçü Eleği, silme betiği, hesaplanmış tablo, alan parametresi, rapor ölçüsü, elle seçim, blockedUnits
