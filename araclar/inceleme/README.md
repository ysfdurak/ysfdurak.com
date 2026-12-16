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
| 15 Ara | pusula-is-takip, destek-merkezi, ShiftFlow (tarandı; düzeltmeler birleşti; aday ve karar listeleri `sonuclar/2026-12-15/`) |
| 16 Ara | butce-sapmasi-rapor-otomasyonu, measure-sieve, sirdas, ysfdurak.com (site) (tarandı; listeler `sonuclar/2026-12-16/`) |
| 17 Ara | emanet, warehouse-decision-lab, nabiz (+nabiz-analiz API'si) |
| 18 Ara | ariza-defteri, zimmet, kalkan |
| 19 Ara | diyalog-atolyesi, termin-olasiligi, aday_atolyesi, sorgu-haritasi |
| 20 Ara | tesvik-laboratuvari, kesit-sql, kesit-python, kesit-powerbi, ysfdurak.github.io |
| 21 Ara | kesit-istatistik, kesit-excel, ingilizce-ogrenme-atolyesi, kivilcim-zihin-oyunlari, unite-atolyesi |

Daha önce tarananlar: ivme-oneri-kaizen, durus-ergonomi, video-zaman-etudu (tek incelemeci + doğrulayıcı; iki incelemeciyle yeniden tarama 22 Ara'da).

Bir gün yetişmeyen proje ertesi günün başına geçer. İlerleme, ysfdurak.com deposundaki "Çok gözlü tarama: ilerleme" issue'sunda tutulur.

## Zamanlanmış görev için notlar

- İşe başlarken günün her deposuna yazma iznini dene: `gh api repos/ysfdurak/<depo> --jq .permissions.push`. Zamanlanmış koşu depo ekleyemez (`add_repo` yok); izin yoksa taramayı yap, düzeltmeleri `git format-patch` ile ysfdurak.com'da `inceleme/yamalar-<gün>` dalına koy ve kullanıcıya görevi bütün portföy depolarıyla yeniden kurmasını bildir (hata defteri: "Zamanlanmış tarama görevinin proje depolarına yazma izni yoktu").
- Canlı sitede değil, yerelde: Pusula demosu `localhost` ile açılır (127.0.0.1'de demo düğmesi 403 verir); demoda günlük IP sınırı (`DEMO_GUEST_PER_IP`) doğrulayıcı için yükseltilir. Destek demosu `DESTEK_CONFIG` ile `demo.acik: true` içeren bir ayar dosyasıyla açılır (ortam değişkeni kipi HTTPS vekil ister).
- Paralel alt ajanların her birine istemde kendi çalışma klasörünü ver (`<scratchpad>/<proje>/`); ortak scratchpad'de aynı adlı betik başka projeye yazdı (hata defteri: "Paralel alt ajanlar ortak scratchpad'de aynı adlı betiği kullandı").
- PR'lar birleştirilmez; birleştirme kullanıcıdadır.
- Bütçe demosu Pyodide'i CDN'den ister; buradan açılmaz. `npm i pyodide@<demo/worker.js'teki sürüm>` ile indir, demonun yanına koy, adrese `?pyodide=<yerel adres>/` ekle.
- `wrangler dev` dış adrese takılıp asılı kalabilir; site için `dist/` klasörünü basit bir sunucuyla aç (`/` yönlendirmesi ve 404 sayfası ayrıca gerekir).
- İncelemeciler ve doğrulayıcılar dondurulmuş bir kopyada çalışır; düzeltme ajanı depoda, kendi kapısında (port) çalışır. Alt ajanlar `pkill -f` ile ad üzerinden süreç öldürmez, yalnız kendi başlattığını durdurur.
- Düzeltmeler bitince ciddiyet 3'leri, düzeltmeyi yapmamış taze bir ajana yeni sürümde yeniden denetlet. 16 Ara'da bu adım Sırdaş'ta 9, Measure Sieve'de 1 yeni ciddi sorun buldu; ikinci tekrarı, düzeltmenin kendisinin getirdiği bir gerilemeyi yakaladı (null içeren JSON).
