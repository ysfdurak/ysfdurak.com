# GitHub kitapçığı

GitHub senin projelerinde dört iş görüyor: **kodun evi** (depo, dal, PR), **kalite kapısı** (Actions ile testler, dal koruması), **otomatik işçi** (zamanlanmış iş akışları: sağlık kontrolü, gece yük testi, güvenlik taraması) ve **dağıtım** (Releases, Packages, Pages). Hesabın `ysfdurak`; portföy depoları herkese açık.

Bir deponun üstünde sekmeler sırayla: Code, Issues, Pull requests, Actions, Projects, Security, Insights, Settings. Hesap ayarları sağ üstteki profil resminden açılır.

## Code sekmesi

### Code: dosyalar, dallar, README
**Nerede:** Depo → Code
**Ne işe yarar:** Deponun dosyaları, dal seçici (main ve diğer dallar), README'nin gösterildiği ana sayfa. Bir dosyada satır numarasına tıklayınca o satırın bağlantısı (`#L36`) çıkar.
**Senin projelerinde:** Ünite Atölyesi'ndeki "Kaynak" bağlantıları tam bu satır bağlantılarıdır (`blob/main/docs/HAKIMIYET.md#L36`). README'lerde TR/EN lisans bölümü ve "Kurumda kurulum" bölümü var.
**Anahtar:** dal|branch, README, satır bağlantısı|#L

### Releases (sürümler)
**Nerede:** Code sekmesinin sağ sütunu → Releases
**Ne işe yarar:** Bir etikete (ör. v1.0.3) bağlı, notu ve indirilebilir dosyaları olan sürüm sayfası.
**Senin projelerinde:** İvme Release'inde kaynak zip'i, Docker imaj arşivi (internetsiz kurulum için `docker save` çıktısı), kurulum kiti ve `SHA256SUMS.txt` var. Zaman Etüdü'nün eski sürümlerini (v2.2.2 ve öncesi) bu sayfadan sildin. Duruş ve ShiftFlow'un Windows kurulum dosyaları da Releases'ta.
**Senaryo:** Bir kurum indirdiği kurulum kitinin değiştirilmediğinden emin olmak istiyor. Ona ne söylersin? → Release'teki SHA256SUMS.txt ile dosyanın özetini karşılaştırmasını: Windows'ta Get-FileHash, Linux'ta sha256sum -c. Tek bayt değişse özet tutmaz.
**Anahtar:** etiket|tag, SHA256SUMS, docker save, kurulum kiti

### Packages (ghcr.io imajları)
**Nerede:** Profil → Packages; ya da depo sağ sütunu → Packages
**Ne işe yarar:** Docker imajlarını GitHub Container Registry'de (`ghcr.io/ysfdurak/...`) barındırır.
**Senin projelerinde:** İvme imajı burada. İlk Release'ten sonra paket bir kez Public yapıldı (Package settings → Change visibility); yoksa kurumlar `docker pull` yapamaz.
**Anahtar:** ghcr.io, Public, docker pull

## Issues sekmesi

### Issues ve etiketler
**Nerede:** Depo → Issues; Labels
**Ne işe yarar:** Yapılacak iş, hata ya da uyarı kaydı. Etiketle sınıflandırılır, kapatılınca geçmişte kalır.
**Senin projelerinde:** Kayıtları çoğunlukla iş akışları açıp kapatıyor: `kesinti` (sağlık kontrolü, "🔴 Kesinti: <proje>"), `guvenlik` (haftalık tarama), `derleme` (Cloudflare derlemesi kırmızıysa). Düzelince kendileri kapanıyor ve süreyi yazıyor.
**Senaryo:** Geçen ay hangi uygulamanın ne kadar süre çöktüğünü görmek istiyorsun. Nereye bakarsın? → ysfdurak.com deposunda Issues → `kesinti` etiketi, kapalılar dahil. Her kayıtta başlangıç zamanı ve süre yazıyor.
**Anahtar:** etiket, kesinti, guvenlik, derleme

## Pull requests sekmesi

### PR açmak ve Files changed
**Nerede:** Depo → Pull requests → New pull request (ya da dal gönderilince çıkan sarı şerit)
**Ne işe yarar:** Bir dalı main'e birleştirme isteği. Files changed sekmesi farkları satır satır gösterir, satıra yorum yazılabilir.
**Senin projelerinde:** Claude'un her değişikliği PR olarak geliyor; dal koruması main'e doğrudan göndermeyi kapatıyor.
**Anahtar:** dal, main, Files changed|fark

