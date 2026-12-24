<!-- bolum: Ürün ve iş mantığı -->
### Reddedilen onarım ikinci arıza sayılıyordu, kapanış ile ret arasındaki duruş kayboluyordu
**Etiket:** proje=nabiz,ariza-defteri · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz · `server/servis.js` `etiketAsama("reddet")`; ariza-defteri · kapanan kaydı açan bir uç yoktu (24 Aralık 2026)
**Ne oldu:** Fren arızası kapatılıp reddedilince Arıza Defteri 2 arıza ve yarı MTBF gösterdi; onayı sabaha kalan işin 8 saati duruş sayılmadı.
**Kök neden:** Arıza Defteri'nde kayıt yalnız ileri gidiyordu (açık → kapalı). Nabız geri dönüşü yeni kayıt açarak taklit ediyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: aynı arıza kapatılıp reddedildi, Arıza Defteri özeti okundu.
**Düzeltme:** Arıza Defteri 0.8.0: `POST /v1/arizalar/{id}/yeniden-ac` aynı kaydı "yeniden_ac" iziyle açar. Nabız reddi buraya gönderir; eski sürümde (404) yeni kaydı onarımın kapandığı saatten başlatır, duruş yine kaybolmaz.
**Kural:** Bir iş geri alınabiliyorsa kaydın kendisi de geri alınabilmeli. Geri dönüşü "yeni kayıt" diye yazan yerde adet ve süre göstergeleri bozulur.
**Koruma:** ariza-defteri `tests/yeniden-ac.test.js`, nabiz `tests/yeniden-ac.test.js`
**Türdeş:** nabiz'de elle duruş kaydı (ret aşaması yok).
**Anahtar:** ret, yeniden açma, MTBF, duruş kayboldu, iki uygulama arası kayıt
