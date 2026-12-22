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

## Hangi projeye hangi yöntem (17 Aralık 2026'dan itibaren, kullanıcı kararı)

Neden değişti: 682 adaydan yalnız 6'sı yeniden üretilemedi (%1'in altı), yani ayrı doğrulama turu çok az şey eliyor. Emanet'te tarama
ve doğrulama 840 bin token tuttu. Emanet ve WDL'deki 18 ciddi bulgunun 17'sini P (tek başına ya da F ile birlikte) buldu.

| Yöntem | Projeler |
|---|---|
| **İki incelemeci** (P + F): sayı yanlışsa karar da yanlış | termin-olasiligi, kalkan, tesvik-laboratuvari |
| **Tek incelemeci** (P) | ariza-defteri, zimmet, diyalog-atolyesi, aday_atolyesi, sorgu-haritasi, ingilizce-ogrenme-atolyesi, kivilcim-zihin-oyunlari, unite-atolyesi, ivme-oneri-kaizen, durus-ergonomi, video-zaman-etudu |
| **Cevap betiği** (bütün alıştırmaların çözümü beklenen sonuçla) + SQL ve İstatistik'te tek incelemeci | kesit-sql, kesit-python, kesit-powerbi, kesit-excel, kesit-istatistik |
| **Yalnız ekran testleri** | ysfdurak.github.io |

Her projede:

1. Önce **ekran testleri** (`sablonlar/ekran-testleri`) yazılır ve düzeltilmemiş sürümde koşturulur. Bulduğu hatalar incelemeciye "bilinen" diye
   verilir; incelemeci sayılara, iş mantığına, veri kaybına ve alan gerçekliğine bakar.
2. P çalışır (gerekiyorsa F ile). Bir ilk kez gelen kişi turu da onun içindedir.
3. **Ayrı doğrulayıcı yok:** düzelten ajan her bulguyu önce kırmızı testle üretir; kırmızı olmuyorsa bulgu düşer.
4. Ciddi düzeltmeleri **taze bir ajan yeniden dener**. Bu adım kalkmaz: Emanet'te "bitti" denen sürümde 7 yeni sorun buldu.
5. Ciddi hatalar `tests/ekran/ekran.json`'a denetim ya da kural olarak eklenir.
6. **Hoyrat kullanıcı testi** (`sablonlar/ekran-testleri/hoyrat.py`, 17 Aralık 2026 kullanıcı kararı: bütün projelere): her ekranda absürt
   yazı, dosya yığma, art arda basma, sekmeler, rastgele hareket. İlk koşuda çıkan hatalar tarama PR'ında düzeltilir; sonra projede
   haftalık `hoyrat.yml` olarak koşar. İncelemeciye bunları denememesi söylenir.

Neyin işe yaradığı (Arıza Defteri, Zimmet, Kalkan; 17 Aralık 2026): ikinci incelemeci Kalkan'da P'nin kaçırdığı 2 ciddi hatayı buldu; iş
kartları düzeltilen yeni hata eklemedi, ürün sorusu çıkardı (bu yüzden yalnız yöntem öneren projelerde); taze yeniden deneme 27 sorun buldu.
Kullanıcının kör testi (Zimmet, 17 Aralık 2026, sürüyor): ilk 3 itirazdan 1'i listemizdeydi (aynı anda forklift ve reach truck; ürün
sorusu diye bekletilmiş, düzeltilmemişti), 2'si hiç yoktu (kalabalık kişi listesi, başkası adına işlem). Tarama bu ölçüde kullanıcının
gözünün yerini tutmuyor. Çıkan iki kural: F9 ve F10 desenleri; **sahada olamayacak bir şeye izin veren bulgu (ör. bir kişide iki araç)
"ürün sorusu" diye bekletilmez**, düzeltilir ve PR'da kullanıcıya söylenir.

Yarım kalan ya da önceden taranan projeler (kullanıcı kararı) en sona kalır.

## Katmanlar (16 Aralık 2026, kullanıcı kararı)

