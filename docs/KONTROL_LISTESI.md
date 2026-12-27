# Portföy kontrol listesi (tek kaynak)

Aralık 2026 turlarından çıktı. Beceriler (`proje-yasam-dongusu`, `proje-denetimi`, `guvenlik-temeli`,
`yayina-alma-kontrol-listesi`, `kullanici-gozuyle-inceleme`) maddeleri kendi içinde tekrar yazmaz, bu dosyaya bağlanır.
Her maddenin bir **kanıt komutu** ya da **otomatik koruması** vardır. "Bakıldı" demek kanıt değildir: komutun çıktısı kanıttır.

## İlke: tarama bütün portföye yapılır

Bir tarama yalnız üzerinde çalışılan depoya değil, türüne uyan **her** depoya uygulanır. Tür testin biçimini
değiştirir, kapsamı değiştirmez:

| Tür | Güvenlik | İstemci perf. | Ajan | Yük | Yedek | Ek |
|---|---|---|---|---|---|---|
| **statik** (Cloudflare Pages/Workers Assets) | haftalık | haftalık | `statik-ajan.yml` | istemci testi = yük | yok | dosya işliyorsa büyük dosya |
| **worker** (Workers + D1/KV) | haftalık | haftalık | depoda senaryo | depoda k6 (`yuk-testi.yml`) | D1 dışa aktarım | |
| **vps** (Docker, ortak sunucu) | haftalık | arayüzü varsa | depoda `tests/yuk/senaryo.py` | `ortak-yuk-testi.yml` (1000 kişi + komşu yük) | `sunucu/yedek.sh` | geri yükleme provası |
| **masaüstü** | haftalık | yok | yok | büyük veri testi | yok | Windows örneklem |
| **gizli** | kendi oturumunda | — | — | — | — | muafiyet gerekçeli |

**Kanıt:** `python3 araclar/portfoy/kapsam.py --depolar <klonlar> --hesap <hesap-listesi>` → `Tam kapsam`.
Tek envanter: `araclar/portfoy/envanter.json`. Yeni depo açılınca önce buraya girer; girmezse haftalık güvenlik
taraması "hesapta var ama envanterde yok" bulgusu verir. Muafiyet gerekçesiz olamaz; `bitis` tarihi geçen muafiyet
bulgu olur.

## Maddeler

