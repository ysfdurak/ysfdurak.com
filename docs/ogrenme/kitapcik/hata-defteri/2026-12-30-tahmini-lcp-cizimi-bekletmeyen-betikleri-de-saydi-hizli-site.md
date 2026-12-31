<!-- bolum: Sunucu, yük ve yayın -->
### Tahmini LCP çizimi bekletmeyen betikleri de saydı, hızlı site yavaş göründü (İvme)
**Etiket:** proje=ysfdurak.com · tarih=2026-12-30 · ciddiyet=dusuk · bulan=claude · uygulanir=claude-ortami
**Nerede:** `araclar/istemci/ozet.py`, `.github/workflows/istemci-performans.yml`
**Ne oldu:** İvme aynı yayınla 1,9 ile 4 sn arasında oynadı; kullanıcıya "İvme yavaşladı" denildi. Ekran her ölçümde aynı anda geliyordu.
**Kök neden:** Lighthouse'un varsayılan LCP'si tahmindir: ilk çizimden önce inmeyi bitirmiş betikleri, çizimi hiç bekletmeseler de sayar. On ölçümde tahmin, o ana kadar inen betikle arttı (36 KB: 1,9 sn, 357 KB: 3,9 sn). Yalnız ortanca saklandığı için kayıttan görülemiyordu.
**Nasıl yakalandı:** Canlıda on iki ölçümün istek zamanları karşılaştırıldı; bağlantı gerçekten yavaşlatılınca üç ölçüm de 1885–1888 ms çıktı.
**Düzeltme:** Tahmin sınırın %90'ına ulaşan site `--throttling-method=devtools` ile üç kez daha ölçülür, LCP ve puan kararını o verir. `istemci-performans.yml`'e tek siteyi inceleme seçeneği (`site`, `tekrar`) eklendi; `ayrinti.py` her ölçümün isteklerini yazar.
**Kural:** "Site yavaşladı" yazmadan önce geçmiş değerlere ve gerçek kısıtlamalı ölçüme bak; tahmini değerin tek başına sınırı aşması bulgu değildir.
**Koruma:** `araclar/istemci/test_ozet.py` (site kontrolünde). ortak: bütün sitelerin gece ölçümü bu betikten geçer.
**Türdeş:** Duruş'ta da aynı: canlıda tahmin 2167–3442 ms oynarken gerçek kısıtlamada 895–901 ms. Depolardaki ekran testleri tarayıcının gözlediği değeri okur, tahmin kullanmaz.
**Anahtar:** lcp, lighthouse, tahmin, devtools, oynaklık
