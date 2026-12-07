# PowerShell ve Windows el kitabı

Windows'ta komut satırı işleri için PowerShell kullanılıyor: dosya doğrulama, sunucuya bağlanma, Power BI Desktop'a bağlanan köprü, zamanlanmış testler. Windows'ta iki PowerShell var: **Windows PowerShell 5.1** (Windows'la gelir, `powershell.exe`) ve **PowerShell 7** (ayrı kurulur, `pwsh.exe`). Measure Sieve köprüsü Windows'ta 5.1'i, Linux'taki testlerde `pwsh`'u çağırıyor.

Bu kitapçıkta PowerShell'in kendisi, Windows'ta yapılan testler (Excel, SQL Server) ve projelerdeki betikler var. Power BI'ın iç yapısı ayrı kitapçıkta.

## Sıfırdan: PowerShell'i açmak ve tanımak

### Hangi PowerShell?
**Ne işe yarar:** Windows'ta iki PowerShell vardır: Windows'la gelen **Windows PowerShell 5.1** (mavi pencere, `powershell.exe`) ve ayrıca kurulan, güncel **PowerShell 7** (`pwsh.exe`; Windows, Linux ve Mac'te çalışır). Komutların çoğu ikisinde aynıdır; 7 daha hızlı, UTF-8 varsayılan ve `&&` destekler.
**Karşılaştırma:** Windows PowerShell 5.1: hazır gelir; şirket bilgisayarında kesin var; varsayılan kodlama eski
PowerShell 7: `winget install Microsoft.PowerShell`; UTF-8; && ve ||; çapraz platform
cmd: eski komut istemi; .bat dosyaları; yeni işte kullanılmaz
**Nasıl:**
```powershell
$PSVersionTable.PSVersion   # sürümü göster
```
**Anahtar:** 5.1 hazır, 7 güncel, pwsh, UTF-8

### Yönetici olarak çalıştırmak
**Ne işe yarar:** Program kurmak, servis başlatmak, sistem ayarı değiştirmek yönetici yetkisi ister. Başlat menüsünde PowerShell'e sağ tık → "Yönetici olarak çalıştır". Pencere başlığında "Yönetici" yazar.
**Dikkat:** Günlük işi yönetici penceresinde yapma; bir betik hatası sistemi etkiler. Şirket bilgisayarında yönetici yetkin yoksa winget ile kullanıcı düzeyinde kurulum (`--scope user`) denenebilir.
**Anahtar:** sağ tık yönetici, gereksizse açma, --scope user

### Gezinmek: konum, listeleme, dosya açmak
**Ne işe yarar:** Dosya Gezgini'nde tıklayarak yaptığın her işin komut karşılığı vardır. PowerShell, Linux'tan gelenler için `ls`, `cd`, `cat`, `pwd` takma adlarını da tanır.
**Nasıl:**
```powershell
Get-Location            # pwd
Set-Location C:\Projeler   # cd
Get-ChildItem           # ls, dir
Get-ChildItem -Recurse -Filter *.csv  # alt klasörlerde ara
Get-Content .\notlar.txt -Tail 20     # cat, son 20 satır
New-Item -ItemType Directory yeni    # mkdir
explorer .              # bulunduğun klasörü Gezgin'de aç
code .                  # VS Code ile aç
```
**Anahtar:** Get-Location, Set-Location, Get-ChildItem, Get-Content, explorer .

### Yardım ve keşif: bir komutu nasıl bulurum?
**Ne işe yarar:** PowerShell kendi kendini anlatır; komut adını bilmesen de bulursun.
**Nasıl:**
```powershell
Get-Command *service*        # adında service geçen komutlar
Get-Help Get-Service -Examples   # örnekler
Get-Service | Get-Member     # nesnenin özellikleri
Get-Alias ls                 # takma ad neye karşılık
```
**Anahtar:** Get-Command, Get-Help -Examples, Get-Member, Get-Alias

### Windows Terminal ve sekmeler
**Ne işe yarar:** Windows Terminal; PowerShell, cmd, Git Bash ve sunucuya SSH oturumunu aynı pencerede sekme olarak açar. Bir sekmede sunucu (`ssh ysf`), ötekinde yerel proje klasörü açık tutmak günlük işin olağan düzenidir.
**Nasıl:** Ctrl+Shift+T yeni sekme; Alt+Shift+D bölünmüş panel; Ctrl+Shift+F arama; ayarlarda varsayılan profil PowerShell 7 seçilir.
**Anahtar:** sekme, bölünmüş panel, varsayılan profil

## PowerShell'in temeli

### Komut adı: Fiil-Ad (cmdlet) ve yardım
**Nerede:** PowerShell penceresi
**Ne işe yarar:** PowerShell komutları `Fiil-Ad` biçimindedir: `Get-Process` (süreçleri getir), `Get-FileHash` (dosya özetini al), `Select-String` (metin ara). `Get-Help <komut> -Examples` örnekleri, `Get-Command *hash*` adında "hash" geçen komutları listeler.
**Senin projelerinde:** `Get-Process -Name PBIDesktop` (Measure Sieve köprüsü), `Get-FileHash` (İvme kurulum kitini doğrulama), `Select-String` (SHA256SUMS içinde satır bulma).
**Senaryo:** Bir komutun adını hatırlamıyorsun, yalnız "dosyanın özetini alacaktım" biliyorsun. Nasıl bulursun? → Get-Command *hash* yazarsın; Get-FileHash çıkar. Sonra Get-Help Get-FileHash -Examples ile kullanımına bakarsın.
**Anahtar:** Fiil-Ad|cmdlet, Get-Help, Get-Command, Examples

### Boru hattı (|) nesne taşır
**Nerede:** `Get-Process | Where-Object CPU -gt 100 | Select-Object Name, CPU`
**Ne işe yarar:** Linux'ta boru metin taşır; PowerShell'de nesne taşır. Bir komutun çıktısındaki alanlara adıyla ulaşılır: `Where-Object` süzer, `Select-Object` alan seçer, `Sort-Object` sıralar, `Measure-Object` sayar.
**Senin projelerinde:** `(Get-FileHash .\dosya.zip).Hash.ToLower()`: Get-FileHash bir nesne döndürür, `.Hash` alanı alınır, küçük harfe çevrilir (SHA256SUMS küçük harf yazar).
**Akış:** Get-Process (süreç nesneleri) → Where-Object CPU -gt 100 (süz) → Sort-Object CPU -Descending (sırala) → Select-Object Name, CPU -First 5 (alan seç) → ekranda tablo
**Anahtar:** nesne, Where-Object, Select-Object, .Hash

### Değişkenler, ortam değişkenleri ve tırnaklar
**Nerede:** `$ad = 'değer'`, `$env:AD`
**Ne işe yarar:** Değişkenler `$` ile başlar. Ortam değişkenleri `$env:` ile okunur ve o oturum için yazılır (`$env:MEASURE_SIEVE_PWSH = 'pwsh'`). Çift tırnak içinde değişken açılır (`"Port: $port"`), tek tırnakta açılmaz. Boşluklu yol tırnak ister: `& "C:\Program Files\...\x.exe"`.
**Senin projelerinde:** Measure Sieve testleri `MEASURE_SIEVE_PWSH`, `MEASURE_SIEVE_ADOMD`, `MEASURE_SIEVE_TOM` ortam değişkenleriyle hangi PowerShell'in ve hangi DLL'in kullanılacağını seçiyor.
**Anahtar:** $env, tek tırnak|çift tırnak, &, ortam değişkeni

### Betik çalıştırma: ExecutionPolicy ve .\
**Nerede:** `.\betik.ps1`; `powershell -ExecutionPolicy Bypass -File betik.ps1`
**Ne işe yarar:** Windows varsayılan olarak indirilen .ps1 betiklerini çalıştırmayabilir. `-ExecutionPolicy Bypass` yalnız o çağrı için bu kısıtı aşar, sistem ayarını değiştirmez. Bulunduğun klasördeki betik `.\` ile çağrılır.
**Senin projelerinde:** Measure Sieve'in Desktop testi: `powershell -ExecutionPolicy Bypass -File tools\desktop-e2e-kur.ps1 -Simdi`. Node tarafı köprüyü `-NoProfile -NonInteractive -ExecutionPolicy Bypass -File` ile çağırıyor.
**Dikkat:** `Set-ExecutionPolicy Unrestricted` ile sistemi kalıcı açma; tek çağrı için Bypass yeter.
**Anahtar:** ExecutionPolicy, Bypass, .\, -File

### param ve parametreler
**Nerede:** Betiğin ilk satırı: `param([Parameter(Mandatory = $true)][string]$InFile)`
**Ne işe yarar:** Betiğin dışarıdan alacağı değerleri tanımlar; `-InFile x.json` gibi verilir. `Mandatory` verilmezse PowerShell sorar ya da hata verir. `[switch]$Simdi` gibi açma-kapama bayrakları değer almaz.
**Senin projelerinde:** `desktop.ps1 -InFile ... -OutFile ...`; `desktop-e2e-kur.ps1 -Simdi` / `-Kaldir`.
**Anahtar:** param, Mandatory, switch

### Hata yönetimi: $ErrorActionPreference ve try/catch
**Nerede:** `$ErrorActionPreference = 'Stop'`; `try { ... } catch { ... }`
**Ne işe yarar:** PowerShell birçok hatada uyarı yazıp devam eder. 'Stop' her hatayı durdurucu yapar; try/catch ile yakalanır. Böylece yarım sonuç "başarılı" gibi dönmez.
**Senin projelerinde:** Measure Sieve köprüleri hatayı yakalayıp çıktı JSON'una `"ok": false` olarak yazıyor; Node tarafı bunu okuyup kullanıcıya açık mesaj veriyor.
**Anahtar:** Stop, try, catch, ok: false

### Karakter kodlaması: UTF-8 ve Türkçe harfler
**Nerede:** `[System.IO.File]::ReadAllText($yol, $utf8)`; `New-Object System.Text.UTF8Encoding($false)`
**Ne işe yarar:** Windows PowerShell 5.1'in konsolu UTF-8 değildir; ş, ğ, İ gibi harfler konsoldan geçerken bozulabilir. Dosyaya açıkça UTF-8 (BOM'suz) yazıp okumak bunu önler.
**Senin projelerinde:** Measure Sieve köprüsü veriyi konsol yerine geçici UTF-8 dosyalarla taşıyor (`-InFile`, `-OutFile`). Excel'e alınan `.bas` makro dosyaları ise Windows-1254 kodlamasında olmalı.
**Senaryo:** Türkçe measure adları Node tarafına "?" olarak geliyor. Nedeni ve çözümü? → Veri 5.1 konsolu üzerinden taşınıyor ve konsol UTF-8 değil. Çözüm veriyi UTF-8 dosyayla taşımak; Measure Sieve'de -InFile/-OutFile bu yüzden var.
**Anahtar:** UTF-8, 5.1, konsol, BOM, 1254

### .NET kütüphanesi (DLL) yükleme
**Nerede:** `Add-Type -Path x.dll` ya da `[System.Reflection.Assembly]::LoadFrom($yol)`
**Ne işe yarar:** PowerShell .NET üzerinde çalıştığı için herhangi bir .NET kütüphanesini yükleyip sınıflarını kullanabilir.
**Senin projelerinde:** Measure Sieve köprüsü, çalışan Power BI Desktop'ın klasöründeki `Microsoft.PowerBI.AdomdClient.dll`'i (sorgu için) ya da `Microsoft.PowerBI.Tabular.dll`'i (model nesneleri için) yüklüyor; ayrıca bir şey kurmak gerekmiyor.
**Anahtar:** DLL, LoadFrom|Add-Type, AdomdClient, .NET

## Sık kullanılan komutlar

### Get-FileHash ve Select-String: dosya doğrulama
**Nerede:** `(Get-FileHash .\ivme-1.0.2-kurulum-kiti.zip -Algorithm SHA256).Hash.ToLower()` ve `Select-String "kurulum-kiti" .\SHA256SUMS.txt`
**Ne işe yarar:** Dosyanın SHA-256 özetini hesaplar ve Release'teki listeyle karşılaştırırsın. Tek bayt değişse özet tamamen değişir.
**Senin projelerinde:** İvme Ders 4 "Kendin dene B": 3.12.2026'da çalıştırıldı, sonuç OK.
**Akış:** Release'ten zip ve SHA256SUMS.txt indir → Get-FileHash ile özet hesapla → küçük harfe çevir → SHA256SUMS'taki satırla karşılaştır → aynıysa dosya bozulmamış ve değiştirilmemiş
**Anahtar:** Get-FileHash, SHA256, Select-String, ToLower

### Get-Process, Stop-Process
**Nerede:** `Get-Process -Name PBIDesktop`, `Stop-Process -Name EXCEL`
**Ne işe yarar:** Çalışan programları listeler ya da kapatır. `.Path` alanı programın kurulu olduğu yeri verir.
**Senin projelerinde:** Measure Sieve köprüsü Desktop'ın yolunu bu yolla buluyor. 28 Kasım testinde takılı kalan bir Power BI penceresi oldu; böyle bir durumda Stop-Process kapatır (kaydedilmemiş iş kaybolur).
**Anahtar:** Get-Process, Stop-Process, .Path

### Test-NetConnection ve ssh
**Nerede:** `Test-NetConnection <ip> -Port 22`; `ssh ysf`
**Ne işe yarar:** Bir sunucunun belirli portuna ulaşılıp ulaşılamadığını söyler. Windows 10/11'de `ssh` komutu yerleşik gelir (OpenSSH istemcisi); anahtarlar `C:\Users\<ad>\.ssh\` klasöründe durur.
**Senin projelerinde:** VPS'e PowerShell'den `ssh ysf` ile bağlanıyorsun; sunucu README'si de giriş komutunu PowerShell bloğunda veriyor.
**Senaryo:** ssh ysf zaman aşımına uğruyor. Sunucu mu kapalı, ağ mı? İlk komut? → Test-NetConnection <sunucu IP> -Port 22. TcpTestSucceeded False ise ağ ya da güvenlik duvarı; True ise sorun anahtarda veya kullanıcıda. Erişim yoksa Contabo konsolundan girilir.
**Anahtar:** Test-NetConnection, Port 22, OpenSSH, .ssh

### Dosya işleri: Copy-Item, Remove-Item, Expand-Archive
**Nerede:** `Expand-Archive .\paket.zip -DestinationPath .\paket`
**Ne işe yarar:** Kopyalama, silme, zip açma. Kısaltmalar da çalışır: `cp`, `rm`, `ls`, `cd`.
**Senin projelerinde:** Kesit Power BI çalışma paketi (`anadolu-market-calisma.zip`) ya da kurulum kiti açılırken.
**Dikkat:** `Remove-Item -Recurse -Force` geri dönüşüm kutusuna gitmez.
**Anahtar:** Expand-Archive, Remove-Item, Recurse

### Invoke-RestMethod ve Invoke-WebRequest
**Nerede:** `Invoke-RestMethod https://emanet.ysfdurak.com/healthz`
**Ne işe yarar:** Bir adrese istek atar. RestMethod JSON cevabı nesneye çevirir; WebRequest durum kodunu ve başlıkları da verir (`.StatusCode`, `.Headers`).
**Senin projelerinde:** Yayından sonra sağlık adresini ve güvenlik başlıklarını (CSP, HSTS) elle kontrol etmek için.
**Anahtar:** Invoke-RestMethod, StatusCode, Headers, healthz

### winget ile program kurma
**Nerede:** `winget install Microsoft.PowerShell`, `winget install Git.Git`
**Ne işe yarar:** Windows'un paket yöneticisi; program sitesine gitmeden kurar ve günceller (`winget upgrade --all`).
**Senin projelerinde:** PowerShell 7 (`pwsh`), Git (Git Bash ile) ve Node.js gibi test araçlarını kurmanın en kısa yolu; Measure Sieve Desktop testi Node.js 20 ve üstü istiyor.
**Anahtar:** winget, install, upgrade

### Zamanlanmış görev (Task Scheduler)
**Nerede:** `Register-ScheduledTask`; Görev Zamanlayıcı
**Ne işe yarar:** Bir betiği belirli zamanda ya da oturum açılışında çalıştırır.
**Senin projelerinde:** Measure Sieve'in `desktop-e2e-kur.ps1` betiği Desktop testini oturum açıldıktan 2 dakika sonra bir kez çalışacak görev olarak kurar, sonunda raporu açar ve görevi siler.
**Anahtar:** Register-ScheduledTask, oturum açılışı, kendini siler

## Sunucu işleri PowerShell'den

### Tek komutla sunucuda iş yaptırmak
**Nerede:** PowerShell
**Ne işe yarar:** `ssh ysf "komut"` sunucuya bağlanır, komutu çalıştırır, çıktıyı getirir ve kapanır. Birden çok komut `&&` ile zincirlenir (biri başarısızsa sonrakiler çalışmaz).
**Nasıl:**
```powershell
ssh ysf "uptime && df -h / && free -h"                       # sağlık özeti
ssh ysf "sudo docker ps --format 'table {{.Names}}\t{{.Status}}'"   # kaplar
ssh ysf "sudo docker logs --tail 30 pusula"                  # bir projenin kaydı
ssh ysf "cd ~/ysfdurak.com && git pull -q && bash sunucu/kurulum-pusula.sh"   # projeyi güncelle
```
**Dikkat:** sudo parola sorarsa tek komut kipinde takılır; `ssh -t ysf "sudo ..."` ile uçbirim açılır.
**Karşılaştırma:** Sağlık: ssh ysf "uptime && df -h / && free -h"
Kaplar: ssh ysf "sudo docker ps"
Kayıt: ssh ysf "sudo docker logs --tail 30 pusula"
Güncelle: ssh ysf "cd ~/ysfdurak.com && git pull -q && bash sunucu/kurulum-pusula.sh"
**Anahtar:** ssh ysf "komut", &&, -t, güncelleme tek satır

### PowerShell profili: kendi kısayolların
**Nerede:** `notepad $PROFILE` (yoksa `New-Item -Force $PROFILE`)
**Ne işe yarar:** PowerShell her açılışta bu dosyayı çalıştırır; sık işleri işlev olarak yazarsın.
**Nasıl:**
```powershell
function Guncelle([string]$proje) { ssh ysf "cd ~/ysfdurak.com && git pull -q && bash sunucu/kurulum-$proje.sh" }
function Kayit([string]$kap, [int]$n = 50) { ssh ysf "sudo docker logs --tail $n $kap" }
function Saglik { ssh ysf "uptime; df -h /; sudo docker ps --format '{{.Names}} {{.Status}}'" }
# kullanım:  Guncelle emanet   |   Kayit pusula 100   |   Saglik
```
**Ne zaman:** Aynı komutu üçüncü kez yazdığında.
**Anahtar:** $PROFILE, function, her açılışta

### Tünel: sunucudaki iç servise bilgisayardan bakmak
**Nerede:** PowerShell
**Ne işe yarar:** Dışarı açık olmayan bir servisi (iç ağdaki yönetim paneli, veritabanı) SSH tüneliyle kendi bilgisayarında açar.
**Nasıl:**
```powershell
ssh -L 5433:localhost:5432 ysf      # sunucudaki 5432 artık bilgisayarında localhost:5433
```
**Dikkat:** Docker iç ağındaki bir kaba tünel için önce o kabın portunu sunucunun yalnız 127.0.0.1'ine yayınlamak gerekir; asla 0.0.0.0'a.
**Anahtar:** ssh -L, yerel port, dışarı açmadan

### Bir adresi dışarıdan denetlemek
**Nerede:** PowerShell
**Ne işe yarar:** Yayından sonra adresin cevap verdiğini, HTTPS'in ve güvenlik başlıklarının doğru olduğunu görmek.
**Nasıl:**
```powershell
(Invoke-WebRequest https://emanet.ysfdurak.com/healthz).StatusCode
(Invoke-WebRequest https://emanet.ysfdurak.com).Headers['Content-Security-Policy']
curl.exe -sI https://ivme.ysfdurak.com      # Windows'taki gerçek curl (PowerShell'de curl, Invoke-WebRequest'in kısaltması)
```
**Anahtar:** StatusCode, Headers, curl.exe

## Windows'ta testler

### Git Bash ne zaman gerekir
**Nerede:** Başlat → Git Bash (Git ile gelir)
**Ne işe yarar:** Windows'ta Linux komutlarını (`bash`, `sha256sum`, `grep`) çalıştırır. Depolardaki `.sh` betikleri bash ister.
**Senin projelerinde:** İvme laboratuvarında `bash scripts/test.sh` Git Bash ile çalıştırılıyor.
**Anahtar:** Git Bash, .sh, bash

### .cmd ve .bat dosyaları
**Nerede:** Çift tıkla ya da komut isteminde adını yaz
**Ne işe yarar:** Eski Windows komut istemi (cmd.exe) betikleri; kurulum kısayolları için pratik.
**Senin projelerinde:** Destek Merkezi'nin `AgaAc.cmd` betiği (bir Windows bilgisayarda denenecekler listende) ve Otopano'nun `Kur.cmd`'si.
**Anahtar:** cmd, .bat, çift tıkla

### Excel makroları: .xlsm, Alt+F11, .bas
**Nerede:** Excel → Alt+F11 (VBA düzenleyicisi) → Dosya → Dosya Al
**Ne işe yarar:** Makro içeren kitap .xlsm olarak kaydedilir (.xlsx makro saklamaz). `.bas` dosyası bir VBA modülüdür; Dosya Al ile içeri alınır.
**Senin projelerinde:** Kesit Excel'in makro atölyesi ve Otopano (`Otopano.bas` → `Otopano_Kur`). Bütçe sapma projesinin Excel VBA sürümü.
**Senaryo:** Kesit'ten indirdiğin .bas makrosundaki Türkçe harfler Excel'de bozuk. Nedeni? → .bas dosyası Windows-1254 kodlamasında değil. VBA düzenleyicisi .bas'ı sistemin eski kod sayfasıyla okur.
**Anahtar:** .xlsm, Alt+F11, Dosya Al, .bas

### Excel'de .Formula ve .FormulaLocal
**Nerede:** VBA: `Range("A1").Formula = "=IF(B1>0,1,0)"`
**Ne işe yarar:** `.Formula` İngilizce işlev adı ve virgül ister; `.FormulaLocal` Excel'in görüntü diline göre yazar (Türkçe Excel'de `=EĞER(B1>0;1;0)`).
**Senin projelerinde:** İngilizce menülü Excel'de `FormulaLocal = "=EĞER(...)"` #NAME? verdi: belirleyici olan Office görüntü dili, bölge ayarı değil. 191 Türkçe işlev adı, Office Türkçe dil paketi kurulup Excel geçici olarak Türkçe yapılarak doğrulandı (27 Kasım).
**Karşılaştırma:** .Formula: İngilizce işlev adı ve virgül; her Excel'de aynı; makroda önerilen
.FormulaLocal: Excel'in görüntü diline göre (Türkçe: EĞER ve noktalı virgül); dil değişince bozulur
.Formula2: dinamik dizi formülleri (Excel 365)
**Anahtar:** .Formula, .FormulaLocal, görüntü dili, #NAME?

