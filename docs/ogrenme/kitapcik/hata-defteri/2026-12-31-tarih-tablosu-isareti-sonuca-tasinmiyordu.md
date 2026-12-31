<!-- bolum: Ürün ve iş mantığı -->
### Tarih tablosu işareti sonuca taşınmıyordu, istisna hiç çalışmıyordu
**Etiket:** proje=measure-sieve · tarih=2026-12-31 · ciddiyet=orta · bulan=ci-test · uygulanir=statik
**Nerede:** measure-sieve `web/js/core.js` (addTable), `web/js/health.js` (tiFactDate)
**Ne oldu:** Model okuyucu tablonun "tarih tablosu" işaretini okuyordu ama analiz sonucundaki tabloya yazmıyordu. `tiFactDate` kuralındaki "işaretli takvimde sus" koşulu bu yüzden hiç sağlanmadı; işaretli ve başka tabloya bağlı takvimde boşuna uyarı verdi. Aynı alanı kullanan yeni `dateMark` kuralı da ilk hâliyle 61 modelde çıktı, düzeltince 8'e indi.
**Kök neden:** `t.dataCategory || ''` yazımı alanın hiç gelmediğini gizledi. Kural yazılırken susma koşulunun örneği testte yoktu.
**Nasıl yakalandı:** Yeni kuralın "işaretli takvimde susar" testi kırmızı oldu.
**Düzeltme:** Alan sonuç nesnesine eklendi; PBIX okuyucusuna sütunun veri kategorisi de eklendi.
**Kural:** Bir kuralın "şu durumda sus" koşulu varsa o durumun örneği de testte olur. `alan || ''` ile okunan bir alanın gerçekten geldiği en az bir testte görülür.
**Koruma:** measure-sieve `tests/saglik.test.mjs` ("Tarih tablosu olarak işaretli tablo okunur" ve üçüncü grubun susma örnekleri; `test.yml`)
**Türdeş:** `git grep -n "dataCategory"`: sorgu-haritasi: ortak motorun kopyası, aynı düzeltme `ortak-esitle` ile gider; öteki depolarda bu alan yok
**Anahtar:** dateMark, tiFactDate, tarih tablosu, dataCategory, susma koşulu, sessiz varsayılan
