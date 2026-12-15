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
**Ekran:** ortak/github-releases.webp | İvme'nin Releases sayfası: v1.2.0 Latest, etiket, commit ve sürüm notu (güncelleme komutları dahil); solda bütün sürümler ve Tags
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
**Ekran:** ortak/github-issues.webp | Issues: solda kendi görünümlerin (atananlar, açtıkların), ortada süzgeç kutusu ve açık kayıtlar; güvenlik taramasının otomatik açtığı kayıt "guvenlik" etiketiyle
**Ne işe yarar:** Yapılacak iş, hata ya da uyarı kaydı. Etiketle sınıflandırılır, kapatılınca geçmişte kalır.
**Senin projelerinde:** Kayıtları çoğunlukla iş akışları açıp kapatıyor: `kesinti` (sağlık kontrolü, "🔴 Kesinti: <proje>"), `guvenlik` (haftalık tarama), `derleme` (Cloudflare derlemesi kırmızıysa). Düzelince kendileri kapanıyor ve süreyi yazıyor.
**Senaryo:** Geçen ay hangi uygulamanın ne kadar süre çöktüğünü görmek istiyorsun. Nereye bakarsın? → ysfdurak.com deposunda Issues → `kesinti` etiketi, kapalılar dahil. Her kayıtta başlangıç zamanı ve süre yazıyor.
**Akış:** Hata ya da iş fark edilir → Issue açılır (şablon, etiket, atanan) → dal açılır → PR açıklamasına Fixes #12 → PR birleşince issue kendiliğinden kapanır
**Anahtar:** etiket, kesinti, guvenlik, derleme

## Pull requests sekmesi

### PR açmak ve Files changed
**Nerede:** Depo → Pull requests → New pull request (ya da dal gönderilince çıkan sarı şerit)
**Ekran:** ortak/github-pr-liste.webp | Pull requests listesi: is:pr süzgeci, birleştirilenler mor simgeyle, yanlarında kontrol sonucu (3/3) ve yorum sayısı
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
**Senin projelerinde:** ysfdurak.com'da: `saglik-kontrolu.yml` (10 dakikada bir), `ortak-yuk-testi.yml` (her gece 01:07 TR), `istemci-performans.yml` (her gün 04:41, Pazartesi tam), `guvenlik-taramasi.yml` (Pazartesi), `site-kontrolu.yml` (her PR'da).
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
**Ekran:** ortak/github-actions-calistirma.webp | Bir çalıştırma: ne tetikledi (push), hangi commit, durum, süre; altta işler (kontrol) ve tıklayınca adım adım günlük; sağ üstte Re-run all jobs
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
**Ekran:** ortak/github-bagimlilik.webp | Dependency graph: depodaki 467 paket, doğrudan (Direct) ya da dolaylı (Transitive), hangi dosyadan bulunduğu ve lisansı; sağ üstte SBOM dışa aktarma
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
**Ekran:** ortak/github-kural-seti.webp | Kural seti "main koruması": Active, hedef varsayılan dal (main); kurallar: silmeyi engelle, birleştirmeden önce PR zorunlu, kontroller yeşil olmalı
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
**Ekran:** ortak/github-pages.webp | ysfdurak.github.io deposunda Pages: site yayında, kaynak "Deploy from a branch", dal main ve kök klasör; altta özel alan adı ve Enforce HTTPS
**Ne işe yarar:** Depodaki statik dosyaları `kullanici.github.io/depo/` adresinde yayınlar. Kaynak olarak dal ve klasör seçilir.
**Senin projelerinde:** Kesit uygulamaları (SQL, Power BI, Python, İstatistik, Excel) 15 Aralık 2026'ya kadar Pages'te yayınlandı; Kesit Excel için main dalı, kök klasör (/) seçilmişti. Şimdi Cloudflare Workers'ta: `kesit.ysfdurak.com`. Pages açık duruyor, çünkü eski `ysfdurak.github.io` adresini açanları yeni adrese oradaki `tasima.js` götürüyor.
**Anahtar:** github.io, dal, kök klasör, statik

### Webhooks, Environments, Deploy keys, Collaborators
**Nerede:** Settings → ilgili menü
**Ne işe yarar:** Webhooks bir olayda başka bir adrese haber gönderir. Environments yayın ortamlarına onay ve ayrı gizli değer koyar. Deploy keys tek depoya özel SSH anahtarıdır. Collaborators başka kişilere depo yetkisi verir.
**Senin projelerinde:** Şu an kullanılmıyor; Cloudflare bağlantısı GitHub uygulaması (GitHub App) üzerinden kurulu, webhook'u kendisi yönetiyor.
**Anahtar:** webhook, ortam|environment, deploy key, yetki

## Hesap ayarları (profil → Settings)

### Parola ve kimlik doğrulama (2FA)
**Nerede:** Profil → Settings → Password and authentication
**Ekran:** ortak/github-2fa.webp | Password and authentication: iki adımlı doğrulamada uygulama ve GitHub Mobile kurulu; SMS önerilmiyor ("Less secure"); GitHub katkı yapan hesaplarda 2FA'yı zorunlu tutuyor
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
**Ekran:** ortak/github-ssh-anahtarlari.webp | SSH and GPG keys: hesapta SSH anahtarı yok, çünkü git işlemleri HTTPS ve gh ile yapılıyor
**Ekran:** ortak/github-tokenlar.webp | Developer settings → Fine-grained tokens: liste boş; dal koruması için açılan geçici anahtarın silindiği buradan doğrulanır
**Ne işe yarar:** SSH anahtarı bilgisayarından şifresiz git işlemi yapar. Kişisel erişim anahtarı (tercihen fine-grained: belirli depolar, belirli izinler, süreli) programların API'yi senin adına kullanmasını sağlar.
**Senin projelerinde:** Dal korumasını kurmak için geçici bir "dal-korumasi-gecici" anahtarı açılıp iş bitince silindi.
**Dikkat:** İş bitince geçici anahtarı sil; süresiz ve bütün depolara yetkili anahtar açma.
**Anahtar:** SSH, fine-grained, süreli, sil

