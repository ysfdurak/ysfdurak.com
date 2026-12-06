# GitHub el kitabı

GitHub senin projelerinde dört iş görüyor: **kodun evi** (depo, dal, PR), **kalite kapısı** (Actions ile testler, dal koruması), **otomatik işçi** (zamanlanmış iş akışları: sağlık kontrolü, gece yük testi, güvenlik taraması) ve **dağıtım** (Releases, Packages, Pages). Hesabın `ysfdurak`; portföy depoları herkese açık.

Bu el kitabı GitHub'ın bütün menülerini anlatır: kullandıklarımız da, henüz hiç kullanmadıklarımız da. Bir deponun üstünde sekmeler sırayla: Code, Issues, Pull requests, Actions, Projects, Security, Insights, Settings. Hesap ayarları sağ üstteki profil resminden açılır.

## Sıfırdan: Git ve GitHub ne işe yarar?

### Sürüm kontrolü: neden gerekir?
**Ne işe yarar:** "rapor_son.xlsx", "rapor_son_GERCEK.xlsx" sorununu çözer. Sürüm kontrolü her değişikliği kim, ne zaman, neden yaptı diye kaydeder; istediğin ana geri dönersin, iki kişi aynı dosyada çalışıp sonra birleştirebilir. **Git** bunu yapan programdır ve senin bilgisayarında çalışır. **GitHub** Git depolarını internette barındıran, üstüne iş birliği araçları (PR, Issues, Actions) ekleyen sitedir.
**Karşılaştırma:** Git: program; bilgisayarında; çevrimdışı çalışır; geçmişi tutar
GitHub: site; depoların uzak kopyası; PR, Issues, Actions, Pages
Alternatifler: GitLab, Bitbucket, Azure DevOps; Git aynı, üstündeki araçlar farklı
**Anahtar:** geçmiş ve geri dönüş, Git program, GitHub site, iş birliği

### Temel kelimeler
**Ne işe yarar:** GitHub ekranlarında sürekli geçen kelimeler; bunları bilince menüler anlam kazanır.
**Ağaç:** Depo (repository)
- Commit: bir değişiklik paketi, açıklaması ve benzersiz numarası (SHA) var
- Dal (branch): ana çizgiden ayrılan çalışma kolu; main ana dal
- Uzak (remote): deponun GitHub'daki kopyası, adı genelde origin
- Pull request (PR): "dalımdaki değişiklikleri main'e almak istiyorum" isteği
- Merge: dalı ana dala katmak
- Issue: yapılacak iş, hata ya da fikir kaydı
- Fork: başkasının deposunun kendi hesabındaki kopyası
- Release ve tag: belli bir commit'e verilen sürüm adı (v1.2.0)
**Anahtar:** commit paket, branch kol, PR istek, merge birleştir, fork kopya

### GitHub akışı (GitHub flow)
**Ne işe yarar:** Neredeyse bütün ekiplerin ve senin projelerinin kullandığı çalışma biçimi: main her zaman çalışır durumdadır; her iş ayrı dalda yapılır ve PR ile içeri alınır.
**Akış:** main'den dal aç → değişiklik yap ve commit et → dalı GitHub'a gönder (push) → PR aç → otomatik testler (Actions) çalışır → gözden geçirme → testler yeşilse birleştir (merge) → dal silinir → main yayına çıkar
**Senin projelerinde:** Her değişiklik bu yoldan geçiyor; testler kırmızıysa birleştirme yapılmıyor. Birleştirme "squash" ile: daldaki küçük commit'ler main'de tek commit olur.
**Anahtar:** main hep çalışır, iş başına dal, PR, test yeşil, squash

### Herkese açık mı, özel mi?
**Ne işe yarar:** Public depoyu herkes görür ve kopyalayabilir (lisans neye izin veriyorsa); private depoyu yalnız davet ettiklerin. Public depoda gizli bilgi (parola, anahtar, kişisel veri) hiç olmamalı; geçmişteki eski bir commit'te bile kalırsa okunabilir.
**Dikkat:** Bir sırrı yanlışlıkla gönderdiysen silip yeni commit atmak yetmez: önce sırrı iptal edip yenisini üret, sonra geçmişi temizle. GitHub'ın secret scanning özelliği bilinen anahtar türlerini yakalar.
**Senin projelerinde:** Portföy depoları public ve PolyForm Shield lisanslı: okumak, kurum içinde kullanmak serbest; satmak izne bağlı.
**Anahtar:** public herkes görür, private davetli, sır geçmişte kalır, önce iptal