### SQL Server: SSMS ve sqlcmd
**Nerede:** SQL Server Management Studio; komut satırında `sqlcmd -S . -E -i dosya.sql`
**Ne işe yarar:** SSMS SQL Server'ın arayüzü; sqlcmd aynı işi komut satırından yapar (`-S .` yerel sunucu, `-E` Windows oturumuyla giriş, `-i` dosyadan çalıştır, `-Q` tek sorgu).
**Senin projelerinde:** 28 Kasım'da Kesit SQL'in Anadolu Market paketi yerel SQL Server 2019'da (`kesit_test` veritabanı, Turkish_CI_AS harmanlaması) kurulup satır sayıları ve kontrol toplamları doğrulandı; veritabanı sonra silindi. İşte SQL erişimin olmadığı için gerçek şirket sorguları yerine bu yol kullanılıyor.
**Anahtar:** SSMS, sqlcmd, -S, Turkish_CI_AS

## Komut komut: bu bilgisayarda gerçekte ne var (Aralık 2026)

Bu bölüm, deneme bilgisayarından (Windows 11) 7 Aralık 2026'da `bilgi.ps1` betiğiyle okunan gerçek değerleri komut komut anlatır. Her maddede komut, çıktının ne demek olduğu ve bizdeki değer var. Kişisel yollar ve adresler maskelendi. Okumada çıkan bulgular önerileriyle yazıldı; hiçbiri sorulmadan değiştirilmedi.