| # | Madde | Tür | Kanıt / koruma |
|---|---|---|---|
| 1 | Lisans (PolyForm Shield 1.0.0; açık kaynak araçlarda Apache-2.0 + NOTICE) | tümü | `tara.py` → `lisans` |
| 2 | SECURITY.md (bildirim yolu) | tümü | `tara.py` → `security-md`; şablon `sablonlar/guvenlik/SECURITY.md` |
| 3 | DURUM.md + `durum.yml` | tümü | `kapsam.py` → `durum`; `tools/durum-kontrol.mjs` |
| 4 | Dependabot | tümü | `tara.py` → `dependabot` |
| 5 | Tek Node sürümü (26) | Node kullanan | `tara.py` → `node-surumu` |
| 6 | CSP satır içi betik yalnız SHA-256 özetiyle | arayüzlü | `tara.py` → `csp-satir-ici`; `sablonlar/guvenlik/csp-ozet.mjs` |
| 7 | `prefers-reduced-motion` | animasyonlu arayüz | `tara.py` → `azaltilmis-hareket` |
| 8 | `[hidden]{display:none!important}` | `hidden` kullanan | `tara.py` → `hidden-ezme` |
| 9 | Gizlilik bağlantısı (ölçülen demo) | ölçülen | `tara.py` → `gizlilik-baglantisi` |
| 10 | Sunucuda saat dilimi açık (`TZ`, `ZoneInfo`) | vps | `tara.py` → `saat-dilimi` |
| 11 | Ortak sözlük ("Kaynak kod" vb.) | arayüzlü | `tara.py` → `ortak-sozluk` |
| 12 | Şablon kopyası kaynakla aynı | şablon kullanan | `tara.py` → `kopya-sapma` |
| 13 | Gece yedeği + prova | vps, veri tutan | `kapsam.py` → `yedek`; `sunucu/test/yedek-sqlite.test.sh` |
| 14 | 1000 eşzamanlı kullanıcı + komşu yük | vps, worker | `kapsam.py` → `yuk`; `docs/YUK_TESTI.md` |
| 15 | Kullanıcı gibi gezen ajan (gezgin, telefon, erişim, dosya) | arayüzlü | `kapsam.py` → `ajan`; erişim personası `AXE_JS` ister (yoksa "orta kapsam" bulgusu) |
| 16 | İstemci performans bütçesi | arayüzlü | `kapsam.py` → `istemci` |
| 17 | Ölçüm kararı (ölçülür / söz / diğer) | tümü | `kapsam.py` → `olcum` |
| 18 | Zamanlanmış iş gerçekten çalışıyor | zamanlanmış işi olan | `scripts/is-izleme.mjs` (her gün, `durdu` issue'su) |
| 19 | Sitede/belgede yazan sayı içerikle aynı | sayı yazan her proje | `araclar/portfoy/sayilar.py` (haftalık); yeni sayı → `sayilar.json` |
| 20 | Tanıtım videosu güncel (TR + EN) | sitede kartı olan | `araclar/portfoy/video.py` (aylık tur): 45 gün + 10 commit ya da 40 commit |
| 21 | Aynı iş her projede aynı adla (Geri bildirim ver, Nasıl çalışır?, Örnek veriyle dene); dışa aktarma düğmesi dosya türünü söyler (Excel'e aktar / Excel'e aktar (CSV) / CSV indir / PDF indir) | arayüzlü | `tara.py` → `ortak-ad`, `disa-aktarma-adi` (haftalık); `sozluk.py` karar bekleyenleri aylık turda sorar |
| 25 | İngilizce sürüm anahtar tabanlı (`__()`, ICU çoğul), denetimi CI'da; DOM çevirmeni yok | İngilizce sürümü olan | `tara.py` → `eski-cevirmen`, `i18n-denetimi`; projede `tools/i18n/i18n_kontrol.py`; ortak araç `araclar/i18n` (`esitle.sh`) |
| 24 | Derleme artığı depoda yok (`__pycache__`, `.pyc`, `.DS_Store`) | tümü | `tara.py` → `derleme-artigi` |
| 22 | Durum tablosu: sürümler, İngilizce, kurum kiti, yük, gece + komşu, ajan, video | tümü | `araclar/portfoy/matris.py` → `docs/PORTFOY_DURUMU.md` (aylık tur) |
| 23 | Gece testinde yük + ajan + komşu | vps, worker | `ortak-yuk-testi.yml` hedefleri; ajan girişi `senaryo` ya da `ajan_senaryo` |
| 26 | Geri bildirim yolu, kurum kurulumunda da (resmî demoda ortak ölçüm düğmesi; dışında ağ isteği göndermeyen `sablonlar/geri-bildirim`, kurum adresi ve kapatma ayarlanabilir) | arayüzlü | `tara.py` → `geri-bildirim-yolu`, `kurum-geri-bildirim`, `kopya-sapma`; statik kurum paketi `statik_paket.py` |
| 27 | Ekran testleri: ekranlar arası aynı sayı, TR = EN sayıları, geçersiz değerde uyarı, kaybolmayan taslak, rastgele kullanımda tutan kurallar; telefonda taşma, tekerlekle değişen sayı, yazısız ölçek, çek/seç, örtülen içerik, boş form, indirilen dosya | arayüzlü | `sablonlar/ekran-testleri`; projede `tests/ekran/`, her PR'da. Henüz girmeyenler `kapsam.py` çıktısında "Ekran testi bekleyen" satırında |
| 28 | Hoyrat kullanıcı testi: her ekranda absürt yazı, bozuk/dev/çok sayıda dosya, Türkçe Excel CSV'si, art arda basma, aynı anda dört sekme, rastgele hareket | arayüzlü | `sablonlar/ekran-testleri/hoyrat.py`; projede haftalık `.github/workflows/hoyrat.yml`. Olmayan arayüzlü depo `kapsam.py`'de bulgudur (22 Aralık 2026); ekranı olmayan servis uçlara absürt istek testi yazar (örnek: Nabız Analiz `tests/test_hoyrat.py`) |
| 29 | Demo verisi ortak evrenden (Yıldız Ev & Yaşam): kişi, rol, depo, ekipman, mağaza, satış tek kaynaktan; kayıtlar tekil ve sahada mantıklı (destek birimi işin içeriğinden) | `"evren": true` olan iş uygulamaları | `araclar/demo-verisi/denetle.py` (evren kopyası, evren dışı kişi/ekipman); `tara.py` → `kopya-sapma` (evren.json); projede tutarlılık testi (ör. İvme `kor-test-saha` bölüm 11); evren kitabı `sablonlar/evren/README.md` |
| 30 | MCP turu: araç açıklaması, `title`, `readOnlyHint`/`destructiveHint`, parametre açıklamaları, `dil`, yanıt boyutu, hata iletisi (sızıntısız); model gözüyle 10 görev (`tests/mcp/gorevler.json`), istem enjeksiyonu, onay, yetki eşitliği; bilinmeyen süzgeç değeri sessiz boş sonuç değil hata; tanınmayan alan reddedilir ve geçerli alanlar söylenir (`tara.py` → `mcp-kati-girdi`); kayıt açan araçta çift kayıt penceresi (+ isteğe bağlı tekrar anahtarı). Yeni projede MCP yazılırken ve her MCP değişikliğinde | MCP'si olan | `araclar/mcp/mcp-tur.mjs` (çıkış kodu K'de 1); yöntem `docs/MCP_TURU.md`; sonuç `on-test/mcp/<proje>.md` |
| 31 | İşleyiş turu: her iş için sahibi (hat ve rol, `docs/ROLLER.md`), gece/izin/ayrılışta kim, onaylayan ve gecikirse kime çıkar, verinin kaynağı ve sahibi (çift giriş), sayının tanımı ve kurumdaki karşılığı, çok depoda ayrım. Kör testten önce ve yeni rol, onay ya da ölçü eklenince | Çok kullanıcılı | `on-test/isleyis/<proje>.md` (şablon `sablonlar/isleyis-turu.md`), Yusuf'un düzeltmesiyle |
| 32 | Gerçek veriyle sınama: örnek verideki sayı, süre ve düzen gerçek hayata uyuyor mu; program bizim üretmediğimiz veriyle doğru sonuç veriyor mu. Veri yoksa web'den bulunur | gizli ve belge dışında tümü | yöntem ve kaynaklar `docs/GERCEK_VERI.md`; kayıt `on-test/gercek-veri/<proje>.md`. Henüz girmeyenler `kapsam.py` çıktısında "Gerçek veriyle sınama bekleyen" satırında |
| 33 | Sorular bilmeden çözülemiyor ve doğal dille yazılmış: yanlış şık gerçek yanılgı, boy ve kelime ipucu yok, senaryolar aynı kalıpta değil | soru, senaryo ya da test içeren her proje | yazım kuralları `docs/SORU_YAZMA_KURALLARI.md` (ilk sorudan önce okunur), araçlar `sablonlar/soru-denetimi/`; `tara.py` → `soru-denetimi`; projede `kor-cozucu.cjs` testi her PR'da |
| 34 | Uçtan uca, iki dilde: iş baştan sona **her dilde ayrı** yapılır ve yol üstündeki her şeye bakılır: örnek veri ve girdi dosyaları, ayar dosyası ve ayar ekranı, her sekme/sayfa (gizli olmayan bütün Excel sayfaları), açılır liste seçenekleri, uyarı ve hata iletileri, indirilen her dosyanın her sayfası, dosya ve klasör adları, posta metni. Seçim değiştirilir ve sonucun değiştiği görülür (İngilizce şablonda "Original budget" seçimi hiçbir şeyi değiştirmiyordu). Başlığa ya da ilk ekrana bakıp "İngilizcesi tamam" denmez | İngilizcesi olan her proje (tek dilli projede aynı tur Türkçe yapılır) | ekran testinin `turkce` bölümü (`sablonlar/ekran-testleri`): bütün İngilizce ekranlar ve indirilen dosyalar taranır, Türkçe kalan metin kırmızıdır, ayarsız koşar; Excel, makro, masaüstü ürününde projenin kendi testi (Bütçe Sapma `test_ingilizce.py`, Otopano `html/test/ingilizce.js`, ShiftFlow `tests/test_ingilizce_ornek.py`) ve gerçek programda her sayfaya bakış |
| 35 | Sayfa, betiğinin kullandığı ortak parçayı kendisi yüklüyor (yoksa sayfa boş açılır) | birden çok sayfası olan | `tara.py` → `ortak-betik-eksik` |
| 36 | Zor veri: gün sınırı Türkiye saatiyle, sessiz üst sınır yok, sayı ve tarih yazımı tahmin edilmez, bozuk dosya sessizce okunmaz, okunamayan parça "yok" sonucu doğurmaz | tarih, özet ya da dosya işleyen her proje | aşağıda "Kural: zor veri"; `tara.py` → `utc-gun`, `sessiz-ust-sinir`; girdi takımı `sablonlar/zor-veri/` |

