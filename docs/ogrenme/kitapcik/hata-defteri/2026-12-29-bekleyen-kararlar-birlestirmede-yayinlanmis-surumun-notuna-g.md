<!-- bolum: Belge ve içerik doğruluğu -->
### Bekleyen kararlar birleştirmede yayınlanmış sürümün notuna girdi
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-29 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen · `CHANGELOG.md`, "Sıradaki sürüm" dalı (29 Aralık 2026)
**Ne oldu:** 2.6.0 yayınlandıktan sonra ana dal taslak dala alındı. Git çakışma vermedi, ama yayınlanmamış altı karar 2.6.0 başlığının altında kaldı. Daha önceki bir düzeltme de aynı yoldan 2.4.0'ın altına girmişti. Yayınlanan 2.6.0 paketi etkilenmedi.
**Kök neden:** Sürüm başlığı "Yayınlanmadı" ile notların arasına girer. Taslak dal aynı notların yanına satır eklediği için git onları eski yerinde, yani yayınlanmış başlığın altında bırakır.
**Nasıl yakalandı:** Claude birleştirmeden sonra sürüm notunu okuyunca.
**Düzeltme:** Satırlar "Yayınlanmadı" altına taşındı.
**Kural:** Ana dal taslak dala alınınca sürüm notu okunur; yayınlanmış sürümün bölümüne satır eklenmez.
**Koruma:** ivme-oneri-kaizen `tools/surum-notu-kontrol.mjs` (`.github/workflows/durum.yml`, her PR; bozuk hâlde kırmızı, "Sıradaki sürüm" PR'ıyla ana dala girer). ortak: yok: sürüm notunun başlık biçimi projeden projeye değişiyor.
**Türdeş:** destek-merkezi ve pusula-is-takip de sürüm notu tutuyor; onlara denetim eklenmedi ve notları bu gözle okunmadı (açık iş). Öteki depolara bakılmadı.
**Anahtar:** changelog, sürüm notu, merge, sıradaki sürüm, yayınlanmadı