### Markdown: GitHub'ın yazı dili
**Ne işe yarar:** README, Issue, PR açıklaması ve yorumlar Markdown ile yazılır: düz metin, birkaç işaretle biçimlenir.
**Nasıl:**
```markdown
# Başlık        ## Alt başlık
**kalın**  *eğik*  `kod`
- madde
1. numaralı
[bağlantı](https://ysfdurak.com)
![görsel](ekran.png)
- [ ] yapılacak kutusu
> alıntı
#12 → 12 numaralı Issue/PR'a bağlantı
```
**Anahtar:** README, # başlık, ** kalın, ` kod, #12 bağlantı

## Code sekmesi

### Code: dosyalar, dallar, README
**Nerede:** Depo → Code
**Ekran:** ortak/github-depo-ana.webp | ysfdurak.com deposu: üstte sekmeler (Code, Issues, Pull requests, Actions, Security and quality, Insights, Settings), ortada klasörler ve her birindeki son commit, sağda About, Releases, Contributors
**Ne işe yarar:** Deponun dosyaları, dal seçici (main ve diğer dallar), README'nin gösterildiği ana sayfa. Bir dosyada satır numarasına tıklayınca o satırın bağlantısı (`#L36`) çıkar.
**Senin projelerinde:** Ünite Atölyesi'ndeki "Kaynak" bağlantıları tam bu satır bağlantılarıdır (`blob/main/docs/HAKIMIYET.md#L36`). README'lerde TR/EN lisans bölümü ve "Kurumda kurulum" bölümü var.
**Ağaç:** Depo (ysfdurak/ysfdurak.com)
- Code: dosyalar, dallar, etiketler, README, Releases
- Issues: işler ve hatalar, etiketler
- Pull requests: değişiklik önerileri, inceleme, kontroller
- Actions: iş akışları ve çalıştırmalar
- Projects: pano
- Security: Dependabot, gizli anahtar taraması, politika
- Insights: trafik, katkı, bağımlılık grafiği
- Settings: genel, dallar, gizli değerler, Pages, webhook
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
**Akış:** Hata ya da iş fark edilir → Issue açılır (şablon, etiket, atanan) → dal açılır → PR açıklamasına Fixes #12 → PR birleşince issue kendiliğinden kapanır
**Anahtar:** etiket, kesinti, guvenlik, derleme

## Pull requests sekmesi

### PR açmak ve Files changed
**Nerede:** Depo → Pull requests → New pull request (ya da dal gönderilince çıkan sarı şerit)
**Ekran:** ortak/github-pr-konusma.webp | Birleştirilmiş bir PR'ın Conversation sekmesi: açıklama, commit ve Cloudflare'in önizleme yorumu; sekmeler Conversation, Commits, Checks, Files changed
**Ekran:** ortak/github-pr-dosyalar.webp | Files changed: solda değişen dosyalar, sağda kırmızı (silinen) ve yeşil (eklenen) satırlar
**Ne işe yarar:** Bir dalı main'e birleştirme isteği. Files changed sekmesi farkları satır satır gösterir, satıra yorum yazılabilir.
**Senin projelerinde:** Claude'un her değişikliği PR olarak geliyor; dal koruması main'e doğrudan göndermeyi kapatıyor.
**Akış:** git switch -c dal → değişiklik ve commit → git push → GitHub'da Compare & pull request → açıklama ve inceleyen → Checks çalışır → inceleme: Approve ya da Request changes → birleştir (squash) → dalı sil
**Anahtar:** dal, main, Files changed|fark

### Checks (kontroller) ve kırmızı/yeşil
**Nerede:** PR → Checks sekmesi; PR'ın altındaki kontrol listesi
**Ekran:** ortak/github-pr-checks.webp | Checks: bu PR'da üç kontrol (Cloudflare derlemesi, Durum belgesi, Site kontrolü); birine tıklayınca adımları ve günlüğü açılır
**Ne işe yarar:** PR'a bağlı iş akışlarının ve dış servislerin sonucu. Bir satıra tıklayınca günlük açılır, hangi adımın düştüğü görünür.
**Senin projelerinde:** Tipik satırlar: `test` (birim ve entegrasyon testleri), `docker` (imaj ve ağsız duman testi), `durum` (DURUM.md kontrolü), `kontrol` (site derleme ve bağlantı), `Workers Builds: <ad>` (Cloudflare derlemesi). Ünite Atölyesi soru bankalarının kaynak denetimi de test/kontrol işinin bir adımı.
**Senaryo:** PR'da `test` kırmızı. Hangi adımın düştüğünü nasıl bulursun? → Checks → test → kırmızı adıma tıkla; günlüğün sonunda hata mesajı ve dosya/satır yazar. Kendi bilgisayarında aynı komutu (ör. npm test, pytest) çalıştırıp tekrar edersin.
**Anahtar:** Checks, günlük|log, kırmızı adım, test

