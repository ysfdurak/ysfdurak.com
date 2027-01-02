<!-- bolum: Ürün ve iş mantığı -->
### Modeli olmayan raporda sağlık ekranı boş kalıyordu
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `web/js/health.js` (`modelHealth`), `web/js/docview.js`
**Ne oldu:** Modele canlı bağlı ince rapor (yalnız `.Report` klasörü) yüklenince sağlık denetimi hiç çalışmıyor, nedeni de söylenmiyordu. Rapor kurallarının modele ihtiyacı yoktu.
**Kök neden:** İşlevin ilk satırı "model yoksa boş dön" diyordu. Rapor kuralları sonradan aynı işleve eklenirken bu çıkış yeniden düşünülmedi.
**Nasıl yakalandı:** Öteki araçla 357 gerçek raporda yazı karşıtlığı tek tek karşılaştırılırken bizim sonuç hep sıfır çıktı.
**Düzeltme:** Model yokken yalnız rapora bakan 25 kural (`REPORT_ONLY`) çalışır; ekran ve komut satırı bunu açıkça yazar.
**Kural:** Bir işleve yeni tür denetim eklenirken baştaki erken çıkışlar yeni tür için de doğru mu diye bakılır. "Hiç bulgu yok" ile "hiç bakılmadı" ayrı gösterilir.
**Koruma:** `tests/hata-ayiklama.test.mjs` → "Klavye sırası, açılış sayfası, seçili dilimleyici, adsız sayfa: model olmadan da söylenir".
**Türdeş:** Sorgu Haritası raporu modelle birlikte okur, sağlık ekranı yok; başka projede bu kalıp bulunmadı.
**Anahtar:** erken çıkış, ince rapor, canlı bağlantı, model yok, sağlık, Measure Sieve
