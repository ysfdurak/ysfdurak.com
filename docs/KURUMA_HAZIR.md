# Kuruma hazır: her projede kurulum kiti

Kasım 2026 kararı: portföy projeleri bir şirkette ya da okulda **kurulabilir hâlde** tutulur. Paket GitHub'da (Releases + ghcr.io imajı), site ise vitrin ve "Kurumunuzda kurun" kapısıdır. Kurumlar kullanırsa haberimiz olur, ama **yalnız onların açık onayıyla**: gizli "eve haber veren" kod yoktur.

İlk uygulanan proje ve başvuru örneği: **İvme** (`ysfdurak/ivme-oneri-kaizen` → `kurulum/`). İkinci: **Destek Merkezi** (`ysfdurak/destek-merkezi` → `kurulum/`, VPS projesi; Node + SQLite, ilk yönetici ortam değişkeninden, haberleşme `server/kurulum.mjs`). Şablon dosyalar: [`sablonlar/kurulum-kiti/`](../sablonlar/kurulum-kiti/).

## 1. Her projede (kontrol listesi)

| # | Ne | Neden |
|---|---|---|
| 1 | **Kurum kipi** ayrı ve güvenli varsayılanlı: demo/vitrin, örnek veri, şifresiz giriş, ölçüm, gece sıfırlaması kapalı. İlk yönetici şifresi ortam değişkeninden (`<PROJE>_ILK_SIFRE`, en az 12 karakter) | Kurum boş ve kendi verisiyle başlar, herkesçe bilinen şifre olmaz |
| 2 | **Ayarlar dışarıda:** `.env.ornek` (her değişken açıklamalı). Kodda `ysfdurak.com` ya da sabit alan adı yok (yalnız isteğe bağlı haberleşme adresleri, boş bırakılınca kapanır) | Kurum kendi alan adı ve e-postasıyla kurar |
| 3 | **Docker imajı** (sunucu projeleri): `USER` root değil, HEALTHCHECK, `/saglik` ya da `/api/saglik`; compose'ta `read_only` + tmpfs, `cap_drop: ALL`, `no-new-privileges`, bellek/pids sınırı, port yalnız `127.0.0.1` | Kurum BT'sinin ilk soracağı sertleştirme hazır |
| 4 | **Ağsız duman testi** (`--network none`): açılış, giriş, kapalı geliştirme uçları, yedek, yeniden başlatmada veri kalıcılığı. CI'da her PR'da ve sürümde | "Dışarıya bir şey göndermez" sözü testle kanıtlı |
| 5 | **Yedek ve geri yükleme** betiği (çalışırken tutarlı kopya), doğrulama komutu | Kurum verisini kaybetmez |
| 6 | **Sürüm:** `package.json`/`pyproject` + uygulama içi sürüm sabiti + `CHANGELOG.md`, üçü aynı (test denetler). `v*` etiketiyle **Sürüm paketi** iş akışı: ghcr.io imajı, internetsiz imaj arşivi (`docker save`), kaynak paketi, kurulum kiti zip'i, `SHA256SUMS.txt`, Release notu | Kurum hangi sürümü kurduğunu bilir, internetsiz kurabilir, dosyayı doğrular |
| 7 | **KURULUM.md (TR + EN özet):** yol seçimi, adımlar, ilk giriş listesi, ayarlar tablosu, haberleşme, BT için "veri nerede, dışarıya ne gider" tablosu, yedek, güncelleme, sınırlar, sorun giderme, geliştirici sürüm adımları | BT onayını hızlandıran tek belge |
| 8 | **Haberleşme** (bölüm 2): onaylı kurulum bildirimi + varsayılan kapalı sürüm kontrolü, yalnız yöneticiye görünür. **18 Aralık 2026:** yöneticinin ilk girişinde bir kez seçim kartı çıkar ("Sürüm kontrolü şu an kapalı", ne gittiği yazılı, [Açık olsun] [Kapalı kalsın]); açıksa yeni sürüm yöneticiye girişte üst şeritte gösterilir (güvenlik: kırmızı, kapatılamaz; normal: sarı, "sonra hatırlat") ve şerit güncelleme adımlarına (madde 14) bağlanır | Kim kullanıyor öğrenilir, güvenlik güncellemesi duyurulur |
| 9 | **Site:** `src/data/projects.ts` → `kurulum: { rehber, paketler, yollar }`. Proje sayfasında "Kurumunuzda kurun" bölümü ve "Kuruma hazır" etiketi çıkar | Vitrin ve kapı |
| 10 | README'de "Kurumda kurulum" bölümü ve lisans bölümündeki kurum notu KURULUM.md'ye bağlanır | Depoya gelen doğru yere gider |
| 11 | **Kurum paketi** (`sablonlar/kurum-paketi`, Aralık 2026): Excel'e aktarma (formül önlemli CSV), web kancası (imzalı olay), kurum hesabıyla giriş (OIDC; çalışanların kurumsal hesabı yoksa bilerek yok), yedek aracı, önceki sürümün veritabanıyla sürüm geçişi testi, `/healthz` sürüm + çalışma süresi | Kurumun sistemleriyle konuşur, veriyi korur |
| 12 | **Yük testi, iki katman** (aynı paket): gerçek tarayıcıyla rol senaryosu + HAR oynatmayla 500 kullanıcı, konteynerin bellek sınırıyla yerelde (canlıda değil). Sonuç (p50/p95, bellek/sınır) proje belgesine yazılır | "500 kişi kullanır" iddiası ölçümle kanıtlı; pilotlarda 3 gerçek hata buldu |
| 13 | **Sabit sürüm (18 Aralık 2026):** kurum compose'u `image: ...:${SURUM:?SURUM .env içinde yazılı olmalı}`; `latest` yok, `.env.ornek`'te o anki sürüm yazılı. Üretici `araclar/kurulum/sunucu_kit_uret.py`'de düzeltilir, elle değil | Habersiz güncelleme olmaz: sıradan bir `docker compose pull` sürüm atlatmaz |
| 14 | **Güncelleme ve geri dönüş bölümü** (KURULUM.md, her kitte aynı üç adım): 1) yedek al ve doğrula, 2) `.env`'de `SURUM`'u değiştir, `pull` + `up -d`, `/healthz` sürümüne bak, 3) sorun çıkarsa eski `SURUM` + güncellemeden önceki yedekle geri dön (yeni sürüm şemayı değiştirmiş olabilir, eski sürüm yeni şemayı okuyamaz; yalnız imajı geri almak yetmez) | Güncellemede veri kaybı olmaz; madde 11'deki sürüm geçişi testiyle tutarlı |
| 15 | **Kaldırma bölümü** (KURULUM.md): son yedeği al, kapları ve veri birimini kaldır (`docker compose down -v`, neyi sildiğiyle birlikte), kurulum bildirimi gönderildiyse silme isteği adresi | Pilot bitince BT'nin ilk sorusu |
| 16 | **Ortak cihaz ayarları (19 Aralık 2026):** 1) **Hareketsizlik kilidi:** süre kurumun ayarıdır (`KILIT_DAKIKA`), `0` = hiç kullanılmaz; **varsayılan kapalı**, yöneticinin ilk girişinde sürüm kontrolü kartıyla aynı biçimde sorulur ("Ortak cihaz kilidi şu an kapalı"). Kilit oturumu kapatmaz: ekran kilitlenir, yarım form saklanır, aynı kişi kısa girişle (PIN ya da kart) devam eder; başka kişi açarsa önceki kişinin taslağı gizlenir ve onun adına saklanır. Vardiya saatine bağlı otomatik kapatma **yok** (fazla mesai, vardiya dışı gelen kişi). 2) **Kritik işlem doğrulaması:** ayrı ayar (`KRITIK_DOGRULAMA`); açıkken geri alınamaz adımlar (teslim, kapatma, onay) öncesi kısa kimlik sorulur; kilit kapalıyken de açılabilir. 3) **"… olarak işlem yapıyorsunuz":** ayar değil, her zaman görünür. Testler ayar açık ve kapalıyken ayrı ayrı (`YOL_HARITASI.md` ön test 4b) | Ortak terminal ya da tablette başkası adına işlem yapılmaz; kurum kendi sahasına göre ayarlar |