## Kural: atlanan denetim bulgudur

- Bir denetim çalışamadıysa (klon yok, `npm audit` okunamadı, `AXE_JS` yok, senaryo eskimiş) sonuç "temiz" değil,
  **"tamamlanamadı"** olur ve raporda ayrı başlıkla çıkar. Sessizce geçen denetim, hata veren denetim kadar sorundur.
- İstisna ve muafiyet **gerekçe** ve mümkünse **`bitis`** taşır. Bitişi geçen istisna korumayı bırakır, kural
  yeniden bulgu verir, rapora "süresi dolan istisna" satırı düşer. Aylık turda 30 gün içinde dolacaklar sorulur.
- **Yeniden değerlendirme tetikleri:** büyük sürüm, yeni giriş/entegrasyon, yeni sunucu, istisnanın dayandığı
  koşulun değişmesi (ör. "kurum kipinde ölçüm kapalı" artık doğru değilse).

## Kural: zor veri (27 Aralık 2026)

27 Aralık 2026 zor veri turunda (74 doğrulanmış bulgu) aynı beş hata türü ayrı ayrı projelerde çıktı. Her proje kendi çözümünü
uydurmaz; kural ve çözüm biçimi hepsinde aynıdır. Bu bölüm beş kuralın tek yeridir; başka belge buraya bağlanır, metni kopyalamaz.

