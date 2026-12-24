<!-- bolum: Belge ve içerik doğruluğu -->
### README 360 görev diyordu, içerikte 363 görev vardı
**Etiket:** proje=kesit-istatistik · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-istatistik `README.md`, `PROJE_REHBERI.md` (24 Aralık 2026)
**Ne oldu:** 7 Aralık'ta s27 dersine 3 görev eklendi; belge eski sayıda kaldı.
**Kök neden:** Sayı belgeye elle yazılmıştı, içerikle karşılaştıran denetim yoktu (`verify-v10.cjs` 363'ü yalnız ekrana yazıyordu).
**Nasıl yakalandı:** Denetimde `ders-alistirma.js` içindeki görevler sayıldı.
**Düzeltme:** README "en az 3 uygulamalı görev (toplam 363)". `tests/sayilar.cjs` ders, modül, görev, vaka, sık hata ve mülakat sayılarını içerikten sayıp README, proje dokümanı ve İngilizce turla karşılaştırır.
**Kural:** Belgede geçen her içerik sayısı bir testte içerikten sayılır.
**Koruma:** kesit-istatistik `tests/sayilar.cjs` (CI: verify.yml)
**Türdeş:** Kesit merkezindeki kart (ysfdurak.github.io) ayrı depo, bu işte değişmedi. kesit-excel README'si 212 işlev diyor, sayıldı: 212. kesit-powerbi README sayıları içerik sayımıyla karşılaştırıldı (`content-manifest.json`).
**Anahtar:** README sayısı, görev sayısı, içerik sayımı