| Katman | Ne zaman | Ne yapar |
|---|---|---|
| **1. Kesin kurallar** | her PR | `sablonlar/ekran-testleri` (sekiz bölüm) ve `tara.py` › `kosmayan-test`. Bulgu PR'ı durdurur |
| **2. Görüntüyle inceleme** | arayüz değişince | Ekranlar 360 ve 1366 pikselde çekilir, aşağıdaki sorular sorulur. Sonuç "aday"dır, kullanıcıya gider, PR'ı durdurmaz |
| **3. Gerçek cihaz** | yayından önce | Excel, kullanıcının bilgisayarında Claude tarafından açılır; telefonda kamera ve paylaşım için iki dakikalık liste |

2. katmanın soruları: Çizimden ne yapılacağı anlaşılıyor mu? Yöntem bu işe uyuyor mu? Bu alan gerekli mi, hangi sonucu değiştiriyor?
Alan uzmanı her yazan işlemde üç soru daha sorar (17 Aralık 2026, Zimmet kör testinden sonra kullanıcının tespiti: inceleme "istediğimi
yapabiliyor muyum" gözüyle bakıyordu): **yan etki** (başka neyi değiştiriyor, geri alınınca o da dönüyor mu), **hata önleme** (yanlışı
engelliyor mu, yoksa yalnız doğruya izin mi veriyor; alan özetindeki "sahada olamaz" listesi tek tek denenir), **süreç gerçekliği**
(sahada kim, ne zaman, elinde ne varken yapıyor; kimlik nasıl doğrulanıyor, kayıt kimin sözüne dayanıyor).
Yalnız bir sektöre mi hitap ediyor? Aynı şey iki yerde mi? Bu kişi gerçekten kendisi mi, başkası adına işlem yapabilir mi? Listede 14 değil 200 kişi olsa kullanılır mı?
Kullanıcının yakaladığı her yeni sorun önce 1. katmana kural, olmuyorsa
2. katmana soru olur. 2. katman önce Duruş'ta denenir; kullanıcının itiraz listesiyle kaçını bulduğu sayılır.

### İkinci katman nasıl çalışır (Duruş'ta denendi: 14 itirazın 9'u tam, 3'ü yarım; `sonuclar/2026-12-17/durus-ikinci-katman/`)

| Ajan | Gördüğü | Hangi projede |
|---|---|---|
| **Habersiz göz** | Yalnız ekran görüntüleri (360 ve 1366) ve çıktı dosyalarının görüntüsü. Kod, belge, sürüm notu yok | hepsi |
| **İş kartları** | Önce uygulamaya bakmadan 6–10 farklı sektörden iş ve beklenen sonucu yazar, sonra uygulamada yürütür | yöntem ya da karar öneren projeler |
| **Kaynak formla karşılaştırma** | Yöntemin özgün formu ile ekran ve çıktı | yöntemi olan projeler (Duruş, Kalkan, Termin, Teşvik) |

Ajanlara kullanıcının önceki itirazları söylenmez. Bulgular aday listesi olur; ciddi olanlar önce yeniden üretilir.

## Akış (iki incelemeci + doğrulayıcı; 14–17 Aralık projeleri böyle tarandı)

1. Uygulamayı yerelde çalıştır (statik: `python3 -m http.server`; VPS: projenin README/KURULUM adımları, gerekirse docker ya da yerel PostgreSQL).
2. **P** (`multi-lens-review/SKILL.md`, Reviewer P) ve **F** (`references/free-reviewer.md` içindeki istem) paralel ve birbirinden habersiz çalışır.
3. `references/merge.md` ile birleştir → `candidates.md`.
4. Taze doğrulayıcı (`references/verifier.md`, `scripts/verify.py`) → `verdicts.md`.
5. Kör puan: aynı kök neden tek hata; ciddiyet 3/2/1.
6. **Ciddi hatalar (3 ve 2) aynı gün düzeltilir** (PR, testle). Görünüm hataları (1) toplu PR'da toplanır. Ürün kararı gerektirenler kullanıcıya sorulur. Düzeltilen her hata `docs/ogrenme/kitapcik/hata-defteri/` klasörüne kendi dosyasıyla yazılır (`python3 tools/hata-defteri-yeni.py`); yeni bir örüntü çıkarsa `references/patterns.md`'ye eklenir.

