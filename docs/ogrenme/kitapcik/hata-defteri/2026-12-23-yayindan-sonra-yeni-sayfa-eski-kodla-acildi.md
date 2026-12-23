<!-- bolum: Sunucu, yük ve yayın -->
### Yayından sonra yeni sayfa eski kodla açıldı
**Etiket:** proje=kiyas · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Kıyas `web/_headers`, 0.6.0 yayını (23 Aralık 2026)
**Ne oldu:** Yeni eklenen iki düğmede metin yerine `mode.two` ve `mode.months` yazdı. Yayından hemen önce siteye girmiş herkes birkaç dakika bunu görebilirdi.
**Kök neden:** Sayfa her açılışta yenileniyor, `/js/*` ise beş dakika önbellekte kalıyordu. Yeni `index.html`, eski `app.js` ve `i18n.js` ile birlikte çalıştı.
**Nasıl yakalandı:** Yayından sonra canlı site, eski sürümü birkaç dakika önce açmış tarayıcıyla denendi. Testler hep boş önbellekle başladığı için bunu göremez.
**Düzeltme:** `/js/*` için `Cache-Control: no-cache`; dosya önbellekte kalır, her açılışta değişip değişmediği sorulur (kiyas #45). Kurum paketinde hiç önbellek satırı yoktu, tarayıcı süreyi kendi tahmin ediyordu; nginx ve IIS örneklerine de eklendi.
**Kural:** Adı sürümle değişmeyen kod dosyası süreyle önbelleğe alınmaz: ya `no-cache` ya da adında özet ve `immutable`. Yayın denemesi eski sürümü görmüş bir tarayıcıyla da yapılır.
**Koruma:** `araclar/guvenlik/tara.py` `kod-onbellegi` kuralı (`test_tara.py` KodOnbellegi); kurum paketi için `araclar/kurulum/test_statik_paket.py`.
**Türdeş:** Aynı satır altı projede daha vardı: Sorgu Haritası #59, Otopano #19, Measure Sieve #51, Sentetik Veri #42, Teşvik #30, Video İş Etüdü #70. sorter-studio deposuna erişim olmadığı için bakılamadı.
**Anahtar:** önbellek, Cache-Control, max-age, _headers, eski sürüm, yayın, Cloudflare