### Bildirimler (Notifications)
**Nerede:** Profil → Settings → Notifications; depoda Watch
**Ekran:** ortak/github-bildirim-ayarlari.webp | Notifications: bildirim e-postası, izlenen depolar ve katıldığın konuşmalar için GitHub ve e-posta; hangi olayların e-postayla geleceği
**Ne işe yarar:** Hangi olayların e-postayla ya da GitHub Mobile ile geleceği.
**Senin projelerinde:** Kesinti issue'ları e-postayla gelir; gelmiyorsa Issues bildirimlerinin açık olduğuna ve depoyu Watch ettiğine bakılır (`IZLEME.md`).
**Anahtar:** Watch, e-posta, Issues

## Depoda diğer sayfalar

### Commits ve Branches listeleri
**Nerede:** Code → commit sayısı (382 Commits); Code → dal sayısı (Branches) ya da `/branches`
**Ekran:** ortak/github-commitler.webp | Commits: main'deki commit'ler, yazarları (ysfdurak ve claude birlikte), PR numarası, kontrol sonucu, Verified rozeti ve kısa SHA
**Ekran:** ortak/github-dallar.webp | Branches: varsayılan dal ve senin dalların; her dalın main'den kaç commit geride/ileride olduğu, kontrol durumu ve çöp kutusu
**Ne işe yarar:** Commits geçmişi tarih, yazar ve dala göre süzer. "Verified" commit'in imzalı olduğunu gösterir (GitHub'ın web arayüzünde ya da imzalı anahtarla yapılmış). Branches hangi dalın eski kaldığını (Stale), hangisinin birleşmeyi beklediğini gösterir; birleşmiş eski dallar buradan silinir.
**Senin projelerinde:** `yuk-testi/...` dalları gece yük testlerinin dallarıdır; birleştirilmez, iş bitince silinebilir.
**Dikkat:** "Behind 31" dalın main'in 31 commit gerisinde olduğu demektir; böyle bir dalda PR açılırsa önce main ile güncellenmesi gerekir.
**Anahtar:** commit geçmişi, Verified, Behind Ahead, Stale dal

### Projects ve Wiki
**Nerede:** Depo → Projects; Depo → Wiki
**Ne işe yarar:** Projects: Issue ve PR'ları pano (kanban), tablo ya da zaman çizelgesi olarak planlama aracı; alanlar (öncelik, tahmin, sprint) eklenir. Wiki: depoya bağlı ayrı bir belge sitesi, kod gibi PR'dan geçmez.
**Senin projelerinde:** İkisi de kullanılmıyor: iş takibi Rota sayfasında ve Pusula'da, belgeler depodaki `docs/` klasöründe (PR ve gözden geçirmeden geçsin diye). Boş Wiki ve Projects ayarlardan kapatılabilir.
**Karşılaştırma:** docs/ klasörü: kodla aynı PR'da değişir; sürümlenir; bizim tercihimiz
Wiki: hızlı düzenleme; gözden geçirme yok; ayrı geçmiş
Projects: planlama panosu; Issue ve PR'lar kart olur; ekip işi
**Anahtar:** Projects pano, Wiki ayrı belge, docs/ tercih

### Insights: Pulse, Contributors, Community, Network, Actions metrikleri
**Nerede:** Depo → Insights → Pulse, Contributors, Community, Community standards, Commits, Code frequency, Network, Forks, Actions usage metrics, Actions performance metrics
**Ekran:** ortak/github-insights-pulse.webp | Pulse: seçilen dönemde birleştirilen PR (71), açılan ve kapanan Issue'lar, commit sayısı, eklenen ve silinen satırlar, en çok commit atanlar
**Ne işe yarar:** Pulse bir haftanın özetidir (ekip toplantısı öncesi). Community standards README, lisans, katkı rehberi, davranış kuralları gibi dosyaların varlığını denetler. Network dalların çizgi grafiği. Actions usage metrics hangi iş akışının ne kadar dakika harcadığını gösterir; ücretli dakika aşımında ilk bakılacak yer.
**Anahtar:** Pulse haftalık özet, Community standards, Actions dakikası

## Settings: geri kalan menüler

### Collaborators, Moderation ve sudo kipi
**Nerede:** Settings → Collaborators; Settings → Moderation
**Ekran:** ortak/github-sudo.webp | Hassas bir ayar sayfasında (Collaborators) GitHub kimliği yeniden doğrulatıyor: passkey, GitHub Mobile, doğrulama uygulaması ya da e-posta kodu
**Ne işe yarar:** Collaborators depoya kişi davet eder ve rol verir (Read, Triage, Write, Maintain, Admin). Moderation herkese açık depoda yorum ve etkileşim sınırları koyar (ör. yeni hesaplar 24 saat yorum yapamasın). Kişi ekleme, silme, anahtar görme gibi hassas işlerde GitHub "sudo kipi"ne girer ve parolayı ya da passkey'i yeniden ister; bir süre sonra tekrar sorar.
**Dikkat:** En dar rolü ver: dokümana katkı için Triage ya da Write yeter, Admin depo silmeyi de kapsar.
**Anahtar:** rol, Read Write Admin, sudo kipi, etkileşim sınırı

### Tags ve sürüm etiketleri
**Nerede:** Settings → Tags (etiket koruma kuralları); Code → Tags
**Ne işe yarar:** Etiket (tag) belli bir commit'e kalıcı ad verir (`v1.2.0`). Release bir etiketin üstüne not ve dosya ekler. Etiket kuralları `v*` gibi etiketlerin silinmesini ya da yeniden yazılmasını engeller.
**Senin projelerinde:** Masaüstü sürümleri `v1.4.1` gibi etiketlerle yayımlanıyor; etiketi iş akışı kendisi oluşturuyor.
**Anahtar:** tag kalıcı ad, Release üstüne not, etiket koruma

