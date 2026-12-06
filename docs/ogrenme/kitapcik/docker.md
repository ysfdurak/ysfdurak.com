# Docker el kitabı

Docker'ın çözdüğü sorun: "benim bilgisayarımda çalışıyordu". Uygulama, ihtiyaç duyduğu her şeyle (dil sürümü, kütüphaneler, ayar) birlikte bir paket hâline getirilir; o paket her makinede aynı çalışır. Zihin modeli: **imaj** bir tarif ve malzemenin donmuş hâli (salt okunur), **kap (container)** o imajdan açılmış çalışan bir kopya. Kap silinip yeniden açılabilir; kalıcı olması gereken veri kabın dışında, **birimde (volume)** durur.

Sanal makineden farkı: sanal makine bütün bir işletim sistemi taşır (GB'larca, dakikalar); kap ana makinenin çekirdeğini paylaşır, yalnız uygulamanın katmanlarını taşır (MB'larca, saniyeler).

## Sıfırdan: Docker neden var?

### "Benim bilgisayarımda çalışıyordu" sorunu
**Ne işe yarar:** Bir uygulama yalnız kendi kodundan oluşmaz: Python ya da Node sürümü, kütüphaneler, işletim sistemi paketleri, ayar dosyaları. Geliştiricinin bilgisayarında hepsi doğru sürümdedir; sunucuda biri farklıysa uygulama çalışmaz. Docker uygulamayı bütün bağımlılıklarıyla birlikte bir **imaja** paketler; o imaj her makinede aynı şekilde çalışır.
**Akış:** Kod + bağımlılıklar + ayar → Dockerfile ile tarif edilir → docker build → imaj (değişmez paket) → docker run → kap (çalışan kopya) → aynı imaj geliştirmede, CI'da ve sunucuda
**Anahtar:** bağımlılık sorunu, imaj paket, her yerde aynı

### Kap (container) ile sanal makine farkı
**Ne işe yarar:** Sanal makine (VM) bütün bir işletim sistemini (kendi çekirdeğiyle) taklit eder: GB'larca yer, dakikalarca açılış. Kap ise ana makinenin çekirdeğini paylaşır, yalnız kendi dosya sistemini ve süreçlerini yalıtır: MB'lar, saniyeler. Bu yüzden bir VPS'te on kap rahat çalışır.
**Karşılaştırma:** Sanal makine: kendi çekirdeği; ağır; güçlü yalıtım; Windows içinde Linux gibi farklı işletim sistemi
Kap: çekirdeği paylaşır; hafif; hızlı açılır; aynı makinede çok sayıda
**Dikkat:** Kap tam bir güvenlik sınırı değildir; root olarak çalışan bir kaptan kaçış mümkündür. Bu yüzden kaplar root olmayan kullanıcıyla ve kısıtlı yetkiyle çalıştırılır.
**Anahtar:** çekirdek paylaşımı, hafif, VM ağır, kap tam sınır değil

### İlk komutlar: run, ps, stop, rm
**Ne işe yarar:** Docker'ı öğrenmenin en kısa yolu bir kap çalıştırıp yaşam döngüsünü izlemektir.
**Nasıl:**
```bash
docker run -d --name deneme -p 8080:80 nginx   # arka planda (-d), port eşle (-p dış:iç)
docker ps                 # çalışan kaplar
docker ps -a              # durmuşlar dahil
docker logs deneme        # çıktısı
docker exec -it deneme sh # içine gir
docker stop deneme        # durdur
docker rm deneme          # sil (imaj kalır)
docker images             # yerel imajlar
```
**Akış:** created → running → stopped (exited) → removed
**Dikkat:** Kap silinince içine yazılan her şey gider. Kalıcı veri birime (volume) yazılır.
**Anahtar:** run -d -p, ps -a, logs, exec -it, rm veriyi siler

