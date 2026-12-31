<!-- bolum: Ürün ve iş mantığı -->
### Uyarıların yarıya yakını doğru ama işe yaramazdı
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-31 · ciddiyet=orta · bulan=test · uygulanir=sorgu-haritasi
**Nerede:** sorgu-haritasi `web/js/rules.js`, `web/js/fanout.js`
**Ne oldu:** 110 gerçek SQL Server dosyasında verilen 233 orta ve yüksek uyarının yaklaşık 103'ü okununca işe yaramaz çıktı: sistem görünümünde NOLOCK (53), tabloyu kendisi kuran sorguda SELECT * (13), sayı üreten TOP. Uyarının dayandığı bilgi doğruydu, o yerde zararı yoktu.
**Kök neden:** Kural "bu yazım var mı" diye soruyordu, "bu yazım burada neyi bozar" diye sormuyordu. Önceki ölçüm yalnız yüksek uyarıları okumuştu; orta düzey hiç tek tek okunmamıştı.
**Nasıl yakalandı:** Kullanıcı karşılaştırmanın bizim ölçütümüzle değil, rakiplerin gözünden yapılmasını isteyince doğruluk da ayrı bir soru olarak ölçüldü.
**Düzeltme:** Zararsız olduğu sorgudan anlaşılan yerde kural susuyor ya da bilgi düzeyine iniyor. 110 dosyada 233 → 109, düzeltirken bakılmamış 150 dosyada 256 → 136.
**Kural:** Uyarı veren araçta her düzeyin uyarıları gerçek dosyada okunur ve "doğru mu"nun yanında "işe yarar mı" sorulur. Kazanç, düzeltirken bakılmamış ayrı dosyalarda ölçülür. Susturulan her kalıbın yanına susmaması gereken en yakın komşusu testte yazılır.
**Koruma:** sorgu-haritasi `tests/tsql-kurallari-3.test.mjs` (susan kalıp ve susmayan komşusu yan yana; `test.yml`)
**Türdeş:** yok: uyarı üreten öteki araç Measure Sieve; onda 968 öğe rakiple tek tek karşılaştırıldı (31 Aralık 2026), aynı kalıptan gereksiz uyarı ölçümü sırada
**Anahtar:** gereksiz uyarı, gürültü, NOLOCK, SELECT *, TOP, doğruluk, karşılaştırma, ayrı dosya
