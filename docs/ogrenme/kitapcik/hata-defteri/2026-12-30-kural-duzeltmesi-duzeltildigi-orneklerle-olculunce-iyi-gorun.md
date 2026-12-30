<!-- bolum: Ürün ve iş mantığı -->
### Kural düzeltmesi, düzeltildiği örneklerle ölçülünce iyi göründü
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/rules.js` ve ölçüm örnekleri
**Ne oldu:** Yanlış alarmlar düzeltilince aynı 240 uyarılık örnekte 41 yanlış alarmdan 3'ü kaldı ve iş bitmiş göründü. Hiç bakılmamış depolarda aynı kurallar 332 yüksek uyarının yarıdan çoğunda yanlış çıktı; 165'i tek deponun `RIGHT JOIN … ON 1=0` kalıbıydı.
**Kök neden:** Düzeltme ve ölçüm aynı örneklerle yapıldı. Kurallar o örneklere uyduruldu, yeni kodda ne yapacağı ölçülmedi.
**Nasıl yakalandı:** Sonucu yazmadan önce hiç kullanılmamış bir depo grubu açıldı ve uyarılar kaynak kodda okundu.
**Düzeltme:** sorgu-haritasi #92 (0.11.0). Nedenler düzeltildi, üçüncü bir yeni grupta (7.752 dosya) ölçüldü: okunan 185 yüksek uyarının %5'i yanlış alarm. Düşürülen uyarılardan da 57'si okundu; biri gerçek hataydı ve geri getirildi.
**Kural:** Bir kural, model ya da eşik düzeltildiyse başarı oranı düzeltmede kullanılan örneklerle değil, hiç bakılmamış örneklerle yazılır. Sonuç kaynak başına da bakılır; tek kaynağın yinelenen kalıbı oranı bozar. Susturulan uyarılardan da örnek okunur.
**Koruma:** sorgu-haritasi `tests/onem-duzeyi.test.mjs` (CI: `npm test`, mcp klasörü): yeni grupta çıkan her neden ve susmaması gereken komşusu. ortak: yok: hangi örneğin daha önce kullanıldığını betik bilemez, yöntem sorgu-haritasi deposunda geniş tarama klasörünün okuma dosyasında yazılı.
**Türdeş:** Duruş'un açı düzeltmeleri kişiye göre ayrılmış deneme setiyle ölçülüyor. Measure Sieve'in sağlık kuralları denendikleri 26 modelle ölçüldü; kural değişirse yeni modeller gerekir.
**Anahtar:** aşırı uyum, ayrı deneme seti, yanlış alarm oranı, ölçüm, örneklem
