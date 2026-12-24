<!-- bolum: Belge ve içerik doğruluğu -->
### README'deki sürüm karşılaştırması eskimişti
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** video-zaman-etudu, `README.md` (24 Aralık 2026)
**Ne oldu:** README "Windows v2.5.3 ile tarayıcı v1.13.4 aynı" diyordu; yayımdaki sürümler 2.7.3 ve 1.15.4'tü.
**Kök neden:** Sürüm numarası elle iki yerde yazılıyordu; `durum-kontrol.mjs` yalnız DURUM.md'yi denetliyor.
**Nasıl yakalandı:** Portföy denetiminde README ile DURUM.md karşılaştırıldı.
**Düzeltme:** Numara README'den çıktı, yerine DURUM.md bağlantısı kondu.
**Kural:** Değişen sayı tek yerde yazılır; öteki belgeler oraya bağlantı verir.
**Koruma:** `Web/tests/v31.test.mjs` (README bu kalıpta sürüm yazarsa kırmızı).
**Türdeş:** Aynı türden eski sayılar Sırdaş (SIR-05) ve Bütçe Sapma (BUT-04) README'lerinde de vardı.
**Anahtar:** README, sürüm, eskimiş sayı, DURUM.md