### Actions ayarları: izinler, saklama süresi, fork onayı
**Nerede:** Settings → Actions → General (Runners, Policies, OIDC alt menüleri)
**Ekran:** ortak/github-actions-ayarlari.webp | Actions permissions: hangi eylemlerin kullanılabileceği, eylemlerin tam SHA ile sabitlenmesini zorunlu kılma, günlük ve çıktıların saklama süresi (90 gün)
**Ne işe yarar:** Hangi dış eylemlerin çalışabileceği, varsayılan `GITHUB_TOKEN` yetkisi (salt okuma önerilir), çatallanmış (fork) depolardan gelen PR'larda iş akışının onaysız çalışıp çalışmayacağı, günlüklerin kaç gün saklanacağı. Runners kendi makinende iş çalıştırmak içindir.
**Dikkat:** Herkese açık depoda "fork PR'larında onay iste" açık kalmalı; yoksa yabancı biri iş akışında kod çalıştırabilir.
**Anahtar:** izinli eylemler, SHA sabitleme, saklama 90 gün, fork onayı, runner

### Webhooks ve Environments
**Nerede:** Settings → Webhooks; Settings → Environments
**Ekran:** ortak/github-webhooks.webp | Webhooks: tanımlı kanca yok; Cloudflare bağlantısı GitHub App üzerinden kurulu olduğu için ayrı webhook gerekmiyor
**Ekran:** ortak/github-ortamlar.webp | Environments: ortam tanımlı değil; ortam yayına onay ve ortama özel gizli değer gerektiğinde açılır
**Ne işe yarar:** Webhook: depoda olay olunca (push, PR, release) verdiğin adrese POST isteği gönderir. Environment: "production" gibi bir ortam için yayından önce onaylayan kişi, bekleme süresi, yalnız belli dallardan yayın ve ortama özel gizli değerler.
**Ne zaman:** Bir kurum kurulumunda canlıya çıkışı bir yöneticinin onaylaması istenirse Environment; kendi sunucun her push'ta bir şey yapsın istenirse webhook.
**Anahtar:** webhook POST, environment onay, ortam gizli değeri

### Copilot, Codespaces ve Advanced Security
**Nerede:** Settings → Copilot; Settings → Codespaces; Settings → Advanced Security
**Ekran:** ortak/github-gelismis-guvenlik.webp | Advanced Security: özel güvenlik açığı bildirimi (kapalı), bağımlılık grafiği (açık), Dependabot uyarıları (açık), zararlı paket uyarıları (kapalı); aşağıda gizli anahtar ve kod taraması
**Ne işe yarar:** Copilot: depoda yapay zekâ kod incelemesi ve ajan ayarları. Codespaces: tarayıcıda çalışan geliştirme ortamı (makine türü, ön derleme). Advanced Security: bağımlılık grafiği, Dependabot uyarıları ve güvenlik güncellemeleri, gizli anahtar taraması ve itme koruması (push protection), kod taraması (CodeQL), özel güvenlik açığı bildirimi.
**Ne zaman:** Herkese açık depolarda kod taraması ücretsizdir; açmak için "Set up" → Default yeterli. Özel açık bildirimini açmak, açığı bulan kişinin herkese açık Issue yerine sana gizli yazmasını sağlar.
**Anahtar:** CodeQL, push protection, özel açık bildirimi, zararlı paket uyarısı

### Deploy keys
**Nerede:** Settings → Deploy keys
**Ne işe yarar:** Tek bir depoya erişen SSH anahtarı (ör. sunucunun özel depoyu çekmesi için); varsayılan salt okuma. GitHub artık daha ince yetki için GitHub App öneriyor.
**Senin projelerinde:** Kullanılmıyor: sunucudaki betikler herkese açık depoları HTTPS ile çekiyor.
**Anahtar:** depo başına SSH, salt okuma, GitHub App önerisi

## Hesap ayarları: geri kalan menüler

### Public profile, Account, Appearance
**Nerede:** Profil → Settings → Public profile; Account; Appearance; Accessibility
**Ekran:** ortak/github-hesap-profil.webp | Hesap ayarlarının sol menüsü ve Public profile: ad, herkese görünen e-posta, kısa tanıtım, bağlantılar, profil fotoğrafı
**Ne işe yarar:** Public profile ziyaretçinin gördüğü bilgiler (ad, tanıtım, site, sosyal bağlantılar); profil README'si ayrı bir depoyla (`ysfdurak/ysfdurak`) yapılır. Account kullanıcı adını değiştirme, hesabı silme ve dışa aktarma. Appearance tema, Accessibility klavye kısayolları ve hareket ayarları.
**Ne zaman:** Portföy için profile ad, unvan ve ysfdurak.com bağlantısı yazılır; boş ad ve tanıtım işe alımcıya eksik görünür.
**Dikkat:** Kullanıcı adı değişirse eski depo adresleri bir süre yönlenir ama site, rozet ve belgelerdeki bağlantılar güncellenmelidir.
**Anahtar:** profil, profil README, kullanıcı adı değişimi

