<!-- bolum: Ürün ve iş mantığı -->
### Denetçi belirtiye bakıp hatanın nedenini uyduruyordu ("$ işaretlerine bakın")
**Etiket:** proje=kesit-excel · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-excel, `docs/motor/denetci.js` (24 Aralık 2026)
**Ne oldu:** İlk satır doğru, aşağıdakiler yanlışsa her seferinde `$` uyarısı çıkıyordu. m3-d3/e1'de formülde `$` gerekmiyordu, hata `>=` yerine `>` yazılmasıydı. `$`'ı doğru 18 yanlış cevabın 9'u bu iletiyi aldı.
**Kök neden:** Bir belirti ("ilk satır tutuyor") tek bir nedene bağlanmıştı; neden sınanmadan söyleniyordu.
**Nasıl yakalandı:** Denetimde çözümlerin yalnız karşılaştırma işareti bozulup iletiler okundu.
**Düzeltme:** Neden denenerek bulunur: `$` ya da `>=`/`>` değiştirilmiş yazım beklenen sonucu veriyorsa o neden söylenir (hangi başvurunun nasıl yazılacağıyla). Bulunamazsa yalnız farklı satır, girdileriyle gösterilir. Deneme 1 saniyeyle sınırlı.
**Kural:** Kullanıcıya "neden" söyleyen ileti, o nedeni sınamış olmalı; emin değilse yalnız gördüğünü yazar.
**Koruma:** kesit-excel `tests/esik.test.mjs` ("$ iletisi yalnız neden $ ise verilir…")
**Türdeş:** kesit-excel'de koşullu biçim ve doğrulama gizli kopya iletileri de `$`'ı olasılık olarak anıyor ("$ işaretlerine bakın … ya da"); kesin hüküm vermedikleri için dokunulmadı.
**Anahtar:** yanlış teşhis, hata iletisi, $ işareti, denetçi, geri bildirim
