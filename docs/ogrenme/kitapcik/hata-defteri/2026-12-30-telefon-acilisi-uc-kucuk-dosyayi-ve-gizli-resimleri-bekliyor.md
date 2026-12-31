<!-- bolum: Arayüz -->
### Telefon açılışı üç küçük dosyayı ve gizli resimleri bekliyordu (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** durus-ergonomi, `tools/i18n/build.mjs` ve `tools/i18n/source.html`; gece istemci performansı ölçümü
**Ne oldu:** Telefonda LCP bir günde 3806 ms'den 4268 ms'ye çıktı ve 4000 ms bütçesini aştı.
**Kök neden:** İlk boyama ayrı istenen `fonts.css`, `ortak-arayuz.js` ve `ortak-zaman.js` dosyalarını bekliyordu. 2.0.28'deki üç çekim resmi de gizli ekranda olduğu hâlde açılışta iniyordu. Önceki gün bütçenin %95'indeydi ama tablo yalnız "tamam" yazıyordu.
**Nasıl yakalandı:** Gece ölçümü. İlk tahmin "yeni resimler" idi; eski ve yeni sürüm yan yana ölçülünce resimleri geciktirmenin LCP'yi tek başına düşürmediği görüldü.
**Düzeltme:** durus-ergonomi #126 (2.0.33): üç dosya derlemede sayfaya gömülür, resimler `loading="lazy"`. Yerel Lighthouse 3,15 → 2,26 sn; uygulama betiği bayt bayt aynı.
**Kural:** Açılış yavaşlayınca düzeltmeden önce aday nedenler tek tek ölçülür. İlk ekranın gerektirdiği birkaç KB'lık dosya ayrı istek olmaz; gizli ekranın resmi geç iner.
**Koruma:** Duruş'ta `test_acilis_istekleri` (ilk boyamayı bekleten ayrı dosya yok, ana sayfada örnek resim inmiyor). ortak: `araclar/istemci/ozet.py` bütçenin %90'ına ulaşan siteyi "sınıra yakın" yazar.
**Türdeş:** 30 sitenin son ölçümüne bakıldı: bütçeyi aşan başka site yok, en yakını Emanet (3322 ms). Çalışan sitelere dokunulmadı.
**Anahtar:** LCP, açılış, bekleten dosya, lazy, gömme, Lighthouse, bütçe
