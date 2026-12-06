# Linux sunucu (VPS) el kitabı

VPS (sanal özel sunucu), bir veri merkezindeki büyük bir makinenin sana ayrılmış parçası: kendi işletim sistemi (çoğunlukla Ubuntu Linux), kendi IP adresi, 7/24 açık. Ekranı yok; ona kendi bilgisayarından SSH ile bağlanıp komut yazarak yönetirsin. Bu el kitabı her Linux sunucusunda geçerli genel işleri anlatır; senin sunucundaki (Contabo, Ubuntu, kullanıcı `yusuf`) karşılıkları "Senin projelerinde" satırlarında.

Zihin modeli: sunucu = uzaktaki bir bilgisayar. Ne yapacaksan (dosya, program, servis, güvenlik duvarı) komutla yaparsın; her şey bir dosyada ya da bir serviste durur. "Kim, nerede, hangi yetkiyle" sorusu her komutta geçerli.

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
**Ne işe yarar:** Yeni kodu GitHub'dan çekip uygulamayı yeniden derler ve başlatır. Genel kalıp: kodu çek → imajı yeniden derle (ya da yeni imajı indir) → kabı yeniden başlat → sağlığına bak.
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
cd ~/ysfdurak.com/sunucu/altyapi && sudo docker compose restart caddy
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