Proje türüne göre:

- **Cloudflare Workers projesi (İvme gibi):** iki yol. A: kurumun Cloudflare hesabı (`wrangler.jsonc` → `env.kurum`, `CLOUDFLARE_ENV=kurum`). B: Docker'da workerd (wrangler yerel kipi). Başlatıcıda `X_LOCAL_EXPLORER=false` (yoksa `/cdn-cgi/local/explorer` veritabanını okuyup yazmaya açar), `X_LOCAL_OBSERVABILITY=false`, `WRANGLER_SEND_METRICS=false`, `CLOUDFLARE_CF_FETCH_ENABLED=false`, `npm_config_registry=http://127.0.0.1:9/`. Ayarlar `--env-file` ile; değerlerde `$` kaçışlanır (dotenv-expand). Şablon: `sablonlar/kurulum-kiti/workers/baslat.sh`.
- **VPS projesi, SQLite (Destek Merkezi gibi):** compose'ta yalnız uygulama + veri birimi; yedek `VACUUM INTO` ile çalışırken alınır (`server/yedek.mjs al | dogrula | geri`). Duman testinde istek konteynerin içinden `node:http` ile atılır (Host başlığı ayarlanan alan adı olmalı; `fetch` Host başlığını değiştirmez).
- **VPS projesi (Node + PostgreSQL):** compose'a PostgreSQL servisi eklenmiş **tek başına** sürüm (`kurulum/compose.yml`: uygulama + `postgres:<sabit>` + birim). Bizim VPS'teki ortak PostgreSQL ve Caddy düzeni kuruma taşınmaz. Yedek `pg_dump`.
- **Python servisi:** aynı ilke, `sablonlar/python-servis` üzerine kurum compose'u.
- **Sunucu (Docker) projeleri, ortak yol (Aralık 2026):** `python3 araclar/kurulum/sunucu_kit_uret.py <depo> <anahtar>` projenin `kurulum/` klasörünü (compose.yml: ghcr imajı, yalnız 127.0.0.1, sertleştirme; .env.ornek: kurum kipi varsayılanları; KURULUM.md) ve `.github/workflows/kurulum-kiti.yml`'ı üretir. Bu iş akışı `ysfdurak.com/.github/workflows/sunucu-kurulum-kiti.yml`'ı çağırır: imaj derlenir, **ağsız** (`--network none`), salt okunur ve yetkisiz kapta kurum ayarlarıyla açılıp `/healthz` ve `/` denenir, ghcr.io'ya gönderilir, Release'e internetsiz imaj arşivi + kurulum kiti + kaynak + SHA256SUMS konur. Projeye özgü bilgiler (zorunlu ayarlar, ilk kullanıcı, dışarıya ne gider) betiğin `PROJELER` tablosundadır. `.gitignore`'da `!kurulum/.env.ornek` olmalı.
- **Statik / tarayıcıda çalışan araç:** Docker gerekmez. Release'e `dist` zip'i + "iç ağdaki herhangi bir web sunucusuna (IIS, nginx) kopyalayın" rehberi. Haberleşme yalnız "E-postayla bildir" bağlantısı (sunucu yok). **Ortak iş akışı (Aralık 2026):** proje deposunda `.github/workflows/kurulum-kiti.yml` yalnız `ysfdurak.com/.github/workflows/statik-kurulum-kiti.yml`'i çağırır (`ad`, `klasor`, isteğe bağlı `derle`). Paketi `araclar/kurulum/statik_paket.py` hazırlar: ortak ölçüm ve sayaç/yorum betiklerini çıkarır (kalıntı varsa durur), `_headers`'tan IIS `web.config` ve `nginx-ornek.conf` üretir, sayfaların yüklediği dış adresleri `DIS-BAGLANTILAR.md`'ye yazar. Belge şablonu: `sablonlar/kurulum-kiti/statik/KURULUM.md`. Sürüm DURUM.md'den; sayı değilse tarih. DURUM.md'de sürüm artınca kendiliğinden yayımlanır (sunucu kitinde package.json/pyproject de); elle: depo → Actions → "Kurulum kiti" → Run workflow. Yalnız elle çalışan kit `portfoy-otomasyon.yml` denetiminde bulgu olur.
- **Windows masaüstü:** imzalı/özetli kurulum dosyası + taşınabilir zip, sessiz kurulum parametresi (`/S`) ve kurumsal dağıtım notu (Intune/GPO). Güncelleme denetimi varsayılan kapalı.