### Port eşleme ve iç ağ
**Ne işe yarar:** Kap kendi küçük ağında çalışır; dışarıdan ulaşılması için `-p 8080:80` ile ana makinenin bir portu kabın portuna bağlanır. Compose'daki kaplar ortak bir iç ağdadır ve birbirini servis adıyla bulur (`postgres:5432`); bu bağlantı için port açmaya gerek yoktur.
**Dikkat:** Docker'ın `-p` ile açtığı port ufw kurallarını atlar. Yalnız iç kullanım içinse `127.0.0.1:8080:80` yazılır ya da port hiç açılmaz.
**Anahtar:** -p dış:iç, servis adıyla bulma, ufw'yi atlar, 127.0.0.1 öneki

### Docker'ın parçaları
**Ne işe yarar:** "Docker" tek program değildir; parçaların adını bilmek hata mesajlarını anlamayı kolaylaştırır.
**Ağaç:** Docker
- Docker Engine (dockerd): arka planda çalışan servis
- docker CLI: senin yazdığın komut, Engine'e istek gönderir
- Docker Compose: çok kaplı düzeni YAML'dan kurar
- Docker Desktop: Windows ve Mac için kurulum (içinde küçük bir Linux sanal makinesi)
- Registry: imaj deposu (Docker Hub, GitHub Container Registry)
**Senaryo:** `Cannot connect to the Docker daemon` hatası ne demek? → CLI, Engine'e ulaşamıyor: servis kapalı (`systemctl start docker`) ya da kullanıcı docker grubunda değil.
**Anahtar:** Engine servis, CLI istemci, Compose, Desktop, Registry

## Temel kavramlar

### İmaj, kap, katman
**Nerede:** `docker images`, `docker ps`
**Ne işe yarar:** İmaj katmanlardan oluşur: taban (ör. `python:3.12-slim`), üstüne kütüphaneler, en üstte kod. Değişmeyen katmanlar önbellekten gelir; bu yüzden Dockerfile'da sık değişen kod en sona yazılır.
**Nasıl:**
```bash
sudo docker images                 # makinedeki imajlar
sudo docker ps                     # çalışan kaplar
sudo docker ps -a                  # durmuş olanlar dahil
```
**Dikkat:** Kabın içinde elle yaptığın değişiklik (dosya düzenleme, paket kurma) kap yeniden oluşunca kaybolur. Kalıcı değişiklik Dockerfile'a ya da birime yazılır.
**Ağaç:** İmaj (salt okunur tarif)
- Katman: python:3.12-slim (taban)
- Katman: pip install (bağımlılıklar, önbellekten)
- Katman: COPY . . (kod, en sık değişen)
- Kap 1 (çalışan kopya) → birim: /veri
- Kap 2 (aynı imajdan ikinci kopya)
**Anahtar:** imaj tarif, kap çalışan kopya, katman önbelleği, kalıcı değil

### Birim (volume) ve bağlama (bind mount)
**Nerede:** compose dosyasında `volumes:`
**Ne işe yarar:** Kabın silinmesinden etkilenmeyen veri alanı. Birim Docker'ın yönettiği adlı alan (`pusula-veri:/data`); bağlama ana makinedeki bir klasörü kabın içine açar (`./ayarlar:/app/ayarlar`).
**Ne zaman:** Veritabanı dosyaları, yüklenen dosyalar birimde; ayar dosyaları ve geliştirmede kaynak kod bağlamayla.
**Senin projelerinde:** SQLite dosyaları birimlerde; İvme'nin kurum kurulumunda D1 verisi sunucudaki birimde bir SQLite dosyası.
**Senaryo:** `docker compose down -v` çalıştırdın, uygulama boş açıldı. Ne oldu? → `-v` birimleri de siler: veritabanı gitti. Geri dönüş yedekten. Bu yüzden günlük işte `down -v` kullanılmaz.
**Anahtar:** kap silinse de kalır, adlı birim, bağlama, down -v siler