### Checks (kontroller) ve kırmızı/yeşil
**Nerede:** PR → Checks sekmesi; PR'ın altındaki kontrol listesi
**Ne işe yarar:** PR'a bağlı iş akışlarının ve dış servislerin sonucu. Bir satıra tıklayınca günlük açılır, hangi adımın düştüğü görünür.
**Senin projelerinde:** Tipik satırlar: `test` (birim ve entegrasyon testleri), `docker` (imaj ve ağsız duman testi), `durum` (DURUM.md kontrolü), `kontrol` (site derleme ve bağlantı), `Workers Builds: <ad>` (Cloudflare derlemesi). Ünite Atölyesi soru bankalarının kaynak denetimi de test/kontrol işinin bir adımı.
**Senaryo:** PR'da `test` kırmızı. Hangi adımın düştüğünü nasıl bulursun? → Checks → test → kırmızı adıma tıkla; günlüğün sonunda hata mesajı ve dosya/satır yazar. Kendi bilgisayarında aynı komutu (ör. npm test, pytest) çalıştırıp tekrar edersin.
**Anahtar:** Checks, günlük|log, kırmızı adım, test

### Birleştirme: merge, squash, rebase ve dal silme
**Nerede:** PR'ın altı → Merge pull request düğmesi ve yanındaki ok
**Ne işe yarar:** Merge commit dalın bütün commit'lerini korur. Squash hepsini tek commit'e indirir. Rebase commit'leri main'in üstüne dizer. "Automatically delete head branches" açıksa birleşen dal silinir.
**Senin projelerinde:** Bugün dört PR "merge" ile birleşti; depolarında birleşen dal otomatik siliniyor. Bazı oturumlarda sistem Claude'un birleştirmesine izin vermediği için PR'ları sen birleştirdin.
**Anahtar:** merge, squash, rebase, dal silme

## Actions sekmesi

### İş akışları (workflows) ve tetikleyiciler
**Nerede:** Depo → Actions; dosyalar `.github/workflows/*.yml`
**Ne işe yarar:** Olaya bağlı çalışan otomasyon. `on:` altında ne zaman çalışacağı yazar: `push`, `pull_request`, `schedule` (cron), `workflow_dispatch` (elle).
**Senin projelerinde:** ysfdurak.com'da: `saglik-kontrolu.yml` (10 dakikada bir), `ortak-yuk-testi.yml` (her gece 03:17 TR), `istemci-performans.yml` (her gün 04:41, Pazartesi tam), `guvenlik-taramasi.yml` (Pazartesi), `site-kontrolu.yml` (her PR'da).
**Dikkat:** cron saatleri UTC'dir: 03:17 Türkiye = `17 0 * * *`.
**Senaryo:** Güvenlik taramasını Pazartesi'yi beklemeden şimdi çalıştırmak istiyorsun. Nasıl? → Actions → "Güvenlik taraması" → Run workflow. Bu düğme iş akışında workflow_dispatch varsa çıkar; komut satırından gh workflow run guvenlik-taramasi.yml.
**Anahtar:** on:, schedule|cron, workflow_dispatch, UTC

### Çalıştırmalar, günlükler ve yeniden çalıştırma
**Nerede:** Actions → bir iş akışı → bir çalıştırma
**Ne işe yarar:** Her çalıştırmanın adımları, süresi, günlüğü ve çıktı dosyaları (artifacts). "Re-run jobs" yalnız düşen işleri ya da hepsini tekrar çalıştırır.
**Senin projelerinde:** Sağlık kontrolünün özet sayfasında bütün adreslerin tablosu ve cevap süreleri var; gece yük testinin sonuçlarını sabah zamanlanmış görev okuyor.
**Anahtar:** Re-run, günlük, artifacts|çıktı, özet

### Zamanlanmış işler ve 60 gün kuralı
**Nerede:** Actions; GitHub'dan gelen e-posta
**Ne işe yarar:** Depoda 60 gün değişiklik olmazsa GitHub zamanlanmış iş akışlarını durdurur ve e-postayla haber verir. Yoğun saatlerde zamanlama birkaç dakika kayabilir.
**Senin projelerinde:** O e-posta gelirse Actions'ta ilgili iş akışını tek tıkla yeniden açarsın (`IZLEME.md`).
**Anahtar:** 60 gün, durdur, yeniden aç