## 2. Haberleşme tasarımı (karar: 28 Kasım 2026)

Seçenekler tartışıldı: (1) onaylı kayıt, (2) kayıt + sürüm kontrolü, (3) yalnız indirme sayıları. Karar: **1 + varsayılan kapalı 2.**

| | Kurulum bildirimi | Sürüm kontrolü |
|---|---|---|
| Varsayılan | Sorulur, yönetici "Bildir" demeden gitmez | **Kapalı**; 18 Aralık 2026 kararı: ilk yönetici girişinde bir kez sorulur, kartta varsayılanın kapalı olduğu yazar |
| Ne gider | proje, sürüm, kuruluma özel rastgele kimlik, kurum adı, isteğe bağlı iletişim ve not, dil | proje adı + sürüm numarası |
| Ne sıklıkta | Bir kez (tekrar bildirirse aynı kayıt güncellenir) | Yönetici girişinde, en çok günde bir (18 Aralık 2026 öncesi: Tanımlar açılınca) |
| Sunucuda ne kalır | `kurulum` tablosu (süresiz, silme isteğiyle silinir) | `surum_sayim`: yalnız gün + proje + sürüm + adet. IP ve kimlik yok |
| Nereye | `POST https://olcum.ysfdurak.com/kurulum/v1/bildir` | `GET https://olcum.ysfdurak.com/kurulum/v1/surum?p=&s=` |
| Kapatma | `<PROJE>_BILDIRIM_URL=` boş → bölüm görünmez | `<PROJE>_SURUM_URL=` boş → bölüm görünmez |
| İnternetsiz | "E-postayla bildir" (mailto) | Çalışmaz |