### Ağ: kaplar birbirini adıyla bulur
**Nerede:** compose dosyasında `networks:`
**Ne işe yarar:** Aynı Docker ağındaki kaplar birbirine adıyla ulaşır (`http://emanet:8000`, `postgres:5432`); dışarıya port açmak gerekmez.
**Senin projelerinde:** Uygulamalar ve Caddy ortak `web` ağında; Caddy `reverse_proxy emanet:8000` der. Nabız Analiz'in Caddy bloğu yok, yalnız iç ağdan (`http://nabiz-analiz:8000`) erişilir.
**Dikkat:** `ports: "8000:8000"` kabı dışarıya açar ve ufw'yi atlar. Ters vekil arkasındaki uygulamada `ports` yazılmaz, yalnız ortak ağ.
**Anahtar:** ağ, ada göre bulma, ports dışarı açar

### Dockerfile: imajın tarifi
**Nerede:** Proje kökünde ya da `deploy/` altında `Dockerfile`
**Ne işe yarar:** İmajın nasıl kurulacağını adım adım yazar.
**Nasıl:** Örnek bir Python servisi:
```dockerfile
FROM python:3.12-slim-bookworm          # sabit sürümlü küçük taban
WORKDIR /app
COPY requirements.txt .
RUN pip install --require-hashes -r requirements.txt   # önce bağımlılık (önbellekten gelir)
COPY . .                                 # en son kod
RUN useradd --system app
USER app                                 # root değil
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/healthz')"
CMD ["uvicorn", "emanet.api:app", "--host", "0.0.0.0", "--port", "8000"]
```
**Alternatifler:** Çok aşamalı derleme (Node projelerinde): ilk aşamada derle, ikinci aşamaya yalnız çıktıyı ve üretim bağımlılıklarını al; imaj küçülür, derleme araçları üretime girmez.
**Anahtar:** FROM sabit sürüm, önce bağımlılık sonra kod, USER, HEALTHCHECK

### Compose: birden çok kabı tek dosyayla yönetmek
**Nerede:** `compose.yml` ya da `docker-compose.*.yml`
**Ne işe yarar:** Hangi imaj, hangi ayar, hangi birim, hangi ağ, hangi sınır: hepsi bir dosyada. Tek komutla kurulur, günceller, durdurulur.
**Nasıl:**
```bash
sudo docker compose up -d --build       # derle ve arka planda başlat (değişen kap yeniden oluşur)
sudo docker compose pull && sudo docker compose up -d   # hazır imajın yenisini indir
sudo docker compose ps                  # bu dosyanın kapları
sudo docker compose logs -f --tail 50   # canlı kayıt
sudo docker compose down                # durdur ve sil (birimler kalır)
sudo docker compose restart caddy       # tek kabı yeniden başlat
```
**Senin projelerinde:** Her projede `name:` açıkça yazılı. Destek ve Pusula aynı `deploy` adını paylaştığında birinde `down` ötekini durdurabiliyordu; bu yüzden ad zorunlu.
**Anahtar:** up -d --build, pull, logs -f, down birimi silmez, name

## İşletme

### Kabın içini görmek: logs, exec, stats, inspect
**Nerede:** Sunucuda
**Ne işe yarar:** Sorun gidermenin dört aracı.
**Nasıl:**
```bash
sudo docker logs --tail 50 emanet        # son kayıtlar (açılış hatası burada)
sudo docker exec -it emanet sh           # kabın içinde kabuk (exit ile çık)
sudo docker stats --no-stream            # işlemci, bellek, sınıra yakınlık
sudo docker inspect emanet --format '{{.State.Health.Status}} {{.RestartCount}}'
```
**Senaryo:** Kap sürekli yeniden başlıyor (`Restarting`). Ne yaparsın? → `docker logs` ile çökme nedenine bak (eksik ortam değişkeni, veritabanına ulaşamama, port çakışması). `docker inspect` ile `OOMKilled` true ise bellek sınırı dar: sınırı ya da uygulamanın bellek kullanımını incele.
**Akış:** docker ps: kap ayakta mı, Restarting mi → docker logs --tail 50: açılış hatası → docker inspect: OOMKilled, RestartCount, Health → docker stats: bellek sınıra yakın mı → docker exec -it: içeride dosya ve ayar
**Anahtar:** logs, exec -it, stats, inspect OOMKilled

