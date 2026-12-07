# Çekilecek ekran görüntüleri

Durum (6 Aralık 2026): işaretli olanlar çekildi; GitHub ve Cloudflare'de toplam 57 görüntü. Gizlilik nedeniyle bilerek çekilmeyenler: GitHub Sessions (şehir ve telefon modeli) ve Security log (anahtar son ekleri) ve `docs/ogrenme/gorsel/ortak/` altında. Çekim yöntemi: Claude masaüstü uygulamasının tarayıcı panosu, 1280×800 görünüm; çekmeden önce sayfadaki e-posta, IP ve hesap kimlikleri betikle gizlendi.

Kural: Ekran görüntülerini kullanıcıdan istemiyoruz. Bilgisayar (Claude in Chrome ya da masaüstü bağlantısı) bağlı olduğunda Claude bu listeyi kendisi çeker, maskeler, `docs/ogrenme/gorsel/ortak/` altına `.webp` olarak koyar ve ilgili kitapçık maddesine `**Ekran:**` satırı ekler. Bağlantı yoksa liste bekler; bir sonraki bağlantıda ilk iş budur.

## Maskeleme (depo herkese açık)
Görüntüde şunlar görünmez; çekmeden önce sayfada gizlenir ya da sonra bulanıklaştırılır:
- Hesap ve bölge kimlikleri (Cloudflare Account ID, Zone ID), API anahtarı ve belirteç değerleri
- E-posta adresleri, telefon, fatura ve kart bilgisi
- Sunucu IP adresi, SSH anahtar parmak izi
- Özel depoların adları, başka kişilerin adları
Hiçbir ayar değiştirilmez, hiçbir düğmeye basılmaz: yalnız sayfa açılır ve görüntü alınır.

## Cloudflare (dash.cloudflare.com)
- [x] Hesap ana sayfası ve sol menü (hesap düzeyi menüler açık)
- [x] ysfdurak.com Overview ve sol menü (alan adı düzeyi)
- [x] DNS → Records (turuncu ve gri bulut)
- [x] SSL/TLS → Overview (Full strict)
- [x] Security → Security rules
- [x] Caching → Configuration
- [x] Rules → Overview
- [x] Compute & AI → Workers & Pages listesi ve bir Worker'ın Settings sekmesi
- [x] Storage & databases → D1 ve R2
- [x] Manage account → Audit logs, Notifications
- [x] Profil → API Tokens (değerler gizli)
- [x] Edge Certificates, düzeltmeden sonra (7 Aralık 2026)
- [x] Speed → Settings, Rules → Managed Transforms
- [x] Speed → Origin Analytics, AI Crawl Control → Optimization
- [ ] Bilerek çekilmedi: Observability → Logs ve Security → Analytics örnek kayıtları (ziyaretçi IP'leri), Authentication sayfası (giriş yöntemleri)

## GitHub (github.com/ysfdurak)
- [x] Depo ana sayfası: Code sekmesi, dallar, README
- [x] Pull requests: bir PR'ın Conversation, Commits, Checks, Files changed sekmeleri
- [x] Actions: iş akışı listesi ve bir çalışmanın adımları
- [x] Security: Dependabot ve code scanning
- [x] Settings: General, Branches (kurallar), Secrets and variables, Pages
- [x] Insights: Traffic
- [x] Hesap Settings: SSH keys, Developer settings → tokens (değerler gizli)

- [x] Billing Overview ve Authorized OAuth Apps (7 Aralık 2026)

## Sunucu ve Windows
- [ ] PowerShell'den `ssh ysf` ile bağlanmış terminal (IP gizli)
- [ ] `docker ps` ve `docker stats` çıktısı
- [ ] Power BI Desktop: model görünümü (yıldız şema) ve DAX sorgu görünümü