- Uç noktalar ölçüm servisinde: `sunucu/olcum/src/kurulum.js`. Sürüm listesi: `sunucu/olcum/surumler.json` (yeni sürümde güncellenir; güvenlik düzeltmesiyse `"guvenlik": true`, yalnız geride kalan kurulumlara uyarı gösterilir).
- Yönetim: `https://olcum.ysfdurak.com/yonetim` → "Kurum kurulumları" ve "Sürüm kontrolleri". İsteğe bağlı haber, iki kanal (`sunucu/olcum/src/haber.js`), birbirinden bağımsız: anlık telefon bildirimi için `KURULUM_HABER_URL` (ntfy); e-posta için Cloudflare Email Service REST API'si (`CF_HESAP_ID`, `CF_EPOSTA_ANAHTAR`, `KURULUM_EPOSTA_KIMDEN`, `KURULUM_EPOSTA_KIME`; dördü de doluysa açılır, Worker gerekmez). Haberde yalnız kurum adı, proje, sürüm gider; bir kanal hata verirse diğeri yine gider, bildirimi yapan kuruma hata dönmez. Açılan kanallar sunucu başlarken günlüğe yazılır ("haber kanalı: ntfy, eposta").
  - **Hangisi?** ntfy anında telefona düşer ama konu adını bilen herkes okuyabilir (konu adını uzun ve tahmin edilemez tut). E-posta kayıt kalır ve aranabilir; kurulumu (alan adı doğrulama, anahtar) biraz daha uzundur. İkisi birlikte de açılabilir.
  - **Şöyle daha iyi olur:** Anahtarı yalnız "Email Sending: Edit" izniyle ve yalnız bu hesaba kısıtlı üret; DNS ya da Workers izni verme. Anahtar sızarsa yalnız e-posta gönderilebilir.
  - **Burada bir test daha yapalım:** Değişkenleri girdikten sonra yönetim sayfasından değil, bir kurulum kitinden gerçek bir bildirim gönder (ör. İvme > Tanımlar > Kurulum ve sürüm); e-postanın geldiğini ve istenmeyen klasöre düşmediğini kontrol et.
- Neden gizli telemetri yok: kurum BT'si fark eder, KVKK açısından açık rıza gerekir, güven bozulur. "Varsayılan hâlde dışarıya hiçbir şey göndermez" cümlesi BT onayını en hızlı alan cümledir.
- Bildirim isteği uygulamanın **sunucusundan** gider (tarayıcıdan değil). Böylece tarayıcı CSP'si yalnız `'self'` kalır.

## 3. Yeni sürüm (her projede aynı)

1. `main`'e birleştir (testler + Docker duman testi yeşil).
2. Sürümü üç yerde güncelle (`package.json`, uygulama içi sabit, `CHANGELOG.md`).
3. `git tag vX.Y.Z && git push origin vX.Y.Z` → Sürüm paketi iş akışı Release'i oluşturur.
4. `sunucu/olcum/surumler.json`'u güncelle (PR) ve VPS'te `bash sunucu/kurulum-olcum.sh`.
5. Güvenlik sürümüyse bildirim göndermiş kurumlara e-posta.

İlk Release'ten sonra ghcr.io paketi **bir kez** herkese açık yapılır: GitHub → profil → Packages → `<depo>` → Package settings → Change visibility → Public. Yoksa kurumlar `docker pull` yapamaz.

## 4. Projelere yayma sırası

**Kurum paketi (madde 11-12):** pilot olarak Kalkan, Zimmet, Nabız, Arıza Defteri, Emanet (Aralık 2026). Pilot bitince
(16 Aralık kararlılık kontrolü) aynı sırayla öteki sunucu projelerine; sonra tarayıcı ve masaüstü projeleri için uyarlanmış
iki şablon (yük testi yerine büyük dosya/başarım testi, OIDC yerine yok, yedek yerine dışa/içe aktarma). Kıyas (benchmark)
yalnız nesnel bir başvuru (yayımlanmış tablo, sertifikalı kütüphane, kamu veri seti) olan projede yapılır.


İvme (yapıldı) → Destek Merkezi (yapıldı, 1.8.0) → Pusula → Emanet → TPM (Arıza Defteri, Nabız) → Kalkan → Zimmet → Termin → Diyalog/Aday (yapay zekâ anahtarı kurumun kendi anahtarı) → tarayıcı araçları (Kıyas, Sorgu Haritası, Sentetik, Teşvik, Sırdaş, Measure Sieve: statik paket) → Windows uygulamaları (Zaman Etüdü, Duruş, ShiftFlow). Kesit ailesi öğrenme sitesidir, kurulum kiti yerine "iç ağda yayınlama" notu yeter.