### Sürüm ve çalıştırma politikası: $PSVersionTable ve Get-ExecutionPolicy
**Nerede:** PowerShell
**Ne işe yarar:** `$PSVersionTable` hangi PowerShell'in açık olduğunu gösterir. `Get-ExecutionPolicy -List` betik çalıştırma kuralını beş kapsamda ayrı ayrı gösterir; geçerli olan, listede yukarıdan aşağı ilk tanımlı olandır.
**Nasıl:**
```powershell
$PSVersionTable.PSVersion          # 5.1.x ise Windows PowerShell, 7.x ise PowerShell 7
Get-ExecutionPolicy -List          # MachinePolicy, UserPolicy, Process, CurrentUser, LocalMachine
```
**Ağaç:** Bizdeki değerler
- PSVersion [bizde: 5.1.22621, PSEdition Desktop]: Windows'la gelen PowerShell. PowerShell 7 kurulu değil
- ExecutionPolicy [bizde: hepsi Undefined]: hiçbir kapsamda tanım yok, bu durumda Windows'un varsayılanı Restricted geçerli olur; çift tıkla `.ps1` çalışmaz
- Process [Bypass]: yalnız `.cmd` dosyamız `-ExecutionPolicy Bypass` ile açtığı o pencerede geçerliydi; pencere kapanınca kalkar
- Windows [bizde: 11 Home Single Language 10.0.22631, 64 bit, arayüz tr-TR, ek dil en-US]
**Dikkat:** Politikayı kalıcı açmak yerine `.cmd` ile tek seferlik Bypass kullanmak daha güvenli: başka yerden inen bir betik kendiliğinden çalışmaz.
**Senin projelerinde:** Bütün Windows testleri (`hazirla.ps1`, `bilgi.ps1`, `bilgi-vps.ps1`) bu yüzden yanlarındaki `.cmd` dosyasıyla çift tıklanarak çalıştı.
**Anahtar:** $PSVersionTable, Get-ExecutionPolicy -List, Undefined = Restricted, tek seferlik Bypass