| Kural | Ortak koruma |
|---|---|
| K1 gün sınırı | `tara.py` → `utc-gun` (her projenin PR'ında; bilinçli kullanım satırına `utc-bilerek: <neden>`); davranış testi `sablonlar/zor-veri/zaman-damgalari.csv` |
| K2 sessiz üst sınır | `tara.py` → `sessiz-ust-sinir` (sınırı söyleyen satıra `sinir-bildiriliyor: <nerede>`); davranış testi projede: sınır + 1 kayıt |
| K3 sayı ve tarih yazımı | statik yakalanmaz; ortak girdi takımı `sablonlar/zor-veri/` (`anahtarlar.csv`, `sayi-yazimi.csv`, `tarih-yazimlari.csv`, `harf-anahtarlari.csv`) |
| K4 bozuk dosya | statik yakalanmaz; `sablonlar/zor-veri/` (`alan-fazla.csv`, `alan-eksik.csv`, `kapanmamis-tirnak.csv`) |
| K5 okunamayan parça | ortak koruma yok (girdi türü projeye özgü); projede "tanınmayan girdi → bilinmiyor" testi |

Girdi takımındaki her dosyanın beklenen sonucu `sablonlar/zor-veri/BENIOKU.md` ve `beklenen.json` içindedir. Dosya ya da tarihli
kayıt okuyan her proje takımı kendi testine kopyalar ve her PR'da koşar.

### K1. Gün, ay ve dönem sınırı Türkiye saatiyledir
"Bugün", "bu hafta", "bu ay", dönem raporu, seri (art arda gün), "son N gün" hesapları UTC gününü kullanmaz.
- Sunucu (kurum uygulaması): gün `Europe/Istanbul` saatine göre kesilir. PostgreSQL: `(ts AT TIME ZONE 'Europe/Istanbul')::date`.
  SQLite: `date(ts, '+3 hours')`. JS: `new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Istanbul' }).format(d)`.
  Python: `zoneinfo.ZoneInfo('Europe/Istanbul')`. Ortak yardımcı `sablonlar/ortak-cati/zaman.mjs` (`trGunu()`, `yerelGun()`); depoda yardımcı varsa o kullanılır, ikincisi yazılmaz.
- Yalnız tarayıcıda çalışan kişisel uygulama (sunucusu yok): cihazın YEREL günü kullanılır (`toISOString().slice(0,10)` yasak).
- Koruma testi (her düzeltmede): UTC 21:30'da (Türkiye 00:30) ayın son günü atılan kayıt SONRAKİ aya/güne sayılır;
  UTC 20:30'daki kayıt aynı günde kalır.

### K2. Sessiz üst sınır yok
- Sayı, toplam, ortalama, Pareto gibi ÖZETLER kesilmiş listeden hesaplanmaz: veritabanında (COUNT, SUM) ya da bütün kayıt üzerinden hesaplanır.
- Liste ve dışa aktarma sınırlanabilir, ama sınıra takıldığında ekranda ve dosyada açıkça yazar: "ilk N kayıt gösteriliyor, toplam M".
  Dışa aktarma mümkünse sınırsız (akışla) yazılır; değilse dosyanın sonuna ve arayüze not düşülür.
- Sınır belgede de yazar (DURUM.md "Bilinen sınır").
- Koruma testi: sınır + 1 kayıtla özetin gerçek sayıyı verdiği; dışa aktarmanın ya tam olduğu ya da "kesildi" notunu taşıdığı.

### K3. Sayı ve tarih yazımı sessizce tahmin edilmez
- ANAHTAR (kod, numara, kimlik) sütunu metindir: sayıya çevrilmez. "1E3" ile "1000", "-123" ile "123", "00123" ile "123" ayrı değerlerdir.
  Bilinçli eşleştirme kuralı varsa (baştaki sıfır, sonda boşluk) kullanıcıya gösterilir ve geri alınabilir; işaret ya da üs asla "güvenli düzeltme" değildir.
- Sayı sütununda yazım belirsizse (bütün değerler `12,500` ya da `0.685` gibi tek ayraç + üç hane) araç seçimini AÇIKÇA söyler ve
  kullanıcı değiştirebilir; seçim yapılana kadar o sütunun toplamı "kesin değil" diye işaretlenir. Arayüz dili İngilizceyse varsayılan İngilizce yazımdır.
- Tarih: desteklenen yazımlar belgede listelenir ve en az şunları kapsar: `GG.AA.YYYY`, `G.A.YYYY`, `GG.AA.YY`, `GG/AA/YYYY`, `GG-AA-YYYY`,
  `YYYY-AA-GG`, `YYYY/AA/GG`, `G Ocak YYYY`, `G Oca YYYY`, `GG-Mon-YY`, Excel seri numarası. Tanınmayan yazım "değişti" diye sayılmaz:
  sütun "tarih olarak tanınmadı, metin olarak karşılaştırıldı" notuyla bildirilir.
- Harf: karşılaştırma büyük küçük harfe duyarsız deniyorsa Türkçe I/İ/ı/i için de duyarsızdır (`toLocaleLowerCase('tr')` tek başına yetmez:
  `IST` ile `ist` eşleşmeli; iki tarafı da hem `tr` hem düz küçültüp karşılaştır ya da I, İ, ı, i harflerini tek harfe indir).

### K4. Bozuk dosya sessizce okunmaz
- CSV'de bir satırın alan sayısı başlıkla tutmuyorsa sütunlar kaydırılmaz: satır sayısı ve ilk örnek satır numarasıyla uyarı çıkar
  ("176 satırın alan sayısı başlıkla tutmuyor; ilk örnek: satır 42"). Kapanmamış tırnak satır numarasıyla bildirilir.
- İçe aktarma özeti her zaman tutar: okunan + atlanan = dosyadaki veri satırı. Atlanan 0 değilse neden atlandığı yazar.
- Koruma testi: alan sayısı fazla, alan sayısı eksik ve kapanmamış tırnak içeren üç dosya; her birinde uyarı var ve sayılar tutuyor.

### K5. Okunamayan parça "yok" sonucu doğurmaz
Bir aracın okuyamadığı ya da tanımadığı girdi parçası (dosya düzeni, ifade türü, komut) "kullanılmıyor", "boş", "bağlı değil" gibi
bir sonuca dönüşmez. Sonuç "bilinmiyor" olur ve neyin okunamadığı ekranda yazar. Silme ya da temizleme öneren araç, okunamayan parça
varken o öneriyi yapmaz.

## Kural: zamana bağlı testler

Tarih, saat, "bugün", gece sıfırlama, son kullanma, vardiya gibi zamana bağlı her mantık için:
- Saat dilimini açıkça ver (sunucu UTC'dir). Test `TZ=UTC` ve `TZ=Europe/Istanbul` altında ikisinde de geçmeli.
- Gün sınırını dene: 20:59 UTC / 23:59 TR, ay sonu, artık gün, yaz/kış (Türkiye'de yok ama kütüphane varsayabilir).
- Testte "şimdi"yi sabitle (enjekte et); gerçek saate bağlı test ara sıra kırmızı olur (Termin kararsız test kaydı).

## Bulgu etiketi: doğrulanmış / aday

Tarama ve incelemede her bulgu iki etiketten birini taşır:
- **Doğrulanmış:** kodda ya da canlıda görüldü, kanıtı var (dosya:satır, komut çıktısı, ekran görüntüsü).
- **Aday:** kalıp eşleşti ama doğrulanmadı (ör. SEO etiketi sunucuda ekleniyor olabilir). Kullanıcıya karar olarak
  sunulmadan önce doğrulanır; doğrulanamıyorsa "aday" diye açıkça yazılır. Aralık 2026'da iki aday (SEO etiketleri,
  yedek riski) doğrulamadan karar gibi sunuldu; ikisi de yanlış pozitifti (hata defteri).

## Kullanıcı gözüyle (ek maddeler)

- Aynı işin adı telefonda ve masaüstünde aynı olmalı (Aday: "Çalışma alanım" / "Çalışmam" ayrışması). Kontrol:
  390 ve 1350 px'te menü etiketlerini listele, farkı yaz.
- Sonucu, puanı ya da kaydı değiştiren alan hazır değerle açılmaz (puan, risk, süre, maliyet). Kontrol: her formu hiç
  dokunmadan kaydetmeyi dene; kaydediyorsa ya da sonuç gösteriyorsa bulgudur. Örnek değer ayrı düğmeyle dolar.
- Her sayfaya eklenen yardımcı düğme sabit konumla içeriğin üstüne konmaz; üst çubukta ya da sayfa sonunda durur.
- Ortak terimler `ortak-sozluk` kuralına girer; yeni bir ortak terim çıkınca kurala eklenir.
- Ölçülen demo: gizlilik bağlantısı görünür yerde (madde 9).

## Yeni proje: fikir aşamasında söylenecekler (kod yazılmadan)

Kullanıcı yeni bir fikir anlattığında Claude ilk yanıtta, sorulmadan şunları kısa ve gerekçeli söyler:

1. **Avantaj / dezavantaj:** kime ne kazandırır, nerede zorlanır (veri bulma, kullanıcıyı ikna, bakım yükü).
2. **Sektör karşılığı:** piyasadaki benzer ürünler (ad ve ne yaptıkları), bizimkinin farkı; pazar/işveren gözünde değeri, portföyde neyi gösterir.
3. **Mimari ve riskleri:** barındırma (statik / Worker / VPS / masaüstü), veri saklama ve büyüme öngörüsü. Örnekler: "büyüme bekliyorsak tarayıcı deposu (localStorage) yetmez", "çok kullanıcılı yazma varsa SQLite tek dosya kilidi darboğaz olur, PostgreSQL", "D1 tek veritabanı: vitrin trafiğinde sınır", "yapay zekâ çağrısı: maliyet ve kötüye kullanım sınırı", "kişisel veri: KVKK, aydınlatma". Seçilen mimarinin hangi büyüklükte kırılacağı yazılır.
4. **İngilizce sürüm kararı** (hedef kitle, potansiyel, maliyet).
5. **Kurum kiti, yük testi, ajan senaryosu, ölçüm, video:** bu tablodaki her satır yeni projeye baştan girer (`envanter.json` kaydı ilk PR'da).
6. **Pilot kullanıcı:** kimle denenecek (kendi ekibi, bir tanıdık şirket, öğrenci), ne ölçülecek, geri bildirim nasıl toplanacak.
7. **Tekrar ziyaret:** ziyaretçiyi geri getirecek ne var (ilerleme kaydı, günlük görev, haftalık yeni içerik, paylaşılabilir sonuç, e-posta/RSS, "kaldığın yerden devam"); yoksa öner.
8. **Tutarlılık:** ortak görünüm ve ortak terimler (`sozluk.json`); yeni ortak terim çıkarsa oraya eklenir.