## Sıra (zamanlanmış görev yok; 16 Aralık 2026 kullanıcı kararı: sohbette, kullanıcı istediğinde sürer)

| Durum | Projeler |
|---|---|
| Tarandı | kiyas, sentetik-veri-atolyesi; pusula-is-takip, destek-merkezi, ShiftFlow (`sonuclar/2026-12-15/`); butce-sapmasi-rapor-otomasyonu, measure-sieve, sirdas, ysfdurak.com (`sonuclar/2026-12-16/`); emanet, warehouse-decision-lab, nabiz, ariza-defteri, zimmet, kalkan, diyalog-atolyesi, termin-olasiligi, aday_atolyesi, sorgu-haritasi (`sonuclar/2026-12-17/`) |
| 3 | tesvik-laboratuvari, kesit-sql, kesit-python, kesit-powerbi, ysfdurak.github.io |
| 4 | kesit-istatistik, kesit-excel, ingilizce-ogrenme-atolyesi, kivilcim-zihin-oyunlari, unite-atolyesi |
| En son | ivme-oneri-kaizen, durus-ergonomi, video-zaman-etudu |

Daha önce tarananlar: ivme-oneri-kaizen, durus-ergonomi, video-zaman-etudu (tek incelemeci + doğrulayıcı; en sonda yeni yöntemle yeniden bakılır).

İlerleme, ysfdurak.com deposundaki "Çok gözlü tarama: ilerleme" issue'sunda tutulur.

## Çalıştırma notları

- İşe başlarken günün her deposuna yazma iznini dene: `gh api repos/ysfdurak/<depo> --jq .permissions.push`. Zamanlanmış koşu depo ekleyemez (`add_repo` yok); izin yoksa taramayı yap, düzeltmeleri `git format-patch` ile ysfdurak.com'da `inceleme/yamalar-<gün>` dalına koy ve kullanıcıya görevi bütün portföy depolarıyla yeniden kurmasını bildir (hata defteri: "Zamanlanmış tarama görevinin proje depolarına yazma izni yoktu").
- Canlı sitede değil, yerelde: Pusula demosu `localhost` ile açılır (127.0.0.1'de demo düğmesi 403 verir); demoda günlük IP sınırı (`DEMO_GUEST_PER_IP`) doğrulayıcı için yükseltilir. Destek demosu `DESTEK_CONFIG` ile `demo.acik: true` içeren bir ayar dosyasıyla açılır (ortam değişkeni kipi HTTPS vekil ister).
- Paralel alt ajanların her birine istemde kendi çalışma klasörünü ver (`<scratchpad>/<proje>/`); ortak scratchpad'de aynı adlı betik başka projeye yazdı (hata defteri: "Paralel alt ajanlar ortak scratchpad'de aynı adlı betiği kullandı").
- PR'ları kullanıcı onaylayınca birleştir (16 Aralık'ta o güne kadarki düzeltmeler için onay verdi).
- Bütçe demosu Pyodide'i CDN'den ister; buradan açılmaz. `npm i pyodide@<demo/worker.js'teki sürüm>` ile indir, demonun yanına koy, adrese `?pyodide=<yerel adres>/` ekle.
- `wrangler dev` dış adrese takılıp asılı kalabilir; site için `dist/` klasörünü basit bir sunucuyla aç (`/` yönlendirmesi ve 404 sayfası ayrıca gerekir).
- İncelemeciler ve doğrulayıcılar dondurulmuş bir kopyada çalışır; düzeltme ajanı depoda, kendi kapısında (port) çalışır. Alt ajanlar `pkill -f` ile ad üzerinden süreç öldürmez, yalnız kendi başlattığını durdurur.
- Düzeltmeler bitince ciddiyet 3'leri, düzeltmeyi yapmamış taze bir ajana yeni sürümde yeniden denetlet. 16 Ara'da bu adım Sırdaş'ta 9, Measure Sieve'de 1 yeni ciddi sorun buldu; ikinci tekrarı, düzeltmenin kendisinin getirdiği bir gerilemeyi yakaladı (null içeren JSON).