### Birleştirme: merge, squash, rebase ve dal silme
**Nerede:** PR'ın altı → Merge pull request düğmesi ve yanındaki ok
**Ne işe yarar:** Merge commit dalın bütün commit'lerini korur. Squash hepsini tek commit'e indirir. Rebase commit'leri main'in üstüne dizer. "Automatically delete head branches" açıksa birleşen dal silinir.
**Senin projelerinde:** Bugün dört PR "merge" ile birleşti; depolarında birleşen dal otomatik siliniyor. Bazı oturumlarda sistem Claude'un birleştirmesine izin vermediği için PR'ları sen birleştirdin.
**Karşılaştırma:** Merge commit: dalın bütün commit'leri + birleştirme commit'i; geçmiş olduğu gibi kalır
Squash and merge: dal tek commit olarak main'e girer; main geçmişi temiz; senin varsayılanın
Rebase and merge: dalın commit'leri main'in ucuna tek tek yazılır; düz geçmiş, birleştirme commit'i yok
**Anahtar:** merge, squash, rebase, dal silme

## Actions sekmesi

### İş akışları (workflows) ve tetikleyiciler
**Nerede:** Depo → Actions; dosyalar `.github/workflows/*.yml`
**Ekran:** ortak/github-actions.webp | Actions: solda iş akışları (Güvenlik taraması, istemci-performans, ortak-yuk-testi, Sağlık kontrolü, Site kontrolü…), sağda bütün çalıştırmalar, tetikleyen olay ve süre
**Ne işe yarar:** Olaya bağlı çalışan otomasyon. `on:` altında ne zaman çalışacağı yazar: `push`, `pull_request`, `schedule` (cron), `workflow_dispatch` (elle).
**Senin projelerinde:** ysfdurak.com'da: `saglik-kontrolu.yml` (10 dakikada bir), `ortak-yuk-testi.yml` (her gece 03:17 TR), `istemci-performans.yml` (her gün 04:41, Pazartesi tam), `guvenlik-taramasi.yml` (Pazartesi), `site-kontrolu.yml` (her PR'da).
**Dikkat:** cron saatleri UTC'dir: 03:17 Türkiye = `17 0 * * *`.
**Senaryo:** Güvenlik taramasını Pazartesi'yi beklemeden şimdi çalıştırmak istiyorsun. Nasıl? → Actions → "Güvenlik taraması" → Run workflow. Bu düğme iş akışında workflow_dispatch varsa çıkar; komut satırından gh workflow run guvenlik-taramasi.yml.
**Ağaç:** .github/workflows/test.yml
- on: ne zaman (push, pull_request, schedule, workflow_dispatch)
- permissions: hangi yetki (contents: read)
- jobs: işler
  - runs-on: ubuntu-latest (makine)
  - steps: adımlar
    - uses: actions/checkout (hazır eylem)
    - run: npm ci && npm test (komut)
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

## Security and quality sekmesi

