<!-- bolum: Ürün ve iş mantığı -->
### Anahtar sütununda "1E3" ile "1000" aynı satır sayıldı, anahtar sessizce genişledi
**Etiket:** proje=kiyas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kiyas, `web/js/core.js` (`normValue`, `keyParts`, `profile`, `diffTables`)
**Ne oldu:** 42 satırlık iki tabloda "1E3" ve "5E2" kodlu satırlar "1000" ve "500" ile eşlendi: beklenen 2 kalkan + 2 eklenen yerine 1 değişen + 41 aynı çıktı, not yoktu. Aynı dosyada ikisi birden varken anahtar uyarısız "Stok Kodu + Raf" ikilisine genişledi.
**Kök neden:** Değerlerinin %90'ı rakam olan kod sütunu sayı türü sayılıyor, sayı okuyucu üslü yazımı kabul ediyordu; anahtar da sütun benzersizliği de bu sayıyla kuruluyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): betik içi 42 ve 63 satırlık tablolar, pandas merge(on='Kod', how='outer') metin anahtarla (both 40, left_only 2, right_only 2).
**Düzeltme:** kiyas #54: anahtar, sütun benzersizliği ve adı kod/no/id olan değer sütunu metin kuralıyla karşılaştırılır (yalnız yalın sayı yazımı sayıya çevrilir); aynı sayılan anahtar yazımı (keyNorm) ve kendiliğinden genişleyen anahtar (keyWide) notla gösterilir.
**Kural:** K3: anahtar (kod, numara, kimlik) sütunu metindir, sayıya çevrilmez; üs ve işaret eşleştirme nedeni olmaz, bilinçli eşleştirme kullanıcıya gösterilir.
**Koruma:** kiyas `tests/zor-veri.test.mjs` (CI: `cd mcp && npm test`, test.yml); düzeltmesiz kodda ilgili 6 test kırmızı. ortak: yok: kural çekirdeğin karşılaştırma mantığında, statik tarama kuralıyla yakalanmaz.
**Türdeş:** Adı kod/no/id olan değer sütunu ve `profile` benzersizlik sayımı aynı PR'da düzeltildi; `aylar.js`, `sicrama.js`, `read.js` içinde ayrı anahtar yolu yok. Tutar gibi değer sütununda 1E3 = 1000 bilerek korundu.
**Anahtar:** 1E3, üslü yazım, bilimsel gösterim, anahtar, kod sütunu, keyNorm, keyWide, K3
