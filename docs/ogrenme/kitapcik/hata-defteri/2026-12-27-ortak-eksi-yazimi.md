<!-- bolum: Ürün ve iş mantığı -->
### Eksi yazımları yedi depoda sessizce yanlış okundu; KİL adımı karşılaştırmadan düştü
**Etiket:** proje=ortak · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ortak içe aktarma şablonu, kiyas, ShiftFlow, tesvik-laboratuvari, kesit-istatistik, video-zaman-etudu
**Ne oldu:** `(-250)` +250 okundu (kiyas, butce), `250-` ve `−250` toplamda uyarısız 0 sayıldı ya da atlandı, `−1.250` -1,25 oldu, `KİL` adımı `KIL` satırına indi.
**Kök neden:** Her proje sayıyı kendi işleviyle okuyor, yalnız düz tireyi tanıyordu; okunamayan değer `|| 0` ile toplama giriyordu. Ad eşleştirme I, İ, ı, i harflerini tek harfe indiriyordu.
**Nasıl yakalandı:** Otopano yarışında bulunan iki kök nedenin türdeş taraması.
**Düzeltme:** ysfdurak.com #770, kiyas #55, video-zaman-etudu #83, tesvik-laboratuvari #41, kesit-istatistik #52, ShiftFlow #74: ortak eksi yazımı kuralı; okunan ve okunamayan eksi sayısı ekranda söylenir.
**Kural:** Sayı okuyan her işlev eksi yazımlarının hepsini (`250-`, `−250`, `(250)`) tanır (K3 eki). Okunamayan sayı 0 sayılmaz, sayısı söylenir.
**Koruma:** `sablonlar/ice-aktarma/vakalar.json` ve `sablonlar/ice-aktarma/iade-raporu.json` (`sablonlar/ice-aktarma/test_ice_aktarma.py`); `kiyas/tests/eksi-yazimi.test.mjs`, `tesvik-laboratuvari/tests/eksi-yazimi.test.mjs`, `ShiftFlow/tests/test_eksi_yazimi.py`, `kesit-istatistik/tests/eksi-yazimi.cjs`, `video-zaman-etudu/Web/tests/ad-eslestirme.test.mjs` (CI).
**Denetimin bulduğu:** Düzeltme önce Power Query (M) kopyasını atladı, `−1 250` ile `−5 %`i reddetti ve boş yerine yazılan `-` için uyarı çıkardı. Üçü de düzeltildi; M kuralı CI'da gerçek motorda sınanır.
**Türdeş:** Bütçe Sapma'nın düzeltmesi ana dala girmedi, kaydı ayrıca eklenecek. nabiz-analiz ve liste dışı depolar taranmadı.
**Anahtar:** eksi, U+2212, sondaki eksi, parantez, SAP, iade, sayiCoz, KIL KİL, sameName