### Araçlar nerede: Get-Command
**Nerede:** PowerShell
**Ne işe yarar:** `Get-Command ad` bir komutun hangi dosyadan çalıştığını söyler. Aynı ad birden çok yerde varsa ilk bulunan çalışır; yanlış sürüm sorunlarının çoğu buradan anlaşılır.
**Nasıl:**
```powershell
'git','gh','ssh','winget','node','python','code','docker','wsl' | ForEach-Object {
  $c = Get-Command $_ -ErrorAction SilentlyContinue
  '{0,-8} {1}' -f $_, $(if ($c) { $c.Source } else { '(yok)' })   # 5.1'de ?? işleci yok
}
```
**Ağaç:** Bizdeki araçlar
- git [bizde: 2.56.0, Program Files\Git]
- ssh, scp [bizde: OpenSSH 9.5p1, Windows'un kendi OpenSSH'ı, System32\OpenSSH]
- winget [bizde: 1.29.380]
- node [bizde: v24.22.3, D:\node.exe]: kurulum değil, tek dosya D sürücüsünün köküne konmuş. npm de `D:\npm.ps1`
- code [bizde: kullanıcı kurulumu, AppData\Local\Programs\Microsoft VS Code]
- wsl [var]: Linux alt sistemi komutu mevcut
- python [bizde: yalnız WindowsApps takma adı]: gerçek Python yok. `python` yazınca Microsoft Store'u açan bir kısayol çalışır ve "Python bulunamadı" der
- gh, docker, wrangler [yok]
**Dikkat:** `python` komutunun "var" görünmesi yanıltıcı: `Get-Command python` WindowsApps altını gösteriyorsa Python kurulu değildir. Kurmak için `winget install Python.Python.3.13`, sonra Ayarlar → Uygulamalar → Gelişmiş → Uygulama yürütme diğer adları'ndan python.exe takma adını kapat.
**Senin projelerinde:** ShiftFlow ve Pit Duvarı gibi Python projelerini bu bilgisayarda kaynaktan çalıştırmak için Python gerekir; Windows paketleri (.exe) Python istemez.
**Anahtar:** Get-Command, WindowsApps takma adı, D:\node.exe, gh yok, docker yok

