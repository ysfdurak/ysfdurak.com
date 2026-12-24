# Linux sunucu (VPS) el kitabı

VPS (sanal özel sunucu), bir veri merkezindeki büyük bir makinenin sana ayrılmış parçası: kendi işletim sistemi (çoğunlukla Ubuntu Linux), kendi IP adresi, 7/24 açık. Ekranı yok; ona kendi bilgisayarından SSH ile bağlanıp komut yazarak yönetirsin. Bu el kitabı her Linux sunucusunda geçerli genel işleri anlatır; senin sunucundaki (Contabo, Ubuntu, kullanıcı `yusuf`) karşılıkları "Senin projelerinde" satırlarında.

Zihin modeli: sunucu = uzaktaki bir bilgisayar. Ne yapacaksan (dosya, program, servis, güvenlik duvarı) komutla yaparsın; her şey bir dosyada ya da bir serviste durur. "Kim, nerede, hangi yetkiyle" sorusu her komutta geçerli.

## Sıfırdan: sunucu ve ağın temeli

### Sunucu nedir, VPS nedir?
**Ne işe yarar:** Sunucu, kapanmadan çalışan ve ağdan gelen isteklere cevap veren bir bilgisayardır. Fiziksel olarak senin bilgisayarından farkı yoktur: işlemci, bellek, disk, ağ kartı. Fark kullanımdadır: ekranı ve klavyesi yoktur, ona ağ üzerinden bağlanırsın; günde 24 saat açıktır; sabit bir IP adresi vardır. VPS (Virtual Private Server, sanal özel sunucu): bir veri merkezindeki büyük bir makinenin sanallaştırma ile bölünmüş bir parçası. Sana ayrılan işlemci, bellek ve diskle kendi işletim sistemin (genelde Ubuntu Linux) çalışır; içinde yönetici (root) sensin.
**Karşılaştırma:** Kendi bilgisayarın: kapanır, IP'si değişir, evde modem arkasında
VPS: hep açık, sabit IP, aylık birkaç dolar, yönetimi sende
Paylaşımlı hosting: ucuz ama yalnız PHP ve dosya; Docker, kendi servisin yok
Sunucusuz (Workers): sunucu yok, kod istek gelince çalışır; uzun süren iş ve kalıcı bağlantı zor
**Senin projelerinde:** Emanet, Diyalog, ortak ölçüm servisi ve PostgreSQL tek bir VPS'te Docker kaplarında çalışıyor; statik ve Workers projeleri Cloudflare'de.
**Anahtar:** hep açık bilgisayar, sanal parça, root sende, sabit IP