### Emails, Sessions, Credentials
**Nerede:** Settings → Emails; Sessions; Credentials
**Ne işe yarar:** Emails: hesaptaki adresler ve "e-postamı gizli tut" (commit'lerde `...@users.noreply.github.com` kullanılır). Sessions: açık oturumlar ve GitHub Mobile cihazları; tanımadığın oturumu buradan kapatırsın. Credentials: passkey ve güvenlik anahtarları gibi kayıtlı kimlik bilgileri.
**Dikkat:** "Block command line pushes that expose my email" açık olursa gerçek adresli commit gönderimi reddedilir; çözüm noreply adresini `git config user.email` olarak yazmaktır.
**Anahtar:** noreply e-posta, oturum kapatma, passkey

### Applications ve Developer settings
**Nerede:** Settings → Applications (Installed GitHub Apps, Authorized GitHub Apps, Authorized OAuth Apps); Settings → Developer settings
**Ekran:** ortak/github-uygulamalar.webp | Kurulu GitHub uygulamaları: ChatGPT Codex Connector, Claude ve Cloudflare Workers and Pages; her birinin Configure düğmesiyle hangi depolara erişeceği seçilir
**Ne işe yarar:** GitHub App depolara izinle bağlanan uygulamadır (Cloudflare'in derlemesi, Claude'un PR açması). Configure içinde "All repositories" yerine "Only select repositories" seçilerek erişim daraltılır. Developer settings kendi uygulamanı ya da kişisel erişim anahtarını oluşturduğun yerdir.
**Senin projelerinde:** Yeni bir depo açıldığında Cloudflare ya da Claude o depoyu görmüyorsa sebep çoğunlukla buradaki depo listesidir: Configure → depoyu ekle.
**Anahtar:** GitHub App, Configure, seçili depolar, Developer settings

### Billing, Repositories, Packages, Security log
**Nerede:** Settings → Billing and licensing; Repositories; Packages; Security log
**Ne işe yarar:** Billing: plan, Actions dakikaları, Packages ve Codespaces kullanımı, harcama sınırları. Repositories: bütün depoların listesi ve silinen depoları geri getirme (90 gün). Packages: ghcr.io imajları. Security log: hesabındaki güvenlikle ilgili her olay (giriş, anahtar oluşturma, uygulama yetkisi, 2FA değişikliği); "Export" ile indirilir.
**Senaryo:** Bir sabah tanımadığın bir PR görüyorsun ve "anahtarım mı çalındı?" diye düşünüyorsun. Nereye bakarsın? → Settings → Security log: son anahtar oluşturma, uygulama yetkilendirme ve girişler; şüpheli bir şey varsa Sessions'tan oturumu kapat, Developer settings'ten anahtarları sil, parolayı ve 2FA'yı yenile.
**Anahtar:** Actions dakikası, silinen depoyu geri getir, Security log

## Sorun giderme: şu olursa şuna bak

### PR'da kontrol kırmızı
**Ne işe yarar:** Kırmızı kontrol "birleştirme" düğmesini kilitler (kural seti testleri zorunlu tutuyor).
**Akış:** PR → Checks → kırmızı iş → kırmızı adım → günlüğün son 30 satırı → hata bizim kodumuzda mı (test, derleme) yoksa geçici mi (ağ, zaman aşımı) → kodsa düzelt ve aynı dala gönder; geçiciyse Re-run failed jobs
**Senin projelerinde:** "Workers Builds" adlı Cloudflare önizleme kontrolü dallarda kırmızı olabilir; zorunlu kontrol değildir, nedeni önizleme ayarıdır (Cloudflare kitapçığında anlatıldı).
**Anahtar:** Checks, günlüğün sonu, Re-run, zorunlu kontrol

### Push reddedildi
**Ne işe yarar:** Gönderimin reddedilme mesajı nedeni söyler; en sık dört neden var.
**Karşılaştırma:** protected branch: main'e doğrudan gönderim yasak; dala gönder ve PR aç
non-fast-forward (rejected): uzakta senin olmayan commit var; önce `git pull --rebase`
push protection: gönderimde gizli anahtar bulundu; anahtarı commit'ten çıkar ve iptal et
403 / Permission denied: yetki yok; token süresi, depo erişimi ya da yanlış hesap
**Anahtar:** protected branch, non-fast-forward, push protection, 403

### Zamanlanmış iş çalışmadı
**Ne işe yarar:** `schedule` ile çalışan iş akışları zamanında başlamayabilir.
**Karşılaştırma:** Birkaç dakika geç başladı: normal; GitHub yoğunlukta zamanlanmış işleri geciktirir
Hiç çalışmadı: 60 gün etkinlik olmayan depoda zamanlanmış işler durur; Actions'ta "Enable workflow"
Yalnız main'de çalışır: cron yalnız varsayılan daldaki dosyadan okunur
**Senin projelerinde:** `is-izleme.yml` her gün iş akışlarının son çalışmasına bakıp geciken varsa Issue açıyor; bu sorun böyle yakalanıyor.
**Anahtar:** gecikme normal, 60 gün kuralı, varsayılan dal

### Cloudflare ya da Claude yeni depoyu görmüyor
**Ne işe yarar:** Uygulama depoya erişemiyorsa derleme başlamaz ya da Claude dal açamaz.
**Akış:** Settings → Applications → ilgili uygulama → Configure → Repository access → depoyu ekle → Save → uygulamada yeniden dene
**Anahtar:** GitHub App erişimi, Configure, seçili depolar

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
**Ekran:** ortak/github-yeni-depo.webp | Create a new repository: sahip ve ad, açıklama, görünürlük (Public), README, .gitignore ve lisans seçimleri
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
**Ekran:** ortak/github-blame.webp | README.md'nin Blame görünümü: solda her satır bloğunu en son değiştiren commit ve tarihi, sağda satırlar; üstte History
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

## Düğme düğme: depo ve hesap ayarları (Aralık 2026)

Bu bölüm GitHub'daki ayar sayfalarını düğme düğme anlatır: her düğmenin ne yaptığı, hangi değerleri aldığı ve bizde ne ayarlı olduğu. Depo ayarları ysfdurak.com deposundan okundu; öbür depolar da aynı kalıpla açıldığı için büyük ölçüde aynıdır. Değerler 7 Aralık 2026'da okundu. Okumada çıkan bulgulardan dördü aynı gün düzeltildi ("Bizim yaptıklarımız" son madde).

### Settings → General: Features ve Pull Requests düğmeleri
**Nerede:** Depo → Settings → General
**Ekran:** ortak/github-ayarlar.webp | Settings → General: solda bütün ayar menüsü, sağda depo adı, varsayılan dal ve özellik düğmeleri
**Ne işe yarar:** Deponun adı, varsayılan dalı ve hangi sekmelerin açık olacağı bu sayfada seçilir. PR'ların hangi yollarla birleştirileceği de burada belirlenir.
**Ağaç:** General sayfası
- Repository name [bizde: ysfdurak.com]: adı değiştirirsen GitHub eski adresi yeni adrese yönlendirir. Ama Cloudflare derlemesindeki depo bağlantısı yeniden kontrol edilmeli
- Template repository [bizde: kapalı]: açılırsa depo "şablon" olur ve başkaları ondan yeni depo üretebilir
- Default branch [bizde: main]: PR'ların varsayılan hedefi. Değiştirirsen kural seti ve iş akışlarındaki `main` adlarını da değiştirmek gerekir
- Releases → Enable release immutability [bizde: kapalı]: yayımlanan sürümün dosyalarının sonradan değiştirilmesini engeller
- Features
  - Wikis [bizde: açık; Restrict editing to collaborators only: açık]: wiki sekmesi; yalnız yetkili kişiler düzenler
  - Issues [bizde: açık]: kesinti ve güvenlik tarama işleri issue açtığı için açık kalmalı
  - Sponsorships [kapalı], Discussions [kapalı], Projects [açık]
  - Preserve this repository [bizde: açık]: herkese açık depoyu GitHub Arctic Code Vault gibi arşiv programlarına dahil eder
- Pull Requests
  - Allow merge commits [açık, mesaj: Default message], Allow squash merging [açık, başlık: commit ya da PR başlığı, gövde: commit mesajları], Allow rebase merging [açık]: üç birleştirme yolu da açık. Biz squash kullanıyoruz
  - Always suggest updating pull request branches [kapalı]: dal main'in gerisinde kalınca "Update branch" önerir
  - Allow auto-merge [kapalı]: açılırsa PR, kontroller geçince kendiliğinden birleşir. Biz bekleme döngüsüyle aynı işi elle yapıyoruz
  - Automatically delete head branches [açık]: PR birleşince dal silinir; dal listesi temiz kalır
- Commits → Require contributors to sign off on web-based commits [kapalı]
- Archives → Include Git LFS objects in archives [kapalı]
- Pushes → Limit how many branches and tags can be updated in a single push [kapalı]
- Issues → Auto-close issues with merged linked pull requests [açık]: PR açıklamasında `Closes #12` yazarsan issue kendiliğinden kapanır
- Danger Zone: görünürlüğü değiştirme, sahibini aktarma, arşivleme, silme. Hepsi onay ister. Silme geri alınamaz
**Dikkat:** Görünürlüğü Private yapmak ücretsiz Actions dakikalarını bitirir (Billing maddesine bak). Kesinti izleme, yük testi ve Lighthouse işleri bu depoda çalışıyor.
**Anahtar:** General, Features, Allow squash merging, Automatically delete head branches, Auto-close issues, Danger Zone

### Rulesets → "main koruması": her seçenek
**Nerede:** Depo → Settings → Rulesets → main koruması (id 27716440)
**Ekran:** ortak/github-kural-seti.webp | Kural seti "main koruması": Active, hedef varsayılan dal (main); silmeyi ve zorla göndermeyi engelleyen kurallar
**Ne işe yarar:** Kural seti, bir dala hangi koşullarda yazılabileceğini belirler. Enforcement status üç değer alır. Active kuralı uygular. Evaluate yalnız kaydeder ve engellemez. Disabled kuralı kapatır. Bypass list, kurala uymak zorunda olmayan kişi ve uygulamaları gösterir.
**Ağaç:** main koruması [Active, bypass listesi boş, hedef: varsayılan dal]
- Restrict creations [kapalı] ve Restrict updates [kapalı]: yalnız bypass listesindekiler dal oluşturabilir ya da güncelleyebilir
- Restrict deletions [açık]: main silinemez
- Require linear history [kapalı]: merge commit'i yasaklar, yalnız squash ya da rebase kalır
- Require deployments to succeed [kapalı]: bir ortama yayının başarılı olmasını şart koşar
- Require signed commits [kapalı]: imzasız commit main'e giremez
- Require a pull request before merging [açık]
  - Required approvals [0]: tek kişilik depoda onay şartı konamaz, çünkü kendi PR'ını onaylayamazsın
  - Dismiss stale approvals [kapalı], Require review from Code Owners [kapalı], Require approval of the most recent push [kapalı], Require conversation resolution [kapalı]
  - Allowed merge methods [Merge, Squash, Rebase]
- Require status checks to pass [açık]: zorunlu kontrol `kontrol` (Site kontrolü iş akışının işi). "Require branches to be up to date" [kapalı]: dal main'in gerisinde olsa da birleşebilir
- Block force pushes [açık]: main'in geçmişi yeniden yazılamaz
- Require code scanning results [kapalı], Require code quality results [kapalı], Restrict code coverage [kapalı], Automatically request Copilot code review [kapalı]
**Senaryo:** PR'da "Merging is blocked" yazıyor. Nereye bakarsın? → PR'ın Checks bölümünde `kontrol` işi kırmızı ya da henüz bitmemiş olabilir. Kural seti bu işin geçmesini şart koşuyor. Kırmızıysa kaydını aç, sorunu düzelt, yeni commit gönder.
**Anahtar:** Ruleset, Enforcement Active, Bypass list, Restrict deletions, Block force pushes, Required status checks, kontrol

### Actions → General: izinler
**Nerede:** Depo → Settings → Actions → General
**Ekran:** ortak/github-actions-ayarlari.webp | Actions permissions: hangi eylemlerin kullanılabileceği, eylemlerin tam SHA ile sabitlenmesi ve iş akışı izinleri
**Ne işe yarar:** İş akışlarının hangi hazır eylemleri (action) kullanabileceği, dışarıdan gelen PR'ların nasıl çalıştırılacağı ve iş akışı anahtarının (`GITHUB_TOKEN`) varsayılan yetkisi burada seçilir.
**Ağaç:** Actions izinleri
- Actions permissions [bizde: Allow ysfdurak, and select non-ysfdurak, actions; 7 Aralık 2026'dan önce Allow all actions]: yalnız kendi eylemlerimiz ve seçilen dış eylemler çalışır. "Allow actions created by GitHub" [açık]: `actions/checkout` gibi GitHub'ın kendi eylemleri. "Marketplace verified creators" [kapalı]. Altındaki kutuya tek tek izin verilecek eylemler de yazılabilir (bizde boş)
- Require actions to be pinned to a full-length commit SHA [kapalı]: `actions/checkout@v7` yerine 40 karakterlik commit kimliği ister; etiket sonradan değiştirilse de çalışan kod değişmez
- Approval for running fork pull request workflows [bizde: Require approval for first-time contributors]: ilk kez katkı yapanın PR'ında iş akışları onay bekler
- Workflow permissions [bizde: Read repository contents and packages permissions]: `GITHUB_TOKEN` varsayılan olarak yalnız okur; yazması gereken iş akışı kendi `permissions:` bölümünde ister
- Allow GitHub Actions to create and approve pull requests [açık]: tanıtım videosu iş akışı sonucu PR olarak açtığı için gerekli
- Artifact and log retention [90 gün]
**Senin projelerinde:** İş akışları yalnız GitHub'ın kendi eylemlerini kullanıyor (`actions/checkout`, `setup-node`, `setup-python`, `upload-artifact`, `cache`). Hepsi sürüm etiketiyle çağrılıyor.
**Dikkat:** İzin daraltıldıktan sonra listede olmayan bir eylemi (ör. `peaceiris/actions-gh-pages`) kullanan iş akışı "not allowed" hatasıyla başlamadan düşer. Böyle bir eylem gerçekten gerekiyorsa adı alttaki kutuya yazılır.
**Anahtar:** Actions permissions, pinned SHA, Workflow permissions, GITHUB_TOKEN read, create pull requests, retention 90

### Advanced Security: her satır
**Nerede:** Depo → Settings → Advanced Security
**Ekran:** ortak/github-gelismis-guvenlik.webp | Advanced Security: özel güvenlik açığı bildirimi (kapalı), bağımlılık grafiği ve Dependabot satırları
**Ne işe yarar:** GitHub'ın depoyu güvenlik açısından taradığı bütün özellikler burada açılıp kapatılır. Herkese açık depolarda bunların çoğu ücretsizdir.
**Ağaç:** Advanced Security
- Private vulnerability reporting [açık, 7 Aralık 2026'dan beri]: dışarıdan biri bir açık bulursa sana herkese açık issue yerine gizli bildirim gönderebilir; bildirim Security sekmesindeki Advisories'e düşer
- Dependency graph [açık]: depo hangi paketleri kullanıyor
- Automatic dependency submission [kapalı]: derleme sırasında ortaya çıkan bağımlılıkları da bildirir
- Dependabot alerts [açık]: kullanılan bir pakette açık çıkınca uyarır
- Malware alerts [açık, 7 Aralık 2026'dan beri]: bağımlılıklarda zararlı paket çıkarsa uyarır
- Dependabot auto-triage rules [1 kural etkin]: bazı uyarıları kendiliğinden kapatır ya da erteler
- Dependabot security updates [açık]: açığı kapatan sürüm için kendiliğinden PR açar
- Grouped security updates [kapalı]: aynı paket yöneticisindeki güncellemeleri tek PR'da toplar
- Dependabot version updates: `.github/dependabot.yml` ile çalışıyor ("Edit dependabot.yml")
- CodeQL analysis [Default setup, 7 Aralık 2026'dan beri]: kodda açık arar (GitHub Actions, JavaScript/TypeScript, Python). Her push ve PR'da ve haftada bir çalışır. Herkese açık depoda ücretsiz. Sonuçlar Security sekmesindeki Code scanning'e düşer
- AI Scan for repositories / pull requests, Scan for AI applications [kapalı]: yapay zekâ kredisi harcar
- Copilot Autofix [açık]: CodeQL bulduğu açık için düzeltme önerir
- Protection rules: kod taraması kontrolünün hangi önem seviyesinde başarısız sayılacağı (High or higher / Only errors)
- Secret Protection [açık]: depoya yanlışlıkla konan anahtarları bulur. Push protection [açık]: anahtar içeren gönderimi baştan engeller
**Senin projelerinde:** Kendi güvenlik taramamız her pazartesi bütün depoları aynı kurallarla tarıyor (`guvenlik-taramasi.yml`, `docs/GUVENLIK_TEMELI.md`). GitHub'ın özellikleri bunu tamamlıyor.
**Karşılaştırma:** Kendi taramamız: başlıklar, lisans, CSP, npm audit / pip-audit; bütün depolar tek raporda
CodeQL: kodun akışını izler (ör. kullanıcı girdisi süzülmeden sorguya gidiyor mu); kendi taramamızın yakalamadığı türden
Push protection: anahtar sızmadan önce durdurur; sızdıktan sonra bulmaktan daha iyidir
**Anahtar:** Private vulnerability reporting, Dependabot alerts, security updates, CodeQL, Secret Protection, Push protection

### Secrets, Environments, Pages, Webhooks, Deploy keys, Branches, GitHub Apps
**Nerede:** Depo → Settings → ilgili menüler
**Ekran:** ortak/github-uygulamalar.webp | Kurulu GitHub uygulamaları: ChatGPT Codex Connector, Claude ve Cloudflare Workers and Pages
**Ne işe yarar:** Bu sayfaların hepsi bizde boş ya da tek satırlık. Her birinin ne zaman dolacağını bilmek yeterli.
**Ağaç:** Bizde durum (7 Aralık 2026)
- Secrets and variables → Actions [gizli değer yok, ortam gizli değeri yok]: iş akışları yalnız GitHub'ın kendi verdiği `GITHUB_TOKEN`'ı kullanıyor. Dışarıdaki bir servise yazacak iş akışı gerekirse anahtar buraya konur; çatallardan (fork) gelen PR'lara verilmez
- Environments [yok]: "New environment" ile ortam açılır; yayına onay şartı ve ortama özel gizli değer için gerekir
- Pages [kapalı, kaynak None]: site Cloudflare'de yayında olduğu için GitHub Pages kullanılmıyor
- Webhooks [yok]: "Add webhook" bir olayda başka bir adrese POST gönderir. Cloudflare bağlantısı GitHub App ile kurulu olduğu için gerek yok
- Deploy keys [yok]: tek depoya erişen SSH anahtarı. Sunucu depoyu çekecekse kullanılır; parolası olmadığı için sunucu ele geçirilirse risklidir
- Branches → klasik koruma kuralı [yok]: koruma kural setiyle yapılıyor
- GitHub Apps [3]: ChatGPT Codex Connector, Claude, Cloudflare Workers and Pages; her birinin "Configure" düğmesi hangi depolara erişeceğini seçtirir
**Anahtar:** Actions secrets, Environments, Pages None, Webhooks, Deploy keys, GitHub Apps Configure

### Hesap: Password and authentication
**Nerede:** Profil → Settings → Password and authentication
**Ekran:** ortak/github-2fa.webp | Password and authentication: iki adımlı doğrulamada uygulama ve GitHub Mobile kurulu; SMS önerilmiyor
**Ne işe yarar:** Hesaba giriş yöntemleri ve iki adımlı doğrulama burada yönetilir.
**Ağaç:** Giriş ve doğrulama (bizde)
- Sign in methods: e-posta (1 doğrulanmış), parola (kurulu), passkey (1), Google (bağlı), Apple (bağlı değil)
- Two-factor authentication [kurulu]: doğrulama uygulaması ve GitHub Mobile (1 cihaz). SMS ve güvenlik anahtarı eklenmemiş. GitHub, katkıların nedeniyle 7 Ocak 2027'den itibaren iki adımlı doğrulamayı zorunlu yapacağını yazıyor; bizde zaten açık
- Preferred 2FA method: girişte önce sorulacak yöntem (uygulama, passkey ya da GitHub Mobile)
- Recovery codes [görüntülenmiş]: telefon kaybolursa hesaba girmenin tek yolu; çevrimdışı bir yerde saklanmalı
**Dikkat:** SMS'i ekleme. GitHub da sayfada "Less secure" diye uyarıyor, çünkü SMS ele geçirilebilir.
**Anahtar:** passkey, 2FA, GitHub Mobile, Authenticator app, Recovery codes, SMS önerilmez

### Hesap: Emails ve Notifications
**Nerede:** Profil → Settings → Emails; Profil → Settings → Notifications
**Ekran:** ortak/github-bildirim-ayarlari.webp | Notifications: bildirim e-postası, izlenen depolar ve katıldığın konuşmalar için nereye bildirim gideceği
**Ne işe yarar:** Emails sayfası hesaba bağlı e-postaları ve bunların gizliliğini yönetir. Notifications sayfası hangi olayın nereye (GitHub, e-posta) bildirileceğini belirler.
**Ağaç:** Bizde
- Emails: tek doğrulanmış e-posta (Google'a bağlı, birincil). Backup email address: ayrı bir yedek adres yok
- Keep my email addresses private [açık]: web'deki commit'lerde gerçek adres yerine GitHub'ın `noreply` adresi kullanılır
- Block command line pushes that expose my email [açık]: komut satırından gerçek adresle yapılan commit'i engeller
- Notifications → Watching ve Participating: GitHub + e-posta
- Customize email updates: Reviews, Pushes, Comments
- Actions: GitHub + e-posta, yalnız başarısız iş akışları. Kesinti ve tarama haberleri bu yolla geliyor
- Dependabot alerts: GitHub, e-posta ve CLI; haftalık özet e-postası
**Dikkat:** GitHub sayfada "tek e-postan var, yedek ekle" diye uyarıyor. Google hesabına erişimi kaybedersen parola sıfırlama da o adrese gidiyor. İkinci bir doğrulanmış e-posta ekleyip "Backup email address" yapmak hesabı kurtarmayı kolaylaştırır.
**Anahtar:** Keep my email private, noreply, Backup email, Notifications, Failed workflows only

### Hesap: SSH/GPG anahtarları, uygulamalar ve token'lar
**Nerede:** Profil → Settings → SSH and GPG keys / Applications / Developer settings
**Ekran:** ortak/github-oauth.webp | Authorized OAuth Apps (7 Aralık 2026, temizlikten önce): GitHub Android ve hiç kullanılmamış Perplexity
**Ne işe yarar:** SSH and GPG keys sayfasında bilgisayardan GitHub'a parolasız bağlanma ve commit imzalama anahtarları durur. "Vigilant mode" imzasız commit'leri "Unverified" diye işaretler. Applications sayfasında hesabına erişim verdiğin uygulamalar listelenir; satırdaki "…" menüsünden ya da "Revoke all" ile erişim geri alınır. Developer settings → Personal access tokens, betiklerin API'ye girdiği anahtarları gösterir.
**Ağaç:** Bizde
- SSH keys [yok], GPG keys [yok], Vigilant mode [kapalı]: git işlemleri HTTPS ve `gh` ile yapılıyor
- Installed GitHub Apps [3]: depo ayarlarındakiyle aynı
- Authorized OAuth Apps: GitHub Android (son 2 haftada kullanıldı). Hiç kullanılmamış Perplexity'nin erişimi 7 Aralık 2026'da kaldırıldı
- Personal access tokens: Fine-grained [yok], Tokens (classic) [yok]
**Dikkat:** Hiç kullanılmamış bir uygulamanın hesaba erişimi açık durmamalı. Bu sayfaya birkaç ayda bir bak; satırda "Never used" yazan uygulamayı "Revoke" ile kaldır.
**Anahtar:** SSH keys, GPG, Vigilant mode, Authorized OAuth Apps, Revoke, Fine-grained tokens

### Hesap: Billing and licensing
**Nerede:** Profil → Settings → Billing and licensing → Overview
**Ekran:** ortak/github-fatura.webp | Billing Overview: Aralık'ta 77,44 dolarlık ölçülen kullanım, 77,51 dolarlık indirimle sıfırlanıyor; plan GitHub Free
**Ne işe yarar:** Planı (GitHub Free), aylık ölçülen kullanımı ve ücretsiz kotaları gösterir. "Usage by products" sekmeleri Actions, Codespaces, Advanced Security, Git LFS, Models, Packages ve Spark kullanımını ayırır. "Manage budgets" harcama sınırı koyar.
**Sayılar:** 77,44 $ | Aralık'ta ölçülen kullanım (büyük kısmı Actions)
0 $ | ödenecek tutar; herkese açık depoların Actions kullanımı ücretsiz sayılıyor
60,19 $ | bu kullanımın ysfdurak.com deposundaki kısmı
12 $ | özel depolar için ayda dahil Actions hesaplama kotası (bizde 0 kullanılmış)
**Senin projelerinde:** Kesinti izleme (10 dakikada bir), gece yük testi ve Lighthouse işleri ysfdurak.com deposunda çalıştığı için kullanımın çoğu orada. Depo herkese açık olduğu sürece bunun karşılığı ödenmiyor.
**Dikkat:** ysfdurak.com deposu özel (Private) yapılırsa bu kullanım 12 dolarlık kotayı birkaç günde aşar ve fatura çıkar. Görünürlüğü değiştirmeden önce bu sayfaya bak ve "Manage budgets" ile 0 dolarlık sınır koy.
**Anahtar:** GitHub Free, metered usage, public repo indirimi, Manage budgets, Actions minutes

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

### 7. Düğme düğme okuma ve dört düzeltme (7 Aralık 2026)
**Nerede:** ysfdurak.com deposu → Settings → Advanced Security ve Actions → General; hesap → Applications
**Ne işe yarar:** Ayar sayfaları düğme düğme okunduğunda altı bulgu çıktı ve beşi aynı gün kapatıldı:
- Hiç kullanılmamış Perplexity uygulamasının hesaba erişimi kaldırıldı (Yusuf).
- Private vulnerability reporting açıldı.
- Malware alerts açıldı.
- CodeQL varsayılan kurulumla açıldı.
- Actions izni "bütün eylemler"den "kendi eylemlerimiz + GitHub'ın eylemleri"ne daraltıldı.

Altıncı bulgu, yani yedek e-posta eklemek, Yusuf'a kaldı, çünkü doğrulama e-postası ona gidiyor.
**Akış:** Sayfayı oku → bulguları listele → onay → panelden uygula (API yazmaya izin vermediği için) → değeri API'den ya da sayfayı yenileyip tekrar oku → bir sonraki PR'da iş akışlarının hâlâ çalıştığını gör
**Dikkat:** Bu dört ayar yalnız ysfdurak.com deposuna uygulandı. Öbür depolarda Private vulnerability reporting, Malware alerts ve CodeQL ayrı ayrı açılmalı. Hesap düzeyinde Settings → Code security → Configurations bölümünde bir güvenlik yapılandırması oluşturulup bütün depolara bir kerede de uygulanabilir.
**Anahtar:** Private vulnerability reporting, Malware alerts, CodeQL default, Actions izni daraltma, OAuth temizliği

### 8. CodeQL'in ilk taraması: 4 uyarı (7 Aralık 2026)
**Nerede:** ysfdurak.com deposu → Security → Code scanning
**Ne işe yarar:** CodeQL açıldıktan sonraki ilk taramada dört uyarı çıktı. Her biri "gerçek mi, nerede çalışıyor" sorusuyla tek tek incelendi.
**Ağaç:** Uyarılar ve karar
- #3 Client-side cross-site scripting ve #2 Client-side URL redirect (`araclar/tanitim/dongu.html`): tanıtım döngüsünü çizen sayfa, ayarlarını adresin `#` kısmından okuyor ve görsel adresini kontrolsüz kullanıyordu. Sayfa sitede yayımlanmıyor, yalnız video üretilirken yerelde açılıyor. Yine de düzeltildi: artık yalnız aynı kökenden görsel kabul ediliyor, sayılar sayıya çevriliyor, bozuk ayar sayfayı çökertmiyor. Üç durumla denendi: doğru ayar, dış adres ya da `javascript:` içeren ayar, bozuk metin
- #4 Double escaping (`sablonlar/kurum-paketi/test/gercek-idp/keycloak.mjs`): HTML çözümü yanlış sıradaydı (önce `&amp;`), bu yüzden "&amp;#61;" iki kez çözülüyordu. Sıra düzeltildi: önce sayısal varlıklar, en son `&amp;`
- #1 Incomplete URL substring sanitization (`araclar/guvenlik/tara.py`): yanlış alarm. Satır bir adresi doğrulamıyor, bir dosyanın içinde "olcum.ysfdurak.com" yazısı geçiyor mu diye bakıyor. Gerekçesi yazılarak "False positive" diye kapatıldı
**Dikkat:** Uyarıyı kapatmadan önce kodun nerede çalıştığına bak: siteye çıkan sayfa mı, yerel araç mı, test mi? Yerel araçtaki açık bugün zararsız olsa da kod kopyalanıp başka bir yerde kullanılabilir. Düzeltmesi kolaysa düzelt.
**Anahtar:** CodeQL ilk tarama, js/xss, client-side redirect, double escaping, false positive, gerekçeli kapatma
