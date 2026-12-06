# Çekilecek ekran görüntüleri

Kural: Ekran görüntülerini kullanıcıdan istemiyoruz. Bilgisayar (Claude in Chrome ya da masaüstü bağlantısı) bağlı olduğunda Claude bu listeyi kendisi çeker, maskeler, `docs/ogrenme/gorsel/ortak/` altına `.webp` olarak koyar ve ilgili kitapçık maddesine `**Ekran:**` satırı ekler. Bağlantı yoksa liste bekler; bir sonraki bağlantıda ilk iş budur.

## Maskeleme (depo herkese açık)
Görüntüde şunlar görünmez; çekmeden önce sayfada gizlenir ya da sonra bulanıklaştırılır:
- Hesap ve bölge kimlikleri (Cloudflare Account ID, Zone ID), API anahtarı ve belirteç değerleri
- E-posta adresleri, telefon, fatura ve kart bilgisi
- Sunucu IP adresi, SSH anahtar parmak izi
- Özel depoların adları, başka kişilerin adları
Hiçbir ayar değiştirilmez, hiçbir düğmeye basılmaz: yalnız sayfa açılır ve görüntü alınır.

## Cloudflare (dash.cloudflare.com)
- [ ] Hesap ana sayfası ve sol menü (hesap düzeyi menüler açık)
- [ ] ysfdurak.com Overview ve sol menü (alan adı düzeyi)
- [ ] DNS → Records (turuncu ve gri bulut)
- [ ] SSL/TLS → Overview (Full strict)
- [ ] Security → Security rules
- [ ] Caching → Configuration
- [ ] Rules → Overview
- [ ] Compute & AI → Workers & Pages listesi ve bir Worker'ın Settings sekmesi
- [ ] Storage & databases → D1 ve R2
- [ ] Manage account → Audit logs, Notifications
- [ ] Profil → API Tokens (değerler gizli)

## GitHub (github.com/ysfdurak)
- [ ] Depo ana sayfası: Code sekmesi, dallar, README
- [ ] Pull requests: bir PR'ın Conversation, Commits, Checks, Files changed sekmeleri
- [ ] Actions: iş akışı listesi ve bir çalışmanın adımları
- [ ] Security: Dependabot ve code scanning
- [ ] Settings: General, Branches (kurallar), Secrets and variables, Pages
- [ ] Insights: Traffic
- [ ] Hesap Settings: SSH keys, Developer settings → tokens (değerler gizli)

## Sunucu ve Windows
- [ ] PowerShell'den `ssh ysf` ile bağlanmış terminal (IP gizli)
- [ ] `docker ps` ve `docker stats` çıktısı
- [ ] Power BI Desktop: model görünümü (yıldız şema) ve DAX sorgu görünümü
