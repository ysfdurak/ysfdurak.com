# Git ve komut satırı el kitabı

Kodun yolculuğu: bilgisayarda (ya da Claude'un çalışma alanında) değişiklik → `git commit` → dal olarak GitHub'a `git push` → PR → kontroller → birleştirme → yayın. Bu kitapçık o yolculuktaki komutları ve paket yöneticilerini anlatır.

## Sıfırdan: komut satırı ve ilk kurulum

### Terminal, kabuk, komut satırı: aynı şey mi?
**Ne işe yarar:** Terminal yazı yazdığın penceredir (Windows Terminal). Kabuk o pencerede komutları yorumlayan programdır: Windows'ta PowerShell ya da cmd, Linux ve Mac'te bash ya da zsh, Windows'ta Git ile gelen Git Bash. Komut satırı bu ikisinin birlikte kullanımıdır. Aynı komut her kabukta çalışmaz: `ls` PowerShell'de takma addır, `grep` PowerShell'de yoktur (karşılığı `Select-String`).
**Karşılaştırma:** PowerShell: Windows'un varsayılanı; nesne taşır; Fiil-Ad komutlar
bash: Linux sunucuların dili; metin taşır; betiklerin çoğu bu dille
Git Bash: Windows'ta bash taklidi; Linux komutlarını Windows'ta denemek için
**Anahtar:** terminal pencere, kabuk yorumlayıcı, PowerShell ve bash farklı

### Git'i ilk kez kurmak ve tanıtmak
**Ne işe yarar:** Git her commit'e adını ve e-postanı yazar; bunlar bir kez ayarlanır. GitHub'a bağlanmak için ya `gh auth login` ile tarayıcıdan giriş yapılır ya da SSH anahtarı eklenir.
**Nasıl:**
```bash
winget install Git.Git GitHub.cli          # Windows'ta kurulum
git config --global user.name "Ad Soyad"
git config --global user.email "ad@ornek.com"
git config --global init.defaultBranch main
gh auth login                              # GitHub hesabına bağlan
git clone https://github.com/ysfdurak/ysfdurak.com.git
```
**Dikkat:** E-postanı gizlemek istiyorsan GitHub → Settings → Emails'teki `...@users.noreply.github.com` adresini kullan.
**Anahtar:** user.name, user.email, gh auth login, clone

### Yol (path), çalışma klasörü ve ortam değişkeni PATH
**Ne işe yarar:** Her komut bir klasörde çalışır (`pwd` gösterir). Göreli yol bulunduğun yere göre (`./docs`), mutlak yol kökten başlar (`/home/claude`, `C:\Users\Yusuf`). Bir programı adıyla çağırabilmen için klasörünün PATH değişkeninde olması gerekir; "komut bulunamadı" hatasının en sık nedeni budur.
**Senaryo:** Git'i kurdun ama PowerShell `git` için "tanınmıyor" diyor. Ne yaparsın? → Terminali kapatıp yeniden aç (PATH yeni pencerede okunur); olmazsa `where.exe git` ile yerini ara, kurulum klasörünü PATH'e ekle.
**Anahtar:** göreli ve mutlak yol, pwd, PATH, terminali yeniden aç

### Çıkış kodu: komut başarılı mı?
**Ne işe yarar:** Her komut bitince bir sayı bırakır: 0 başarılı, başka her şey hata. Betikler, CI ve `&&` bu sayıya bakar. GitHub Actions'ta bir adım kırmızıysa o adımdaki komut 0 dışında bir kodla bitmiştir.
**Nasıl:**
```bash
npm test; echo $?          # bash: son komutun kodu
npm test; $LASTEXITCODE    # PowerShell
```
**Anahtar:** 0 başarı, sıfır dışı hata, CI buna bakar, $? ve $LASTEXITCODE

## Git

### clone, pull, status
**Nerede:** Terminal: `git clone <adres>`, `git pull`, `git status`
**Ne işe yarar:** clone depoyu ilk kez indirir; pull uzak depodaki yenilikleri çeker; status hangi dosyaların değiştiğini ve hangi dalda olduğunu gösterir.
**Senin projelerinde:** VPS'te her güncellemenin ilk adımı `cd ~/ysfdurak.com && git pull`. Kurulum betikleri proje deposu yoksa clone, varsa pull yapıyor.
**Anahtar:** clone, pull, status

### Dal açma: git switch -c
**Nerede:** `git switch -c dal-adi` (eski yazımı `git checkout -b`)
**Ne işe yarar:** Yeni dal açıp ona geçer. main'e dokunmadan çalışmanın yolu.
**Senin projelerinde:** Claude her iş için ayrı dal açıyor (ör. `ogrenme-soru-bankasi`); İvme laboratuvarında `git switch -c lab/bozarak-ogren`.
**Anahtar:** switch -c, dal, main'e dokunmadan

### add, commit, push
**Nerede:** `git add <dosya>`, `git commit -m "mesaj"`, `git push -u origin dal-adi`
**Ne işe yarar:** add değişikliği bir sonraki commit'e alır; commit kaydı ve mesajı oluşturur; push dalı GitHub'a gönderir (`-u` dalı uzaktakine bağlar).
**Senin projelerinde:** Commit mesajları ne değiştiğini ve neden değiştiğini anlatıyor (ör. "Belgeler: model başarısı sayıları bugünkü ölçümle eşitlendi"). Dal koruması yüzünden main'e doğrudan push yok.
**Anahtar:** add, commit, push, -u

### Geri alma: checkout --, restore, revert
**Nerede:** `git checkout -- dosya` (ya da `git restore dosya`), `git checkout -- .`, `git revert <commit>`
**Ne işe yarar:** Commit edilmemiş değişikliği son commit'e döndürür. revert commit edilmiş bir değişikliği yeni bir ters commit'le geri alır, geçmişi silmez.
**Senin projelerinde:** Bozarak öğren laboratuvarlarında her bozma `git checkout -- lib/model.ts` gibi geri alınıyor.
**Dikkat:** `git checkout -- .` commit edilmemiş bütün değişiklikleri siler.
**Senaryo:** main'e birleşen bir PR canlıda hata yaptı. Geçmişi silmeden nasıl geri alırsın? → GitHub'daki PR sayfasında Revert düğmesi ya da git revert <birleştirme commit'i> ile ters değişiklik içeren yeni PR açıp birleştirirsin. Workers projesinde hızlı çözüm ayrıca Cloudflare'de rollback.
**Anahtar:** checkout --, restore, revert, geçmişi silmez

### log, diff, tag
**Nerede:** `git log --oneline -5`, `git diff`, `git tag v1.0.3 && git push origin v1.0.3`
**Ne işe yarar:** log geçmişi, diff farkları gösterir. tag bir commit'e sürüm etiketi koyar; etiket push edilince Sürüm paketi iş akışı Release üretir.
**Senin projelerinde:** İvme'de sürüm etiketi Release'i tetikliyor; Claude'un oturumundan etiket gönderilemediği için sürüm Actions → Sürüm paketi → Run workflow ile de çıkarılabiliyor.
**Anahtar:** log, diff, tag, Release

### .gitignore ve .env
**Nerede:** Deponun kökü
**Ne işe yarar:** `.gitignore` depoya girmeyecek dosyaları listeler. `.env` ayar ve gizli değer dosyasıdır; asla depoya girmez.
**Senin projelerinde:** Her depoda `.env`, `.env.*`, `node_modules/`, veri ve yedek klasörleri `.gitignore`'da; kurum kurulumu için her değişkeni açıklayan `.env.ornek` var.
**Anahtar:** .gitignore, .env, .env.ornek

### Zihin modeli: çalışma alanı, sahne, depo, uzak
**Nerede:** Her git deposu
**Ne işe yarar:** Dört katman: çalışma klasörün (dosyaları düzenlediğin yer) → sahne (`git add` ile seçtiklerin) → yerel depo (`git commit` ile kaydedilenler) → uzak depo (`git push` ile GitHub). `git status` hangi dosyanın hangi katmanda olduğunu söyler.
**Akış:** Çalışma alanı (dosyayı düzenlersin) → git add → Sahne (bir sonraki commit'e girecekler) → git commit → Yerel depo (geçmiş) → git push → Uzak depo (GitHub) → git pull ile diğer bilgisayara
**Anahtar:** çalışma alanı, sahne, commit, uzak

### fetch ile pull farkı
**Nerede:** Terminal
**Ne işe yarar:** `git fetch` uzaktaki yenilikleri indirir ama dosyalarına dokunmaz; `git pull` = fetch + birleştirme. Önce ne geleceğine bakmak için fetch, sonra `git log main..origin/main`.
**Anahtar:** fetch indirir, pull birleştirir, önce bak

### stash: yarım işi kenara koymak
**Nerede:** Terminal
**Ne işe yarar:** Commit etmeden değişiklikleri geçici rafa kaldırır; başka dala geçip dönünce geri alırsın.
**Nasıl:**
```bash
git stash push -m "yarim form"
git switch main && git pull
git switch dalim && git stash pop
```
**Anahtar:** geçici raf, stash pop

### merge mi, rebase mi?
**Nerede:** Dalı güncel main'le buluştururken
**Ne işe yarar:** merge iki geçmişi birleştirme commit'iyle bağlar (geçmiş olduğu gibi kalır). rebase dalın commit'lerini main'in ucuna yeniden yazar (düz geçmiş). Paylaşılmış (push edilmiş, başkasının da kullandığı) dalı rebase etme: geçmişi değişir.
**Senin projelerinde:** PR'lar çoğunlukla "squash" ile birleşiyor: dalın bütün commit'leri main'e tek commit olarak giriyor.
**Anahtar:** merge geçmişi korur, rebase yeniden yazar, paylaşılmış dalı rebase etme, squash

### Satır sonları: CRLF ve LF
**Nerede:** `.gitattributes`; Windows ile Linux arasında çalışırken
**Ne işe yarar:** Windows satır sonunu CRLF, Linux LF yazar. Bash betiği CRLF'le gelirse sunucuda `$'\r': command not found` hatası verir. `.gitattributes` içinde `*.sh text eol=lf` bunu önler.
**Anahtar:** CRLF LF, .gitattributes, eol=lf, \r hatası

### Kaybolan commit'i bulmak: reflog
**Nerede:** Terminal
**Ne işe yarar:** `git reflog` dalın ucunun son haftalarda nerelerde olduğunu listeler; yanlış reset ya da silinen daldaki commit buradan geri bulunur (`git switch -c kurtar <hash>`).
**Anahtar:** reflog, yanlış reset, geri bulma

## Paket yöneticileri

### npm ci, npm install, npx
**Nerede:** Node projesinin klasörü
**Ne işe yarar:** `npm install` bağımlılıkları kurar ve kilit dosyasını güncelleyebilir. `npm ci` kilit dosyasındaki sürümleri birebir kurar, uyuşmazlıkta hata verir; CI'da kullanılır. `npx <araç>` kurulu olmayan bir aracı bir kez çalıştırır (`npx wrangler`).
**Senin projelerinde:** ysfdurak.com'un Site kontrolü `npm ci` ile başlıyor; Measure Sieve testleri `mcp` klasöründe `npm ci && npm test`.
**Senaryo:** Bilgisayarında çalışan proje CI'da "lockfile ile uyuşmuyor" hatası veriyor. Neden? → Sen npm install ile package.json'u değiştirdin ama package-lock.json'u göndermedin; CI npm ci ile kilit dosyasına birebir uyduğu için duruyor. Kilit dosyasını da commit etmek gerekir.
**Karşılaştırma:** npm install: kurar, kilit dosyasını güncelleyebilir; geliştirirken
npm ci: kilit dosyasına birebir; uyuşmazsa hata; CI ve sunucuda
pnpm install --frozen-lockfile: pnpm'de npm ci karşılığı
pip install --require-hashes: Python'da özet tutmayan paketi reddeder
**Anahtar:** npm ci, kilit dosyası|lockfile, npx, birebir

### pnpm ve corepack
**Nerede:** `corepack enable`, `pnpm install --frozen-lockfile`
**Ne işe yarar:** pnpm npm'e benzer ama paketleri ortak depoda tutup bağlar, daha hızlı ve az yer kaplar. corepack, package.json'da yazan pnpm sürümünü etkinleştirir. `--frozen-lockfile` kilit dosyasına birebir uyar.
**Senin projelerinde:** İvme pnpm kullanıyor; Dockerfile'da da `corepack enable` var.
**Anahtar:** pnpm, corepack, frozen-lockfile

### pip, requirements.txt ve özetler
**Nerede:** `pip install --require-hashes -r requirements.txt`; `pip-compile --generate-hashes requirements.in`
**Ne işe yarar:** Python paket yöneticisi. requirements.in doğrudan bağımlılıkları, requirements.txt alt bağımlılıklar dahil sürüm ve özetleri tutar. `--require-hashes` özeti tutmayan paketi reddeder.
**Senin projelerinde:** Emanet, Nabız Analiz ve Python şablonu böyle; CI'da ayrıca `pip-audit`.
**Anahtar:** requirements.in, require-hashes, pip-audit

### python -m ve sanal ortam
**Nerede:** `python -m pytest -q`, `python -m venv .venv`
**Ne işe yarar:** `-m` modülü doğru Python ortamı içinden çalıştırır. Sanal ortam (venv) projenin paketlerini sistemden ayırır.
**Senin projelerinde:** Emanet CI'ı `python -m pytest -q`; yerel kurulum `python -m emanet.yerel`.
**Anahtar:** -m, venv, pytest

## Terminal araçları

### curl: indir ve sorgula
**Nerede:** `curl -fsSL <adres> -o dosya`; `curl -I <adres>`
**Ne işe yarar:** Adrese istek atar. `-f` hata kodunda boş dosya yerine hata döndürür, `-sS` sessiz ama hatayı gösterir, `-L` yönlendirmeyi izler, `-o` dosyaya yazar, `-I` yalnız başlıkları getirir.
**Senin projelerinde:** VPS kurulum betikleri curl ile indirilip less ile okunuyor; yayından sonra `curl -I https://<proje>.ysfdurak.com` ile CSP ve HSTS başlıkları kontrol edilebilir.
**Karşılaştırma:** curl -I adres: yalnız başlıklar (CSP, HSTS)
curl -fsSL adres -o dosya: güvenli indirme
curl -d veri adres: POST gönder
curl -v adres: ayrıntılı, bağlantı adımları
**Anahtar:** -fsSL, -o, -I, başlık

### grep, less, tail
**Nerede:** Linux ya da Git Bash
**Ne işe yarar:** grep metin arar (`grep -rn "kelime" klasör`), less dosyayı sayfa sayfa okutur (q ile çık), tail son satırları gösterir (`tail -f` canlı izler).
**Senin projelerinde:** Yedek günlüğü: `tail -50 /var/log/ysf-yedek.log`.
**Anahtar:** grep, less, tail -f

### bash betiği: set -euo pipefail
**Nerede:** `.sh` dosyalarının başı
**Ne işe yarar:** `-e` bir komut başarısız olunca durur, `-u` tanımsız değişkende hata verir, `-o pipefail` borudaki herhangi bir hatayı yakalar.
**Senin projelerinde:** Kurulum betikleri böyle başlıyor. İvme'nin `test.sh`'i bir birim testi düşünce duruyor; bu yüzden tek bir entegrasyon testini ayrıca çalıştırırsan eski derlemeyi sınayabilir.
**Anahtar:** set -e, pipefail, durur

## Bizde gerçekte ne var (Aralık 2026)

Bilgisayardaki ve sunucudaki Git 7 Aralık 2026'da salt okuyan bir betikle okundu.

### Windows'taki Git ayarları
**Nerede:** `git config --list --show-origin` · global: `C:\Users\<kullanıcı>\.gitconfig` · sistem: Git'in kurulum klasörü
**Ne işe yarar:** Git ayarı üç katmandadır: sistem (bütün kullanıcılar), global (sen), depo (yalnız o klasör). Alttaki üsttekini ezer. `--show-origin` her ayarın hangi dosyadan geldiğini gösterir.
**Ağaç:** Bizdeki değerler
- Sürüm [2.56.0.windows.4]
- Global [yalnız user.email]: user.name tanımlı değil; commit yaparsan Git adı soracak ya da bilgisayar adını yazacak
- core.autocrlf [true, sistemden]: dosyaları alırken satır sonunu CRLF'ye çevirir, gönderirken LF'ye geri çevirir. Windows'ta güvenli varsayılan
- credential.helper [manager]: Git Credential Manager; GitHub'a ilk girişte tarayıcıdan giriş ister, belirteci Windows Kimlik Yöneticisi'nde saklar
- Windows Kimlik Yöneticisi'nde GitHub kaydı [yok]: bu bilgisayardan henüz GitHub'a yazma yapılmamış
- init.defaultbranch [master]: yeni depo "master" dalıyla açılır; bizim depolar "main" kullanıyor
- pull.rebase [false]: `git pull` birleştirme (merge) yapar
**Nasıl:**
```powershell
git config --global user.name "Yusuf Durak"
git config --global init.defaultBranch main
```
**Dikkat:** Öneri, yapılmadı: ad satırı ve "main" varsayılanı. İkisi de yalnız bu bilgisayarda yeni commit ya da yeni depo açınca önem kazanır.
**Anahtar:** --show-origin, sistem/global/depo katmanı, autocrlf true, credential manager, defaultBranch master

### Sunucudaki depolar
**Nerede:** Sunucuda `~/<proje>/` klasörleri
**Ne işe yarar:** Her sunucu projesi GitHub'dan klonlanmış bir depodur; güncelleme `git pull` ve kabı yeniden kurmakla yapılır. Sunucuda elle dosya değiştirilmez: her değişiklik GitHub'dan gelmelidir, yoksa bir sonraki `git pull` çakışır.
**Sayılar:** Depo = 11; Hepsinin dalı = main; Elle değiştirilmiş dosyası olan = 1 (diyalog-atolyesi, 4 dosya); Sunucu Git sürümü = 2.53.0; Sunucuda .gitconfig = yok (sunucudan commit yapılmıyor, doğru)
**Dikkat:** diyalog-atolyesi'nde 4 dosya GitHub'daki hâlinden farklı. Neyin değiştiğine bakılmalı; büyük olasılıkla kurulumda oluşan bir dosya ya da elle yapılmış bir düzeltme. Bakmak için (yalnız okur):
```bash
ssh ysf 'cd ~/diyalog-atolyesi && git status --short && git diff --stat'
```
**Anahtar:** sunucuda elle değişiklik yapma, git status --porcelain, diyalog-atolyesi 4 dosya