### Dependabot uyarıları ve güvenlik güncellemeleri
**Nerede:** Security and quality → Dependabot; Settings → Advanced Security; dosya `.github/dependabot.yml`
**Ekran:** ortak/github-guvenlik.webp | Security and quality → Overview: Dependabot uyarıları ve gizli anahtar taraması açık, kod taraması kurulmamış, güvenlik politikası yok
**Ne işe yarar:** Bağımlılıklardaki bilinen açıkları listeler ve düzelten sürüm için PR açar. `dependabot.yml` ayrıca haftalık sürüm güncellemesi PR'ları açtırır.
**Senin projelerinde:** Hesap düzeyinde bütün depolarda açık (20 Kasım). ysfdurak.com'da npm ve GitHub Actions Pazartesi kontrol ediliyor, küçük güncellemeler tek PR'da gruplanıyor. İvme'de 4 Aralık'tan beri minimatch, cross-spawn ve terser güvenlik güncellemesi kurulamıyor (Actions'ta "Dependabot" satırı kırmızı).
**Senaryo:** Termin'de Dependabot Node 22'den 26'ya PR açtı ama kırmızı. Ne yaparsın? → Kırmızının nedenine bakarım; 28 Kasım'da neden PR'ın eski main üzerinde olmasıydı. Aynı değişikliği güncel main üzerinde yeni PR olarak açıp test ve docker yeşil olunca birleştirdik, eskisini kapattık.
**Akış:** Bağımlılıkta açık yayınlanır → Dependabot uyarısı (Security sekmesi) → güvenlik güncellemesi PR'ı → CI testleri → birleştirme → uyarı kendiliğinden kapanır
**Anahtar:** Dependabot, açık|zafiyet, PR, dependabot.yml

### Gizli anahtar taraması (secret scanning)
**Nerede:** Security and quality → Secret scanning; Settings → Advanced Security
**Ne işe yarar:** Depoya yanlışlıkla gönderilen anahtarları (API anahtarı, token) bulur; push protection açıksa gönderimi baştan engeller.
**Senin projelerinde:** Anahtarlar yalnız sunucudaki `.env` dosyalarında ve Cloudflare/GitHub gizli değişkenlerinde; `.gitignore`'da `.env` var. Tarama ikinci emniyet kemeri.
**Anahtar:** anahtar|token, push protection, .env, .gitignore

## Insights sekmesi

### Traffic ve Dependency graph
**Nerede:** Insights → Traffic; Insights → Dependency graph
**Ekran:** ortak/github-trafik.webp | Insights → Traffic: son 14 günde klonlanma ve ziyaretçi grafikleri; klon sayısı ziyaretçiden çok yüksekse kaynağı genelde otomatik işlerdir (CI, tarama)
**Ne işe yarar:** Traffic son 14 günün görüntülenme, ziyaretçi ve klonlama sayısını, hangi siteden gelindiğini gösterir. Dependency graph bağımlılık ağacını gösterir.
**Senin projelerinde:** Portföy görünürlüğü için: LinkedIn paylaşımından sonra hangi depoya bakıldığını Traffic'ten görürsün.
**Karşılaştırma:** Traffic: 14 günlük ziyaret, klon, nereden gelindi
Contributors: kim ne kadar commit
Dependency graph: hangi paketlere bağlısın, kim sana bağlı
Network: dalların ağ görünümü
**Anahtar:** Traffic, 14 gün, ziyaretçi, bağımlılık

## Settings sekmesi (depo ayarları)

### General: varsayılan dal, birleştirme seçenekleri, dal silme
**Nerede:** Settings → General
**Ekran:** ortak/github-ayarlar.webp | Settings → General: solda bütün ayar menüsü (Access, Code and automation, Security), sağda depo adı ve varsayılan dal
**Ne işe yarar:** Depo adı, görünürlük, varsayılan dal, hangi birleştirme düğmelerinin açık olduğu ve "Automatically delete head branches".
**Senin projelerinde:** Bütün portföy depolarında birleşen dal otomatik siliniyor. Teşvik deposunun adı burada `tesvik-laboratuvari` olarak düzeltildi.
**Anahtar:** varsayılan dal, Automatically delete head branches, görünürlük

### Branches: dal koruması ve kural setleri
**Nerede:** Settings → Branches (ya da Rules → Rulesets)
**Ekran:** ortak/github-dal-kurallari.webp | Settings → Branches: klasik koruma kuralı yok, çünkü bu depoda main "main koruması" adlı kural setiyle (Rulesets) korunuyor; GitHub da kural setlerini öneriyor
**Ne işe yarar:** main'e kurallar koyar: doğrudan gönderim yok, PR zorunlu, belirli kontroller yeşil olmadan birleştirme yok.
**Senin projelerinde:** 17 depoda 20 Kasım'da kuruldu: PR zorunlu, CI yeşil olmadan birleştirme yok. Termin'de hem test hem docker zorunlu. Dal koruması API'den her zaman kurulamadığı için bazı depolarda sen kurdun.
**Senaryo:** Yeni açılan "otopano" deposuna dal koruması ekleyeceksin. Adımlar? → Settings → Branches → Add rule (ya da ruleset) → hedef main → "Require a pull request before merging" ve "Require status checks to pass" → zorunlu kontrol olarak test işini seç → kaydet.
**Akış:** Biri main'e doğrudan push dener → kural seti: yalnız PR ile → PR açılır → zorunlu kontroller yeşil mi → gerekiyorsa onay var mı → birleştirme izni
**Anahtar:** main, PR zorunlu, status checks|kontrol, ruleset

### Secrets and variables (Actions)
**Nerede:** Settings → Secrets and variables → Actions
**Ekran:** ortak/github-gizli-degerler.webp | Secrets and variables: bu depoda gizli değer yok; iş akışları yalnız GitHub'ın kendi verdiği GITHUB_TOKEN'ı kullanıyor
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
**Ağaç:** Hesap Settings
- Public profile: ad, fotoğraf, README
- Password and authentication: parola, 2FA, passkey
- SSH and GPG keys
- Notifications
- Applications: GitHub Apps, OAuth uygulamaları
- Developer settings: kişisel erişim anahtarları
- Billing: ücretli özellikler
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
**Karşılaştırma:** gh pr: list, create, view, merge (PR işleri)
gh run: list, view --log-failed, rerun (çalıştırmalar)
gh workflow: list, run (iş akışını elle başlat)
gh api: GitHub REST API'ye doğrudan istek
**Anahtar:** gh api, REST, GraphQL, check-runs

## Depo açmak ve gezinmek

### Yeni depo (New repository)
**Nerede:** Sağ üst + → New repository
**Ne işe yarar:** Depo adı, açıklama, görünürlük (Public herkese açık, Private yalnız davet edilenler), başlangıç dosyaları (README, .gitignore şablonu, lisans) seçilir. "Template repository" olarak işaretli bir depodan da başlatılabilir.
**Ne zaman:** Her yeni proje. Portföy için Public; müşteri ya da kişisel veri içeren iş için Private.
**Senin projelerinde:** Yeni projeler lisans (PolyForm Shield), `.gitignore` ve README'nin TR/EN lisans bölümüyle açılıyor.
**Dikkat:** Public depoya bir kez giren gizli bilgi silinse bile geçmişte kalır; anahtarı iptal etmek gerekir.
**Akış:** + → New repository → ad, açıklama, Public ya da Private → README, .gitignore şablonu, lisans → Create → Settings: dal koruması, Dependabot, gizli anahtar taraması → ilk iş akışı (test)
**Anahtar:** Public Private, README .gitignore lisans, şablon depo

### Fork, Star, Watch
**Nerede:** Deponun sağ üstü
**Ne işe yarar:** Fork başkasının deposunun kendi hesabına kopyası; değişikliği oradan PR ile önerirsin (açık kaynak katkının yolu). Star yer imi ve beğeni. Watch bildirim düzeyi: tüm etkinlik, yalnız katıldıkların, yalnız sürümler.
**Ne zaman:** Bir kütüphanede hata düzeltmek istersen Fork + PR; izlemek istediğin projeye Watch → Releases only.
**Karşılaştırma:** Fork: depoyu kendi hesabına kopyalar; değişikliği PR ile önerirsin
Star: yer imi ve beğeni
Watch: bildirim düzeyi (tümü, katıldıkların, yalnız sürümler)
Clone: depoyu bilgisayarına indirir
**Anahtar:** fork kopya, PR ile öneri, star, watch düzeyi

### Code düğmesi: clone, zip, Codespaces
**Nerede:** Code sekmesinde yeşil Code düğmesi
**Ne işe yarar:** Depoyu bilgisayara almak: HTTPS adresi (`git clone https://...`), SSH adresi (`git@github.com:...`, anahtarla), GitHub Desktop ile aç, ZIP indir (git geçmişi olmadan). Codespaces sekmesi tarayıcıda bulut geliştirme ortamı açar.
**Anahtar:** HTTPS, SSH, ZIP geçmişsiz, Codespaces

### Dosya geçmişi, blame, kalıcı bağlantı
**Nerede:** Bir dosyayı aç → History, Blame; satır numarasına tıkla
**Ne işe yarar:** History dosyanın değiştiği commit'leri listeler. Blame her satırı en son kimin, hangi commit'le değiştirdiğini gösterir ("bu satır neden böyle?" sorusunun cevabı). Satır numarasına tıklayınca `#L36` bağlantısı oluşur; `y` tuşu bağlantıyı commit'e sabitler (dosya değişse de aynı satırı gösterir).
**Senin projelerinde:** Ünite Atölyesi'ndeki "Kaynak" bağlantıları bu satır bağlantıları.
**Anahtar:** History, Blame, #L satır, y kalıcı bağlantı

### Klavye kısayolları ve github.dev
**Nerede:** Herhangi bir depo sayfası
**Ne işe yarar:** `t` dosya ara, `.` (nokta) depoyu tarayıcıda VS Code görünümünde açar (github.dev; kurulum yok, kod çalıştırmaz ama düzenleyip commit edebilir), `?` bütün kısayolları gösterir, `/` arama.
**Anahtar:** t dosya ara, nokta github.dev, ? kısayollar

### Kod arama
**Nerede:** Üstteki arama çubuğu
**Ne işe yarar:** Tüm GitHub'da ya da bir depoda kod arar. Süzgeçler: `repo:ysfdurak/emanet`, `path:docs/`, `language:python`, `"tam ifade"`.
**Nasıl:**
```text
repo:ysfdurak/ivme-oneri-kaizen canSee
org:ysfdurak path:.github/workflows cron
```
**Anahtar:** repo:, path:, language:, tam ifade

## İş birliği

### PR incelemesi: Approve, Request changes, önerilen değişiklik
**Nerede:** PR → Files changed → Review changes
**Ne işe yarar:** İnceleyen satıra yorum bırakır, sonunda üç karardan birini verir: Comment (yalnız yorum), Approve (onay), Request changes (değişiklik iste; dal kuralı varsa birleştirme kapanır). "Suggest changes" düğmesiyle satırın önerilen hâli yazılır, yazar tek tıkla kabul eder.
**Ne zaman:** Ekipte en az bir kişinin onayı zorunlu tutulabilir (Settings → Rules).
**Karşılaştırma:** Comment: yalnız yorum; birleştirmeye etkisi yok
Approve: onay; zorunlu onay kuralını karşılar
Request changes: değişiklik ister; kural varsa birleştirme kapanır
Suggest changes: satırın önerilen hâli; yazar tek tıkla kabul eder
**Anahtar:** Approve, Request changes, satır yorumu, önerilen değişiklik

### Draft PR ve inceleyen atama
**Nerede:** PR açarken Create draft pull request; sağ sütunda Reviewers, Assignees, Labels
**Ne işe yarar:** Taslak PR "henüz hazır değil, ama görün" der; birleştirilemez, hazır olunca "Ready for review" denir. Reviewers inceleme ister, Assignees işin sahibini gösterir.
**Anahtar:** taslak, Ready for review, Reviewers, Assignees

### Birleştirme çakışması (merge conflict)
**Nerede:** PR sayfasında "This branch has conflicts"
**Ne işe yarar:** İki dal aynı satırı farklı değiştirmişse git hangisinin kalacağını bilemez. Basit çakışma "Resolve conflicts" düğmesiyle tarayıcıda çözülür; işaretler (`<<<<<<<`, `=======`, `>>>>>>>`) arasındaki doğru hâl bırakılır.
**Nasıl:**
```bash
git switch dalim && git fetch origin && git merge origin/main
# çakışan dosyaları düzenle, işaretleri sil
git add . && git commit && git push
```
**Senin projelerinde:** İvme 1.0.3 dalı main 1.1.0'a geçince sürüm satırlarında çakıştı; içerik 1.2.0 olarak birleştirildi.
**Anahtar:** aynı satır, Resolve conflicts, işaretler, main'i dala birleştir

### Issue'yu PR'a bağlamak
**Nerede:** PR açıklaması
**Ne işe yarar:** Açıklamaya `Fixes #12` ya da `Closes #12` yazılırsa PR birleşince 12 numaralı issue kendiliğinden kapanır ve ikisi birbirine bağlanır.
**Anahtar:** Fixes #, Closes #, otomatik kapanma

### Issue şablonları, kilometre taşları, kapatma nedeni
**Nerede:** Settings → General → Features → Issues → Set up templates; Issues → Milestones
**Ne işe yarar:** Şablon, hata bildiren kişiye doldurması gereken alanları sorar (adımlar, beklenen, olan). Milestone issue'ları bir sürüme toplar ve ilerleme yüzdesi gösterir. Issue kapatılırken "completed" ya da "not planned" seçilir.
**Anahtar:** şablon, milestone, not planned

## Planlama ve topluluk

### Projects (proje panosu)
**Nerede:** Depo ya da profil → Projects
**Ne işe yarar:** Issue ve PR'ları pano (Kanban), tablo ya da zaman çizelgesi görünümünde toplar; özel alanlar (öncelik, tahmini süre) eklenir, issue durumu değişince kart kendiliğinden taşınır.
**Alternatifler:** Jira, Trello, Pusula: GitHub Projects kodla iç içe işte pratik; kod dışı ekiplerde ayrı araç daha uygun.
**Karşılaştırma:** Pano (Kanban): sütunlar Yapılacak, Sürüyor, Bitti
Tablo: alanlar (öncelik, süre) ve süzgeç
Zaman çizelgesi: tarih aralıkları
Otomasyon: issue kapanınca kart Bitti'ye
**Anahtar:** pano tablo zaman çizelgesi, özel alan, otomatik taşıma

### Wiki ve Discussions
**Nerede:** Depo sekmeleri (Settings → Features'tan açılır)
**Ne işe yarar:** Wiki depodan ayrı belgeler; Discussions soru-cevap ve fikir forumu (issue gibi iş takibi değil).
**Senin projelerinde:** Belgeler `docs/` klasöründe tutuluyor: kodla aynı PR'da güncelleniyor ve kaynak denetimi onları okuyabiliyor. Wiki bunu yapamazdı.
**Anahtar:** Wiki ayrı belge, Discussions forum, docs/ kodla birlikte

### Security policy ve güvenlik bildirimleri
**Nerede:** Security sekmesi → Security policy, Advisories, Code scanning
**Ne işe yarar:** `SECURITY.md` açığı bulanın nasıl haber vereceğini yazar. Private vulnerability reporting açıksa kişi açığı herkese açık issue yerine gizli bildirir. Code scanning (CodeQL) kodda bilinen hata kalıplarını tarar.
**Anahtar:** SECURITY.md, gizli bildirim, CodeQL

### Insights: Contributors, Commits, Network
**Nerede:** Insights sekmesi
**Ne işe yarar:** Kim ne kadar katkı vermiş, haftalık commit grafiği, dalların ağ görünümü, bağımlılık grafiği.
**Anahtar:** Contributors, Network, bağımlılık grafiği

## Diğer ayarlar ve ürünler

### Settings → General: Danger Zone
**Nerede:** Depo Settings → General → en alt
**Ne işe yarar:** Görünürlük değiştirme, depoyu başka hesaba aktarma (Transfer), arşivleme (salt okunur olur, iş akışları durur), silme.
**Ne zaman:** Biten ama saklanacak projede Archive; Delete bütün issue, PR ve geçmişi götürür (kişisel depolar kısa bir süre Settings → Repositories → Deleted repositories altından geri yüklenebilir, ama buna güvenme).
**Anahtar:** Archive salt okunur, Transfer, Delete geri alınamaz

### Collaborators ve roller
**Nerede:** Settings → Collaborators
**Ne işe yarar:** Kişisel depoda davet edilen kişi yazabilir. Kuruluş (Organization) depolarında roller ayrıntılı: Read, Triage, Write, Maintain, Admin.
**Anahtar:** davet, Read Write Admin, Organization

### Environments ve Deploy keys
**Nerede:** Settings → Environments, Deploy keys
**Ne işe yarar:** Environment (ör. production) kendi gizli değerleri ve onay kuralıyla gelir: "üretime yayından önce şu kişi onaylasın". Deploy key tek depoya erişen SSH anahtarıdır; sunucunun özel depoyu çekmesi için.
**Senin projelerinde:** Depolar herkese açık olduğu için sunucu anahtarsız `git pull` yapıyor; deploy key gerekmedi.
**Anahtar:** onaylı yayın, ortama özel gizli, tek depo anahtarı

### GitHub Apps ve OAuth uygulamaları
**Nerede:** Hesap Settings → Applications (Installed GitHub Apps, Authorized OAuth Apps)
**Ne işe yarar:** Dış hizmetlerin hesabına erişimi. GitHub App seçilen depolara, ince izinlerle kurulur; OAuth uygulaması senin adına davranır. Erişimi buradan kaldırırsın.
**Senin projelerinde:** Cloudflare ve Claude bu yolla bağlı; Cloudflare derlemeleri GitHub App'in yolladığı olaylarla tetikleniyor.
**Anahtar:** GitHub App ince izin, OAuth senin adına, Installed, kaldırma

### Kişisel erişim anahtarı: fine-grained ve classic
**Nerede:** Settings → Developer settings → Personal access tokens
**Ne işe yarar:** Program ve betiklerin senin adına API kullanması için. Fine-grained: yalnız seçilen depolar ve izinler, son kullanma tarihi zorunlu. Classic: geniş kapsamlı, eski yöntem.
**Ne zaman:** Mümkünse fine-grained, en dar izin, kısa süre; iş bitince sil.
**Karşılaştırma:** Fine-grained: seçilen depolar; ince izin; son kullanma tarihi zorunlu; önerilen
Classic: kapsamlar geniş (repo, workflow); eski yöntem
GitHub App: kurum ve uygulama için; anahtar kişiye bağlı değil
SSH anahtarı: yalnız git push/pull; API'ye erişmez
**Anahtar:** fine-grained, en dar izin, son kullanma, classic geniş

### Gist, profil README, GitHub Desktop, Copilot
**Nerede:** gist.github.com; `ysfdurak/ysfdurak` deposu; desktop.github.com
**Ne işe yarar:** Gist tek dosyalık paylaşım (kod parçası, not). Kullanıcı adınla aynı adlı depodaki README profil sayfanın üstünde görünür. GitHub Desktop komut satırı olmadan commit, dal, PR. Copilot editörde kod öneren yapay zekâ.
**Anahtar:** Gist, profil README, Desktop, Copilot

### Sürüm numarası: ANA.ARA.YAMA
**Nerede:** Etiketler ve Releases
**Ne işe yarar:** Anlamsal sürümleme: YAMA yalnız düzeltme (1.0.1 → 1.0.2), ARA geriye uyumlu yeni özellik (1.1.0 → 1.2.0), ANA uyumsuz değişiklik (veri ya da kurulum biçimi değişti, 2.0.0).
**Senin projelerinde:** İvme 1.1.0 tek paket, 1.2.0 boş başlangıç ve e-posta ayarı (yeni özellik, veri biçimi aynı).
**Akış:** Düzeltme: 1.2.0 → 1.2.1 (YAMA) → yeni özellik, geriye uyumlu: 1.2.1 → 1.3.0 (ARA) → kurulum ya da veri biçimi değişti: 1.3.0 → 2.0.0 (ANA)
**Anahtar:** yama düzeltme, ara özellik, ana uyumsuz

## Bizim yaptıklarımız: GitHub hesabında adım adım

### 1. Hesap güvenliği: iki adımlı doğrulama ve Dependabot
**Ne işe yarar:** GitHub hesabında iki adımlı doğrulama açıldı. Hesap düzeyinde (Settings → Code security) Dependabot alerts ve Dependabot security updates bütün depolar için açıldı: açıklı bir bağımlılık bulununca e-posta gelir ve güncelleme PR'ı kendiliğinden açılır.
**Anahtar:** 2FA, hesap düzeyi Dependabot, otomatik güvenlik PR'ı

### 2. 17 depoya dal koruması: geçici token ve PowerShell betiği
**Ne işe yarar:** Bütün depoların `main` dalına aynı kural kondu: PR zorunlu, testler yeşil olmadan birleştirme yok, zorla gönderme ve dal silme kapalı, birleşen dal kendiliğinden silinir. 17 depoyu tek tek tıklamak yerine PowerShell betiği (`kur.ps1` ve depo başına kural dosyası) kullanıldı. Betik için yalnız "Administration: Read and write" yetkili, 7 günlük ince ayarlı (fine-grained) bir token üretildi; iş bitince token silindi.
**Akış:** Settings → Developer settings → Fine-grained tokens → yalnız gerekli yetki ve kısa süre → betiği bilgisayarda çalıştır → API ile doğrula → token'ı sil
**Dikkat:** Bu oturumdaki bağlantı dal korumasını ve depo oluşturmayı API'den yapamıyor (403). Yeni depoyu kullanıcı boş açar; korumayı ya betik ya da web arayüzü kurar.
**Anahtar:** main koruması, kur.ps1, kısa ömürlü dar token, iş bitince sil

### 3. Web arayüzünden dal koruması (Arıza Defteri, Nabız, Nabız Analiz)
**Nerede:** Depo → Settings → Branches → Add classic branch protection rule
**Ne işe yarar:** Yeni üç depoda kural elle kuruldu ve Claude API ile doğruladı.
**Nasıl:** Branch name pattern `main` → Require a pull request before merging (onay sayısı istenmez: tek kişi) → Require status checks to pass → arama kutusuna `test` yazıp seç → Create. Ardından Settings → General → Pull Requests → Automatically delete head branches.
**Dikkat:** Kural eklenip Save/Create'e basılmadan sayfadan çıkılırsa kaydedilmez. Telefonda GitHub uygulamasında bu ayarlar yok; tarayıcıda masaüstü sitesi açılır.
**Anahtar:** classic rule, status check test, onay yok, dalı otomatik sil

### 4. Masaüstü sürümlerini tarayıcıdan yayımlamak
**Ne işe yarar:** Duruş ve Video İş Etüdü'nün Windows sürümleri önce git etiketi göndererek yayımlanıyordu; bilgisayarda git ile uğraşmamak için iş akışına elle tetikleme eklendi: Actions → Masaüstü (Windows) → Run workflow → `surum` kutusuna `v1.4.1`. İş akışı sürümün `package.json` ile aynı olduğunu denetler, etiketi ve Release'i kendisi oluşturur. ShiftFlow'da ise Release formu doldurulmuş bağlantıyla açılıp yalnız "Publish release"e basılır.
**Nasıl:**
```text
https://github.com/ysfdurak/ShiftFlow/releases/new?tag=v3.11.1&target=main&title=ShiftFlow%20v3.11.1
```
**Dikkat:** Bu oturum Release oluşturamıyor ve etiket gönderemiyor; yayın düğmesine kullanıcı basar.
**Anahtar:** Run workflow ile yayın, sürüm denetimi, hazır doldurulmuş Release bağlantısı

### 5. GitHub Pages'i açmak ve depo bilgileri
**Ne işe yarar:** Kesit Excel'de Pages, bilgisayara bağlıyken Claude tarafından tarayıcıdan açıldı: Settings → Pages → Branch `main`, klasör `/ (root)` → Save. Depolarda About'taki dişliden açıklama ve site adresi yazıldı; boş Wiki ve Projects kapatıldı.
**Anahtar:** Pages main root, About açıklama ve Website, boş özellikleri kapat

### 6. Dependabot PR'larıyla çalışmak
**Ne işe yarar:** Dependabot'un açtığı PR testleri geçerse birleştirildi. Eski tabana dayanan PR'a `@dependabot rebase` yorumu yazılarak güncellendi. Büyük sürüm atlayan bir öneri (Emanet'te yeni Python imajı) CI Docker imajını denemediği için kapatılıp Dependabot yalnız yama sürümlerini önerecek şekilde ayarlandı.
**Nasıl:**
```yaml
# .github/dependabot.yml içinde (örnek biçim)
ignore:
  - dependency-name: "python"
    update-types: ["version-update:semver-major", "version-update:semver-minor"]
```
**Anahtar:** test geçerse birleştir, @dependabot rebase, büyük sürüme ignore