### İş akışı izinleri (permissions)
**Nerede:** İş akışı dosyasının üstü; Settings → Actions → General → Workflow permissions
**Ne işe yarar:** İş akışına verilen GITHUB_TOKEN'ın yetkisi. En az yetki: `contents: read`; issue açacaksa `issues: write`.
**Senin projelerinde:** Her iş akışında üst düzey `permissions:` yazılı; `pull_request_target` yok; kullanıcı metni `run:` içine değil `env:` ile veriliyor (`GUVENLIK_TEMELI.md` 1).
**Anahtar:** permissions, contents: read, GITHUB_TOKEN, en az yetki

## Security sekmesi

### Dependabot uyarıları ve güvenlik güncellemeleri
**Nerede:** Security → Dependabot alerts; Settings → Code security; dosya `.github/dependabot.yml`
**Ne işe yarar:** Bağımlılıklardaki bilinen açıkları listeler ve düzelten sürüm için PR açar. `dependabot.yml` ayrıca haftalık sürüm güncellemesi PR'ları açtırır.
**Senin projelerinde:** Hesap düzeyinde bütün depolarda açık (20 Kasım). ysfdurak.com'da npm ve GitHub Actions Pazartesi kontrol ediliyor, küçük güncellemeler tek PR'da gruplanıyor. İvme'de 4 Aralık'tan beri minimatch, cross-spawn ve terser güvenlik güncellemesi kurulamıyor (Actions'ta "Dependabot" satırı kırmızı).
**Senaryo:** Termin'de Dependabot Node 22'den 26'ya PR açtı ama kırmızı. Ne yaparsın? → Kırmızının nedenine bakarım; 28 Kasım'da neden PR'ın eski main üzerinde olmasıydı. Aynı değişikliği güncel main üzerinde yeni PR olarak açıp test ve docker yeşil olunca birleştirdik, eskisini kapattık.
**Anahtar:** Dependabot, açık|zafiyet, PR, dependabot.yml

### Gizli anahtar taraması (secret scanning)
**Nerede:** Security → Secret scanning; Settings → Code security
**Ne işe yarar:** Depoya yanlışlıkla gönderilen anahtarları (API anahtarı, token) bulur; push protection açıksa gönderimi baştan engeller.
**Senin projelerinde:** Anahtarlar yalnız sunucudaki `.env` dosyalarında ve Cloudflare/GitHub gizli değişkenlerinde; `.gitignore`'da `.env` var. Tarama ikinci emniyet kemeri.
**Anahtar:** anahtar|token, push protection, .env, .gitignore

## Insights sekmesi

### Traffic ve Dependency graph
**Nerede:** Insights → Traffic; Insights → Dependency graph
**Ne işe yarar:** Traffic son 14 günün görüntülenme, ziyaretçi ve klonlama sayısını, hangi siteden gelindiğini gösterir. Dependency graph bağımlılık ağacını gösterir.
**Senin projelerinde:** Portföy görünürlüğü için: LinkedIn paylaşımından sonra hangi depoya bakıldığını Traffic'ten görürsün.
**Anahtar:** Traffic, 14 gün, ziyaretçi, bağımlılık

## Settings sekmesi (depo ayarları)

### General: varsayılan dal, birleştirme seçenekleri, dal silme
**Nerede:** Settings → General
**Ne işe yarar:** Depo adı, görünürlük, varsayılan dal, hangi birleştirme düğmelerinin açık olduğu ve "Automatically delete head branches".
**Senin projelerinde:** Bütün portföy depolarında birleşen dal otomatik siliniyor. Teşvik deposunun adı burada `tesvik-laboratuvari` olarak düzeltildi.
**Anahtar:** varsayılan dal, Automatically delete head branches, görünürlük

### Branches: dal koruması ve kural setleri
**Nerede:** Settings → Branches (ya da Rules → Rulesets)
**Ne işe yarar:** main'e kurallar koyar: doğrudan gönderim yok, PR zorunlu, belirli kontroller yeşil olmadan birleştirme yok.
**Senin projelerinde:** 17 depoda 20 Kasım'da kuruldu: PR zorunlu, CI yeşil olmadan birleştirme yok. Termin'de hem test hem docker zorunlu. Dal koruması API'den her zaman kurulamadığı için bazı depolarda sen kurdun.
**Senaryo:** Yeni açılan "otopano" deposuna dal koruması ekleyeceksin. Adımlar? → Settings → Branches → Add rule (ya da ruleset) → hedef main → "Require a pull request before merging" ve "Require status checks to pass" → zorunlu kontrol olarak test işini seç → kaydet.
**Anahtar:** main, PR zorunlu, status checks|kontrol, ruleset

### Secrets and variables (Actions)
**Nerede:** Settings → Secrets and variables → Actions
**Ne işe yarar:** İş akışlarının kullandığı gizli değerler (`${{ secrets.AD }}`) ve düz değişkenler. Gizli değer bir kez yazılır, sonra görünmez; günlüklerde maskelenir.
**Senin projelerinde:** Diyalog'un uzman karşılaştırmasında `ANTHROPIC_API_KEY` gibi anahtarlar gerektiğinde buraya konur, koda değil.
**Anahtar:** secrets, maskelenir|görünmez, iş akışı

### Pages (GitHub Pages)
**Nerede:** Settings → Pages
**Ne işe yarar:** Depodaki statik dosyaları `kullanici.github.io/depo/` adresinde yayınlar. Kaynak olarak dal ve klasör seçilir.
**Senin projelerinde:** Kesit uygulamaları (SQL, Power BI, Python, İstatistik, Excel) Pages'te; Kesit Excel için main dalı, kök klasör (/) seçildi: `ysfdurak.github.io/kesit-excel/`. Merkez sayfa `ysfdurak.github.io` deposu.
**Anahtar:** github.io, dal, kök klasör, statik

### Webhooks, Environments, Deploy keys, Collaborators
**Nerede:** Settings → ilgili menü
**Ne işe yarar:** Webhooks bir olayda başka bir adrese haber gönderir. Environments yayın ortamlarına onay ve ayrı gizli değer koyar. Deploy keys tek depoya özel SSH anahtarıdır. Collaborators başka kişilere depo yetkisi verir.
**Senin projelerinde:** Şu an kullanılmıyor; Cloudflare bağlantısı GitHub uygulaması (GitHub App) üzerinden kurulu, webhook'u kendisi yönetiyor.
**Anahtar:** webhook, ortam|environment, deploy key, yetki

## Hesap ayarları (profil → Settings)

### Parola ve kimlik doğrulama (2FA)
**Nerede:** Profil → Settings → Password and authentication
**Ne işe yarar:** İki adımlı doğrulama, geçiş anahtarları (passkey), kurtarma kodları.
**Senin projelerinde:** İki adımlı doğrulama 20 Kasım'da açıldı. Kurtarma kodlarını parola yöneticisinde tut.
**Anahtar:** 2FA|iki adımlı, kurtarma kodları, passkey

### SSH anahtarları ve kişisel erişim anahtarları (tokens)
**Nerede:** Profil → Settings → SSH and GPG keys; Developer settings → Personal access tokens
**Ne işe yarar:** SSH anahtarı bilgisayarından şifresiz git işlemi yapar. Kişisel erişim anahtarı (tercihen fine-grained: belirli depolar, belirli izinler, süreli) programların API'yi senin adına kullanmasını sağlar.
**Senin projelerinde:** Dal korumasını kurmak için geçici bir "dal-korumasi-gecici" anahtarı açılıp iş bitince silindi.
**Dikkat:** İş bitince geçici anahtarı sil; süresiz ve bütün depolara yetkili anahtar açma.
**Anahtar:** SSH, fine-grained, süreli, sil

### Bildirimler (Notifications)
**Nerede:** Profil → Settings → Notifications; depoda Watch
**Ne işe yarar:** Hangi olayların e-postayla ya da GitHub Mobile ile geleceği.
**Senin projelerinde:** Kesinti issue'ları e-postayla gelir; gelmiyorsa Issues bildirimlerinin açık olduğuna ve depoyu Watch ettiğine bakılır (`IZLEME.md`).
**Anahtar:** Watch, e-posta, Issues

## Komut satırı: git ve gh

### gh CLI: pr, run, workflow ve api
**Nerede:** Terminal (`gh` komutu)
**Ne işe yarar:** GitHub'ı komut satırından kullanır: `gh pr list/view/merge`, `gh run list/watch`, `gh workflow run <dosya>`, `gh api <adres>` (her REST ucunu doğrudan çağırır).
**Senin projelerinde:** PR'lar ve birleştirmeler `gh api` ile yapılıyor: oluşturma `POST repos/ysfdurak/<depo>/pulls`, birleştirme `PUT .../pulls/<no>/merge`, kontrol sonuçları `.../commits/<dal>/check-runs`. `gh pr create` GraphQL kullandığı ve oturumda GraphQL kapalı olduğu için REST'e geçildi (`KOMUT_NOTLARI.md`).
**Anahtar:** gh api, REST, GraphQL, check-runs
