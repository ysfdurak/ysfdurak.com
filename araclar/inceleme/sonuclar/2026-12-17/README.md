# 17 Aralık 2026 taraması: Emanet, WDL, Nabız; Arıza Defteri, Zimmet, Kalkan

| Proje | Aday | Ciddi veri (3) | Ciddi akış (2) | İki tarafın ortak bulduğu | Düzeltme |
|---|---|---|---|---|---|
| emanet | 97 | 6 | 28 | 25 | emanet #49 |
| warehouse-decision-lab | 97 | bkz. kararlar.md | bkz. kararlar.md | 21 | warehouse-decision-lab #14 |
| nabiz | 76 | bkz. duzeltmeler.md | bkz. duzeltmeler.md | 32 | nabiz #45 |

- `adaylar.md`: birleştirilmiş adaylar. `kararlar.md`: doğrulayıcının kararları (Nabız'da ayrı doğrulayıcı yoktu, `duzeltmeler.md`).
- `yeniden-denetim.md`: düzeltmeyi yapmamış ajanın yeni sürümü denemesi. Emanet'te 7, WDL'de 3, Nabız'da 3 yeni bulgu çıktı; Emanet N4 (tasarım gereği) dışında hepsi düzeltildi.
- WDL'de rota ağı düzeltmesi örnek deponun sonucunu değiştirdi: 106.909 → 60.349 m, 201.637 → 148.652 TL.

## İkinci grup: Arıza Defteri, Zimmet, Kalkan

| Proje | İncelemeci bulgusu (ciddi) | Habersiz göz | İş kartı | Yeniden denetimde çıkan | Düzeltme |
|---|---|---|---|---|---|
| ariza-defteri | P 19 (4) | 14 | - | 6, hepsi düzeltildi | ariza-defteri #35 |
| zimmet | P 24 (3) | 15 | - | 10, biri karar bekliyor | zimmet #32 |
| kalkan | P 22 (5), F 39 (7) | 15 | 14 | 11; 10'u düzeltildi, N10'un iki maddesi karar bekliyor | kalkan #25 |

- Kalkan'da düzeltmelerin 6'sı yeniden denetimde "kısmen" çıktı: düzeltmeyi yapmayan birinin denemesi bu yüzden atlanmaz.
- Kalkan N4 (fotoğraf temizliği) aynı dosyayı kullanan Zimmet'e de taşındı.
- Sayılar bulgu adedidir; listeler arasında ortak bulgular vardır, toplanmaz.

## Üçüncü grup: Diyalog Atölyesi, Termin Olasılığı, Aday Atölyesi, Sorgu Haritası

| Proje | İncelemeci bulgusu (ciddi) | Habersiz göz | Yeniden denetimde çıkan (ciddi) | Düzeltme |
|---|---|---|---|---|
| diyalog-atolyesi | P 29 (0) | 11 | 7 (0) | diyalog-atolyesi #57 |
| termin-olasiligi | P 27 (7), F 25 (6) | 12 | 9 (2) | dal `claude/tarama-19` |
| aday_atolyesi | P 30 (8) | 12 | 12 (1) | dal `claude/tarama-19` |
| sorgu-haritasi | P 30 (7) | 12 | 12 (4) | sorgu-haritasi #36 |

- Termin'de ikinci incelemeci, P'nin ciddi saymadığı ya da görmediği iki ciddi hatayı ekledi (F4 iş silme, F5 yinelenen kod).
- Dört projenin dördünde de taze yeniden deneme, düzeltmenin getirdiği en az bir gerileme buldu.
- Hesap doğrulaması: Termin bağımsız Monte Carlo ile en çok 0,34 iş günü fark; Sorgu Haritası önerileri SQLite'ta 15.300 karşılaştırmada fark 0.

## Hoyrat testi, ilk koşu

| Proje | Gerçek hata | Düzeltme |
|---|---|---|
| kalkan | 3 | kalkan #26 |
| sirdas | 3 (Windows-1254 CSV, çöken sekme, program dosyası) | sirdas #34 |
| durus-ergonomi | 2 | durus-ergonomi #67 |
| video-zaman-etudu | 2 | video-zaman-etudu #50 |
| shiftflow | 2 | ShiftFlow #41 |
| butce-sapmasi-rapor-otomasyonu | 1 | butce-sapmasi-rapor-otomasyonu #51 |

