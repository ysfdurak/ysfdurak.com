<!-- bolum: Ürün ve iş mantığı -->
### Boş ya da yarıda kesilmiş TMDL dosyası uyarısız okundu
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`tmdlOdd`)
**Ne oldu:** 0 baytlık ya da ifadenin ortasında kesilmiş tablo dosyası için uyarı çıkmıyordu (model.bim'de "dosya yarıda bitiyor" uyarısı vardı); kesilen kısmın kullandığı öğeler "kullanılmıyor" çıkıyordu. İlk düzeltme ters yönde de yanıldı: Bütün TMDL dosyaları satır sonu olmadan biten sağlam modelde hiç aday verilmedi (hakemin 5 zor modeli).
**Kök neden:** TMDL okuyucusu gördüğü satırları okuyup geçiyordu; dosyanın bütün olup olmadığına bakan bir denetim yoktu. Satır sonu kuralı ise tek dosyaya bakıyordu; gerçek 514 dosyanın hepsi satır sonuyla bittiği için yokluğu kesin iz sanıldı.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026), ikinci tur: gerçek Sales modelinde dosyayı rastgele yerde kesen 10 deneme ve denetçinin dört kesik biçimi.
**Düzeltme:** measure-sieve #59: boş dosya, kapanmamış çit, açık kalmış son ifade (parantez, tırnak, sonda işleç) ve satır sonuyla bitmeyen dosya "tam okunamadı" notu doğurur; o modelde aday çıkmaz. Tam satır sonunda kesilmiş dosya ayırt edilemez, "Bilinen sınır"a yazıldı. measure-sieve #61: karar modelin bütününe bakar; kesik olduğu ayırt edilemeyen modelde sütun ve tablo aday olmaz, ölçüler olur (hakemin 217 kesiğinde yanlış aday 200 → 0).
**Kural:** K5: içeriği gelmemiş ya da yarıda kalmış dosya "boş" sayılmaz; okuyucu dosyanın bütünlüğüne dair elindeki izleri (kapanmamış yapı, eksik satır sonu) denetler ve şüphede "bilinmiyor" der. Bir dosyadaki "bozulma izi" önce aynı kaynaktan gelen öteki dosyalarla karşılaştırılır.
**Koruma:** measure-sieve `tests/tmdl-okuma.test.mjs` ("2-03: boş ya da yarıda kesilmiş dosya bildirilir") ve `tests/tmdl-bozma.test.mjs` ("kes" bozması); CI'da `npm test`. · measure-sieve `tests/denetim-kalanlari.test.mjs`, satır sonu testleri (beş test) (CI: `npm test`, mcp klasörü). ortak: yok: denetim dosya biçimine özgü.
**Türdeş:** model.bim'de karşılığı zaten vardı (`modelCut`). Rapor dosyaları JSON, bozuksa `reportPartUnreadable`. Yalnız ilişki ya da işlev dosyasında satır sonu eksikse model hâlâ kapanıyor.
**Anahtar:** kesik dosya, 0 bayt, boş dosya, yarıda kesilmiş, eşitleme, TMDL, tam okunamadı
