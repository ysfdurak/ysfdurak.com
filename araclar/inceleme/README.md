# Çok gözlü tarama (iki incelemeci + doğrulayıcı)

Portföydeki her arayüzlü uygulama bu akıştan geçer. Beceri: `multi-lens-review/` (İngilizce; GitHub paketi olarak da yayınlanacak).

## Neden bu yapı (Aralık 2026 kör testi)

Kıyas ve Sentetik Veri Atölyesi'nde beceri (örüntü + betik) ile iyi yazılmış bir istem yarıştırıldı. İki tarafın adayları aynı bağımsız doğrulayıcıdan geçti ve kör puanlandı.

| | Beceri (P) | İyi istem (F) |
|---|---|---|
| Doğrulanmış gerçek hata | 102 | 102 |
| Ağırlıklı puan (3 veri, 2 akış, 1 görünüm) | 160 | 154 |
| Ciddi (3) | 12 | 8 |
| Yeniden üretilemeyen | 1 / 106 | 0 / 105 |

- İki taraf hataların ancak yarısında örtüştü (Kıyas 29/72, Sentetik 33/74). İkisi birlikte, tek bir incelemecinin bulduğunun yaklaşık 1,5 katı hata buldu.
- Uydurmayı bitiren adım doğrulayıcıdır: aday, temiz tarayıcıda yeniden üretilmedikçe bulgu sayılmaz.

## Akış

1. Uygulamayı yerelde çalıştır (statik: `python3 -m http.server`; VPS: projenin README/KURULUM adımları, gerekirse docker ya da yerel PostgreSQL).
2. **P** (`multi-lens-review/SKILL.md`, Reviewer P) ve **F** (`references/free-reviewer.md` içindeki istem) paralel ve birbirinden habersiz çalışır.
3. `references/merge.md` ile birleştir → `candidates.md`.
4. Taze doğrulayıcı (`references/verifier.md`, `scripts/verify.py`) → `verdicts.md`.
5. Kör puan: aynı kök neden tek hata; ciddiyet 3/2/1.
6. **Ciddi hatalar (3 ve 2) aynı gün düzeltilir** (PR, testle). Görünüm hataları (1) toplu PR'da toplanır. Ürün kararı gerektirenler kullanıcıya sorulur. Düzeltilen her hata `docs/ogrenme/kitapcik/hata-defteri.md`'ye yazılır; yeni bir örüntü çıkarsa `references/patterns.md`'ye eklenir.

## Takvim (her gün en az 3 büyük ya da 5'e kadar küçük proje; etkisi büyük olan önce; kullanıcının öne aldıkları 14 Ara: ShiftFlow, Bütçe Sapması, Ölçü Eleği, Sırdaş, Pusula, Destek Merkezi)

| Gün | Projeler |
|---|---|
| 14 Ara | kiyas, sentetik-veri-atolyesi (tarandı; ciddi hataların düzeltmesi) |
| 15 Ara | pusula-is-takip, destek-merkezi, ShiftFlow |
| 16 Ara | butce-sapmasi-rapor-otomasyonu, measure-sieve, sirdas, ysfdurak.com (site) |
| 17 Ara | emanet, warehouse-decision-lab, nabiz (+nabiz-analiz API'si) |
| 18 Ara | ariza-defteri, zimmet, kalkan |
| 19 Ara | diyalog-atolyesi, termin-olasiligi, aday_atolyesi, sorgu-haritasi |
| 20 Ara | tesvik-laboratuvari, kesit-sql, kesit-python, kesit-powerbi, ysfdurak.github.io |
| 21 Ara | kesit-istatistik, kesit-excel, ingilizce-ogrenme-atolyesi, kivilcim-zihin-oyunlari, unite-atolyesi |

Daha önce tarananlar: ivme-oneri-kaizen, durus-ergonomi, video-zaman-etudu (tek incelemeci + doğrulayıcı; iki incelemeciyle yeniden tarama 22 Ara'da).

Bir gün yetişmeyen proje ertesi günün başına geçer. İlerleme, ysfdurak.com deposundaki "Çok gözlü tarama: ilerleme" issue'sunda tutulur.

## Zamanlanmış görev için notlar

- Bir depoya push 403 verirse depo oturuma bağlı değildir: `add_repo` aracını (owner `ysfdurak`, access `push`) çağır, sonra var olan klondan yeniden push et.
- PR'lar birleştirilmez; birleştirme kullanıcıdadır.
