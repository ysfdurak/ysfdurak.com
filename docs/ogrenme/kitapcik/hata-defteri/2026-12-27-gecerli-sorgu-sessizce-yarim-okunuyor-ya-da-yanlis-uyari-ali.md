<!-- bolum: Ürün ve iş mantığı -->
### Geçerli sorgu sessizce yarım okunuyor ya da yanlış uyarı alıyordu: on iki yazım
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/lexer.js`, `parser.js`, `analyze.js`, `rules.js`, `diff.js`, `map.js` (#81)
**Ne oldu:** T-SQL'de tek satırdaki `x < 5 GROUP BY a, b, c HAVING … > 10` şablon değişkeni sanılıp ortası okunmadı ve yanlış yüksek bulgu çıktı. Kapanmayan kesme işaretinden sonraki tablolar bildirimsiz kayboldu. Özyinelemeli CTE'nin kendine bağı haritada yoktu, T-SQL ve Oracle'da "kullanılmayan join" diye önerildi. `ORDER BY tutar`, seçilen `s.tutar` varken belirsiz sayıldı. BigQuery'de sütunu tırnağa almak sürüm farkı sayıldı. Metnin sonunda kapanmayan parantezde "Risk bulunmadı" yazdı; `GO 5` satırındaki 5 okunmamış ifade sayıldı. `COUNT(1)` ile sayılan LEFT JOIN "kullanılmıyor" denip kaldırılması önerildi (sayı değişirdi). `NOT IN (SELECT COALESCE(x, 0) …)`, ROLLUP ile DISTINCT ve Power BI'da sabite bölme boşuna uyarı aldı. MySQL ve SQLite'ta `s.b 'Soyad'` yazımında tablo okunmadı.
**Kök neden:** Testler çok satırlı ve kısa örneklerdi; şablon tanıma, yanında duran değere bakmıyordu (27 Aralık birleşmesiyle geldi). Çıktı adı yalnız AS yazılınca tutuluyordu; kendine dönen bağ baştan atılıyordu.
**Nasıl yakalandı:** Sürekli kontrolün altın sorularında; beklenen cevap uygulamadan bağımsız üretildi.
**Düzeltme:** sorgu-haritasi #81 (0.9.0): Değerin ardındaki `<` karşılaştırmadır; açık metin satırıyla bildirilir; kendine bağ halka olarak çizilir; AS'siz çıktı adı yalnız çıplak `ORDER BY ad` yazımında ve SQLite dışında geçerlidir (`ORDER BY ad + 1` PostgreSQL'de belirsizdir; bağımsız ölçüm buldu).
**Kural:** Bir yazımı tanıyan desen, aynı işaretlerin sıradan kullanımıyla (tek satırda) da denenir. Okuyucu bir parçayı atlıyorsa söyler.
**Koruma:** sorgu-haritasi `tests/kontrolun-bulduklari.test.mjs` ve `tests/altin` (her PR'da ana dalla yarış). ortak: yok: kural bu okuyucuya özgü.
**Türdeş:** 1.643 sqlfluff örneği kendi lehçesiyle eski ve yeni kodda karşılaştırıldı; bir Oracle dosyasında yeni ve doğru bildirim çıktı.
**Anahtar:** özyinelemeli CTE, SSMS şablonu, kapanmayan tırnak, ORDER BY, belirsiz sütun, BigQuery tırnak
