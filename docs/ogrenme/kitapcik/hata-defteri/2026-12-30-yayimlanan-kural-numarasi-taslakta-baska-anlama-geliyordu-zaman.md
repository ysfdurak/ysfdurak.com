<!-- bolum: Ürün ve iş mantığı -->
### Yayımlanan kural numarası bekleyen taslakta başka anlama geliyordu (Zaman Etüdü)
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-30 · ciddiyet=yuksek · bulan=yontem-denetimi · uygulanir=video-zaman-etudu
**Nerede:** video-zaman-etudu · `Web/js/core.js` (`RULE`, `resultChange`), `Core/StudyRules.cs`; taslak PR #89
**Ne oldu:** Etüt dosyası hangi hesap kuralıyla kaydedildiğini numarayla taşır; sonuç değişince program bu numaraya bakıp haber verir. v1.15.6 / v2.10.0 kural 3'ü "makineden uzun iç iş" olarak yayımladı. Bekleyen taslakta 3 numara başka kuraldı. Taslak öyle birleşseydi yeni sürümde onaylanmış 6 saniyelik etüt 10 saniye olacak, "Onaylandı" yazısı kalacak ve hiçbir bildirim çıkmayacaktı. Yayına çıkmadan yakalandı.
**Kök neden:** Numara iki dalda ayrı ayrı "sıradaki sayı" diye verildi. Aynı numaranın iki anlamı git çakışması olarak görünür ama çakışmanın yanlış çözülmesi hiçbir testi kırmızı yapmıyordu; altın yarış da kayıtlı numarayı değil yalnız sayıyı karşılaştırıyordu.
**Nasıl yakalandı:** Taslağın bağımsız denetiminde, yayındaki kodla kaydedilen onaylı etüt taslakta açıldı.
**Düzeltme:** Yayımlanan 3 korundu, taslağın kuralları 4-9'a kaydırıldı; numara listesi `docs/PROJE.md`'ye yazıldı.
**Kural:** Kayda yazılan numara (kural, şema, paket sürümü) yayımlandıktan sonra anlam değiştirmez; yeni anlam sona eklenir. Bekleyen taslak varken numara veren sürüm çıkarsa taslak, yayınlanan sürümün kaydıyla açılıp denenir.
**Koruma:** `Web/tests/v34.test.mjs` ve `Checks/ExtraChecks.cs`: "yayımlanmış 3. kural korunur" (3 ile onaylanan etüt 10 sn açılır, önceki sayı ve yeniden onay çıkar). Taslak #89 ile gelir. ortak: yok; kural numarası yalnız bu projede var.
**Türdeş:** Bütün depolarda sürüm numarası taşıyan sabit arandı; benzeri yalnız warehouse-decision-lab `SCHEMA_VERSION` (6). Açık dallarında farklı anlamda numara yok, düzeltme gerekmedi.
**Anahtar:** kural numarası, RULE, sürüm numarası, taslak, paralel dal, onay, sonuç değişti, geriye uyum