### SSH ayarı ve anahtar: ~/.ssh ve ssh-agent
**Nerede:** `C:\Users\<kullanıcı>\.ssh\` · Hizmetler (services.msc) → OpenSSH Authentication Agent
**Ne işe yarar:** `config` dosyası kısa adı (Host) gerçek adrese ve kullanıcıya bağlar. `id_ed25519` özel anahtardır ve parolası (passphrase) vardır. ssh-agent açıksa parolayı oturum başına bir kez sorar; kapalıysa her bağlantıda sorar.
**Nasıl:**
```powershell
Get-Content ~\.ssh\config                     # Host ysf → HostName (sunucu adresi), User yusuf
Get-Service ssh-agent | Select Status, StartType
# ajanı açmak (Yönetici PowerShell):
Set-Service ssh-agent -StartupType Automatic; Start-Service ssh-agent
ssh-add ~\.ssh\id_ed25519                    # parolayı bir kez sorar
```
**Ağaç:** Bizdeki durum
- config [bizde: Host ysf, User yusuf, HostName maskeli]
- id_ed25519 ve id_ed25519.pub [12 Kasım 2026'da oluşturuldu, parolalı]
- known_hosts [son değişiklik 28 Kasım 2026]: sunucunun parmak izi burada
- ssh-agent [okunduğunda: Stopped, Disabled; 7 Aralık'ta açıldı: Running, Automatic]
**Dikkat:** Ajan kapalı olduğu için `ssh -o BatchMode=yes` (parola sormayan kip) "Permission denied (publickey)" verdi. Anahtar doğru, yalnız parolayı soracak kimse yoktu. Bu yüzden sunucu bilgisi betiği etkileşimli çalıştırıldı.
**Senin projelerinde:** 7 Aralık'ta açıldı (`10-adim6-ssh-agent-ac.cmd`): servis Running / Automatic, anahtar ajanda, `ssh -o BatchMode=yes ysf` parolasız bağlandı. Bu sayede çekirdek güncellemesinde betik sunucunun yeniden açılmasını kendisi bekleyip kontrol edebildi.
**Anahtar:** ~/.ssh/config, Host ysf, passphrase, ssh-agent Disabled, BatchMode

### Profil, kodlama ve Türkçe harfler
**Nerede:** `$PROFILE` · `[Console]::OutputEncoding`
**Ne işe yarar:** Profil her açılışta çalışan betiktir. Konsol kodlaması, programların yazdığı Türkçe harflerin doğru görünüp görünmeyeceğini belirler.
**Nasıl:**
```powershell
Test-Path $PROFILE                                   # bizde: False (profil yok)
[Console]::OutputEncoding                            # Windows PowerShell 5.1'de çoğu zaman OEM 857
[Console]::OutputEncoding = [Text.UTF8Encoding]::new()   # o pencere için UTF-8
```
**Ağaç:** Bizde görülenler
- Profil [yok]: önerilen kısayollar ("PowerShell profili" maddesi) henüz yazılmadı
- Kültür [tr-TR]: tarih `12.11.2026`, ondalık virgül; betik çıktısında sayılar buna göre görünür
- Kodlama sorunu: sunucudaki `git log` çıktısı "uyarılar" yerine "uyar─▒lar" diye geldi. Sunucu UTF-8 yolladı, konsol OEM kod sayfasıyla okudu
- Türkçe yol: `D:\İndirilenler` içindeki İ harfi `.cmd` dosyasında kod sayfasına göre bozulabilir; bu yüzden `.cmd` dosyalarında yol `%~dp0` (dosyanın kendi klasörü) ile verildi
**Dikkat:** Kalıcı çözüm profile `[Console]::OutputEncoding = [Text.UTF8Encoding]::new()` satırını eklemek ya da PowerShell 7 kullanmaktır (7 varsayılan olarak UTF-8).
**Anahtar:** $PROFILE yok, OEM 857, UTF-8, %~dp0, uyar─▒lar

## Bizim yaptıklarımız: PowerShell'den yapılan işler

### 1. Sunucunun adresini unutunca: known_hosts'tan bulmak
**Ne işe yarar:** Bağlandığın her sunucunun adresi bilgisayarındaki `known_hosts` dosyasına yazılır. Yeniden başlatmadan sonra `ssh vps` çalışmayınca adres buradan bulundu, sonra kalıcı kısayol eklendi.
**Nasıl:**
```powershell
Get-Content $env:USERPROFILE\.ssh\known_hosts | ForEach-Object { ($_ -split ' ')[0] } | Sort-Object -Unique
Add-Content $env:USERPROFILE\.ssh\config "`nHost vps`n  HostName SUNUCU_ADRESI`n  User yusuf"
ssh vps
```
**Dikkat:** PowerShell'de satır sonu `` `n `` ile yazılır (ters tırnak); bash'teki `\n` değil.
**Anahtar:** known_hosts, ~/.ssh/config, Host kısayolu, `n satır sonu

### 2. Yük testini kendi bilgisayarından çalıştırmak (üç pencere)
**Ne işe yarar:** k6 testleri bilgisayardan çalıştırılırken sunucu aynı anda izlendi. Windows Terminal'de üç sekme: ikisi sunucuya bağlı, biri yerel.
**Karşılaştırma:** Sekme 1 (sunucu): `docker stats` ile kap başına işlemci ve bellek
Sekme 2 (sunucu): `top` ile toplam yük
Sekme 3 (bilgisayar, ssh yok): `cd $env:USERPROFILE\Downloads` ve `k6 run yuk-testi-v3.js`
**Dikkat:** Yeni sekmede önceki `ssh` komutunu yukarı okla getirebilirsin. Testin anahtarı gibi gizli değerler `-e ANAHTAR=...` ile verilir, sohbete yazılmaz.
**Anahtar:** üç sekme, docker stats ve top, k6 run, -e ile gizli değer

### 3. Takılan işlemi durdurmak ve geçici klonu silmek
**Ne işe yarar:** Bir git işlemi PowerShell'de takılınca Ctrl+C ile durduruldu, Temp'teki yarım klon silindi; sonra aynı iş tarayıcıdan yapılacak şekilde değiştirildi.
**Nasıl:**
```powershell
cd $env:TEMP
Remove-Item -Recurse -Force durus-ergonomi
```
**Dikkat:** `Remove-Item -Recurse -Force` geri dönüşüm kutusuna atmaz, kalıcı siler; yolu iki kez kontrol et.
**Anahtar:** Ctrl+C, Remove-Item -Recurse, kalıcı silme

### 4. Çift tıklanan betiklerle bilgisayar ve sunucu okuması (Aralık 2026)
**Ne işe yarar:** Bilgisayar ve sunucu bilgisi elle tek tek sorulmadı; üç betik hazırlandı ve kullanıcı yalnız çift tıkladı. `1-sorgu-haritasi-hazirla.cmd` eklentiyi kurup deneme klasörlerini açtı. `2-bilgi-topla.cmd` Windows bilgisini, `3-vps-bilgi.cmd` sunucu bilgisini topladı. Çıktılardaki adresler ve e-postalar betik içinde maskelendi, sonra dosya Claude'a geri aktarıldı. İlk sunucu denemesi ssh-agent kapalı olduğu için düştü; ikinci betik etkileşimliydi, parolayı kullanıcı yazdı.
**Nasıl:**
```bat
@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0bilgi.ps1"
```
**Senaryo:** Uzaktaki birinden bilgisayar bilgisi istiyorsun ama o kişi komut yazmak istemiyor. Ne yaparsın? → Salt okuyan bir `.ps1` yaz, yanına onu Bypass ile açan bir `.cmd` koy, çıktıyı maskeleyerek dosyaya yazdır. Kişi yalnız çift tıklar; sen dosyayı okursun.
**Anahtar:** .cmd + .ps1, salt okuma, maskeleme, BatchMode düştü, etkileşimli ssh

### 5. Otopano'nun Excel'de ilk gerçek denemesi (Aralık 2026)
**Ne işe yarar:** Otopano eklentisi (`Otopano.bas` → `Otopano_Kur`) Windows Excel'de örnek satış dosyasıyla (yildiz_satis_2025_2026.xlsx) uçtan uca denendi. Çalışanlar: "Otomatik tasarla" Türkçe özet sayfasını kurdu (toplam 307.253, önceki yıla göre +%20,1); "Tüm grafikler" 1014 grafiklik listeyi üretti; PDF dışa aktarımı Belgeler\Otopano-kontrol klasörüne kaydetti. Dört bulgu çıktı; kaynak kod bu oturumda olmadığı için düzeltilmedi, depo açılınca ilk iş bunlar:
1. Bölge adının yazım farkları ("İç Anadolu", "Ic Anadolu", "iç anadolu", sonda boşluklu) ayrı bölge sayılıyor; ne birleştiriliyor ne uyarılıyor. Eşleşme hatası aracındaki "boşluk ve Türkçe karakter" denetimi gruplamaya da uygulanmalı.
2. TR/EN düğmesi yalnız Özet grubunun etiketlerini çeviriyor; diğer şerit grupları Türkçe kalıyor.
3. Korumalı bir özet sayfasında "Otomatik tasarla" Excel'in ham İngilizce hata penceresini gösteriyor; anlaşılır Türkçe uyarı gerekli.
4. "Tüm grafikler" yaklaşık 45 saniye Excel'i donduruyor ve ilerleme göstermiyor; durum çubuğunda sayaç ya da parça parça üretim gerekli.
**Senaryo:** Eklenti senin bilgisayarında testlerden geçti ama gerçek Excel'de takıldı. Neden? → Testler kurgulanmış veriyle çalışır; gerçek dosyada aynı değerin farklı yazımları, korumalı sayfalar ve büyük hacim olur. Bu yüzden her eklentiyi en az bir kez gerçek bir dosyayla ve gerçek Excel'de dene.
**Senin projelerinde:** Düzeltmek için `ysfdurak/otopano` deposunun açılması gerekiyor: https://github.com/new
**Anahtar:** Otopano, gerçek Excel denemesi, yazım farkı, TR/EN şerit, korumalı sayfa, ilerleme göstergesi