### IP adresi, port ve alan adı
**Ne işe yarar:** İnternetteki her makinenin bir adresi vardır: IP (ör. `203.0.113.10`; IPv6'da `2001:db8::1` gibi daha uzun). Bir makinede birden çok servis çalışır; hangisine gideceğini **port** numarası söyler: 22 SSH, 80 HTTP, 443 HTTPS, 5432 PostgreSQL. Adres + port = kapı numarası olan bina gibi. İnsanlar sayı ezberlemesin diye **alan adı** (ysfdurak.com) kullanılır; DNS bu adı IP'ye çevirir.
**Akış:** Tarayıcıya emanet.ysfdurak.com yazılır → DNS sorgusu: bu adın IP'si ne → cevap IP gelir → tarayıcı o IP'nin 443 portuna bağlanır → TLS ile şifreli kanal kurulur → HTTP isteği gönderilir → sunucudaki ters vekil isteği doğru kaba iletir
**Sayılar:** SSH = 22; HTTP = 80; HTTPS = 443; PostgreSQL = 5432; Yerel geliştirme = 3000-8000 (alışkanlık)
**Dikkat:** Bir portun "açık" olması, internetten herkesin o servise ulaşabilmesi demektir. Veritabanı portu (5432) asla dışarı açılmaz; yalnız 22, 80, 443 açık kalır.
**Anahtar:** IP makinenin adresi, port servisin kapısı, DNS ad→IP, 5432 dışarı kapalı

### localhost, 127.0.0.1 ve 0.0.0.0
**Ne işe yarar:** `localhost` (127.0.0.1) makinenin kendisi demektir: oradan gelen istek dışarı çıkmaz. Bir program `127.0.0.1:8000`'de dinliyorsa yalnız aynı makineden ulaşılır; `0.0.0.0:8000`'de dinliyorsa bütün ağ kartlarından, yani internetten de ulaşılabilir.
**Ne zaman:** Sunucuda bir servisi yalnız ters vekil (Caddy) üzerinden yayınlamak istiyorsan servisi 127.0.0.1'e ya da Docker iç ağına bağlarsın; dışarı yalnız Caddy açılır.
**Senaryo:** Kendi bilgisayarında `localhost:3000` açılıyor ama telefondan aynı ağdaki IP ile açılmıyor. Neden? → Program 127.0.0.1'de dinliyor; telefon için 0.0.0.0'da dinlemeli (ör. `--host 0.0.0.0`) ve bilgisayarın güvenlik duvarı izin vermeli.
**Anahtar:** 127.0.0.1 yalnız ben, 0.0.0.0 her yer, iç servis içeride kalır

### HTTPS ve sertifika
**Ne işe yarar:** HTTP düz metindir: aradaki herkes (kafe Wi-Fi'ı, internet sağlayıcısı) okuyabilir ve değiştirebilir. HTTPS aynı HTTP'nin TLS ile şifrelenmiş hâlidir. Sertifika, "bu alan adı gerçekten bu sunucunun" diye güvenilir bir kurumun (Let's Encrypt, Cloudflare) imzaladığı belgedir; tarayıcıdaki kilit simgesi bunu doğrular.
**Akış:** Tarayıcı bağlanır → sunucu sertifikasını gönderir → tarayıcı imzayı ve alan adını doğrular → ikisi ortak bir oturum anahtarı üzerinde anlaşır → bundan sonra her şey şifreli
**Senin projelerinde:** Ziyaretçi → Cloudflare arası Cloudflare'in sertifikası; Cloudflare → VPS arası Caddy'nin aldığı sertifika (Full strict). Sertifikalar kendiliğinden yenilenir.
**Anahtar:** TLS şifreleme, sertifika kimlik kanıtı, Let's Encrypt, otomatik yenileme

### Linux dosya sistemi: nerede ne var?
**Ne işe yarar:** Linux'ta her şey tek bir kökten (`/`) dallanır; Windows'taki C:, D: yoktur.
**Ağaç:** / (kök)
- /home/kullanıcı: senin dosyaların (Windows'taki Belgeler)
- /root: yönetici kullanıcının evi
- /etc: ayar dosyaları (ssh, caddy, cron, ufw)
- /var/log: günlük kayıtları
- /var/lib/docker: Docker imajları ve birimleri
- /opt ve /srv: kurulan uygulamalar, projeler
- /tmp: geçici dosyalar, yeniden başlatınca silinir
- /usr/bin: programlar
**Nasıl:**
```bash
pwd                 # neredeyim
ls -la              # gizli dosyalar dahil listele
cd /etc/caddy       # klasöre gir
cat Caddyfile       # dosyayı göster
nano Caddyfile      # düzenle (Ctrl+O kaydet, Ctrl+X çık)
```
**Dikkat:** Linux büyük-küçük harfe duyarlıdır: `Dosya.txt` ile `dosya.txt` iki ayrı dosyadır. Gizli dosyalar nokta ile başlar (`.env`, `.ssh`).
**Anahtar:** tek kök /, /etc ayar, /var/log kayıt, büyük-küçük harf duyarlı

### Kullanıcı, root ve sudo
**Ne işe yarar:** Linux çok kullanıcılıdır. `root` her şeyi yapabilir (silmek, ayar değiştirmek). Günlük işte normal kullanıcıyla çalışılır; yönetici işi gerektiğinde komutun başına `sudo` yazılır ("yönetici olarak yap"). Böylece bir hata ya da ele geçirilen hesap her şeyi bozamaz.
**Nasıl:**
```bash
whoami                      # hangi kullanıcıyım
sudo apt update             # yönetici yetkisiyle
sudo adduser deploy         # yeni kullanıcı
sudo usermod -aG docker deploy  # docker grubuna ekle
```
**Dikkat:** `docker` grubundaki kullanıcı pratikte root'tur (kapla diske erişebilir). Gruba yalnız güvendiğin hesabı ekle.
**Anahtar:** root her şey, sudo geçici yetki, docker grubu = root

### Kabuk (shell) ve komut satırı mantığı
**Ne işe yarar:** Sunucuda fare yoktur; her iş komutla yapılır. Kabuk (bash) yazdığın komutu çalıştıran programdır. Komutun biçimi: `program -seçenek argüman`. Komutlar birbirine bağlanabilir.
**Nasıl:**
```bash
ls -l /var/log                  # program, seçenek, argüman
journalctl -u caddy | tail -50  # | : birinin çıktısı diğerinin girdisi
echo "not" > dosya.txt          # > : dosyaya yaz (üzerine)
echo "not" >> dosya.txt         # >> : sonuna ekle
komut1 && komut2                # 1 başarılıysa 2'yi çalıştır
man ls                          # yardım; çıkmak için q
```
**Dikkat:** Tab tuşu adları tamamlar; yukarı ok önceki komutu getirir; Ctrl+C çalışan komutu durdurur; Ctrl+R geçmişte arar.
**Anahtar:** program seçenek argüman, boru |, > ve >>, &&, Tab tamamlar

### İşlem (process) ve servis farkı
**Ne işe yarar:** Çalışan her program bir işlemdir; numarası (PID) vardır. Terminalden başlattığın program, terminali kapatınca durur. **Servis** ise sistemin arka planda yönettiği, açılışta başlayan ve çökünce yeniden başlatılan programdır (systemd yönetir). Docker kapları da Docker servisinin yönettiği işlemlerdir.
**Nasıl:**
```bash
ps aux | grep caddy     # işlemi bul
top                     # canlı işlem listesi (q ile çık)
systemctl status docker # servis durumu
```
**Anahtar:** PID, terminal kapanınca durur, servis systemd ile yaşar

## Bağlanma

### SSH ile bağlanmak (Windows PowerShell'den)
**Nerede:** Kendi bilgisayarında PowerShell; Windows 10/11'de `ssh` yerleşik gelir
**Ne işe yarar:** Sunucuya şifreli bir uçbirim açar; yazdığın komutlar sunucuda çalışır. Çıkmak için `exit`.
**Nasıl:**
```powershell
ssh yusuf@SUNUCU_IP          # uzun yol
ssh ysf                      # ~/.ssh/config'teki kısaltmayla
ssh ysf "uptime"             # bağlanmadan tek komut çalıştır, sonucu getir
```
**Senin projelerinde:** Sunucuya yalnız anahtarla `yusuf` kullanıcısı girer; şifreyle ve root ile giriş kapalı. `ssh ysf` kısaltması `C:\Users\<ad>\.ssh\config` dosyasında tanımlı.
**Dikkat:** İlk bağlanışta "authenticity of host" sorusu gelir; sunucunun parmak izini kabul edersin. Sunucu yeniden kurulursa bu iz değişir ve SSH uyarır: `ssh-keygen -R SUNUCU_IP` ile eski izi silersin.
**Akış:** PowerShell'de ssh ysf → ~/.ssh/config'te ysf = IP + kullanıcı + anahtar → sunucu genel anahtarı authorized_keys'te arar → eşleşirse uçbirim açılır → komutlar sunucuda çalışır → exit
**Anahtar:** ssh, kullanıcı@IP, config kısaltması, exit

### SSH anahtarı üretmek ve sunucuya koymak
**Nerede:** PowerShell; anahtarlar `C:\Users\<ad>\.ssh\` içinde
**Ne işe yarar:** Şifre yerine anahtar çifti: özel anahtar (`id_ed25519`) bilgisayarında kalır, genel anahtar (`id_ed25519.pub`) sunucudaki `~/.ssh/authorized_keys` dosyasına eklenir. Şifre tahmin edilemez çünkü şifre yok.
**Nasıl:**
```powershell
ssh-keygen -t ed25519 -C "yusuf-dizustu"
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh ysf "cat >> ~/.ssh/authorized_keys"
```
**Ne zaman:** Yeni bilgisayardan bağlanacaksan; her cihaza ayrı anahtar (kaybolanı tek başına iptal edebilmek için).
**Dikkat:** Özel anahtarı kimseyle paylaşma, e-postayla gönderme. Anahtara parola (passphrase) koymak çalınırsa ikinci kilit olur.
**Anahtar:** ed25519, özel ve genel anahtar, authorized_keys, cihaz başına anahtar

### ~/.ssh/config: kısaltma dosyası
**Nerede:** `C:\Users\<ad>\.ssh\config` (uzantısız)
**Ne işe yarar:** Uzun bağlantı bilgisini bir ada bağlar.
**Nasıl:**
```text
Host ysf
    HostName SUNUCU_IP
    User yusuf
    IdentityFile ~/.ssh/id_ed25519
```
**Anahtar:** Host, HostName, User, IdentityFile

### Dosya taşımak: scp ve rsync
**Nerede:** PowerShell (scp) ya da Linux/Git Bash (rsync)
**Ne işe yarar:** Bilgisayarla sunucu arasında dosya kopyalar. scp basit kopya; rsync yalnız değişeni gönderir, yarıda kalanı sürdürür.
**Nasıl:**
```powershell
scp .\rapor.xlsx ysf:~/gelen/            # bilgisayardan sunucuya
scp ysf:~/yedek/pusula.db .\             # sunucudan bilgisayara
```
**Ne zaman:** Yedeği indirmek, tek seferlik veri dosyası göndermek. Kod için scp kullanılmaz: kod git ile gelir (sunucuda `git pull`).
**Anahtar:** scp, rsync, kod git ile gelir

### Sunucuya bağlanamıyorsam
**Nerede:** PowerShell ve sağlayıcının paneli
**Ne işe yarar:** Sorunun ağda mı, sunucuda mı, anahtarda mı olduğunu ayırmak.
**Nasıl:**
```powershell
Test-NetConnection SUNUCU_IP -Port 22    # TcpTestSucceeded True mu?
ssh -v ysf                               # ayrıntılı: hangi anahtar denendi, nerede durdu
```
**Senaryo:** `ssh ysf` zaman aşımına uğruyor, siteler de açılmıyor. Ne yaparsın? → Önce sunucunun kendisi mi düştü bak: sağlayıcı panelinde (Contabo) durum ve konsol. Panelde açıksa konsoldan (VNC) gir, `sudo ufw status` ve `systemctl status ssh` ile güvenlik duvarına ve SSH servisine bak. Panelde kapalıysa yeniden başlat; sonra `journalctl -b -1` ile önceki açılışın son kayıtlarını oku.
**Senin projelerinde:** Contabo panelinde VNC konsolu var; SSH kapansa bile oradan girilir.
**Anahtar:** Test-NetConnection, ssh -v, panel konsolu, ufw

## Günlük işler

### Sistemi güncellemek (apt)
**Nerede:** Sunucuda, sudo ile
**Ne işe yarar:** Ubuntu'nun paket yöneticisi: işletim sistemi ve programların güvenlik yamalarını kurar.
**Nasıl:**
```bash
sudo apt update            # paket listesini tazele
sudo apt upgrade -y        # kurulu paketleri güncelle
sudo apt autoremove -y     # artık gereksiz paketleri sil
cat /var/run/reboot-required 2>/dev/null && sudo reboot   # çekirdek güncellendiyse yeniden başlat
```
PowerShell'den tek satırda:
```powershell
ssh ysf "sudo apt update && sudo apt upgrade -y"
```
**Ne zaman:** Ayda bir elle; güvenlik yamaları zaten otomatik gelir (unattended-upgrades).
**Dikkat:** Yeniden başlatma bütün siteleri birkaç dakika kapatır; Docker kapları `restart: unless-stopped` ise kendiliğinden geri gelir. Yoğun saatte yapma.
**Senin projelerinde:** `ilk-kurulum.sh` otomatik güvenlik güncellemelerini açtı.
**Anahtar:** apt update, apt upgrade, reboot-required, unattended-upgrades

### Projeyi sunucuda güncellemek
**Nerede:** PowerShell'den tek komut ya da sunucuda
**Ne işe yarar:** Yeni kodu GitHub'dan çekip uygulamayı yeniden derler ve başlatır. 21 Aralık 2026'dan beri bunu `ysf-guncelle` kendisi yapar (aşağıda); elle yol bakımda ve ilk kurulumda kullanılır. Genel kalıp: kodu çek → imajı yeniden derle (ya da yeni imajı indir) → kabı yeniden başlat → sağlığına bak.
**Nasıl:**
```powershell
# Senin sunucunda: kurulum betiği hem ilk kurulum hem güncellemedir (tekrar çalıştırmak güvenli)
ssh ysf "cd ~/ysfdurak.com && git pull -q && bash sunucu/kurulum-emanet.sh"
```
Elle aynı iş:
```bash
cd ~/emanet && git pull
cd deploy && sudo docker compose -f docker-compose.ortak.yml up -d --build
sudo docker logs --tail 20 emanet
curl -fsS https://emanet.ysfdurak.com/healthz
```
**Dikkat:** Veritabanı biçimi değişen bir güncellemeden önce yedek al. `.env` dosyasına betikler dokunmaz; yeni ayar gelirse `.env.example`'a bakıp elle eklersin.
**Senaryo:** Güncellemeden sonra site 502 veriyor. Sırayla neye bakarsın? → `sudo docker ps` (kap ayakta mı, yeniden başlayıp duruyor mu), `sudo docker logs --tail 50 <kap>` (açılış hatası: eksik ayar, veritabanı), kap ayaktaysa Caddy'nin onu bulup bulamadığı (aynı ağda mı, adı doğru mu). Hızlı geri dönüş: `git checkout <önceki commit>` ve yeniden derle.
**Akış:** git pull (yeni kod) → docker compose up -d --build (yeni imaj, kap yeniden oluşur) → docker logs (açılış hatası var mı) → curl /healthz (200 mü) → sorun varsa önceki commit'e dön ve yeniden derle
**Anahtar:** git pull, up -d --build, docker logs, healthz

### Kendiliğinden güncelleme (ysf-guncelle)
**Nerede:** `/usr/local/bin/ysf-guncelle` (kaynağı `sunucu/guncelle/guncelle.py`), liste `sunucu/guncelle/projeler.txt`, cron `/etc/cron.d/ysf-guncelle`, kurulum `bash ~/ysfdurak.com/sunucu/kurulum-guncelle.sh`
**Ne işe yarar:** PR birleşince elle `kurulum-<proje>.sh` çalıştırma işini sunucu kendisi yapar. 5 dakikada bir GitHub'da yeni commit var mı bakar; testleri yeşilse projenin kendi kurulum betiğini çalıştırır, kabın Docker sağlık denetimi `healthy` olmazsa eski imaja döner ve telefona haber verir.
**Senin projelerinde:** 21 Aralık 2026'da "manueli bırakalım" kararıyla geldi; pilotlar dahil 11 VPS servisi (Arıza, Nabız Analiz, Nabız, Destek, Diyalog, Emanet, Kalkan, Pusula, Termin, Zimmet, ölçüm). Tetikçinin GitHub anahtarını ve nöbetçinin ntfy konusunu kullanır; yeni anahtar ya da açık port yok.
**Nasıl:**
```bash
sudo ysf-guncelle durum          # her projenin kurulu sürümü ve son sonuç
sudo ysf-guncelle simdi destek   # beklemeden kur (test sonucuna bakmaz)
sudo ysf-guncelle durdur         # bakım yaparken kendiliğinden kurulumu durdur; açmak: devam
sudo tail -50 /var/lib/ysf-guncelle/kayit/<proje>-<zaman>.log   # bir kurulumun tam çıktısı
```
**Neden böyle:**
- *Çekme, itme değil:* GitHub Actions SSH ile sunucuya bağlanıp kurabilirdi. Ama SSH anahtarı GitHub'a konurdu; depoya ya da bir iş akışına sızan biri sunucuda komut çalıştırırdı. Sunucunun kendisinin bakması dışarıya hiçbir kapı açmaz. Bedeli: en çok 5 dakika gecikme.
- *Test kapısı:* Commit bir PR'dan geldiyse PR'ın testleri, doğrudan main'e geldiyse main koşusu yeşil olmalı. PR zaten yeşilken birleştiği için çoğu zaman beklemeden kurulur. Paket, sürüm ve durum iş akışları beklenmez (kurulumla ilgisi yok, uzun sürer).
- *Aynı betik:* Elle ne yapılıyorsa otomatik de onu yapar (`kurulum-<proje>.sh`, yusuf olarak). İki ayrı yol olsaydı biri eskirdi.
- *Geri dönüş imajla, git'le değil:* Kurulumdan önce kabın imaj kimliği not edilir; yeni kap sağlıksızsa eski imaj kabın imaj adına geri etiketlenip `up -d --no-build` ile başlatılır. Derleme gerekmediği için saniyeler sürer ve depo dalına dokunulmaz.
- *Altyapıda durur:* Bozuk bir Caddyfile bütün siteleri düşürür. Bu yüzden Caddy'ye tek betik dokunur: `sunucu/caddy-kur.sh` önce `caddy validate` ile doğrular, sonra kurar ve kurduğu sürümü yazar. Proje betikleri siteyi çekmez, Caddy'yi yeniden başlatmaz. `sunucu/altyapi/` değiştiyse (ya da çekilmiş ama kurulmamışsa) bütün kurulumlar durur, telefona "altyapıyı elle kur" gelir. *Eskiden neden yetmiyordu:* kural vardı ama her proje betiği son adımda siteyi çekip Caddy'yi yeniden başlatıyordu; derleme sırasında birleşen Caddyfile kuralın arkasından dolaşıyordu (24 Aralık 2026).
- *Kendini de günceller, önce dener (22 Aralık 2026):* `sunucu/guncelle/` değişince yeni sürüm bir kenarda `sinama` ile açılır (liste okunuyor mu, kurulum betikleri var mı). Geçerse eskisi `/var/lib/ysf-guncelle/yedek/`e alınıp yerine konur; ilk turu hata verirse kendiliğinden eskiye döner ve o sürüm bir daha denenmez. Neden yalnız kendini denemekle yetinmiyor da yedek tutuyor? Çünkü bozuk bir güncelleyici bundan sonraki bütün kurulumları sessizce durdururdu; onu düzeltecek başka bir otomatik yol yok. Sudo ve cron satırı (`kurulum-guncelle.sh`) yine elle kurulur.
- *İlk kurulum elle:* Diyalog ve Pusula ilk kurulumda soru sorar, `.env` yazılır. Sunucuda dizini ve kabı olmayan proje atlanır.
- *Önce veri yedeği (24 Aralık 2026):* Yeni sürüm kurulmadan hemen önce o uygulamanın veritabanı `/var/backups/postgres/kurulum-oncesi/` altına kopyalanır (son 5 dosya kalır). Kopya alınamazsa kurulmaz ve haber gelir. Kurulum bozulursa haberde dosyanın yeri yazar.
- *Yalnız testi yeşil olan sürüm:* Betik "dalda ne varsa" değil, testleri geçen commit'i kurar (`YSF_HEDEF`, `sunucu/cek.sh`). Arka arkaya iki birleşmede testi bitmemiş olan canlıya çıkamaz.
- *Haftalık temizlik:* Her güncelleme eski imajı diskte bırakır. Haftada bir, etiketsiz ve 7 günden eski imajlar ile derleme önbelleği silinir; veri birimlerine dokunulmaz.
- *Sessiz durursa:* Son turu 90 dakikadan eskiyse nöbetçi, GitHub'ı bir saat okuyamazsa güncelleyicinin kendisi haber verir.

**Dikkat:** Geri dönüş kodu geri alır, veriyi almaz. Yeni sürüm veritabanı biçimini değiştirip sonra çöktüyse eski imaj yeni biçimli veriyle açılır. Kurulum öncesi kopya bu durum içindir; geri koymak elle yapılır. Şifresiz izin yalnız `docker` içindir (`/etc/sudoers.d/ysf-guncelle`); yusuf zaten docker grubunda olduğundan yeni yetki açılmaz.
**Senaryo:** Destek'e birleşen PR'dan sonra telefona "destek kurulamadı, eski sürüme dönüldü" geldi. Ne yaparsın? → Site eski sürümle çalışıyor, acele yok. `sudo ysf-guncelle durum` ile nedeni gör (ör. `true unhealthy`), kayıt dosyasının son satırlarına ve `sudo docker logs --tail 50 destek`'e bak. Düzeltme PR'ı birleşince kendiliğinden yeniden denenir; aynı bozuk commit tekrar denenmez. Sence neden tekrar denenmiyor? (İpucu: 5 dakikada bir derlemek, her seferinde siteyi birkaç saniye kesmek.)
**Akış:** cron (5 dk) → ysfdurak.com'u çek (altyapı değiştiyse dur) → her proje: GitHub'daki son commit ≠ sunucudaki → test kapısı yeşil → eski imaj kimliğini not et → `kurulum-<proje>.sh` → `healthy` mi? → evet: haber (düşük öncelik) / hayır: eski imaja dön, commit'i kötü işaretle, haber (yüksek öncelik)
**Anahtar:** ysf-guncelle, çekme tabanlı dağıtım, test kapısı, imajla geri dönüş, durdur/devam

### Servisler: systemctl ve journalctl
**Nerede:** Sunucuda
**Ne işe yarar:** systemd, Linux'ta arka planda çalışan programları (servis) yönetir. `systemctl` başlatır, durdurur, açılışta çalışmaya ayarlar; `journalctl` kayıtlarını gösterir.
**Nasıl:**
```bash
systemctl status docker          # çalışıyor mu, son satırlar
sudo systemctl restart docker    # yeniden başlat
sudo systemctl enable docker     # açılışta başlasın
journalctl -u docker --since "1 hour ago"
journalctl -b -1 -p err          # önceki açılışın hataları
```
**Senin projelerinde:** Uygulamalar systemd servisi değil Docker kabı; systemd'de yalnız Docker, SSH, fail2ban gibi temel servisler var.
**Anahtar:** systemctl status, restart, enable, journalctl -u

### Disk, bellek, işlemci
**Nerede:** Sunucuda
**Ne işe yarar:** Sunucunun nefes alıp almadığını görmek.
**Nasıl:**
```bash
df -h                    # disklerde boş yer
du -sh ~/* | sort -h     # klasör boyutları
free -h                  # bellek ve swap
htop                     # canlı işlemci ve bellek (q ile çık)
sudo docker system df    # Docker'ın kapladığı yer
```
**Senaryo:** Disk %95 doldu. Önce nereye bakarsın? → `sudo docker system df` (eski imajlar ve derleme önbelleği en sık suçlu; `sudo docker image prune` ile kullanılmayan imajlar silinir), sonra kayıt dosyaları (`/var/log`, Docker kayıtları) ve yedek klasörü. Kap kayıtlarına boyut sınırı konmadıysa sınır koy.
**Senin projelerinde:** Docker kayıtlarına sınır `kayit-siniri.sh` ile kondu; yedekler sunucuda 7 gün tutuluyor.
**Karşılaştırma:** Disk: df -h; du -sh ~/* | sort -h; docker system df
Bellek: free -h; docker stats --no-stream
İşlemci: htop; uptime (yük ortalaması)
Kayıt: journalctl -p err; docker logs --tail
**Anahtar:** df -h, free -h, htop, docker system df

### Dosya izinleri ve sahiplik
**Nerede:** `ls -l` çıktısındaki `-rw-r--r--` sütunu
**Ne işe yarar:** Her dosyanın sahibi, grubu ve üç izin kümesi (sahip, grup, diğerleri) vardır: r okuma, w yazma, x çalıştırma. `chmod` izni, `chown` sahibi değiştirir.
**Nasıl:**
```bash
ls -l .env               # -rw------- yalnız sahibi okur/yazar
chmod 600 .env           # gizli dosya: yalnız sahibi
chmod +x betik.sh        # çalıştırılabilir yap
umask 077                # bundan sonra açılan dosyalar yalnız sahibine
```
**Senin projelerinde:** `.env` dosyaları `umask 077` ile açılıyor; yedekleri yalnız root okur.
**Dikkat:** "Çalışmıyor, chmod 777 yapayım" yapma: herkese yazma izni verir.
**Anahtar:** rwx, chmod 600, chown, umask 077

### Zamanlanmış görev: cron
**Nerede:** `/etc/cron.d/<ad>` ya da `crontab -e`
**Ne işe yarar:** Komutu belli saatte çalıştırır. Beş alan: dakika saat gün ay haftanın-günü.
**Nasıl:**
```text
30 3 * * * root /usr/local/bin/ysf-yedek >> /var/log/ysf-yedek.log 2>&1
```
**Senin projelerinde:** Gece yedeği 03:30'da (sunucu saati İstanbul). GitHub Actions'taki cron ise UTC'dir.
**Alternatifler:** systemd timer (kaçırılan çalışmayı sonradan yapabilir, kaydı journalctl'de); GitHub Actions zamanlaması (sunucu dışından, ör. yük testi).
**Anahtar:** beş alan, /etc/cron.d, saat dilimi, systemd timer

## Güvenlik ve dayanıklılık

### İlk saatte sertleştirme
**Nerede:** Yeni sunucuda, root olarak bir kez
**Ne işe yarar:** İnternete açık her sunucu dakikalar içinde taranır. Temel önlemler: sudo yetkili normal kullanıcı, anahtarla giriş, root ve şifre girişini kapatma, güvenlik duvarı, otomatik güvenlik güncellemeleri, fail2ban, swap.
**Nasıl:**
```bash
ssh root@SUNUCU_IP
curl -fsSL https://raw.githubusercontent.com/ysfdurak/ysfdurak.com/main/sunucu/ilk-kurulum.sh -o ilk-kurulum.sh
less ilk-kurulum.sh      # önce oku, q ile çık
bash ilk-kurulum.sh
```
**Senin projelerinde:** `sunucu/ilk-kurulum.sh` bu adımları sırayla yapar; sonra `kurulum-2-docker.sh` ve `kurulum-3-veritabani.sh`.
**Dikkat:** İnternetten indirilen betiği okumadan `curl ... | bash` ile çalıştırma.
**Akış:** root ile ilk giriş → sudo yetkili kullanıcı aç → anahtarla giriş → root ve parola girişini kapat → ufw: yalnız 22, 80, 443 → otomatik güvenlik güncellemeleri → fail2ban → swap → Docker kurulumu
**Anahtar:** sudo kullanıcı, root kapalı, ufw, fail2ban, swap

### Güvenlik duvarı: ufw ve Docker istisnası
**Nerede:** `sudo ufw status`
**Ne işe yarar:** Hangi portların dışarıdan açık olduğunu belirler. Web sunucusu için yalnız 22 (SSH), 80, 443.
**Nasıl:**
```bash
sudo ufw allow 22/tcp && sudo ufw allow 80,443/tcp && sudo ufw enable
sudo ufw status numbered
```
**Dikkat:** Docker, yayınladığı portlar için ufw'yi atlar (kendi iptables kurallarını yazar). Bu yüzden kapların portu dışarı yayınlanmaz; Docker portları `DOCKER-USER` zincirinde süzülür.
**Senin projelerinde:** 80/443 yalnız Cloudflare IP'lerine açık (`sunucu/cloudflare-kaynak.sh`); uygulama kapları port yayınlamaz, yalnız Caddy dinler.
**Anahtar:** 22 80 443, ufw enable, Docker ufw'yi atlar, DOCKER-USER

### fail2ban
**Nerede:** `sudo fail2ban-client status sshd`
**Ne işe yarar:** Kayıtlarda çok sayıda başarısız giriş deneyen IP'yi bir süre engeller.
**Nasıl:**
```bash
sudo fail2ban-client status sshd                # engellenen IP'ler
sudo fail2ban-client set sshd unbanip 1.2.3.4   # kendini kilitlediysen
```
**Anahtar:** başarısız giriş, geçici engel, unbanip

### Ters vekil (reverse proxy): Caddy
**Nerede:** `sunucu/altyapi/Caddyfile`; kap adı `caddy`
**Ne işe yarar:** Tek kapı: 80 ve 443'ü dinler, alan adına göre isteği doğru uygulamaya iletir, HTTPS sertifikasını kendi alır ve yeniler, güvenlik başlıklarını ekler. Uygulamalar dışarıya hiç açılmaz.
**Nasıl:**
```text
emanet.ysfdurak.com {
    import uygulama emanet:8000
}
```
```bash
cd ~/ysfdurak.com && git pull && bash sunucu/caddy-kur.sh     # önce doğrular; değişmediyse dokunmaz
sudo docker logs --tail 30 caddy
```
**Alternatifler:** Nginx (en yaygın, ama sertifika için ayrı araç ve daha uzun ayar), Traefik (Docker etiketlerinden kendisi bulur; büyük kurulumda pratik, küçükte karmaşık). Caddy kısa ayar ve otomatik HTTPS için seçildi.
**Senin projelerinde:** Sertifika Cloudflare DNS doğrulamasıyla alınıyor (`acme_dns cloudflare`); `trusted_proxies` yalnız Cloudflare aralıklarından gelen `CF-Connecting-IP`'ye güveniyor.
**Ağaç:** İnternet (443)
- Cloudflare (proxy, WAF)
  - Caddy (tek kapı, HTTPS, başlıklar)
    - emanet.ysfdurak.com → emanet:8000
    - pusula.ysfdurak.com → pusula:3000
    - nabiz.ysfdurak.com → nabiz:8000
    - … her proje kendi kabında, port dışarı açık değil
**Anahtar:** tek kapı, alan adına göre yönlendirme, otomatik HTTPS, reverse_proxy

### Yedek: 3-2-1 kuralı
**Nerede:** Sunucudaki yedek betiği ve uzak depolama
**Ne işe yarar:** 3 kopya, 2 farklı ortam, 1 tanesi başka yerde. Yedek alınmadıysa veri yok sayılır; geri yüklemesi denenmediyse yedek yok sayılır.
**Nasıl:**
```bash
sudo ysf-yedek                         # elle yedek
tail -50 /var/log/ysf-yedek.log        # son yedeğin sonucu
```
**Senin projelerinde:** Gece 03:30'da veritabanları ve SQLite dosyaları R2'ye şifreli (rclone crypt) gider; sunucuda 7 gün, R2'de 30 gün. Şifre parola yöneticisinde.
**Senaryo:** Bir kullanıcı "dün öğleden sonra girdiğim kayıtlar yok" diyor. Ne yaparsın? → Önce gerçekten silinme mi, görünürlük mü (filtre, yetki) ayır. Silinmişse önceki gecenin yedeğini ayrı bir yere aç (canlının üzerine değil), eksik kayıtları bul, yalnız onları geri taşı. Gece yedeğinden sonra girilenler yedekte yoktur; bunu kullanıcıya açıkça söyle.
**Anahtar:** 3-2-1, geri yükleme denemesi, şifreli, R2

### Sağlayıcı paneli
**Nerede:** Contabo müşteri paneli → VPS
**Ne işe yarar:** Sunucunun fişi: yeniden başlatma, VNC konsolu (SSH çalışmazken giriş), anlık görüntü (snapshot), yeniden kurulum, ters DNS, fatura.
**Ne zaman:** SSH kapandığında, riskli bir işlemden önce anlık görüntü almak için.
**Dikkat:** "Reinstall" diski siler. Anlık görüntü yedeğin yerine geçmez: aynı sağlayıcıda durur.
**Anahtar:** VNC konsolu, snapshot, reinstall siler

## Kavramlar

### VPS mi, paylaşımlı hosting mi, sunucusuz mu?
**Nerede:** Mimari karar
**Ne işe yarar:** Paylaşımlı hosting ucuz ama kısıtlı (yalnız PHP gibi hazır ortamlar). VPS tam kontrol: istediğin dili, veritabanını, arka plan işini çalıştırırsın, bakımı sende. Sunucusuz (Cloudflare Workers, Vercel) bakım istemez, kullanım kadar ödenir, ama uzun süren iş, büyük bellek ve kalıcı bağlantı sınırlıdır.
**Ne zaman:** Kalıcı veri, giriş, sürekli çalışan arka plan işi, Python kütüphaneleri (scikit-learn) gerekiyorsa VPS; çoğu iş tarayıcıda dönüyorsa statik; istek-cevap ağırlıklı ve küçük veriyse Workers.
**Senin projelerinde:** Emanet (Python + scikit-learn, model eğitimi), Pusula, Nabız VPS'te; İvme ve Measure Sieve Cloudflare'de; Kesit uygulamaları statik.
**Karşılaştırma:** Statik: maliyet yok; bakım yok; veri tarayıcıda; giriş ve ortak veri yok
Sunucusuz (Workers): yönetim yok; kendiliğinden ölçek; kısa işlem; Python sınırlı
VPS: tam kontrol; arka plan işi ve ağır kütüphane; bakım ve güvenlik sende; sabit aylık ücret
Masaüstü: yerel dosya ve Office; internetsiz; kurulum ve güncelleme dağıtımı
**Anahtar:** tam kontrol, bakım sende, sunucusuz sınırlar, statik

### Ortam değişkenleri ve .env
**Nerede:** Proje klasöründe `.env`; örneği `.env.example`
**Ne işe yarar:** Kodu değiştirmeden ayar vermek: veritabanı adresi, gizli anahtarlar, demo modu. Kod depoya girer, `.env` girmez.
**Nasıl:**
```bash
cat .env.example                 # hangi ayarlar var
grep MCP ~/emanet/.env           # tek ayarı görmek
nano .env                        # düzenle (Ctrl+O kaydet, Ctrl+X çık)
```
**Anahtar:** ayar koddan ayrı, .env depoya girmez, .env.example

## Komut komut: sunucuda gerçekte ne var (Aralık 2026)

Bu bölüm sunucudan 7 Aralık 2026'da salt okuyan bir betikle (`bilgi-vps.ps1`, PowerShell'den `ssh ysf 'bash -s'`) alınan değerleri komut komut anlatır. sudo parolası gerektiren üç okuma yapılamadı; onlar "sudo ile bak" diye ayrıca yazıldı. Bulgular önerileriyle birlikte; hiçbiri sorulmadan değiştirilmedi.

### Sistem ve kaynaklar: lsb_release, uptime, nproc, free, df
**Nerede:** Sunucu (ssh ysf)
**Ne işe yarar:** Beş komut sunucunun kimliğini ve ne kadar dolu olduğunu söyler. load average son 1, 5 ve 15 dakikadaki ortalama iş kuyruğudur; çekirdek sayısının altında kalması rahat demektir.
**Nasıl:**
```bash
lsb_release -ds; uname -r      # işletim sistemi ve çekirdek
uptime                         # ne zamandır açık, yük ortalaması
nproc; free -h; df -h /        # çekirdek, bellek, disk
```
**Sayılar:** Sistem = Ubuntu 26.04.1 LTS, çekirdek 7.0.0-44; Açık kalma = 8 gün 22 saat; Yük = 1,40 / 0,86 / 0,94 (6 çekirdekte rahat); Bellek = 11 GiB, 2,4 kullanılan, 9,2 kullanılabilir; Takas = 2 GiB, 663 MiB kullanılmış; Disk = 193 GB, %12 dolu (171 GB boş)
**Dikkat:** Bellek boşken takasın 663 MiB kullanılmış olması tek başına sorun değildir: çekirdek uzun süre dokunulmayan sayfaları takasa atar. Sorun, takas kullanımı sürekli artıyorsa ya da `vmstat 1` çıktısında si/so sütunları sürekli sıfırdan büyükse başlar.
**Anahtar:** lsb_release, uptime, load average, free -h, df -h, takas

### Servisler: systemctl is-active / is-enabled
**Nerede:** Sunucu
**Ne işe yarar:** `is-active` servisin şu an çalışıp çalışmadığını, `is-enabled` açılışta kendiliğinden başlayıp başlamayacağını söyler.
**Nasıl:**
```bash
for s in ssh docker unattended-upgrades fail2ban cron; do
  echo "$s $(systemctl is-active $s) $(systemctl is-enabled $s)"; done
```
**Ağaç:** Bizdeki servisler
- ssh [active, disabled]: "disabled" endişe verici görünür ama değil. Ubuntu 24.04'ten beri ssh soket etkinleştirmesiyle çalışır: `ssh.socket` 22. portu dinler, bağlantı gelince servisi başlatır
- docker [active, enabled]
- unattended-upgrades [active, enabled]: güvenlik güncellemeleri kendiliğinden kurulur (`APT::Periodic::Unattended-Upgrade "1"`)
- fail2ban [active, enabled]: tekrarlanan hatalı girişleri yasaklar
- cron [active, enabled]
**Anahtar:** is-active, is-enabled, ssh.socket, unattended-upgrades, fail2ban

### Güncellemeler ve yeniden başlatma
**Nerede:** Sunucu
**Ne işe yarar:** Bekleyen paket sayısını ve çekirdek güncellemesinden sonra yeniden başlatma gerekip gerekmediğini gösterir.
**Nasıl:**
```bash
apt list --upgradable 2>/dev/null | tail -n +2 | wc -l     # bekleyen paket sayısı
[ -f /var/run/reboot-required ] && echo gerekli || echo hayir
sudo apt update && sudo apt upgrade -y                     # elle güncelleme (sudo parolası ister)
```
**Sayılar:** Bekleyen paket = 24; Yeniden başlatma = gerekmiyor
**Dikkat:** unattended-upgrades yalnız güvenlik kaynağını kurar; geri kalanını elle kurmak gerekir. 7 Aralık'ta 23 paketten 19'u `apt-get upgrade` ile kuruldu (Docker dahil; kaplar kısa süre yeniden başlayıp kendiliğinden geldi). Kalan 4'ü yeni çekirdek (7.0.0-44 → 7.0.0-48): `apt-get upgrade` yeni paket kurmadığı için çekirdeği bilerek bekletir. Onu `sudo apt full-upgrade` kurar ve ardından `sudo reboot` gerekir. Aynı gün öğleden sonra yapıldı: 4 paket güncellendi, 8 yeni paket kuruldu; sunucu 66 saniyede geri geldi, çekirdek 7.0.0-48, 13 kap çalışıyor (12'si sağlık denetimli ve sağlıklı; Caddy'nin denetimi yok), beş VPS sitesi 200 verdi, bekleyen paket 0. Ardından `sudo apt autoremove` en eski çekirdeği (7.0.0-38) ve artık gerekmeyen 12 paketi kaldırdı; /boot'ta çalışan 48 ve yedek 44 kaldı. Kayıt klasörü `/var/log/unattended-upgrades/` sudo olmadan okunmadı.
**Anahtar:** apt list --upgradable, reboot-required, güvenlik dışı paketler

### Yedek ve zamanlanmış işler: cron
**Nerede:** `/etc/cron.d/` · `/usr/local/bin/ysf-yedek`
**Ne işe yarar:** Kullanıcının kendi crontab'ı ile sistemin `/etc/cron.d/` dosyaları ayrı yerlerdedir. Bizim yedek işi sistem tarafında, root'a ait.
**Nasıl:**
```bash
crontab -l                      # bizde: no crontab for yusuf
ls /etc/cron.d                  # e2scrub_all, staticroute, ysf-yedek
cat /etc/cron.d/ysf-yedek       # ne zaman çalıştığı
ls -l /usr/local/bin/ysf-yedek  # betik: root'a ait, 2905 bayt, 23 Kasım
```
**Dikkat:** "Son yedek" satırı boş geldi: yedek dosyalarının durduğu yer yusuf kullanıcısıyla okunamadı. Yedeğin gerçekten çalıştığını görmek için `sudo ls -lt <yedek klasörü> | head` bakılmalı.
**Anahtar:** crontab -l, /etc/cron.d, ysf-yedek, root betiği

### Kullanıcı ve yetki: id
**Nerede:** Sunucu
**Ne işe yarar:** `id` kullanıcının hangi gruplarda olduğunu gösterir; grup yetkiyi belirler.
**Ağaç:** yusuf (uid 1001)
- sudo [üye]: parolayla yönetici komutu çalıştırabilir
- docker [üye]: `docker` komutunu sudo olmadan çalıştırır. Docker grubu fiilen root yetkisi demektir; bu grupta yalnız güvendiğin hesap olmalı
- users
**Dikkat:** `last` komutu kurulu değil (Ubuntu 26.04'te ayrı pakette). Son girişleri görmek için `journalctl -u ssh --since "-7d" | grep Accepted` (sudo gerekebilir).
**Anahtar:** id, sudo grubu, docker grubu = root, last yok

### sudo ile bakılması gerekenler
**Nerede:** Sunucu (etkileşimli ssh, parolayı sen yazarsın)
**Ne işe yarar:** Üç önemli ayar yalnız sudo ile okunur. Betik parola sormadığı için bunlar boş kaldı.
**Nasıl:**
```bash
ssh -t ysf
sudo ufw status verbose                       # güvenlik duvarı: açık portlar
sudo sshd -T | grep -Ei 'passwordauth|permitroot|pubkey'   # ssh sertleştirmesi
sudo iptables -L DOCKER-USER -n               # Docker'ın açtığı portlara ek kural
sudo ss -tlnp                                 # hangi süreç hangi portu dinliyor
```
**Ağaç:** Bizde okunan (7 Aralık 2026, adım 5)
- ufw [active; gelen: deny, giden: allow]: yalnız 22, 80 ve 443 açık (IPv4 ve IPv6)
- sshd: port 22, permitrootlogin no, passwordauthentication no, kbdinteractiveauthentication no, pubkeyauthentication yes, maxauthtries 3, allowusers yusuf
- x11forwarding [okunduğunda yes; 7 Aralık'ta no]: sunucuda grafik arayüz yok. `/etc/ssh/sshd_config.d/90-x11-kapali.conf` dosyasına `X11Forwarding no` yazıldı, `sshd -t` denetiminden geçince `systemctl reload ssh` ile yüklendi; geçersiz olsaydı betik dosyayı silip geri alacaktı. Öbür ayarlar değişmedi, yeni bağlantı denendi
- fail2ban [1 hapis: sshd]: o an 0 yasaklı; toplam 7331 hatalı deneme, 509 yasak. Sunucuya sürekli parola denemesi geliyor ve fail2ban bunları kesiyor
- DOCKER-USER [CF-KAYNAK zincirine gidiyor]: Docker'ın açtığı 80 ve 443'e yalnız Cloudflare adreslerinden gelen istek geçer; sunucunun adresini bilen biri Cloudflare'i atlayıp doğrudan bağlanamaz
- Dinleyen portlar: 22 sshd, 80 ve 443 docker-proxy (Caddy), 53 yalnız sunucunun kendi DNS çözücüsü
**Dikkat:** ufw Docker'ın açtığı portları tek başına koruyamaz; Docker kuralları ufw'den önce işler. Bu yüzden asıl koruma DOCKER-USER zinciridir. Bizde bu kural var.
**Anahtar:** ufw status, sshd -T, DOCKER-USER, CF-KAYNAK, fail2ban 509 yasak, ss -tlnp

## Bizim yaptıklarımız: sunucunun hikâyesi

### 1. Sunucuyu seçmek ve ölçerek karar vermek
**Ne işe yarar:** Sunucu Contabo Cloud VPS 6 (6 vCPU, 12 GB RAM, 200 GB SSD, Ubuntu). Büyütme ya da uzun sözleşme önerilmeden önce ölçüldü: `free -h`, `docker stats`, `top`, `uptime` çıktıları RAM'in yaklaşık %15'inin, diskin %8'inin, işlemcinin %1'inin kullanıldığını gösterdi; büyütmeye gerek olmadığına karar verildi. Contabo desteğine sorularak 12 ayın peşin yenilenmesiyle (108 €) fiyatın Aralık 2027'ye kadar sabitlenebildiği, ileride bir üst pakete IP ve veri kaybı olmadan geçilebildiği öğrenildi. Yeni sunucuya taşınmak yılda yaklaşık 16 € kazandıracaktı; taşıma riskine değmedi.
**Sayılar:** RAM kullanımı = %15; Disk = %8; İşlemci = %1; Peşin 12 ay = 108 €
**Anahtar:** önce ölç sonra büyüt, peşin yenileme, taşıma riski

### 2. Kurulum betikleri sırayla
**Ne işe yarar:** Sunucuda elle ayar yapılmadı; her adım depoda bir betik oldu, böylece sunucu bozulursa aynı sırayla yeniden kurulur.
**Akış:** ilk-kurulum.sh: yusuf kullanıcısı, SSH anahtarı ve sertleştirme, ufw, fail2ban, otomatik güvenlik güncellemeleri, swap → kurulum-2-docker.sh: Docker, web ve db ağları, Caddy → kurulum-3-veritabani.sh: PostgreSQL, rclone, gece yedeği → db-olustur.sh: projeye ayrı veritabanı ve kullanıcı → kurulum-<proje>.sh: projeyi kur ya da güncelle → cloudflare-kaynak.sh: 80/443 yalnız Cloudflare'den → kayit-siniri.sh: Docker günlük sınırı
**Senin projelerinde:** Bütün betikler `ysfdurak.com` deposunun `sunucu/` klasöründe, sunucuda `~/ysfdurak.com` olarak klonlu.
**Anahtar:** elle ayar yok, betik sırası, yeniden kurulabilir sunucu

### 3. Zombi süreç sorunu ve init: true
**Ne işe yarar:** Destek Merkezi kabında ölmüş ama kaydı silinmemiş (zombi) süreçler birikiyordu. Kök neden: kabın içinde 1 numaralı süreç uygulamanın kendisiydi ve çocuk süreçlerin kaydını toplamıyordu. Önce Destek'te elle, sonra 11 projenin `compose` dosyasına `init: true` eklenerek kalıcı düzeltildi: Docker küçük bir başlatıcı (tini) koyar, o toplar. Güvenlik tarama aracına da bu satırı arayan bir kural eklendi.
**Nasıl:**
```bash
ps -eo stat,pid,ppid,comm | awk '$1 ~ /^Z/'   # zombi süreçleri listele
```
**Anahtar:** zombi süreç, PID 1, init: true, tarama kuralı

### 4. Çekirdek güncellemesi sonrası yeniden başlatma
**Ne işe yarar:** Güvenlik güncellemesi yeni çekirdek getirince `/var/run/reboot-required` dosyası oluştu ve sunucu yeniden başlatıldı. Kaplar `restart: unless-stopped` olduğu için 13 kabın hepsi kendiliğinden geri geldi. Bağlanırken `ssh vps` "bulunamadı" dedi, çünkü o ad `~/.ssh/config`'te tanımlı değildi; Contabo'nun verdiği sunucu adıyla bağlanıldı ve kısayol eklendi. `<IP>` yer tutucusunu işaretleriyle yazmak bash'te "syntax error near unexpected token newline" hatası verdi.
**Nasıl:**
```bash
cat /var/run/reboot-required 2>/dev/null || echo "yeniden başlatma gerekmiyor"
sudo reboot
docker ps --format 'table {{.Names}}\t{{.Status}}' | sort   # geri geldi mi
```
**Dikkat:** Belgelerdeki `<...>` bir yer tutucudur; içine gerçek değer işaretler olmadan yazılır.
**Anahtar:** reboot-required, unless-stopped, ssh kısayolu, yer tutucu

### 5. Yük testinde bulunan iki darboğaz
**Ne işe yarar:** 300 sanal kullanıcılı k6 testinde Caddy işlemcisi %80-98'e çıktı. Neden: Pusula'nın 828 KB'lık tek dosyalık arayüzü her istekte yeniden sıkıştırılıyordu. Pusula açılışta sayfayı bir kez br ve gzip ile sıkıştırıp ETag eklemeye başladı (sayfa yaklaşık 257 KB'a indi). İkinci bulgu: Arıza Defteri'nin dakikalık hız sınırı, Nabız ve Nabız Analiz'in iç ağdan gelen isteklerini de kesiyordu; iç ağ istekleri sınırdan muaf tutuldu.
**Sayılar:** Arayüz = 828 KB (ham); Sıkıştırılmış = ~257 KB (br); Test = 300 kullanıcı (ilk tur)
**Anahtar:** önceden sıkıştırma, ETag 304, iç ağ hız sınırı muafiyeti

### 6. 1000 kullanıcıda zaman aşımı: sorun sunucuda mıydı?
**Ne işe yarar:** 1000 kullanıcılık denemede binlerce "istek zaman aşımı" görüldü. Sunucu ve Caddy kayıtlarında bunların hiçbirinin karşılığı yoktu; Caddy'de yalnız birkaç zararsız MCP bağlantı kaydı vardı. Sonuç: tek bir ev bilgisayarı ve ev bağlantısı aynı anda bu kadar bağlantı açamıyordu; darboğaz test eden taraftaydı. Büyük testler artık gece GitHub Actions'tan (`ortak-yuk-testi.yml`) çalışıyor.
**Senaryo:** Yük testi hata gösteriyor ama sunucu kayıtları temiz. Ne düşünürsün? → Hatalar sunucuya hiç ulaşmamış olabilir: test eden makinenin bağlantı sınırı, ev ağı ya da istemci zaman aşımı. Sunucu kayıtlarıyla karşılaştırmadan sunucuyu suçlama.
**Anahtar:** istemci darboğazı, kayıtlarla karşılaştır, testi veri merkezinden çalıştır

### 7. Geçmiş verisi 360 günden 1095 güne
**Ne işe yarar:** Arıza Defteri'nin örnek veri üretimi ve Nabız Analiz'in analiz penceresi 360 gündü; gerçekçi arıza sıklığında bir yılda güvenilirlik modeline yetecek kadar olay birikmiyordu. Kod (PR) ve sunucudaki `.env` değerleri (`GECMIS_GUN`, `ANALIZ_GUN`) 1095'e çıkarıldı ve doğrulandı.
**Anahtar:** GECMIS_GUN, ANALIZ_GUN, 3 yıl, .env güncelleme

### 8. Salt okuma turu, bulgular ve bakım (7 Aralık 2026)
**Ne işe yarar:** Sunucu, PowerShell'den çalışan salt okuyan bir betikle baştan sona okundu ve değerler "Komut komut" bölümüne yazıldı. Sistem sağlıklı: 14 kabın hepsi çalışıyor ve sağlıklı, hiçbiri yeniden başlamamış; disk %12, bellek yarıdan az dolu; yeniden başlatma gerekmiyor. Öneriler aynı gün kullanıcının onayıyla, her biri ayrı bir çift tıklanan betikle sırayla yapıldı; her betik önce ve sonra durumu yazdı: (1) ivme-deneme kaldırıldı: 13 kap, bellek 2,4 → 1,7 GB, 18787 kapandı; (2) derleme önbelleği: 10,39 GB; (3) kullanılmayan 4 imaj: 3,2 GB; disk 23 GB → 9,9 GB (%12 → %6); (4) 19 paket güncellendi, çekirdek bekliyor; (5) sudo okuması: ufw, sshd, fail2ban ve DOCKER-USER beklendiği gibi. İlk kaldırma denemesi hiçbir şey yapmadan bitti (hata defteri: compose proje adı).
**Sayılar:** Kap = 14 → 13, hepsi sağlıklı; Disk = 23 GB → 9,9 GB; Boşaltılan = 10,39 GB önbellek + 3,2 GB imaj; Güncellenen = 19 + 4 paket; Çekirdek = 7.0.0-44 → 7.0.0-48; Kesinti = 66 sn (ssh geri gelişi)
**Anahtar:** salt okuma, öneri listesi, ivme-deneme, builder prune, sudo okumaları
