# VPS kitapçığı

VPS (sanal sunucu) sürekli çalışması, kalıcı veri tutması ya da giriş gerektirmesi gereken projelerin evi: Pusula, Destek Merkezi, Diyalog, Emanet, Arıza Defteri, Nabız (ve Nabız Analiz), Kalkan, Zimmet, Termin, ölçüm servisi. Sunucu: Contabo Cloud VPS, Ubuntu 26.04 LTS, Almanya.

Katmanlar dıştan içe: **Cloudflare** (DNS, kalkan) → **güvenlik duvarı** (yalnız 22, 80, 443) → **Caddy** (tek giriş kapısı, HTTPS) → **Docker konteynerleri** (her proje ayrı) → **PostgreSQL** (iç ağda) ve **SQLite** dosyaları → **gece yedeği** (R2'ye şifreli). Belgeler: `sunucu/README.md`, `docs/GUVENLIK_TEMELI.md` 3-4, `docs/IZLEME.md`.

## Sunucuya giriş ve temel kurulum

### SSH ile bağlanma ve ~/.ssh/config
**Nerede:** Kendi bilgisayarında PowerShell ya da Git Bash: `ssh yusuf@SUNUCU_IP` veya `ssh ysf`
**Ne işe yarar:** Sunucuya şifreli bağlantıyla komut satırı açar. Anahtarla giriş: bilgisayarında özel anahtar, sunucuda açık anahtar durur.
**Senin projelerinde:** Şifreyle giriş ve root girişi kapalı; yalnız anahtarla `yusuf` kullanıcısı girer. `ssh ysf`, `~/.ssh/config` dosyasındaki kısaltmadır (`KOMUT_NOTLARI.md`).
**Dikkat:** İlk kurulumda root penceresini kapatmadan yeni pencerede `ssh yusuf@...` ile denemen istendi; anahtar yanlışsa kendini dışarıda bırakmamak için.
**Anahtar:** anahtar, root kapalı, ssh ysf|config, yusuf

### ilk-kurulum.sh: sertleştirme adımları
**Nerede:** `sunucu/ilk-kurulum.sh` (bir kez, root olarak)
**Ne işe yarar:** Sunucuyu güvenli başlangıç durumuna getirir: güncelleme ve saat dilimi (İstanbul), sudo yetkili `yusuf` kullanıcısı, root ve şifreyle girişi kapatma, güvenlik duvarında yalnız 22/80/443, otomatik güvenlik güncellemeleri ve fail2ban, 2 GB swap.
**Senin projelerinde:** Betik `curl -fsSL ... -o ilk-kurulum.sh`, `less ilk-kurulum.sh`, `bash ilk-kurulum.sh` sırasıyla çalıştırıldı: önce indirip okunur, sonra çalıştırılır.
**Senaryo:** Yeni bir sunucu aldın. İlk saatte hangi adımları yaparsın? → Anahtarla giriş, root ve şifre girişini kapatma, sudo'lu kullanıcı, ufw'de yalnız 22/80/443, otomatik güvenlik güncellemeleri, fail2ban, swap; hepsi ilk-kurulum.sh'te. Sonra kurulum-2-docker.sh ve kurulum-3-veritabani.sh.
**Anahtar:** sudo, ufw|güvenlik duvarı, fail2ban, swap, otomatik güncelleme

### sudo ve kullanıcılar
**Nerede:** Sunucuda `sudo <komut>`
**Ne işe yarar:** Günlük işler yetkisiz kullanıcıyla yapılır; yönetici gerektiren komut başına `sudo` konur ve `yusuf` şifresi sorulur.
**Senin projelerinde:** Docker komutları, yedek (`sudo ysf-yedek`), güvenlik duvarı ayarları sudo ister.
**Anahtar:** sudo, root değil, şifre

### ufw (güvenlik duvarı) ve Docker'ın onu atlaması
**Nerede:** `sudo ufw status`; `sunucu/cloudflare-kaynak.sh`
**Ne işe yarar:** ufw gelen bağlantılara port bazında izin verir. Ama Docker'ın yayımladığı portlar ufw'yi atlar; bu yüzden "yalnız Cloudflare'den gelsin" kuralı Docker'ın `DOCKER-USER` zincirine yazılır ve açılışta bir systemd servisi (`cf-kaynak.service`) tarafından yeniden yazılır.
**Senin projelerinde:** `cloudflare-kaynak.sh` bunu kurar; geri alma `sudo bash cloudflare-kaynak.sh --kaldir`.
**Senaryo:** Biri sunucunun IP'sini biliyor ve Cloudflare'i atlayıp doğrudan 443'e istek atıyor. Bu nasıl engellendi? → cloudflare-kaynak.sh 80/443'ü yalnız Cloudflare'in IP aralıklarına açıyor; kural DOCKER-USER zincirinde, çünkü ufw Docker portlarını süzmüyor.
**Anahtar:** ufw, DOCKER-USER, Cloudflare aralıkları, atlar

### fail2ban ve otomatik güvenlik güncellemeleri
**Nerede:** `systemctl status fail2ban`; `unattended-upgrades`
**Ne işe yarar:** fail2ban çok sayıda hatalı giriş deneyen IP'yi bir süre engeller. unattended-upgrades güvenlik yamalarını kendiliğinden kurar.
**Senin projelerinde:** İkisi de ilk kurulumda açıldı (`systemctl enable --now unattended-upgrades fail2ban`).
**Anahtar:** hatalı giriş, engelle, yama

### systemd ve günlükler (systemctl, journalctl)
**Nerede:** `systemctl status <servis>`, `sudo systemctl restart <servis>`, `journalctl -u <servis>`
**Ne işe yarar:** Linux'ta arka planda çalışan servisleri başlatır, durdurur, açılışta çalışacak hâle getirir (`enable`); journalctl servis günlüklerini okur.
**Senin projelerinde:** docker, ssh, fail2ban ve cf-kaynak servisleri systemd ile çalışıyor; kayıt sınırı ayarından sonra `sudo systemctl restart docker` gerekiyor (uygulamalar 10-30 saniye kesilir).
**Anahtar:** systemctl, enable, restart, journalctl

### cron (zamanlanmış görev)
**Nerede:** `/etc/cron.d/ysf-yedek`
**Ne işe yarar:** Komutu belli saatte kendiliğinden çalıştırır. Satır biçimi: dakika saat gün ay haftanın-günü kullanıcı komut.
**Senin projelerinde:** `30 3 * * * root /usr/local/bin/ysf-yedek` her gece 03:30'da yedeği çalıştırıyor; çıktı `/var/log/ysf-yedek.log`'a yazılıyor. Sunucu saati İstanbul olduğu için burada saat yerel (GitHub Actions'taki cron ise UTC).
**Anahtar:** 03:30, /etc/cron.d, ysf-yedek.log, yerel saat

## Docker

### Konteyner, imaj, birim (volume), ağ
**Nerede:** Kavramlar
**Ne işe yarar:** İmaj, uygulamanın çalışmaya hazır paketidir (kod + bağımlılıklar). Konteyner o imajın çalışan kopyasıdır. Birim, konteyner silinse de kalan veri klasörüdür. Ağ, konteynerlerin birbirini adıyla bulduğu iç ağdır.
**Senin projelerinde:** Projeler `web` ağında (Caddy ile konuşur, dışarı port açmaz); veritabanı `db` iç ağında. Veriler birimlerde: ör. `deploy_pusula-data`, İvme'de `ivme-veri`.
**Senaryo:** Bir projenin konteynerini silip yeni sürümle kurdun. Veri neden kaybolmadı? → Veri konteynerin içinde değil, ayrı bir Docker biriminde (/data ya da /veri); yeni konteyner aynı birime bağlanıyor.
**Anahtar:** imaj, konteyner, birim|volume, ağ

### docker ps, logs, exec, stats, inspect
**Nerede:** Sunucuda `sudo docker ...`
**Ne işe yarar:** `ps` çalışan konteynerleri ve sağlık durumunu (healthy/unhealthy) listeler. `logs --tail 50 <ad>` son günlük satırlarını gösterir. `exec -it <ad> sh` konteynerin içinde komut çalıştırır. `stats` anlık işlemci ve bellek kullanımını gösterir. `inspect` ayarları ve yeniden başlama sayısını verir.
**Senin projelerinde:** Kesinti olunca ilk üç komut: `sudo docker ps`, `sudo docker logs --tail 50 pusula`, gerekirse altyapıyı `docker compose up -d` (`IZLEME.md`). Emanet yayından sonra `docker stats emanet` ile bellek kontrolü; pilotlarda 16 Aralık kararlılık kontrolü `docker inspect` ile.
**Anahtar:** ps, logs, exec, stats, inspect

### docker compose: up, down, pull, build
**Nerede:** Projenin compose dosyasının klasöründe: `sudo docker compose up -d --build`
**Ne işe yarar:** Compose dosyasında tanımlı servisleri birlikte kurar. `up -d` arka planda başlatır, `--build` imajı yeniden derler, `down` durdurup kaldırır, `pull` yeni imajı indirir.
**Senin projelerinde:** Kurulum betikleri (`kurulum-<proje>.sh`) içeride `git pull` ve `docker compose up -d --build` yapıyor. Altyapı (Caddy, PostgreSQL) için `cd ~/ysfdurak.com/sunucu/altyapi && sudo docker compose up -d`.
**Dikkat:** Proje adı (`name:`) açık yazılmazsa compose klasör adını kullanır; Destek ve Pusula aynı `deploy` adını paylaşınca birinde `down` ötekini durdurabiliyordu.
**Anahtar:** up -d, --build, down, name:

### Compose sertleştirme ayarları
**Nerede:** `deploy/docker-compose.*.yml`
**Ne işe yarar:** `read_only: true` kök dosya sistemini salt okunur yapar (yazma yalnız birime ve `tmpfs: /tmp`'ye). `cap_drop: [ALL]` Linux yetkilerini kaldırır. `no-new-privileges` yetki yükseltmeyi kapatır. `mem_limit` ve `pids_limit` bellek ve süreç sınırı koyar. `init: true` PID 1 olarak tini çalıştırıp zombie süreçleri toplar. `restart: unless-stopped` çökünce yeniden başlatır.
**Senin projelerinde:** Bütün uygulama servislerinde uygulandı (Kasım 2026 taraması); `init: true` Destek'te zombie süreç görüldükten sonra eklendi.
**Senaryo:** Bir uygulama sunucuda açılmıyor, `docker logs` "read-only file system" diyor. Ne yaparsın? → Uygulama /data ve /tmp dışına yazmaya çalışıyor. Geçici çözüm: compose'ta read_only satırını kapatıp kurulum betiğini yeniden çalıştırmak ve Claude'a haber vermek; kalıcı çözüm yazdığı yeri birime taşımak.
**Anahtar:** read_only, cap_drop, mem_limit, init, tmpfs

### Dockerfile: çok aşamalı derleme, USER, HEALTHCHECK
**Nerede:** Proje deposunda `Dockerfile` (İvme'de `kurulum/Dockerfile`)
**Ne işe yarar:** İmajın tarifi. Çok aşamalı derlemede derleme araçları ilk aşamada kalır, çalışan imaja yalnız sonuç girer. `USER` root olmayan kullanıcıyla çalıştırır. `HEALTHCHECK` belli aralıkla sağlık adresini sorar; cevap gelmezse konteyner `unhealthy` olur.
**Senin projelerinde:** İvme Dockerfile'ı derleme sonunda kurum ayarlarını denetliyor: demo ayarıyla imaj üretilemiyor (poka-yoke). Python projelerinde sabit taban imaj ve `pip install --require-hashes`.
**Anahtar:** çok aşamalı, USER, HEALTHCHECK, unhealthy

### Kayıt (log) sınırı
**Nerede:** `/etc/docker/daemon.json`; `sunucu/kayit-siniri.sh`
**Ne işe yarar:** Docker günlüklerinin diski doldurmasını önler: konteyner başına en fazla 3 × 10 MB.
**Senin projelerinde:** Yeni sunucuda Docker kurulduktan sonra bir kez çalıştırılır; Docker yeniden başladığı için uygulamalar kısa süre kesilir.
**Anahtar:** daemon.json, 10 MB, disk

## Caddy (ters vekil)

### Caddyfile blokları ve reverse_proxy
**Nerede:** `sunucu/altyapi/Caddyfile`
**Ne işe yarar:** Her alt alan adı için bir blok: gelen isteği o projenin konteynerine iletir (`reverse_proxy pusula:8080` gibi). Caddy HTTPS sertifikasını kendi alır ve yeniler.
**Senin projelerinde:** Yeni proje = Cloudflare'de A kaydı + Caddyfile'a blok + kurulum betiği. Nabız Analiz'in bloğu yok: yalnız iç ağdan (`http://nabiz-analiz:8000`) erişiliyor.
**Senaryo:** Yeni bir proje için konteyner çalışıyor ama adres 502 veriyor. Nereye bakarsın? → Caddyfile'daki bloğun konteyner adını ve portunu doğru yazdığına, konteynerin web ağında olduğuna ve docker ps'te ayakta olduğuna. 502, Caddy'nin arkadaki konteynere ulaşamadığı demek.
**Anahtar:** reverse_proxy, blok, web ağı, 502

### Güvenlik başlıkları ve trusted_proxies
**Nerede:** Caddyfile
**Ne işe yarar:** Caddy her yanıta HSTS, nosniff, Referrer-Policy, Permissions-Policy, X-Frame-Options ekler ve Server başlığını gizler. `trusted_proxies` yalnız Cloudflare'den gelen IP başlığına güvenir.
**Senin projelerinde:** Uygulama başlık göndermeyi unutsa da tarayıcı korumaları açık kalıyor.
**Anahtar:** HSTS, nosniff, trusted_proxies, Server

## Veritabanı ve yedek

### PostgreSQL: iç ağ ve proje başına veritabanı
**Nerede:** `sunucu/kurulum-3-veritabani.sh`, `sunucu/db-olustur.sh`
**Ne işe yarar:** Tek PostgreSQL 18 konteyneri; her proje kendi veritabanını ve kullanıcısını alır. `db` iç ağında durur, internete açılmaz.
**Senin projelerinde:** Ölçüm servisi PostgreSQL `olcum` veritabanını kullanıyor; çoğu proje SQLite. Yeni veritabanı: `bash ~/ysfdurak.com/sunucu/db-olustur.sh <ad>`. Elle sorgu: `sudo docker exec -it postgres psql -U admin`.
**Anahtar:** iç ağ, db-olustur, psql, proje başına

### Gece yedeği: ysf-yedek, R2, şifreleme
**Nerede:** `/usr/local/bin/ysf-yedek` (kaynağı `sunucu/yedek.sh`), `sunucu/yedek-sifrele.sh`, `/etc/ysf-yedek.env`
**Ne işe yarar:** Her gece veritabanlarını sıkıştırır, bütünlüğünü denetler, R2'ye gönderir. Sunucuda 7 gün, R2'de 30 gün. R2'ye rclone crypt ile istemci tarafında şifreli gider; sunucudaki dosyaları yalnız root okur (umask 077).
**Senin projelerinde:** 23 Kasım'da yeni ysf-yedek kuruldu ve şifreleme açıldı; iki şifre parola yöneticisinde. Elle deneme: `sudo ysf-yedek` "şifresiz" uyarısı vermemeli.
**Senaryo:** Dünkü bir hatayı geri almak için PostgreSQL'i dünkü yedekten dönmek istiyorsun. Komut? → sudo zcat /var/backups/postgres/<dosya>.sql.gz | sudo docker exec -i postgres psql -U admin. Sunucuda 7 günlük yedek var; daha eskisi R2'den rclone cat ile alınır.
**Anahtar:** rclone crypt, 7 gün, 30 gün, iki şifre, geri yükleme

## Proje kurulumu ve güncelleme

### kurulum-<proje>.sh betikleri
**Nerede:** `sunucu/kurulum-*.sh`; çalıştırma `bash ~/ysfdurak.com/sunucu/kurulum-<proje>.sh`
**Ne işe yarar:** Projeyi kurar ya da günceller: deponun kopyasını çeker ya da günceller (`git pull`), ilk kurulumda `.env` dosyasını sorularla oluşturur (`umask 077` ile yalnız sahibi okur), Docker imajını derleyip başlatır.
**Senin projelerinde:** Pusula'nın betiği Google girişi bilgilerini sorup `.env`'e yazıyor. Pilotlarda sıra önemli: önce `cd ~/ysfdurak.com && git pull`, sonra kurulum-ariza → kurulum-nabiz-analiz → kurulum-nabiz.
**Senaryo:** Claude bir VPS projesinde PR birleştirdi ve "VPS'te güncelle" dedi. Hangi iki komut? → cd ~/ysfdurak.com && git pull (kurulum betiklerinin son hâli için), sonra bash ~/ysfdurak.com/sunucu/kurulum-<proje>.sh. Ardından sağlık adresi (/healthz) ve docker ps ile kontrol.
**Anahtar:** git pull, .env, umask 077, kurulum betiği

### Sağlık adresi (/healthz) ve dışarıdan izleme
**Nerede:** `https://<proje>.ysfdurak.com/healthz`; GitHub Actions sağlık kontrolü
**Ne işe yarar:** Uygulamanın ayakta olduğunu söyleyen küçük adres; Docker HEALTHCHECK ve dışarıdaki sağlık kontrolü bunu sorar.
**Senin projelerinde:** Sağlık kontrolü 10 dakikada bir sunucunun dışından bütün adresleri yokluyor; sunucu çökse bile haber verebiliyor.
**Anahtar:** /healthz, 10 dakika, dışarıdan

### Contabo paneli
**Nerede:** Contabo müşteri paneli
**Ne işe yarar:** Sunucuyu yeniden başlatma, konsol (VNC) ile SSH çalışmıyorken giriş, yeniden kurulum, anlık görüntü ve faturalama.
**Senin projelerinde:** SSH ile giremediğin bir durumda (ör. güvenlik duvarı hatası) panelin konsolundan girip düzeltirsin.
**Dikkat:** "Reinstall" sunucudaki her şeyi siler; yedeğin R2'de olduğunu ve iki şifrenin elinde olduğunu bilmeden basma.
**Anahtar:** konsol|VNC, yeniden başlat, reinstall