### Yeniden başlatma politikası ve sağlık
**Nerede:** compose: `restart: unless-stopped`, `healthcheck:`
**Ne işe yarar:** Kap çökerse ya da sunucu yeniden başlarsa kendiliğinden kalkar. Sağlık denetimi uygulamanın gerçekten cevap verip vermediğini düzenli sorar; durum `healthy`/`unhealthy` olur.
**Anahtar:** unless-stopped, healthcheck, healthy

### Sertleştirme ve kaynak sınırları
**Nerede:** compose dosyası
**Ne işe yarar:** Kap ele geçirilse bile hasarı sınırlamak ve bir uygulamanın sunucuyu tek başına tüketmesini önlemek.
**Nasıl:**
```yaml
read_only: true            # kök dosya sistemi salt okunur
tmpfs: [/tmp]
cap_drop: [ALL]            # Linux yetkilerinin hepsi kapalı
security_opt: [no-new-privileges:true]
mem_limit: 512m
pids_limit: 200
logging: { driver: json-file, options: { max-size: 10m, max-file: "3" } }
```
**Senin projelerinde:** Güvenlik temeli bu ayarları her VPS projesinde ister; gece yük testi kapları VPS'tekiyle aynı bellek sınırıyla açar.
**Anahtar:** read_only, cap_drop, mem_limit, kayıt sınırı

### Temizlik: prune
**Nerede:** Sunucuda
**Ne işe yarar:** Her derleme yeni imaj katmanı bırakır; zamanla disk dolar.
**Nasıl:**
```bash
sudo docker system df                  # ne kadar yer
sudo docker image prune -f             # etiketsiz eski imajlar
sudo docker builder prune -f           # derleme önbelleği
```
**Dikkat:** `docker system prune -a --volumes` kullanılmayan birimleri de siler; durmuş bir projenin verisi gidebilir.
**Anahtar:** system df, image prune, builder prune, --volumes tehlikeli

### İmaj deposu (registry)
**Nerede:** Docker Hub, GitHub Container Registry (`ghcr.io`)
**Ne işe yarar:** Derlenmiş imajın saklandığı yer. Kurum imajı kendi derlemek yerine hazırını indirir (`docker compose pull`).
**Senin projelerinde:** İvme'nin kurum kurulumu `ghcr.io/ysfdurak/ivme-oneri-kaizen:${IVME_SURUM}` imajını kullanıyor; sürüm `.env`'den.
**Alternatifler:** Sunucuda kaynaktan derlemek (`build:`): imaj deposu gerekmez ama her sunucu derleme yapar, sürüm sabitlemek zorlaşır.
**Anahtar:** ghcr.io, pull, sürüm etiketi

### Docker mu, doğrudan kurulum mu?
**Nerede:** Mimari karar
**Ne işe yarar:** Doğrudan kurulumda (sunucuya Python, Node kur, systemd servisi yaz) her proje sunucudaki ortak sürümlere bağımlı olur; bir projenin güncellemesi ötekini bozabilir. Docker'da her proje kendi kutusunda.
**Alternatifler:** Doğrudan kurulum (en az katman, ama sürüm çakışması ve elle bakım); Kubernetes (çok sunuculu ölçek için; tek VPS'te gereksiz karmaşa); sunucusuz (bakım yok ama sınırlı).
**Senin projelerinde:** Tek VPS'te 10'dan fazla proje Python, Node ve farklı sürümlerle aynı anda çalışıyor; Docker olmadan bu yönetilemezdi. Kurumlara teslimde de aynı imaj kullanılıyor.
**Karşılaştırma:** Doğrudan kurulum: en az katman; projeler ortak sürüme bağımlı; elle bakım
Docker: her proje kendi kutusunda; aynı imaj kuruma gider; compose ile tek komut
Kubernetes: çok sunuculu ölçek; tek VPS'te gereksiz karmaşa
Sunucusuz: bakım yok; uzun iş ve büyük bellek sınırlı
**Anahtar:** izolasyon, sürüm çakışması, Kubernetes gereksiz, aynı imaj kuruma
