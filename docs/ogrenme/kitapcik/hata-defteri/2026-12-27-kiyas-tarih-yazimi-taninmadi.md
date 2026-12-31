<!-- bolum: Ürün ve iş mantığı -->
### Aynı tarih başka yazımla gelince tanınmadı, bütün satırlar "değişti" çıktı
**Etiket:** proje=kiyas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kiyas, `web/js/core.js` (`DATE_RE`, `parseDate`, `dateOrder`, `dateIssues`), `web/js/i18n.js`, README
**Ne oldu:** Bir dosyada 01.01.2026, öbüründe 01.01.26, 1 Ocak 2026, 11-01-2026, 2026/01/11, 11-Jan-26 ya da 11 Oca 2026 yazan sütunda 30/30 ve 45/45 satır "değişti" çıktı; not yoktu, belge desteklenen yazımları saymıyordu.
**Kök neden:** Üç kalıp vardı (YYYY-AA-GG, dört haneli yıllı GG.AA.YYYY ve yalnız eğik çizgiyle iki haneli yıl); tanınmayan sütun metin kalıyor, öbür dosyada tarih olduğu hiçbir yerde söylenmiyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): aynı Date nesnelerinden üretilen 30 ve 45 satırlık tablolar, beklenen değişen 0; denetçi on ayrı yazımla yeniden denedi.
**Düzeltme:** kiyas #54: K3 listesindeki bütün yazımlar ve Excel seri numarası okunur; iki haneli yıl 00-69 → 20xx, 70-99 → 19xx (belgede); tanınmayan sütun (dateText), okunamayan hücre (dateBad) ve karışık gün-ay sırası (dateMixed) notla bildirilir; README'de iki dilde liste.
**Kural:** K3: desteklenen tarih yazımları belgede listelenir; tanınmayan yazım sessizce "değişti" sayılmaz, "tarih olarak tanınmadı, metin olarak karşılaştırıldı" diye bildirilir; karışık gün-ay sırası tahmin edilmez.
**Koruma:** kiyas `tests/zor-veri.test.mjs` (CI: `cd mcp && npm test`, test.yml); 13 yazım iki yönde, yüzyıl kuralı, tanınmayan ve karışık sütun; düzeltmesiz kodda ilgili 14 test kırmızı. ortak: yok: kural çekirdeğin tarih okuyucusunda, statik tarama kuralıyla yakalanmaz.
**Türdeş:** `parseDate` tek yerde; `aylar.js` dönem adını ayrı okur (dosya adı, hücre değil), kapsam dışı. Kod sütununda "01.02.10" hesap kodu tarih sayılmasın diye ayrıca korundu.
**Anahtar:** tarih yazımı, iki haneli yıl, ay adı, seri numarası, dateText, dateMixed, gün-ay sırası, K3
