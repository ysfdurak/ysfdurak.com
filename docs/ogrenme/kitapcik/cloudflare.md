# Cloudflare el kitabı

Cloudflare iki iş yapıyor: **alan adının önünde duran kalkan ve hızlandırıcı** (DNS, SSL, güvenlik duvarı, önbellek) ve **kod çalıştıran sunucusuz platform** (Workers, D1, R2). ysfdurak.com'un kendisi, statik ve Workers projeleri burada; VPS'teki projelerin de önünde Cloudflare duruyor.

Panel iki düzeyde: **hesap düzeyi** (Workers & Pages, D1, R2, API anahtarları, Zero Trust) ve **alan adı düzeyi** (ysfdurak.com'u seçince açılan DNS, SSL/TLS, Security, Caching, Rules). Cloudflare menü adlarını ve yerlerini sık değiştiriyor (2025-2026'da gezinme birkaç kez yenilendi). Bir menüyü bulamazsan paneldeki aramaya ürünün adını yaz (ör. "DNS", "D1", "API Tokens").

Bu el kitabı Aralık 2026 panosundaki bütün menüleri anlatır: kullandıklarımızı ayrıntılı, kullanmadıklarımızı ne işe yaradığı ve ne zaman gerekeceğiyle. Menü yolları Cloudflare'in kendi belge sitesindeki gezinme listesinden alındı. Bu kitapçıktaki "senin projelerinde" satırları depolardaki belgelere dayanır: `sunucu/README.md`, `docs/NASIL-CALISIR.md`, `docs/IZLEME.md`, `docs/GUVENLIK_TEMELI.md`, `docs/KURUMA_HAZIR.md`.


## Sıfırdan: Cloudflare nasıl çalışır?

### Sitenin önündeki vekil (proxy)
**Ne işe yarar:** Turuncu bulut açıkken ziyaretçi senin sunucuna değil, Cloudflare'e bağlanır. Cloudflare isteği inceler (saldırı mı, bot mu), önbellekte varsa kendisi cevaplar, yoksa senin sunucuna (köken, origin) iletir. Sunucunun gerçek IP'si dışarıdan görünmez.
**Akış:** Ziyaretçi → en yakın Cloudflare veri merkezi → güvenlik kuralları (WAF, bot, hız sınırı) → önbellekte var mı? → varsa hemen cevap → yoksa kökene (VPS ya da Worker) iletilir → cevap önbelleğe alınıp ziyaretçiye gider
**Anahtar:** ters vekil, köken gizli, önce kural sonra önbellek

### Anycast: aynı IP dünyanın her yerinde
**Ne işe yarar:** Cloudflare'in IP adresleri dünyadaki yüzlerce veri merkezinden aynı anda duyurulur; ağ, ziyaretçiyi en yakın merkeze götürür. İstanbul'daki ziyaretçi İstanbul ya da yakınındaki merkeze, Berlin'deki Berlin'e bağlanır. Bu hem hız hem DDoS dayanıklılığı sağlar: saldırı trafiği tek bir yere yığılmaz.
**Anahtar:** aynı IP çok merkez, en yakın merkez, DDoS dağılır

### Cloudflare'in iki yüzü
**Ne işe yarar:** Bir yanı var olan siteni koruyan ve hızlandıran ağ (DNS, SSL, WAF, önbellek); öteki yanı sunucusuz geliştirme platformu (Workers, D1, R2, KV). İkisi aynı panoda ama ayrı düşünülür: biri "sitenin önünde ne olsun", diğeri "kod nerede çalışsın".
**Karşılaştırma:** Ağ ürünleri: DNS, SSL/TLS, WAF, önbellek, kurallar; alan adı düzeyinde
Geliştirici platformu: Workers, Pages, D1, R2, KV, Queues; hesap düzeyinde
Zero Trust: kurum içi erişim, Access, Tunnel; çalışanlar ve iç uygulamalar
**Anahtar:** ağ yüzü, platform yüzü, Zero Trust

### Planlar: ücretsiz neyi kapsar?
**Ne işe yarar:** Ücretsiz plan kişisel ve küçük projeler için yeterlidir: DNS, sınırsız DDoS koruması, evrensel SSL, temel WAF kuralları, önbellek, Workers (günde 100.000 istek). Pro ve Business planları ek yönetilen kurallar, görüntü iyileştirme ve destek ekler; Enterprise sözleşmelidir.
**Dikkat:** Bir menüde kilit ya da "Upgrade" görüyorsan özellik planına bağlıdır. Bu el kitabında ücretli olanlar ayrıca belirtilmiştir. Kesin sınırlar değişebilir: Cloudflare'in plan sayfasına bak.
**Anahtar:** ücretsiz yeterli, DDoS her planda, Workers günlük sınır, kilit = ücretli

## Panonun haritası

### Hesap düzeyi ve alan adı düzeyi
**Nerede:** dash.cloudflare.com → hesap seçilir (hesap menüleri) → bir alan adı seçilir (alan adı menüleri)
**Ne işe yarar:** Hesap düzeyindeki ürünler bütün alan adlarını etkiler (Workers, R2, D1, üyeler, faturalar); alan adı düzeyindekiler yalnız o siteyi (DNS, SSL, güvenlik kuralları, önbellek). Bir ayarı bulamıyorsan önce hangi düzeyde olduğunu sor.
**Nasıl:** Klavye kısayolları: `?` hepsini gösterir; `g z` alan adı özeti, `g w` Workers & Pages, `g b` faturalar, `g o` hesap özeti, `s z` alan adı değiştir.
**Ağaç:** Cloudflare panosu (Aralık 2026, panodan okundu)
- Hesap düzeyi
  - Account home, Recents
  - Domains (Overview, Registrations, Transfers)
  - Observability (Logs, Traces, Analytics, Web analytics, Logpush, Monitors, Usage, Dashboards, Plans)
  - Build › Compute (Workers & Pages, Observability, Workers for Platforms, Containers, Durable Objects, Queues, Workflows, Browser Run, VPC, Email Service, Workers plans, Flagship)
  - Build › AI (Models, Workers AI, AI Gateway, MCP Portals, Vectorize, AI Search, Agents)
  - Build › Storage & databases (R2, Hyperdrive, Workers KV, D1, Artifacts, Analytics Engine, Pipelines, Secrets Store)
  - Build › Images & Stream, Realtime
  - Protect & connect › Application security (Security insights, BotBase, Infrastructure, Turnstile, Data Localization Suite)
  - Protect & connect › Zero Trust (Insights & Logs, Team & Resources, Access controls, Traffic controls, DLP, Email security, Browser isolation, Integrations)
  - Protect & connect › Networking (Tunnels, Mesh, Routes, IP addresses), Threats & defense (Threat intelligence, Investigate)
  - Monetize, Delivery & performance (Bulk redirects, Load Balancing, Web tag management)
  - Manage account (Abuse & enforcement, Settings: üyeler, fatura, hesap API anahtarları, denetim kaydı, uyarılar, listeler)
- Alan adı düzeyi (ysfdurak.com)
  - Overview, AI Crawl Control, Agent Readiness, Analytics, Observability
  - DNS (Records, Analytics, Settings)
  - Email (Email Sending, Email Routing, DMARC Management, Email Security)
  - SSL/TLS (Overview, Edge Certificates, Client Certificates, Origin Server, Custom Hostnames)
  - Security (Overview, Analytics, Account Abuse Protection, Web assets, Security rules, Settings), Access
  - Speed (Observatory, Origin Analytics, Real user monitoring, Synthetic monitoring, Settings, Smart Shield)
  - Caching (Overview, Configuration, Cache Rules, Tiered Cache, Cache Reserve), Workers Routes
  - Rules (Overview, Redirect Rules, Rule simulator, Snippets, Cloud Connector, Page Rules, Settings), Error Pages
  - Network, Traffic (Argo Smart Routing, Load Balancing, Health Checks, Waiting Room), Web3
**Ekran:** ortak/cf-alan-ozet.webp | ysfdurak.com Overview: solda alan adı düzeyindeki menü, ortada son 24 saatin ziyaretçi, istek ve önbellekten karşılanma oranı (%69)
**Dikkat:** Cloudflare menü adlarını sık değiştirir (2025-2026'da güvenlik, ağ ve Zero Trust gezinmesi yenilendi; eski "Scrape Shield" menüsü kalktı, ayarları Security → Settings'e taşındı). Hesap ve kullanıcı ayarları sol alttaki Settings'te bir pencerede açılır. Bulamadığın menüyü panodaki arama kutusuna ürünün adını yaz.
**Anahtar:** hesap düzeyi, alan adı düzeyi, kısayol ?, menüler değişir

## Alan adı ve DNS

### DNS kayıtları (A, CNAME, TXT)
**Nerede:** ysfdurak.com → DNS → Records
**Ekran:** ortak/cf-dns.webp | DNS → Records: sunucu projelerinin A kayıtları turuncu bulutla (Proxied); 200 kayıt hakkından 34'ü kullanılıyor; üstte DMARC kaydı eksik uyarısı. IP adresleri gizlendi.
**Ne işe yarar:** Bir adın hangi adrese gideceğini söyler. A kaydı bir adı IPv4 adresine bağlar, CNAME bir adı başka bir ada yönlendirir, TXT doğrulama metni taşır (alan adı sahipliği, e-posta gönderici kayıtları).
**Senin projelerinde:** VPS'teki her proje için bir A kaydı açıldı: pusula, destek, diyalog, emanet, ariza, nabiz, kalkan, zimmet, termin, olcum alt adları VPS'in IP'sine gider. Workers projelerinde (İvme, Measure Sieve, Kıyas gibi) kaydı Cloudflare kendisi oluşturur: Worker'a özel alan adı bağlayınca DNS kaydı otomatik açılır.
**Dikkat:** Yeni VPS projesinde sıra: önce A kaydı (proxy açık), sonra Caddyfile bloğu, sonra kurulum betiği. Sıra tersine olursa Caddy sertifika alamaz.
**Senaryo:** Yeni bir VPS projesi "stok.ysfdurak.com" adresinde açılacak. Cloudflare'de ilk ne yaparsın? → DNS → Records'ta "stok" adında A kaydı açarım, değer VPS'in IP'si, proxy açık (turuncu bulut). Sonra sunucuda Caddyfile'a blok eklenir ve kurulum betiği çalışır.
**Karşılaştırma:** A: ad → IPv4 adresi (sunucu)
AAAA: ad → IPv6 adresi
CNAME: ad → başka bir ad (takma ad)
TXT: doğrulama ve e-posta kuralları (SPF, DKIM, DMARC)
MX: alan adının e-postasını kim alır
**Anahtar:** A kaydı, IP, turuncu|proxy, Caddyfile

### Proxy durumu: turuncu ve gri bulut
**Nerede:** DNS kaydının "Proxy status" sütunu
**Ne işe yarar:** Turuncu bulut (Proxied) trafiğin Cloudflare'den geçtiği demek: ziyaretçi sunucunun gerçek IP'sini görmez, SSL, güvenlik duvarı ve önbellek devreye girer. Gri bulut (DNS only) yalnız adres çözer, trafik doğrudan sunucuya gider.
**Senin projelerinde:** Bütün kayıtlar turuncu olmalı. 23 Kasım'da diyalog ve destek kayıtlarını kontrol ettin; `cloudflare-kaynak.sh` 80/443'ü yalnız Cloudflare adreslerine açtığı için gri bir kayıt bu betikten sonra çalışmaz.
**Dikkat:** Gri bulutla bırakılan kayıt sunucunun IP'sini herkese gösterir.
**Senaryo:** cloudflare-kaynak.sh çalıştıktan sonra bir alt adres hiç açılmıyor, diğerleri çalışıyor. İlk neye bakarsın? → O adın DNS kaydının bulutuna. Gri ise trafik Cloudflare'den geçmiyor; sunucu yalnız Cloudflare'den gelen bağlantıyı kabul ettiği için istek reddediliyor. Turuncuya çevirmek yeter.
**Akış:** Ziyaretçi emanet.ysfdurak.com yazar → DNS Cloudflare'in IP'sini verir (turuncu bulut) → Cloudflare: HTTPS, WAF, bot koruması, önbellek → isteği sunucunun gerçek IP'sine iletir → Caddy → uygulama
**Anahtar:** turuncu, gri, gerçek IP, cloudflare-kaynak

### Ad sunucuları (nameserver)
**Nerede:** ysfdurak.com → Overview (ya da DNS → Records sayfasının altı)
**Ne işe yarar:** Alan adının DNS'ini kimin yönettiğini belirler. Alan adını satın aldığın yerde Cloudflare'in verdiği iki ad sunucusu yazılıdır; bu yüzden DNS kayıtları Cloudflare'den yönetilir.
**Senin projelerinde:** ysfdurak.com Cloudflare'den alındı ve DNS'i Cloudflare'de; ayrıca bir ad sunucusu ayarı gerekmedi.
**Anahtar:** ad sunucu|nameserver, DNS kimde

## SSL/TLS ve sertifikalar

### SSL/TLS şifreleme modu
**Nerede:** ysfdurak.com → SSL/TLS → Overview
**Ekran:** ortak/cf-ssl.webp | Şifreleme modu Full (strict): tarayıcı → Cloudflare → köken sunucusu iki bağlantı da şifreli; altta TLS sürümüne göre trafik
**Ne işe yarar:** Cloudflare ile senin sunucun arasındaki bağlantının nasıl kurulacağını seçer. Flexible: Cloudflare-sunucu arası şifresiz. Full: şifreli ama sertifika doğrulanmaz. Full (strict): şifreli ve sunucunun sertifikası geçerli olmalı.
**Senin projelerinde:** VPS için Full (strict) seçildi (`sunucu/README.md`, 2. aşama). Caddy gerçek sertifika aldığı için strict sorunsuz çalışıyor.
**Dikkat:** Flexible ile Caddy'nin HTTPS yönlendirmesi birleşince sonsuz yönlendirme döngüsü olur.
**Senaryo:** Bir alt adreste tarayıcı "çok fazla yönlendirme" hatası veriyor. Cloudflare'de nereye bakarsın? → SSL/TLS modu Flexible ise Cloudflare sunucuya HTTP ile gider, Caddy HTTPS'e yönlendirir, Cloudflare yine HTTP ile gider: döngü. Mod Full (strict) olmalı.
**Karşılaştırma:** Off: şifre yok; kullanılmaz
Flexible: ziyaretçi-Cloudflare şifreli; Cloudflare-sunucu düz; güvensiz, yönlendirme döngüsü yapabilir
Full: iki yol şifreli; sunucu sertifikası doğrulanmaz
Full (strict): iki yol şifreli ve sunucu sertifikası geçerli olmalı; senin ayarın
**Anahtar:** Full (strict), Flexible, şifreli, sertifika

### Edge Certificates: Always Use HTTPS, HSTS
**Nerede:** ysfdurak.com → SSL/TLS → Edge Certificates
**Ekran:** ortak/cf-edge-sertifika.webp | Edge Certificates: paylaşılan evrensel sertifika ve her Worker özel alan adı için Cloudflare'in kendiliğinden ürettiği "Advanced" sertifikalar (butce, tesvik, kiyas…), her biri yenilenme tarihiyle
**Ne işe yarar:** Ziyaretçiyle Cloudflare arasındaki sertifikayı Cloudflare kendisi verir ve yeniler. Always Use HTTPS http isteğini https'e çevirir. HSTS tarayıcıya "bu siteye bir daha yalnız HTTPS ile gel" der.
**Senin projelerinde:** HSTS başlığı ayrıca Caddy'de ve Worker yanıtlarında da gönderiliyor (`GUVENLIK_TEMELI.md` 2 ve 4).
**Dikkat:** HSTS bir kez açılıp tarayıcılara yayıldıktan sonra kapatmak aylar sürer; HTTPS'siz alt adres kalmamalı.
**Anahtar:** sertifika, HTTPS, HSTS

### Origin sertifikası ve DNS doğrulaması
**Nerede:** Sunucu tarafında Caddy; Cloudflare'de Settings → User settings → API credentials
**Ne işe yarar:** Sunucunun kendi sertifikası. Caddy bunu Let's Encrypt'ten DNS doğrulamasıyla alır: Cloudflare API'si üzerinden geçici bir TXT kaydı yazar, sahipliği kanıtlar, sonra kaydı siler.
**Senin projelerinde:** Caddy'nin kullandığı "Edit zone DNS" yetkili token sunucuda `sunucu/altyapi/.env` dosyasında, GitHub'a girmez.
**Dikkat:** Token yalnız ysfdurak.com bölgesine ve yalnız DNS düzenleme yetkisiyle sınırlı olmalı.
**Anahtar:** DNS doğrulama, TXT, token, .env

## Güvenlik

### WAF özel kuralları (Custom rules)
**Nerede:** ysfdurak.com → Security → Security rules
**Ekran:** ortak/cf-guvenlik-kurallari.webp | Security rules: ücretsiz planda 5 özel kural ve 1 hız sınırı kuralı hakkı; yönetilen kurallar ücretli plan ister. Aralık 2026'da hiç özel kural yok.
**Ne işe yarar:** Gelen isteği koşula göre engeller, doğrular ya da geçirir: ülke, IP, adres, kullanıcı ajanı gibi.
**Senin projelerinde:** `IZLEME.md`'ye göre sağlık kontrolü bir gün bütün adreslerde 403 alırsa, `ysfdurak-saglik-kontrolu` kullanıcı ajanına izin veren bir kural eklenir.
**Senaryo:** Sağlık kontrolü bir sabah her adreste aynı anda HTTP 403 verdi, siteler tarayıcıdan açılıyor. Ne yaparsın? → Kesinti değil, Cloudflare'in bot koruması GitHub sunucularını bot sanmış. Security → WAF'ta ysfdurak-saglik-kontrolu kullanıcı ajanına izin kuralı eklenir.
**Akış:** İstek Cloudflare'e gelir → WAF kuralları sırayla: ülke, yol, kullanıcı ajanı, hız → eşleşen kural: engelle, meydan okuma (challenge) ya da kaydet → geçen istek sunucuya → Security Events'te iz
**Anahtar:** kural, kullanıcı ajanı, izin, 403

### Bot koruması ve Security Events
**Nerede:** ysfdurak.com → Security → Settings (Bot fight mode); Security → Analytics (engellenen istekler)
**Ekran:** ortak/cf-guvenlik-ayarlari.webp | Security → Settings: ayarlar tehdit türüne göre gruplu (API abuse, Bot traffic, Client side abuse, DDoS); Cloudflare'in yönetilen kural seti ücretsiz planda da hep açık
**Ne işe yarar:** Bot Fight Mode bilinen bot desenlerine zorluk sayfası gösterir. Security → Analytics hangi isteğin hangi kural yüzünden engellendiğini listeler; yanlış engeli burada bulursun.
**Senin projelerinde:** Otomatik testler ve ölçüm betiği bot gibi görünebilir; engel olursa Events'te kural adı görünür.
**Anahtar:** Bot Fight, Events|olaylar, engellendi

### Turnstile (insan doğrulaması)
**Nerede:** Hesap → Application security → Turnstile
**Ne işe yarar:** CAPTCHA yerine görünmez ya da tek tıklık insan doğrulaması; site anahtarı sayfaya, gizli anahtar sunucuya konur.
**Senin projelerinde:** Henüz yok. Yapılacaklar listende "demo kötüye kullanılırsa Turnstile site anahtarı oluştur, Claude formlara ekler" diye duruyor.
**Anahtar:** site anahtarı, gizli anahtar, form

## Önbellek ve kurallar

### Browser Cache TTL ve önbellek ayarları
**Nerede:** ysfdurak.com → Caching → Configuration
**Ekran:** ortak/cf-onbellek.webp | Caching → Configuration: önbelleği tamamen ya da seçerek temizleme (Purge), bayat işaretleme (Invalidate) ve önbellek düzeyi
**Ne işe yarar:** Cloudflare'in ve tarayıcının dosyaları ne kadar süre saklayacağını belirler. "Respect Existing Headers" uygulamanın kendi Cache-Control başlığına uyar.
**Senin projelerinde:** 25 Kasım'da "Respect Existing Headers" yapıldı; böylece API yanıtlarındaki `no-store` ve sürümlü dosyaların uzun önbelleği uygulamanın kararıyla çalışıyor.
**Dikkat:** Cloudflare kendi süresini dayatırsa yeni sürüm yayınlandığında ziyaretçi eski dosyayı görebilir.
**Karşılaştırma:** Tarayıcı önbelleği: ziyaretçinin cihazında; Browser Cache TTL ve Cache-Control belirler
Kenar önbelleği (CDN): Cloudflare veri merkezinde; statik dosyalar; Purge ile boşalır
Uygulama önbelleği: sunucu belleğinde; hesap sonucu; veri değişince geçersiz
Önbelleğe alınmaz: kişisel veri; Cache-Control: no-store
**Anahtar:** Respect Existing Headers, Cache-Control, no-store

### Önbelleği temizleme (Purge cache)
**Nerede:** ysfdurak.com → Caching → Configuration → Purge Cache
**Ne işe yarar:** Cloudflare'in sakladığı kopyaları siler; ilk istek yeniden sunucudan gelir.
**Senin projelerinde:** Statik sitede yeni sürümden sonra eski içerik görünürse önce tarayıcıda Ctrl+F5, yine eskiyse purge.
**Anahtar:** purge|temizle, Ctrl+F5, eski içerik

### Yönlendirmeler (Redirect Rules ve _redirects)
**Nerede:** ysfdurak.com → Rules → Redirect Rules; sitede `public/_redirects`
**Ne işe yarar:** Bir adresi başka adrese 301/302 ile gönderir.
**Senin projelerinde:** ysfdurak.com yönlendirmeleri panelden değil depodaki `_redirects` dosyasından yapılıyor; böylece kodla birlikte sürümlenir ve bağlantı kontrolü bunları da sınar. Kök adresteki dil seçimi ise `worker/kok.js`'te.
**Anahtar:** _redirects, 301, depoda|kodla

### E-posta adresi gizleme (Email Address Obfuscation)
**Nerede:** ysfdurak.com → Security → Settings (eskiden Scrape Shield menüsündeydi)
**Ne işe yarar:** Sayfadaki e-posta adreslerini botlardan gizlemek için HTML'i değiştirir.
**Senin projelerinde:** Kullanılmıyor: Workers ve statik sunumda uygulanmayabiliyor, uygulandığında ETag'i bozuyor (Pusula'da bu yüzden kapalı). Adres bunun yerine `Eposta.astro` ile kodlu yazılıyor.
**Anahtar:** ETag, Eposta.astro, kapalı

## Workers & Pages (kod çalıştırma)

### Worker oluşturma ve depoya bağlama (Workers Builds)
**Nerede:** Hesap → Compute → Workers & Pages → Create application → Import a repository
**Ekran:** ortak/cf-workers.webp | Workers & Pages: her proje bir uygulama, yanında bağlı GitHub deposu ve son derleme; üstte günlük 100.000 istek hakkından kullanılan
**Ne işe yarar:** GitHub deposunu Cloudflare'e bağlar; main'e her gönderimde Cloudflare depoyu çeker, derler ve yayınlar. PR dallarında önizleme derlemesi yapar.
**Senin projelerinde:** ysfdurak.com, İvme (ivme ve ivme-en iki ayrı proje), Measure Sieve, Kıyas, Sorgu Haritası, Sentetik, Teşvik, Sırdaş, Zaman Etüdü, Duruş, Aday ve İngilizce Atölyesi böyle yayında. Kesit uygulamaları ise GitHub Pages'te. PR'lardaki "Workers Builds: <ad>" kontrol satırı bu derlemedir.
**Dikkat:** Derleme kırmızıysa site eski sürümde kalır ve sağlık kontrolü bunu görmez; bu yüzden `cf-derleme.yml` kırmızı derlemede issue açar.
**Senaryo:** Yeni bir statik araç "kesit-excel" dışında bir Workers projesi olarak yayına alınacak. Panelde adımlar? → Workers & Pages → Create → Import a repository → depoyu seç, proje adını yaz, derleme komutunu onayla. İlk yayından sonra Settings → Domains & Routes'tan özel alan adını ekle.
**Akış:** GitHub'a push → Cloudflare GitHub App olayı alır → Workers Builds: npm ci ve derleme → yeni sürüm yayına çıkar → Deployments'ta listelenir → sorun olursa Rollback ile önceki sürüme
**Anahtar:** Import a repository, main, derle|build, Workers Builds

### Özel alan adı (Domains & Routes)
**Nerede:** Worker → Settings → Domains & Routes
**Ne işe yarar:** Worker'ı `ad.workers.dev` yerine kendi adresinle (ör. ivme.ysfdurak.com) yayınlar; DNS kaydını ve sertifikayı Cloudflare kendisi açar.
**Senin projelerinde:** ivme.ysfdurak.com, measure-sieve.ysfdurak.com, kiyas.ysfdurak.com, sentetik.ysfdurak.com, tesvik.ysfdurak.com bu yolla bağlandı.
**Anahtar:** custom domain|özel alan adı, workers.dev, otomatik

### Değişkenler ve gizli değerler (Variables and Secrets)
**Nerede:** Worker → Settings → Variables and Secrets; komut satırında `npx wrangler secret put AD`
**Ekran:** ortak/cf-worker-ayarlar.webp | ysfdurak-com Worker'ının Settings sekmesi: sağda bölümler (Variables and secrets, Bindings, Observability, Runtime, Builds, Trigger events, General, Danger zone); günlükler (Logs) kapalı
**Ne işe yarar:** Kodun okuduğu ayarları kod dışında tutar. Değişken herkesin görebileceği ayar, secret ise bir kez yazılıp bir daha gösterilmeyen gizli değer.
**Senin projelerinde:** İvme kurum kurulumunda `IVME_DEMO=0` ve `npx wrangler secret put IVME_ILK_SIFRE` (en az 12 karakter) gerekiyor; yoksa uygulama açılmıyor. Demo ayarları (`IVME_VITRIN`) `wrangler.jsonc`'de.
**Dikkat:** Gizli değeri `wrangler.jsonc`'ye yazma; açık depoda herkes görür.
**Anahtar:** secret, wrangler secret put, wrangler.jsonc, açık depo

### Derlemeler, yayınlar ve geri alma (Deployments)
**Nerede:** Worker → Deployments (ve Builds)
**Ekran:** ortak/cf-worker-yayinlar.webp | Deployments: etkin sürüm trafiğin %100'ünü alıyor; altta her birleştirmenin derlemesi, durumu (Ready), süresi ve dalı; satırın ⋯ menüsünden eski sürüme dönülür
**Ne işe yarar:** Her yayının listesi; derleme günlüğü, hangi commit'ten çıktığı ve bir önceki sürüme tek tıkla geri dönme (rollback).
**Senin projelerinde:** 26 Kasım'da geçersiz derleme anahtarı yüzünden derlemeler düştü; nedeni Builds günlüğünde görünüyordu.
**Senaryo:** Yeni yayından sonra İvme demosu hata veriyor, düzeltme bir saat sürecek. Ne yaparsın? → Worker → Deployments'tan bir önceki sürüme rollback; düzeltme PR'ı birleşince yeni yayın yine en üste geçer.
**Anahtar:** rollback|geri al, günlük|log, commit

### Günlükler (Logs, Observability) ve wrangler tail
**Nerede:** Worker → Logs / Observability; komut: `npx wrangler tail <ad>`
**Ne işe yarar:** Worker'ın canlı isteklerini ve hatalarını gösterir; tail komutu bunları terminale akıtır.
**Senin projelerinde:** Workers projesinde sunucu olmadığı için `docker logs`'un karşılığı budur.
**Anahtar:** tail, canlı, hata

### D1 (SQLite veritabanı)
**Nerede:** Hesap → Storage & databases → D1 SQLite Database
**Ekran:** ortak/cf-d1.webp | D1: 6 veritabanı (ücretsiz planda 10), okunan ve yazılan satır, toplam boyut ve faturalanan kullanım
**Ne işe yarar:** Workers'tan kullanılan sunucusuz SQLite. Panelde Console ile SQL çalıştırılır; Time Travel ile geçmiş bir ana geri dönülebilir.
**Senin projelerinde:** İvme'nin verisi D1'de: `workspace` tablosunda tek satırda JSON (1,9 MB kayıt sınırı, ≈800 öneri). Komut satırında `npx wrangler d1 execute <db> --command "SELECT ..."`.
**Dikkat:** Satır başına boyut sınırı var; büyük veri tek kayıtta tutulmaz.
**Anahtar:** SQLite, Console, Time Travel, 1,9 MB

### R2 (nesne depolama)
**Nerede:** Hesap → Storage & databases → R2 Object Storage → bucket; R2 → Manage API tokens
**Ekran:** ortak/cf-r2.webp | R2: bu ayki işlem sayıları ve toplam 743 kB depolama, faturalanan kullanım 0 $; hesap kimliği gizlendi
**Ne işe yarar:** Dosya (nesne) saklama; S3 ile uyumlu. Çıkış (indirme) ücreti yok.
**Senin projelerinde:** VPS'in gece yedekleri `ysfdurak-yedek` bucket'ına gidiyor; yalnız o bucket'a "Object Read & Write" yetkili token var. Yedekler rclone crypt ile şifreli, 30 gün saklanıyor.
**Dikkat:** Token'ı bütün hesaba değil tek bucket'a sınırla.
**Anahtar:** bucket, Object Read & Write, rclone, 30 gün

### Kök adres Worker'ı ve run_worker_first
**Nerede:** ysfdurak.com deposu → `worker/kok.js`, `wrangler.jsonc`
**Ne işe yarar:** Statik sitenin önüne yalnız belirli adreslerde çalışan küçük bir kod koyar.
**Senin projelerinde:** `ysfdurak.com/` kökünde tarayıcı dili Türkçeyse /tr/, değilse /en/; Googlebot gibi dil bilgisi olmayana /tr/. Diğer sayfalar doğrudan statik dosyadan gelir, Worker çalışmaz.
**Anahtar:** kok.js, run_worker_first, tarayıcı dili

## Hesap ve erişim

### API anahtarları (Settings → API credentials)
**Nerede:** Sol alt Settings → User settings → API credentials (kişisel); Account settings → Account API tokens (hesaba bağlı)
**Ne işe yarar:** Programların Cloudflare'de iş yapması için sınırlı yetkili anahtar. Şablondan ("Edit zone DNS") ya da özel izinle oluşturulur; bölge, süre ve IP kısıtı konabilir.
**Senin projelerinde:** Caddy için "Edit zone DNS" (yalnız ysfdurak.com), R2 yedek için bucket token'ı, Workers Builds'in kendi anahtarı, kurulum bildiriminin e-postası için "Email Sending: Edit".
**Dikkat:** Global API Key kullanma; her iş için ayrı, en dar yetkili token.
**Senaryo:** R2 anahtarının sızdığından şüpheleniyorsun. İlk iki adım? → API Tokens'ta (ya da R2 → Manage API tokens) anahtarı iptal edip yenisini üretmek, sunucudaki /etc/ysf-yedek.env'i güncellemek. Yedekler istemci tarafında şifreli olduğu için sızan anahtarla içerik okunamaz.
**Karşılaştırma:** API Token (önerilen): seçilen hesap ve alan adı; seçilen izin (ör. DNS düzenle); süre ve IP sınırı verilebilir
Global API Key: hesabın her şeyine erişir; sızarsa her şey gider; kullanma
**Anahtar:** en dar yetki, Edit zone DNS, iptal|roll, Global API Key

### Zero Trust Access (giriş kapısı)
**Nerede:** Hesap → Zero Trust → Access controls → Applications
**Ne işe yarar:** Bir adresin önüne giriş koyar: yalnız izin verdiğin e-postalar tek kullanımlık kodla girer; uygulamanın kendi giriş sistemi gerekmez.
**Senin projelerinde:** Hâkimiyet Atölyesi kapsamında web girişi için önerildi; şu an Ünite Atölyesi claude.ai hesabıyla açıldığı için gerekmedi.
**Akış:** Kullanıcı korunan adrese gider → Cloudflare Access giriş ister (e-posta kodu ya da kurum hesabı) → kural tutarsa geçiş belirteci → istek uygulamaya ulaşır; tutmazsa uygulama isteği hiç görmez
**Anahtar:** e-posta, tek kullanımlık kod, kapı|giriş

### E-posta gönderimi (Email Service)
**Nerede:** Hesap → Compute → Email Service → Email Sending
**Ne işe yarar:** Doğrulanmış alan adından program yoluyla e-posta gönderir.
**Senin projelerinde:** Ölçüm servisinin kurulum bildirimi e-postası için: `CF_HESAP_ID`, `CF_EPOSTA_ANAHTAR`, `KURULUM_EPOSTA_KIMDEN`, `KURULUM_EPOSTA_KIME` (`KURUMA_HAZIR.md`).
**Anahtar:** alan adı doğrulama, anahtar, bildirim

## Komut satırı: wrangler

### wrangler komutları
**Nerede:** Proje klasöründe terminal (`npx wrangler ...`)
**Ne işe yarar:** Cloudflare Workers'ın komut satırı aracı. `wrangler dev` yerelde çalıştırır, `wrangler deploy` yayınlar, `wrangler secret put` gizli değer yazar, `wrangler d1 execute` SQL çalıştırır, `wrangler tail` canlı günlük akıtır.
**Senin projelerinde:** Projelerin çoğu Workers Builds ile yayınlandığı için deploy elle çalıştırılmıyor; elle kullanılanlar secret put ve d1 execute. İvme'nin Docker kurulumunda wrangler yerel kipte çalışıyor ve geliştirme gezgini kapatıldı (`X_LOCAL_EXPLORER=false`).
**Dikkat:** Yerel kipteki geliştirme gezgini veritabanını okuyup yazmaya açar; kurumda kapalı olmalı.
**Ağaç:** wrangler
- login / whoami (hesap)
- dev (yerelde çalıştır)
- deploy (yayınla)
- tail (canlı günlük)
- secret put (gizli değer)
- d1 execute / d1 export (veritabanı)
- r2 object put / get (nesne depolama)
**Anahtar:** dev, deploy, secret put, d1 execute, tail

## Alan adı: Overview ve Analytics

### Overview: Under Attack, Development Mode, hızlı işlemler
**Nerede:** ysfdurak.com → Overview
**Ne işe yarar:** Sitenin özeti: etkin mi, ad sunucuları, son 24 saat trafik. Hızlı işlemler: **Under Attack Mode** (her ziyaretçiye birkaç saniyelik tarayıcı denetimi; saldırı sırasında açılır), **Development Mode** (3 saat önbelleği atlar; değişikliği hemen görmek için), **Purge cache**.
**Ne zaman:** Site yoğun saldırı alıyorsa Under Attack geçici açılır; iş bitince kapatılır (gerçek kullanıcıyı da yavaşlatır, API ve MCP istemcilerini bozabilir).
**Anahtar:** Under Attack geçici, Development Mode 3 saat, Purge

### Analytics ve Observability (alan adı)
**Nerede:** ysfdurak.com → Analytics; ysfdurak.com → Observability → Logs, Traces, Export, Logpush, OpenTelemetry, Dashboards
**Ne işe yarar:** HTTP Traffic: istek sayısı, ülke, durum kodu, önbellekten karşılanan oran. Web analytics: çerezsiz ziyaretçi ölçümü (sayfa görüntüleme, Core Web Vitals). Security: engellenen ve meydan okunan istekler. Instant Logs: canlı istek akışı (ücretli planlarda). Logpush: kayıtları R2 ya da başka depoya sürekli gönderir.
**Alternatifler:** Kendi ölçüm servisi (ekran ve işlem adlarıyla huni); Cloudflare yalnız istek düzeyini görür, uygulamanın içini görmez.
**Senin projelerinde:** Ürün ölçümü ortak ölçüm servisinde (`olcum.ysfdurak.com`); Cloudflare analizleri trafik ve saldırı için.
**Anahtar:** HTTP Traffic, çerezsiz Web analytics, Instant Logs, Logpush

## Alan adı: DNS ve Email ayrıntıları

### DNS Settings: DNSSEC ve CNAME düzleştirme
**Nerede:** ysfdurak.com → DNS → Settings
**Ekran:** ortak/cf-dns-ayarlar.webp | DNS → Settings: Cloudflare'in verdiği iki ad sunucusu (alan adı kaydında bunlar yazılı olmalı), altta DNSSEC, çoklu imzalayıcı ve çoklu sağlayıcı ayarları
**Ne işe yarar:** DNSSEC DNS cevaplarını imzalar; araya giren biri sahte IP veremez (alan adı kayıt firmasına DS kaydı eklenir; alan adı Cloudflare'den alındıysa tek tık). CNAME düzleştirme kök alan adında (`ysfdurak.com`) CNAME kullanmayı mümkün kılar. DNS → Analytics hangi kayda ne kadar sorgu geldiğini gösterir.
**Dikkat:** Alan adını başka kayıt firmasına taşırken önce DNSSEC kapatılır, yoksa site erişilemez olabilir.
**Anahtar:** DNSSEC imza, DS kaydı, CNAME düzleştirme, taşımadan önce kapat

### Email Routing: alan adına e-posta adresi
**Nerede:** ysfdurak.com → Email → Email Routing
**Ne işe yarar:** `iletisim@ysfdurak.com` gibi adreslere gelen postayı kişisel kutuna (Gmail) yönlendirir; posta sunucusu gerekmez. Cloudflare MX ve SPF kayıtlarını kendisi ekler. Bir Worker'a da yönlendirilebilir (gelen postayı kodla işlemek).
**Alternatifler:** Google Workspace ya da Microsoft 365: gönderme ve tam posta kutusu, ücretli. Routing yalnız alır ve iletir.
**Anahtar:** alma ve iletme, MX otomatik, Worker'a posta

### DMARC Management
**Nerede:** ysfdurak.com → Email → DMARC Management
**Ekran:** ortak/cf-dmarc.webp | DMARC Management (6 Aralık 2026, kayıt eklenmeden önce): DMARC kaydı yok (N/A), SPF "soft fail" uyarısı, DKIM kullanılıyor, BIMI yok; rapor toplamak için Enable DMARC Management
**Ne işe yarar:** Alan adın adına kimlerin e-posta gönderdiğini raporlardan gösterir; sahte gönderimleri (phishing) görmeni ve DMARC politikasını `none` → `quarantine` → `reject` diye sıkılaştırmanı sağlar.
**Akış:** SPF: hangi sunucular gönderebilir → DKIM: e-posta imzalı mı → DMARC: ikisi tutmazsa ne yapılsın (none, quarantine, reject) ve rapor nereye → DMARC Management raporları okur
**Anahtar:** SPF, DKIM, DMARC politikası, sahte gönderim

## Alan adı: SSL/TLS, Security ve hız

### Client Certificates ve Custom Hostnames
**Nerede:** ysfdurak.com → SSL/TLS → Client Certificates, Custom Hostnames, Staging Certificates
**Ne işe yarar:** Client Certificates (mTLS): yalnız sertifikası olan cihaz ya da programın bağlanmasına izin verir (makineler arası API). Custom Hostnames (Cloudflare for SaaS): müşterilerin kendi alan adını senin uygulamana bağlaması (`oneri.kurum.com` → İvme). Staging: yeni sertifikayı canlıya almadan denemek.
**Ne zaman:** İvme'yi çok kurumlu SaaS olarak satsaydın Custom Hostnames, kurum içi makineler arası bağlantıda mTLS.
**Anahtar:** mTLS, Custom Hostnames SaaS, Staging

### Security Overview, Analytics ve Web assets
**Nerede:** ysfdurak.com → Security → Overview, Analytics, Account Abuse Protection, Web assets
**Ekran:** ortak/cf-guvenlik-ozet.webp | Security Overview: henüz tarama yapılmamış; öneriler listesinde Bot Fight Mode'u açmak (orta) ve AI Labyrinth (düşük) bekliyor
**Ne işe yarar:** Overview önerileri ve yanlış ayarları tek yerde toplar ("şu kural açık değil"). Analytics bütün istekleri ve engellenenleri örnek kayıtlarla gösterir; bir kayıttan doğrudan kural oluşturulur. Web assets Cloudflare'in keşfettiği adresleri (API uçları dahil) listeler; hangisinin korunması gerektiğini söylersin.
**Anahtar:** öneriler, örnek kayıttan kural, uç keşfi

### Security rules: özel kurallar, hız sınırı, yönetilen kurallar
**Nerede:** ysfdurak.com → Security → Security rules
**Ne işe yarar:** Custom rules: kendi koşulun (yol, ülke, bot puanı) → engelle, meydan oku, atla. Rate limiting rules: bir adrese dakikada en çok N istek. Managed rules: Cloudflare'in hazır saldırı kuralları (SQL enjeksiyonu, XSS, bilinen açıklar; ücretsiz planda temel set). IP Access rules ve Lists: IP ya da ülke listesi.
**Karşılaştırma:** Custom rule: kendi koşulun; senin kuralın, senin sorumluluğun
Rate limiting: aynı kaynaktan çok istek; giriş ve API uçlarında
Managed rules: bilinen saldırı kalıpları; Cloudflare günceller
IP Access ve Lists: belli IP, ağ ya da ülke; en basit
**Senin projelerinde:** Uygulamanın kendi hız sınırı da var; Cloudflare'deki kural ilk kapı, uygulamadaki son kapı.
**Anahtar:** custom rule, rate limiting, managed rules, IP listesi

### Security Settings: bot, DDoS, güvenlik düzeyi
**Nerede:** ysfdurak.com → Security → Settings
**Ne işe yarar:** Tehdit türüne göre ayarlar: Bot fight mode ve AI botlarını engelleme, DDoS koruması (her planda açık, hassasiyet ayarı), meydan okuma geçerlilik süresi (Challenge Passage), tarayıcı bütünlük denetimi.
**Dikkat:** Bot fight mode, kendi programlarının (izleme betiği, MCP istemcisi) isteklerini de engelleyebilir; sorun olursa o yol için atlama kuralı yazılır.
**Anahtar:** bot fight, DDoS her planda, Challenge Passage, atlama kuralı

### Speed: Observatory ve ayarlar
**Nerede:** ysfdurak.com → Speed → Observatory, Origin Analytics, Real user monitoring, Synthetic monitoring, Settings, Smart Shield
**Ne işe yarar:** Observatory sayfayı Lighthouse ile test eder ve önerir. Real user monitoring gerçek ziyaretçilerin açılış sürelerini gösterir. Settings: Brotli sıkıştırma, Early Hints, HTTP/3, görüntü iyileştirme (Polish, ücretli), Rocket Loader (betikleri ertelemek; bazı uygulamaları bozar).
**Senin projelerinde:** İstemci performansı ölçümü GitHub Actions'ta Lighthouse ile yapılıyor (`istemci-performans.yml`).
**Dikkat:** Rocket Loader ve otomatik betik değişiklikleri sıkı CSP ile çatışabilir; açmadan önce dene.
**Anahtar:** Observatory Lighthouse, RUM, Brotli Early Hints, Rocket Loader dikkat

### Caching: Cache Rules, Tiered Cache, Cache Reserve
**Nerede:** ysfdurak.com → Caching → Overview, Configuration, Cache Rules, Tiered Cache, Cache Reserve
**Ne işe yarar:** Cache Rules hangi adresin ne kadar süre önbellekte kalacağını belirler (ör. `/img/*` 30 gün, `/api/*` hiç). Tiered Cache: veri merkezleri önce birbirine sorar, sunucuna daha az istek gelir. Cache Reserve: önbelleği R2'de kalıcı tutar (ücretli).
**Akış:** İstek gelir → Cache Rules: bu adres önbelleğe alınır mı → kenar önbellekte var mı (HIT) → yoksa üst katman veri merkezi (Tiered) → yoksa sunucuya git (MISS) → cevabı sakla
**Anahtar:** Cache Rules, HIT MISS, Tiered Cache, Cache Reserve

### Rules: yönlendirme, dönüştürme, köken ve yapılandırma kuralları
**Nerede:** ysfdurak.com → Rules → Overview (bütün kural türleri tek listede: Redirect, URL Rewrite, Configuration, Origin, istek ve cevap başlığı dönüştürme, Cache, Compression, Trace), Redirect Rules, Rule simulator, Snippets, Cloud Connector, Page Rules, Settings
**Ekran:** ortak/cf-kurallar.webp | Rules → Overview: www'yi ana adrese yönlendiren kural ve Pusula için yapılandırma kuralı etkin
**Ne işe yarar:** Redirect rules: adres yönlendirme. Transform rules: istek ya da cevap başlığını, adresi değiştirme (ör. güvenlik başlığı ekleme). Origin rules: isteği başka sunucuya ya da porta gönderme. Configuration rules: belli yolda ayar değiştirme (ör. `/api` için bot korumasını kapatma). Snippets: küçük JavaScript ile istek ve cevabı değiştirme. Trace: bir isteğin hangi kurallardan geçtiğini gösterir. Page Rules eski yöntem; yeni işte kullanılmaz.
**Senin projelerinde:** Workers projelerinde başlıklar ve yönlendirmeler kodda ya da `_redirects`'te; kural yerine kodda olunca depoda görünür ve sürümlenir.
**Anahtar:** Redirect, Transform, Origin, Configuration, Trace, Page Rules eski

### Traffic ve Network
**Nerede:** ysfdurak.com → Traffic (Argo Smart Routing, Load Balancing, Health Checks, Waiting Room); → Network
**Ekran:** ortak/cf-ag.webp | Network: IPv6 açık, gRPC kapalı, WebSockets açık; altta Pseudo IPv4 ve diğerleri
**Ekran:** ortak/cf-saglik-kontrolu.webp | Health Checks: ücretsiz planda hak sıfır (Pro gerekir); artık Smart Shield'in parçası
**Ne işe yarar:** Load Balancing: birden çok sunucu arasında yük dağıtır, sağlıksız olanı devreden çıkarır (ücretli). Health Checks: sunucunu dışarıdan yoklar ve e-posta atar (ücretsiz planda hak yok, Pro gerekir). Waiting Room: çok yoğunlukta ziyaretçiyi sıraya alır (bilet satışı gibi). Argo: daha hızlı ağ yolu (ücretli). Network: HTTP/3, WebSockets (sürekli bağlantı), IPv6, en büyük yükleme boyutu (ücretsiz planda 100 MB), gRPC.
**Ne zaman:** Tek VPS'te Load Balancing gereksiz; ikinci sunucu eklenince gerekir. Kesinti izleme bizde GitHub Actions'taki sağlık kontrolüyle yapılıyor; Health Checks ücretli planla ikinci yol olabilir.
**Dikkat:** 100 MB yükleme sınırı büyük dosya kabul eden projelerde (video) Cloudflare'den geçen yüklemeyi keser.
**Anahtar:** Load Balancing, Health Checks, Waiting Room, 100 MB sınır, WebSockets

### AI Crawl Control, Agent Readiness, Workers Routes, Hotlink koruması
**Nerede:** ysfdurak.com → AI Crawl Control; Agent Readiness; Workers Routes; Security → Settings (Hotlink Protection)
**Ekran:** ortak/cf-ai-tarayici.webp | AI Crawl Control: son 7 günde yapay zekâ tarayıcılarından yaklaşık 5.650 istek; en çok okunan adres pusula.ysfdurak.com/mcp, isteklerin 2.970'i Claude-User'dan
**Ekran:** ortak/cf-worker-rotalari.webp | Workers Routes: rota yok; projeler Worker'a rota yerine özel alan adıyla (Custom Domain) bağlı
**Ne işe yarar:** Hotlink Protection (başka sitenin senin görsellerini kendi sayfasında göstermesini engeller). AI Crawl Control: yapay zekâ tarayıcılarının (GPTBot, ClaudeBot vb.) siteni okumasını izler, izin verir ya da engeller; `robots.txt`'i yönetir. Agent Readiness: sitenin yapay zekâ ajanlarına hazırlığı (sayfaları Markdown olarak sunma, WebMCP, deneme alanı). Workers Routes: bir adres kalıbını (`ysfdurak.com/api/*`) bir Worker'a bağlar.
**Anahtar:** Hotlink Protection, AI tarayıcıları, robots.txt, route kalıbı

## Hesap: Compute, AI ve depolama

### Compute: Workers dışındaki işlem ürünleri
**Nerede:** Hesap → Compute → Durable Objects, Queues, Workflows, Containers, Browser Run, VPC, Workers for Platforms, Observability
**Ne işe yarar:** Durable Objects: tek bir nesnede güçlü tutarlılık ve durum (sohbet odası, sayaç, ortak belge). Queues: işi kuyruğa at, arka planda işle (e-posta gönderimi). Workflows: çok adımlı, kendini yeniden deneyen uzun işler. Containers: Worker'dan kap çalıştırma (Python, ağır kütüphane). Browser Run: sunucuda başsız tarayıcı (ekran görüntüsü, PDF). Workers for Platforms: müşterilerin kendi kodunu senin platformunda çalıştırması.
**Ne zaman:** İvme'nin giden kutusu Queues ile, uzun rapor üretimi Workflows ile yapılabilirdi; Emanet'in Python modeli Containers ile Cloudflare'e taşınabilir (VPS yerine).
**Anahtar:** Durable Objects durum, Queues kuyruk, Workflows uzun iş, Containers Python

### Workers AI, AI Gateway, AI Search
**Nerede:** Hesap → AI → Models, Workers AI, AI Gateway, MCP Portals, Vectorize, AI Search, Agents
**Ne işe yarar:** Workers AI: açık modelleri (metin, gömme, görüntü, ses) Cloudflare'de çalıştırır, istek başına ödenir. AI Gateway: herhangi bir yapay zekâ API'sine (Anthropic, OpenAI) giden istekleri tek kapıdan geçirir: kayıt, önbellek, hız sınırı, maliyet görünümü. AI Search: belgelerinden hazır RAG (arama + cevap). Vectorize: gömme vektörleri için veritabanı.
**Ne zaman:** İvme'nin benzer öneri aramasına gömme modeli eklenecekse Workers AI + Vectorize; Diyalog'un Anthropic çağrılarını izlemek ve tavan koymak için AI Gateway.
**Anahtar:** Workers AI açık model, AI Gateway tek kapı, AI Search RAG, Vectorize

### Storage & databases: KV, Hyperdrive, Pipelines, Secrets Store
**Nerede:** Hesap → Storage & databases
**Ne işe yarar:** Workers KV: anahtar-değer deposu, okuması çok hızlı, yazması dünyaya birkaç saniyede yayılır (ayar, oturum dışı önbellek). Hyperdrive: Worker'dan kendi PostgreSQL'ine hızlı ve havuzlu bağlantı. Analytics Engine: Worker'dan yüksek hacimli ölçüm yazma. Pipelines: olay akışını toplayıp R2'ye yazma. Secrets Store: gizli değerleri hesap düzeyinde tek yerde tutup birden çok Worker'a verme.
**Karşılaştırma:** D1: SQL tablo ve sorgu; ilişkili veri; İvme
KV: anahtar-değer; çok okunan az yazılan; ayar
R2: dosya ve nesne; yedek, görsel, ek
Durable Objects: tek nesnede güçlü tutarlılık; canlı ortak durum
Hyperdrive: dış PostgreSQL; var olan veritabanına bağlanmak
**Anahtar:** KV hızlı okuma, Hyperdrive PostgreSQL, Secrets Store, hangi depo

### Images & Stream ve Realtime
**Nerede:** Hesap → Images & Stream (Transformations, Hosted images, Hosted videos, Live inputs); Hesap → Realtime
**Ne işe yarar:** Stream: video yükle, otomatik farklı çözünürlüklere çevir, oynatıcıyla yayınla. Images: görselleri depolayıp boyut ve biçim dönüştürerek sun (WebP, küçük resim). Realtime: görüntülü görüşme ve ses (WebRTC) altyapısı.
**Ne zaman:** Tanıtım videolarını sitede kendin barındırmak yerine Stream; çok sayıda ekran görüntüsü olan sayfada Images ile otomatik boyutlandırma.
**Anahtar:** Stream video, Images dönüştürme, Realtime WebRTC

## Hesap: güvenlik, ağ, alan adı kaydı, yönetim

### Application security (hesap düzeyi)
**Nerede:** Hesap → Application security → Security insights, BotBase, Infrastructure, Turnstile, Data Localization Suite; Hesap → Threats & defense → Threat intelligence, Investigate
**Ne işe yarar:** Security insights bütün alan adlarındaki riskleri tarar (açıkta kalan DNS kaydı, SSL ayarı, eksik koruma). Investigate bir IP ya da alan adının kötü amaçlı olup olmadığını sorgular. Threat intelligence bilinen saldırgan ve kampanyalar hakkında bilgi verir.
**Anahtar:** Security insights tarama, hesap WAF, Investigate, Brand protection

### Networking ve Cloudflare Tunnel
**Nerede:** Hesap → Networking → Tunnels (ayrıca Mesh, Routes, IP addresses)
**Ne işe yarar:** Cloudflare Tunnel: sunucuda çalışan küçük bir program (`cloudflared`) Cloudflare'e dışa doğru bağlantı açar; sunucunun hiçbir portu internete açılmadan site yayınlanır. Networking altındaki WAN, ağ güvenlik duvarı ve DNS Firewall kurum ağları içindir.
**Alternatifler:** Senin kurulumun: 80/443 açık ama yalnız Cloudflare IP'lerine izinli (`cloudflare-kaynak.sh`). Tunnel ile hiç port açmadan aynı iş yapılabilirdi; ev ya da kurum ağındaki bir sunucuyu yayınlamanın en kolay yolu.
**Anahtar:** cloudflared, port açmadan, dışa doğru bağlantı, kurum ağı

### Zero Trust: Access, Gateway, cihazlar
**Nerede:** Hesap → Zero Trust → Access controls, Traffic controls, Team & Resources (Devices, Users)
**Ne işe yarar:** Access: uygulamanın önüne giriş kapısı (yukarıda). Gateway: kurum çalışanlarının internet trafiğini süzme (zararlı site engelleme, DNS süzgeci). WARP istemcisi ve cihazlar: çalışan bilgisayarlarını Cloudflare ağına bağlar, VPN'in yerini alır. 50 kullanıcıya kadar ücretsiz.
**Ne zaman:** Bir kurum İvme'yi internete açmadan kullanmak isterse: Tunnel + Access (yalnız kurum e-postasıyla giriş).
**Anahtar:** Access kapı, Gateway süzgeç, WARP VPN yerine, 50 kullanıcı ücretsiz

### Domains: alan adı kaydı ve taşıma
**Nerede:** Hesap → Domains → Overview, Registrations, Transfers
**Ekran:** ortak/cf-alan-adlari.webp | Domains → Overview: ysfdurak.com etkin, 4 güvenlik önerisi var
**Ekran:** ortak/cf-kayitlar.webp | Registrations: ysfdurak.com etkin, otomatik yenileme açık, bitiş 10 Kasım 2027; kişi bilgileri (WHOIS) varsayılan gizli
**Ne işe yarar:** Alan adını maliyet fiyatına (kâr payı eklemeden) satın alma, başka firmadan taşıma, yenileme ve kilit. Kayıtlı kişi bilgileri (WHOIS) gizli tutulur.
**Senin projelerinde:** ysfdurak.com Cloudflare'de; otomatik yenileme açık olmalı, kart süresi dolarsa alan adı ve bütün projeler düşer.
**Dikkat:** Taşıma için eski firmada kilit açılır ve yetki kodu alınır; son 60 günde kaydedilen ya da taşınan alan adı tekrar taşınamaz.
**Anahtar:** maliyet fiyatı, otomatik yenileme, yetki kodu, 60 gün

### Settings: üyeler, denetim kaydı, uyarılar
**Nerede:** Sol alt Manage account → Settings → Account settings: General, Members, Billing, Account API tokens, OAuth clients, Audit logs, Alerts, DNS Settings, Lists
**Ekran:** ortak/cf-ayarlar.webp | Settings penceresi: üstte kişisel (User settings), altta hesap ayarları (Account settings); e-posta gizlendi
**Ekran:** ortak/cf-denetim.webp | Audit logs: son 7 günde yaklaşık 2.000 değişiklik, kim, hangi kaynağa, hangi yolla (API anahtarı ya da panel); e-posta gizlendi
**Ne işe yarar:** Members: hesaba kişi davet etme ve rol verme (yalnız DNS, yalnız Workers gibi). Audit logs: kim ne zaman hangi ayarı değiştirdi. Alerts: olaylar için e-posta ya da web kancası (SSL süresi doluyor, DDoS saldırısı, Worker hata oranı, kullanım sınırı). Account API tokens: kişiye değil hesaba bağlı anahtar (otomasyon için). Lists: kurallarda kullanılan IP ve adres listeleri.
**Ne zaman:** Bir ajansa ya da kuruma erişim verirken Members'ta en dar rol; bir ayar "kendiliğinden" değiştiyse önce Audit logs.
**Senaryo:** Site bir sabah açılmıyor; DNS kaydı değişmiş görünüyor. Nereye bakarsın? → Settings → Audit logs: kayıt kim tarafından, ne zaman, hangi anahtarla değişti. API anahtarıyla değiştiyse o anahtarı iptal et, kaydı düzelt, Alerts'te DNS değişikliği uyarısı kur.
**Anahtar:** Members rol, Audit logs, Notifications, Account API tokens

### Kullanıcı ayarları: kimlik doğrulama ve tercihler
**Nerede:** Sol alt Settings → User settings → General, Notifications, API credentials, Authentication, Active sessions, Connected Applications, Login events
**Ne işe yarar:** Authentication: iki adımlı doğrulama (uygulama kodu, güvenlik anahtarı) ve kurtarma kodları. Active sessions: açık oturumlar, uzaktan kapatma. Login events: hangi giriş ne zaman nereden. General: dil, saat dilimi, görünüm, klavye kısayolları. API credentials: kişisel anahtarlar (yukarıda).
**Dikkat:** Cloudflare hesabı ele geçirilirse bütün alan adı ve projeler gider: iki adımlı doğrulama zorunlu, kurtarma kodları parola yöneticisinde.
**Anahtar:** 2FA, kurtarma kodu, Sessions, hesap = her şey

## Rehber: alan adı menüleri, şunu yaparsan ne olur

### Overview ve hızlı işlemler
**Nerede:** ysfdurak.com → Overview (sağ sütunda hızlı işlemler, API bölümünde Zone ID)
**Ne işe yarar:** Alan adının durumu (Active ya da Pending), son 24 saatin trafiği ve en sık kullanılan düğmeler. Pending ise ad sunucuları henüz Cloudflare'e çevrilmemiştir ve hiçbir ayar etkili değildir.
**Karşılaştırma:** Under Attack Mode aç: herkes birkaç saniyelik tarayıcı denetiminden geçer; API, MCP, izleme betikleri bozulur; saldırı bitince kapat
Development Mode aç: 3 saat önbellek devre dışı; değişiklik hemen görünür, sunucuya yük artar; kendiliğinden kapanır
Pause Cloudflare: proxy durur, trafik doğrudan sunucuya gider; bizim sunucu yalnız Cloudflare'i kabul ettiği için siteler açılmaz
Remove site: alan adı hesaptan çıkar; DNS kayıtları silinir, bütün siteler düşer
**Dikkat:** "Pause" ve "Remove" düğmeleri en tehlikeli iki düğmedir; bizim kurulumda ikisi de bütün projeleri kapatır.
**Anahtar:** Active Pending, Under Attack geçici, Development Mode 3 saat, Pause ve Remove tehlikeli

### AI Crawl Control ve Agent Readiness
**Nerede:** ysfdurak.com → AI Crawl Control (Overview, Metrics, Security, Optimization, Preferences); Agent Readiness (Overview, AI Playground, Markdown for Agents, WebMCP)
**Ne işe yarar:** Yapay zekâ şirketlerinin tarayıcılarını (GPTBot, ClaudeBot, Claude-User, Applebot vb.) görür ve her biri için izin ver, engelle ya da ücret iste (Pay per crawl) kararı verdirir. Agent Readiness sitenin ajanlara hazırlığını ölçer: sayfayı Markdown olarak sunma (Pro), WebMCP, deneme alanı.
**Karşılaştırma:** Bir tarayıcıyı engelle: o şirketin modeli siteni okuyamaz; içerik korunur ama yapay zekâ aramalarında görünürlük azalır
Bot Preference Sync aç: robots.txt'in başına Cloudflare'deki kararlar eklenir
İzin ver (varsayılan): içerik okunur; trafik ve sunucu yükü artar
**Senin projelerinde:** Son 7 günde yaklaşık 5.650 yapay zekâ isteği geldi; en çok okunan adres `pusula.ysfdurak.com/mcp`, isteklerin yarısından fazlası Claude-User (kullanıcının Claude üzerinden bağlandığı MCP trafiği). Bu trafiği engellemek Pusula'nın Claude bağlantısını keser.
**Senaryo:** Claude'daki Pusula bağlayıcısı birden "bağlanamıyor" diyor, site tarayıcıda açılıyor. Nereye bakarsın? → AI Crawl Control → Claude-User engellenmiş mi; Security → Analytics'te `/mcp` isteklerine ne olmuş (Block, Challenge); bot kuralları ve Bot fight mode MCP istemcisini de bot sanabilir.
**Anahtar:** yapay zekâ tarayıcıları, izin engel ücret, Claude-User MCP, robots.txt

### Analytics ve Observability (alan adı)
**Nerede:** ysfdurak.com → Analytics; Observability → Logs, Traces, Logpush, Dashboards
**Ne işe yarar:** Analytics: ziyaretçi, istek, önbellek oranı, ülke, durum kodu. Observability: istek kayıtları (planına göre sınırlı), Logpush ile kayıtları R2 ya da başka depoya sürekli aktarma.
**Senaryo:** "Site bugün yavaş" şikâyeti geldi. Hangi sırayla bakarsın? → Analytics'te istek sayısı ani artmış mı (saldırı ya da tarayıcı) → durum kodlarında 5xx var mı (sunucu) → önbellek oranı düşmüş mü (bir kural önbelleği kapatmış) → sonra sunucuda `docker stats`.
**Anahtar:** istek ve durum kodu, önbellek oranı, Logpush, sıra: trafik → hata → önbellek → sunucu

### DNS Records: kayıt ekleme, silme, bulut
**Nerede:** ysfdurak.com → DNS → Records
**Ne işe yarar:** Her alt alan adının nereye gideceği. Değişiklik saniyeler içinde Cloudflare'de etkili olur; dünyadaki önbelleklerden silinmesi TTL kadar (Auto = 5 dk) sürebilir.
**Karşılaştırma:** VPS projesinin A kaydını sil: o site 1016 hatası verir; sunucudaki uygulama çalışmaya devam eder
Turuncu bulutu griye çevir: sunucu IP'si görünür; bizim güvenlik duvarı yalnız Cloudflare'i kabul ettiği için site zaman aşımına düşer
Worker'ın özel alan adı kaydını elle sil: Worker'ın Domains sekmesindeki bağlantı kopar; geri eklemek için Worker → Domains
MX ya da TXT (SPF, DKIM) kaydını sil: e-posta gelmez ya da gönderilen posta spam'e düşer
**Dikkat:** Kayıt silmeden önce Export ile yedek al (BIND dosyası); yanlış silinen kayıt Import ile geri gelir.
**Anahtar:** kayıt etkisi saniyeler, TTL, griye çevirme, Export yedek

### DNS Settings: ad sunucuları ve DNSSEC
**Nerede:** ysfdurak.com → DNS → Settings
**Ne işe yarar:** Cloudflare'in verdiği iki ad sunucusu, DNSSEC, çoklu sağlayıcı. Alan adı Cloudflare'de kayıtlı olduğu için ad sunucuları zaten doğru ve DNSSEC tek tıkla açılabilir.
**Karşılaştırma:** DNSSEC aç: DNS cevapları imzalanır, sahte cevap verilemez; taşıma öncesi kapatılması gerekir
DNSSEC kapat: imza kalkar; ad sunucusu değişiminde zorunlu adım
Ad sunucularını değiştir (kayıt firmasında): bütün DNS başka yere geçer; Cloudflare ayarları devre dışı kalır
**Anahtar:** iki ad sunucusu, DNSSEC aç kapat, taşıma sırası

### Email: Routing, Sending, DMARC, Email Security
**Nerede:** ysfdurak.com → Email → Email Sending, Email Routing, DMARC Management, Email Security
**Ne işe yarar:** Routing gelen postayı yönlendirir; Sending Worker'dan posta gönderir; DMARC kimin senin adına posta gönderdiğini raporlar; Email Security kurum posta kutularını oltalamaya karşı tarar (Zero Trust ürünü).
**Senin projelerinde:** 6 Aralık 2026'da DMARC Management açıldı ve Cloudflare `_dmarc` TXT kaydını ekledi: `v=DMARC1; p=none; rua=mailto:…@dmarc-reports.cloudflare.net`. p=none yalnız izler, hiçbir postayı engellemez; raporlar Cloudflare'e gider ve DMARC Management ekranında görünür (ilki 24 saat içinde). SPF hâlâ "soft fail" (`~all`), DKIM var. Sıradaki adım: birkaç hafta raporlarda yalnız bilinen gönderenler (Email Sending, Google) görünürse politika `quarantine`, sonra `reject` yapılır.
**Nasıl:** Kayıt elle de eklenebilir: DNS → Add record → TXT, ad `_dmarc`, değer ilk adım olarak yalnız izleme:
```text
v=DMARC1; p=none; rua=mailto:RAPOR_ADRESI
```
Raporlar birkaç hafta temizse `p=quarantine`, sonra `p=reject`.
**Senaryo:** Sitenin iletişim formundan giden posta alıcıda spam'e düşüyor. Nereye bakarsın? → Email → DMARC Management'ta SPF, DKIM, DMARC durumu; gönderen servis SPF kaydında var mı; DKIM imzası tutuyor mu; DMARC yoksa ekle.
**Anahtar:** SPF soft fail, DKIM, DMARC p=none ilk adım, spam

### SSL/TLS: mod, kenar sertifikaları, köken sertifikası
**Nerede:** ysfdurak.com → SSL/TLS → Overview, Edge Certificates, Client Certificates, Origin Server, Custom Hostnames
**Ne işe yarar:** Overview şifreleme modunu seçer. Edge Certificates ziyaretçinin gördüğü sertifikalar ve ayarlar (Always Use HTTPS, HSTS, en düşük TLS sürümü, otomatik HTTPS yeniden yazma). Origin Server, Cloudflare'in yalnız kendisinin güvendiği 15 yıllık köken sertifikasını üretir (bizde Caddy Let's Encrypt kullandığı için gerekmiyor).
**Karşılaştırma:** Modu Flexible yap: Cloudflare sunucuya HTTP ile gider; Caddy HTTPS'e yönlendirir; ERR_TOO_MANY_REDIRECTS döngüsü
Modu Full yap: sertifika doğrulanmaz; çalışır ama araya girmeye açık
Full (strict) (bizimki): sertifika geçerli olmalı; Caddy sertifika alamazsa 526
HSTS aç: tarayıcı aylarca yalnız HTTPS dener; geri almak zordur, tüm alt alan adları HTTPS'e hazır değilse açma
**Senin projelerinde:** Her Worker özel alan adı için Cloudflare kendiliğinden bir "Advanced" kenar sertifikası üretiyor ve yeniliyor; elle bir şey yapılmıyor.
**Anahtar:** Flexible döngü, Full strict, HSTS geri alınmaz, otomatik kenar sertifikası

### Security: Overview, Analytics, Web assets, Account Abuse Protection
**Nerede:** ysfdurak.com → Security → Overview, Analytics, Account Abuse Protection, Web assets
**Ne işe yarar:** Overview öneri listesi ve isteğe bağlı güvenlik taraması (Scan now). Analytics her isteğin hangi kuraldan geçtiğini ve ne olduğunu gösterir: asıl hata ayıklama ekranı. Account Abuse Protection giriş ve kayıt sayfalarında sızdırılmış parola ve hesap ele geçirme denemelerini algılar. Web assets keşfedilen uçları (API) listeler.
**Senin projelerinde:** Öneri listesinde Bot Fight Mode'u açmak ve AI Labyrinth bekliyor; ikisi de kapalı. Bot Fight Mode MCP ve izleme isteklerini engelleyebileceği için bilinçli olarak açılmadı.
**Senaryo:** Bir kullanıcı "403, erişim engellendi" ekran görüntüsü gönderdi, Ray ID yazıyor. Ne yaparsın? → Security → Analytics → süzgece Ray ID'yi yaz → hangi kural (custom, managed, bot, rate limit) ve hangi eylem → kural yanlışsa kuralı daralt ya da o yol için atlama (skip) kuralı ekle.
**Anahtar:** Scan now, Analytics Ray ID, hangi kural, atlama kuralı

### Security rules ve Settings: kural, hız sınırı, bot
**Nerede:** ysfdurak.com → Security → Security rules; Security → Settings
**Ne işe yarar:** Security rules: özel kurallar (5 hak), hız sınırı (1 hak), yönetilen kurallar (ücretli). Settings: Bot fight mode, tarayıcı bütünlük denetimi, Challenge passage süresi, e-posta gizleme, hotlink koruması, Cloudflare'in her planda açık yönetilen kural seti.
**Karşılaştırma:** Ülke engelle (custom rule): o ülkeden herkes 1020 alır; yurt dışındaki işe alımcı da
Hız sınırı koy (/giris için dakikada 10): aşan IP 429 ya da 1015 alır; uygulamanın kendi sınırına ek kapı
Bot fight mode aç: otomatik istemciler meydan okuma alır; GitHub Actions sağlık kontrolü ve MCP istemcileri bozulabilir
Kuralın eylemini Log yap (ücretli) ya da önce dar yolla dene: engellemeden ne yakalayacağını gör
**Anahtar:** 1020 engel, 429 1015 hız, bot fight yan etkisi, önce dar dene

### Speed: Observatory, RUM, ayarlar, Smart Shield
**Nerede:** ysfdurak.com → Speed → Observatory, Origin Analytics, Real user monitoring, Synthetic monitoring, Settings, Smart Shield
**Ne işe yarar:** Observatory Lighthouse testi ve öneriler; RUM gerçek ziyaretçilerin süreleri; Origin Analytics köken sunucunun cevap süreleri; Smart Shield kökeni koruma paketi (bağlantı havuzu, sağlık kontrolü). Settings sıkıştırma ve protokol iyileştirmeleri.
**Karşılaştırma:** Rocket Loader aç: betikler ertelenir; sıkı CSP'li sayfalarda (bizim projeler) betikler bozulabilir
Early Hints aç: tarayıcı kaynakları erken ister; zararsız, küçük kazanç
Bir iyileştirme sonrası sayfa bozuldu: önce o ayarı kapat, sonra Development Mode ile önbelleği atla
**Anahtar:** Observatory, RUM, Rocket Loader ve CSP, Smart Shield

### Caching: Overview, Configuration, Cache Rules, Tiered Cache, Cache Reserve
**Nerede:** ysfdurak.com → Caching → Overview, Configuration, Cache Rules, Tiered Cache, Cache Reserve
**Ne işe yarar:** Configuration: temizleme (Purge), bayatlatma (Invalidate), önbellek düzeyi, tarayıcı önbellek süresi, Always Online. Cache Rules: hangi adres ne kadar saklanır. Tiered Cache: veri merkezleri önce birbirine sorar. Cache Analytics ücretli planlarda.
**Karşılaştırma:** Purge Everything: bütün önbellek silinir; birkaç dakika sunucuya yük artar
Custom Purge (adres ya da önek): yalnız değişen dosya; tercih edilen yol
"Cache Everything" kuralı: HTML de saklanır; giriş gerektiren sayfalarda başkasının sayfası görünebilir, kişisel sayfalarda kullanma
**Senaryo:** Yeni sürüm yayına çıktı ama bazı kullanıcılar eski sayfayı görüyor. Nereye bakarsın? → Cevap başlığında `cf-cache-status: HIT` mı → hangi Cache Rule saklıyor → değişen dosyalar için Custom Purge; kalıcı çözüm dosya adına sürüm eklemek (`app.3f2a.js`) ve HTML'i kısa saklamak.
**Anahtar:** Purge, cf-cache-status, Cache Everything riski, sürümlü dosya adı

### Rules: yönlendirme, dönüştürme, yapılandırma, köken, sıkıştırma
**Nerede:** ysfdurak.com → Rules → Overview, Redirect Rules, Rule simulator, Snippets, Cloud Connector, Page Rules, Settings
**Ne işe yarar:** Bütün kural türleri tek listede sırayla çalışır; aynı şeyi değiştiren iki kuraldan sonuncusu kazanır. Rule simulator bir isteğin hangi kurallardan geçeceğini önceden gösterir.
**Karşılaştırma:** Redirect rule yanlış hedefle: sonsuz yönlendirme ya da 404; önce simülatörde dene
Configuration rule: belli adreste bir ayarı kapatır; bizde Pusula'da e-posta gizleme ve otomatik HTTPS yeniden yazma kapalı (ETag için)
Origin rule: isteği başka porta ya da sunucuya yollar; yanlışsa 52x hataları
Page Rules: eski yöntem, yeni kural türlerine taşınması öneriliyor; ikisi çakışırsa yeni kurallar önce çalışır
**Senin projelerinde:** Etkin iki kural: www'den ana adrese 301 yönlendirmesi ve Pusula'nın yapılandırma kuralı.
**Anahtar:** sıra önemli, simülatör, Configuration rule, Page Rules eski

### Workers Routes, Error Pages, Network, Traffic, Web3
**Nerede:** ysfdurak.com → Workers Routes; Error Pages; Network; Traffic; Web3
**Ne işe yarar:** Workers Routes adres kalıbını Worker'a bağlar (bizde boş; özel alan adı kullanılıyor). Error Pages Cloudflare'in 5xx ve engel sayfalarını kendi tasarımınla değiştirir. Network: IPv6, WebSockets, gRPC, en büyük yükleme. Traffic: Argo, yük dengeleme, sağlık kontrolü (Pro), bekleme odası. Web3: IPFS ve Ethereum geçitleri.
**Karşılaştırma:** WebSockets kapat: canlı bağlantı kullanan sayfalar (SSE değil, WebSocket) kopar; bizde açık
IPv6 açık bırakılır: IPv6 ziyaretçi Cloudflare'e IPv6 ile gelir, Cloudflare sunucuna IPv4 ile gider; kapatmanın faydası yok
100 MB'tan büyük yükleme: ücretsiz planda Cloudflare 413 döner; büyük dosyayı parçala ya da doğrudan R2'ye yükle
**Anahtar:** Routes boş, Error Pages, WebSockets açık, 100 MB 413

## Rehber: hesap menüleri, şunu yaparsan ne olur

### Domains: kayıt, yenileme, taşıma
**Nerede:** Hesap → Domains → Overview, Registrations, Transfers
**Ne işe yarar:** Hesaptaki alan adları ve güvenlik önerileri; Cloudflare'den alınan alan adlarının yenilemesi, kişi bilgileri, kilit; başka firmadan taşıma.
**Senin projelerinde:** ysfdurak.com etkin, otomatik yenileme açık, bitiş 10 Kasım 2027.
**Karşılaştırma:** Otomatik yenilemeyi kapat: süre bitince alan adı askıya alınır, bütün projeler düşer, kısa bir kurtarma süresi sonra başkası alabilir
Kayıtlı kart geçersiz: yenileme başarısız olur; Cloudflare e-posta atar, Billing'den kartı güncelle
Alan adını başka firmaya taşı: önce DNSSEC kapat, kilidi aç, yetki kodunu al
**Anahtar:** otomatik yenileme açık, 10 Kasım 2027, kart, taşıma sırası

### Compute: Worker sekmeleri ve ayarları
**Nerede:** Hesap → Compute → Workers & Pages → bir Worker → Overview, Metrics, Deployments, Observability, Issues, Domains, Access, Settings
**Ne işe yarar:** Metrics istek, hata ve işlemci süresi. Deployments sürümler ve geri dönüş. Domains özel alan adları ve workers.dev adresi. Access Worker'ın önüne giriş kapısı. Settings: değişkenler ve gizli değerler, bağlamalar (D1, R2, KV), günlükler, çalışma zamanı (uyumluluk tarihi), derleme (Git bağlantısı, dal kontrolü, derleme ve yayın komutları), tetikleyiciler (cron, kuyruk, e-posta), silme.
**Karşılaştırma:** Deployments'ta eski sürüme dön (Rollback): saniyeler içinde eski kod yayında; D1'deki veri değişikliği geri gelmez
Settings → Builds → Disconnect: GitHub gönderimleri artık yayın yapmaz ("Manually deployed")
Observability → Logs aç: hata ayıklarken gerekli; ücretsiz planda günlük kayıt hakkı sınırlı
Workers.dev adresini kapat: yalnız özel alan adından erişilir; önizleme adresleri etkilenebilir
**Senin projelerinde:** ysfdurak-com Worker'ında günlükler kapalı, bağlama yok, derleme ysfdurak/ysfdurak.com deposuna bağlı. Her birleştirme Deployments'ta yeni bir sürüm olarak görünüyor.
**Anahtar:** Rollback, Disconnect, Logs, Bindings, uyumluluk tarihi

### AI, Storage & databases, Images & Stream, Realtime
**Nerede:** Hesap → AI; Storage & databases; Images & Stream; Realtime
**Ne işe yarar:** Ürünlerin listesi ve kullanımı (her birinin ayrıntısı yukarıdaki maddelerde). Burada asıl bakılacak şey kullanım ve sınır: D1'de veritabanı sayısı (10), okunan ve yazılan satır; R2'de işlem sayısı ve depolama; Workers'ta günlük 100.000 istek.
**Karşılaştırma:** Ücretsiz sınır aşılırsa (Workers): o gün için istekler hata alır; ücretli plan ya da ertesi gün
D1 veritabanını sil: geri dönüş yoktur (Time Travel süresi dışında); önce dışa aktar
R2 kovasını sil: içindeki bütün dosyalar gider; yedekler orada duruyorsa yedek de gider
Budget Alert ekle: kullanım belirli tutarı geçince e-posta; ücretli plana geçtiysen ilk iş
**Anahtar:** kullanım ve sınır, silme geri dönmez, Budget Alert

### Application security, Zero Trust, Networking, Threats & defense
**Nerede:** Hesap → Application security; Zero Trust; Networking; Threats & defense
**Ne işe yarar:** Hesap düzeyinde güvenlik: Security insights bütün alan adlarını tarar; Turnstile insan doğrulaması; Zero Trust çalışan erişimi (Access, Gateway, cihazlar); Networking tüneller ve kurum ağları; Threats & defense tehdit istihbaratı ve bir IP ya da alan adını sorgulama (Investigate).
**Senaryo:** Sunucu kayıtlarında aynı IP'den binlerce giriş denemesi görüyorsun. Cloudflare'de ne yaparsın? → Threats & defense → Investigate ile IP'yi sorgula → kötü amaçlıysa alan adı → Security rules → o IP'yi engelleyen özel kural ya da giriş adresine hız sınırı.
**Anahtar:** Security insights, Investigate, Tunnel, Zero Trust

### Settings: üyeler, anahtarlar, uyarılar, denetim kaydı
**Nerede:** Sol alt Settings → User settings ve Account settings
**Ne işe yarar:** Hesabın anahtarları, üyeleri, uyarıları ve denetim kaydı; buradaki bir değişiklik bütün projeleri etkileyebilir.
**Karşılaştırma:** API anahtarını sil: o anahtarı kullanan iş anında durur (bizde Caddy'nin sertifika yenilemesi ve Workers derlemeleri)
Üye ekle: rol neyse onu yapabilir; en dar rolü ver
Alerts kur: SSL süresi, DDoS, kullanım, Worker hata oranı için e-posta; bir sorunu kullanıcıdan önce öğrenirsin
2FA kapat: hesap yalnız parolaya kalır; hiçbir zaman kapatma
**Dikkat:** API anahtarını silmeden önce nerede kullanıldığını bul (sunucuda `sunucu/altyapi/.env`, Worker derleme anahtarı); yoksa sertifika yenilemesi 60-90 gün sonra sessizce bozulur.
**Anahtar:** anahtar silme etkisi, Alerts, en dar rol, 2FA

## Hata rehberi: belirtiden menüye

### 52x: Cloudflare sunucuya ulaşamıyor
**Ne işe yarar:** 52x kodları sorunun Cloudflare ile köken (VPS) arasında olduğunu söyler; Cloudflare çalışıyor, arka taraf sorunlu.
**Karşılaştırma:** 521 bağlantı reddedildi: Caddy ya da Docker kapalı; `sudo docker ps`
522 zaman aşımı: sunucu kapalı, donmuş ya da güvenlik duvarı Cloudflare IP'lerini atıyor; `cloudflare-kaynak.sh --durum`
524 100 sn'de cevap yok: uygulama takıldı ya da uzun bir işlem; uygulama günlüğü, uzun işi arka plana al
525 / 526 SSL: sunucuda o alan adının sertifikası yok ya da geçersiz; Caddy günlüğünde `acme`, DNS token'ı geçerli mi
**Senaryo:** Bütün VPS projeleri aynı anda 522 veriyor, Cloudflare'deki statik site açılıyor. İlk ne yaparsın? → `ssh ysf` çalışıyor mu (çalışmıyorsa sunucu kapalı, Contabo paneli) → çalışıyorsa güvenlik duvarı: Cloudflare IP listesi değişmiş olabilir, `cloudflare-kaynak.sh` yeniden çalıştırılır.
**Anahtar:** 521 kapalı, 522 zaman aşımı, 524 yavaş, 525 526 sertifika

### 1xxx: DNS, kural ve Worker hataları
**Karşılaştırma:** 1016 Origin DNS error: kaydın hedefi çözülemiyor; DNS → Records'ta kayıt silinmiş ya da yanlış
1020 Access denied: bir güvenlik kuralı engelledi; Security → Analytics'te Ray ID ile kural
1101 Worker threw exception: Worker kodu hata verdi; Worker → Observability (Logs açık olmalı) ya da `npx wrangler tail`
1102 / 1015: Worker kaynak sınırını aştı ya da hız sınırına takıldı; işlemci süresi ve kural
**Ne işe yarar:** 1xxx kodları Cloudflare'in kendi katmanında (DNS, kural, Worker) olan sorunları söyler; sunucuya hiç gidilmemiştir.
**Anahtar:** 1016 DNS, 1020 kural, 1101 Worker hatası, Ray ID

### Tarayıcı hataları: yönlendirme döngüsü, sertifika, eski sayfa
**Karşılaştırma:** ERR_TOO_MANY_REDIRECTS: SSL modu Flexible ve sunucu HTTPS'e yönlendiriyor; modu Full (strict) yap
NET::ERR_CERT_COMMON_NAME_INVALID: alt alan adı için kenar sertifikası yok (çok düzeyli alt alan adı ya da kayıt gri bulut); Edge Certificates
Eski sayfa görünüyor: önbellek (cf-cache-status: HIT); Custom Purge ya da Development Mode
DNS_PROBE_FINISHED_NXDOMAIN: kayıt yok ya da alan adı süresi dolmuş; DNS Records ve Domains → Registrations
**Ne işe yarar:** Tarayıcının hata kodu hangi menüye bakılacağını söyler.
**Anahtar:** Flexible döngü, sertifika adı, cf-cache-status, NXDOMAIN

### Derleme ve yayın hataları (Workers Builds)
**Karşılaştırma:** GitHub'a gönderdim, yayına çıkmadı: Worker "Manually deployed"; Settings → Builds → Git repository bağla
Derleme "name mismatch" ile düştü: panodaki Worker adı ile `wrangler.jsonc` içindeki `name` farklı
main yeşil, dallar kırmızı: önizleme ayarı (`previews`) ya da önizleme için D1/R2 yok; gerekmiyorsa Branch control'den dal derlemelerini kapat
Derleme geçti, site hata veriyor: Deployments'ta önceki sürüme Rollback, sonra günlükten nedeni bul
**Ne işe yarar:** Derleme sorununun yeri: Worker → Deployments ve Builds; derleme kaydının son 50 satırı.
**Anahtar:** Manually deployed, name mismatch, previews, Rollback

### E-posta ve alan adı sorunları
**Karşılaştırma:** iletisim@ adresine posta gelmiyor: Email Routing etkin mi, MX kayıtları duruyor mu, hedef adres doğrulanmış mı
Giden posta spam'e düşüyor: SPF, DKIM, DMARC (DMARC Management)
Alan adı süresi dolmak üzere e-postası: Domains → Registrations, otomatik yenileme ve kart
Google Search Console doğrulaması kayboldu: DNS'te Google TXT kaydı silinmiş
**Ne işe yarar:** E-posta ve alan adı sorunları siteyi değil iletişimi bozar; sessiz kalır, bu yüzden Alerts ve DMARC raporları önemlidir.
**Anahtar:** Email Routing MX, SPF DKIM DMARC, otomatik yenileme, doğrulama TXT

## Düğme düğme: alan adı sayfaları (ysfdurak.com, Aralık 2026)

Bu bölüm her sayfadaki düğmeleri, açma-kapama düğmelerini ve seçim kutularını tek tek anlatır. Her düğme için şunlar yazılı: ne yaptığı, hangi değerleri aldığı, her değerin sonucu ve ysfdurak.com'da şu an ne ayarlı olduğu. "Bizde" değerleri 6 Aralık 2026'da panodan okundu. Okumada çıkan üç eksik aynı gün düzeltildi: Always Use HTTPS, en düşük TLS sürümü ve DNSSEC ("Bizim yaptıklarımız" 9. madde). "(kilitli)" yazan ayarı ücretsiz planda değiştiremezsin ya da Cloudflare onu hep açık tutar.

### SSL/TLS → Edge Certificates: bütün düğmeler
**Nerede:** ysfdurak.com → SSL/TLS → Edge Certificates
**Ekran:** ortak/cf-edge-sertifika-2.webp | Edge Certificates (7 Aralık 2026): Always Use HTTPS açık, HSTS Cloudflare'de açılmamış (başlığı kod gönderiyor), en düşük TLS 1.2
**Ne işe yarar:** Ziyaretçinin tarayıcısıyla Cloudflare arasındaki HTTPS bağlantısının kurallarını belirler. Sertifikalar bu sayfada listelenir, şifreleme sürümü ve yönlendirme ayarları da burada yapılır.
**Ağaç:** Edge Certificates
- Order an advanced certificate: ücretli (Advanced Certificate Manager); sertifikayı kendin seçersin (CA, süre, alan adları). Bizde yok; Worker özel alan adlarının sertifikasını Cloudflare kendisi üretiyor
- Upload a custom certificate: başka yerden aldığın sertifikayı yüklersin; Business ve üstü planlarda
- Disable Universal SSL: ücretsiz paylaşılan sertifikayı kapatır. Basarsan sitenin HTTPS'i hemen bozulur; hiç basma
- Select a Certificate Authority: Universal sertifikayı hangi kurumun vereceği (Let's Encrypt, Google, SSL.com). Değiştirmek yalnız sertifikanın yenilenmesini etkiler; ziyaretçi farkı görmez
- Always Use HTTPS [bizde: açık, 6 Aralık 2026'dan beri; önce kapalıydı]
  - Açık: http:// ile gelen her isteği 301 ile https://'e çevirir
  - Kapalı: http isteği olduğu gibi geçer; yönlendirmeyi uygulama ya da Worker yapmalı
- HSTS [bizde: Cloudflare'de açılmamış, "Enable HSTS" düğmesi duruyor]: tarayıcıya bir süre boyunca siteye yalnız HTTPS ile gelmesini söyler. Max-Age (süre), Include subdomains (bütün alt adresler), Preload (tarayıcıların hazır listesine girmek) seçenekleri var
- Minimum TLS Version [bizde: TLS 1.2, 6 Aralık 2026'dan beri; önce varsayılan 1.0'dı]
  - 1.0 ve 1.1: çok eski cihazlar da bağlanır; bu sürümlerin bilinen zayıflıkları var
  - 1.2: bugün önerilen alt sınır; 2014 sonrası tarayıcıların hepsi destekler
  - 1.3: yalnız yeni tarayıcılar; eski kurumsal bilgisayarlar bağlanamayabilir
- Opportunistic Encryption [bizde: açık]: HTTP ile gelen ziyaretçiye "şifreli yol da var" bilgisini verir; zararsız
- TLS 1.3 [bizde: açık]: en hızlı ve en güvenli TLS sürümüne izin verir; açık kalmalı
- Automatic HTTPS Rewrites [bizde: açık]: sayfadaki http:// bağlantıları, https karşılığı varsa https'e çevirir ("karışık içerik" uyarısını önler)
- Certificate Transparency Monitoring [bizde: kapalı]: alan adına başka biri sertifika aldırırsa e-postayla haber verir. Açmanın zararı yok
- Total TLS [bizde: kapalı, kilitli]: her alt adres için ayrı sertifika üretir; ücretli
**Senin projelerinde:** HSTS başlığını Caddy ve Worker yanıtları zaten gönderiyor, bu yüzden Cloudflare'deki HSTS düğmesine gerek kalmadı.
**Dikkat:** Always Use HTTPS açılmadan önce, ilk kez http:// ile gelen ziyaretçiyi yalnız uygulama yönlendirirse korunuyordu; HSTS başlığı da ancak ilk HTTPS ziyaretinden sonra işe yarar. Ayarın çalıştığını PowerShell'de denetle: `curl.exe -sI http://ysfdurak.com`. Çıktıda `301` ve `Location: https://ysfdurak.com/` görmelisin. Ayar Caddy'nin sertifika almasını bozmaz, çünkü Caddy sahipliği HTTP ile değil DNS kaydıyla kanıtlıyor.
**Senaryo:** Minimum TLS'i 1.3 yaptın, depodaki eski bir el terminali siteye bağlanamıyor. Neden? → Eski cihazın tarayıcısı ya da işletim sistemi en çok TLS 1.2 konuşuyor. Ayarı 1.2'ye geri al.
**Anahtar:** Always Use HTTPS, HSTS, Minimum TLS Version, TLS 1.3, Automatic HTTPS Rewrites, Universal SSL

### SSL/TLS → Origin Server ve Client Certificates
**Nerede:** ysfdurak.com → SSL/TLS → Origin Server; SSL/TLS → Client Certificates
**Ne işe yarar:** Origin Server sayfasında "Create Certificate" düğmesi var. Bu düğme sunucuna kurman için Cloudflare imzalı bir sertifika üretir (süresi 15 yıla kadar seçilebilir). Bu sertifikaya yalnız Cloudflare güvenir, tarayıcılar güvenmez. Client Certificates sayfası tersini yapar: siteye bağlanan cihazdan sertifika ister (mTLS). "Hosts → Edit" ile mTLS'in hangi alt adreslerde çalışacağı seçilir.
**Senin projelerinde:** İkisi de kullanılmıyor. Sunucuda Caddy, Let's Encrypt'ten DNS doğrulamasıyla gerçek sertifika alıyor; Full (strict) bununla çalışıyor. Client Certificates listesi boş, Hosts süzgeci "All statuses".
**Karşılaştırma:** Origin sertifikası: 15 yıl, yenileme derdi yok; turuncu bulut kapanırsa tarayıcı hata verir
Let's Encrypt (bizim yol): 90 günlük, Caddy kendisi yeniler; bulut kapansa da geçerli
Client sertifikası (mTLS): yalnız sertifikası olan cihaz girer; kurum içi API ve cihazlar için
**Dikkat:** Origin sertifikasının özel anahtarı yalnız oluşturma anında bir kez gösterilir. Kaybedersen sertifikayı yeniden üretmen gerekir.
**Anahtar:** Origin CA, Create Certificate, mTLS, Client Certificates

### Network: bütün düğmeler
**Nerede:** ysfdurak.com → Network
**Ekran:** ortak/cf-ag.webp | Network: IPv6 açık, gRPC kapalı, WebSockets açık; altta Pseudo IPv4 ve diğerleri
**Ne işe yarar:** Cloudflare'in hangi bağlantı türlerini kabul edeceğini ve kökene hangi bilgileri ekleyeceğini belirler.
**Ağaç:** Network
- IPv6 Compatibility [bizde: açık, kilitli]: IPv6 ile gelen ziyaretçiyi kabul eder, kökene IPv4 ile gider; ücretsiz planda panodan kapatılamıyor
- gRPC [bizde: kapalı, kilitli]: gRPC protokolünü kökene geçirir; bizde gRPC kullanan servis yok
- WebSockets [bizde: açık]: kalıcı iki yönlü bağlantılar (canlı bildirim, sohbet) geçer. Kapatırsan bu bağlantılar kurulamaz
- Pseudo IPv4 [bizde: Off]
  - Off: kökene IPv6 adres olduğu gibi gider
  - Add header: IPv6 ziyaretçiye sahte bir IPv4 üretip ayrı başlıkta ekler
  - Overwrite headers: ziyaretçi IP başlıklarını bu sahte IPv4 ile değiştirir; yalnız IPv6 okuyamayan eski yazılımlar için
- IP Geolocation [bizde: açık]: kökene `CF-IPCountry` başlığıyla ziyaretçinin ülkesini ekler; ölçüm servisi ülkeyi buradan okuyabilir
- Maximum Upload Size [bizde: 100 MB]: tek bir istekle gönderilebilecek en büyük dosya. Ücretsiz planda üst sınır 100 MB; daha fazlası için plan yükseltmek gerekir. Daha büyük gönderim 413 hatası alır
- Onion Routing [bizde: açık]: Tor tarayıcısıyla gelenlere .onion yolunu sunar; Tor ziyaretçisinin karşısına daha az doğrulama çıkar
**Senaryo:** VPS'teki bir projeye 150 MB'lık dosya yükleyen kullanıcı 413 hatası alıyor. Nereye bakarsın? → Network → Maximum Upload Size 100 MB'ta duruyor ve ücretsiz planda artırılamıyor. Çözüm dosyayı parçalara bölüp göndermek ya da yüklemeyi tarayıcıda işlemek.
**Anahtar:** WebSockets, IPv6, Pseudo IPv4, CF-IPCountry, 413, 100 MB

### Caching → Configuration: bütün düğmeler
**Nerede:** ysfdurak.com → Caching → Configuration
**Ekran:** ortak/cf-onbellek.webp | Caching → Configuration: önbelleği tamamen ya da seçerek temizleme (Purge), bayat işaretleme (Invalidate) ve önbellek düzeyi
**Ne işe yarar:** Cloudflare'in önbelleğini temizleme düğmeleri ve önbelleğin genel davranışı bu sayfadadır.
**Ağaç:** Caching Configuration
- Custom Purge: seçtiğin URL'leri, alt adresleri (hostname), ön ekleri ya da etiketleri önbellekten siler. Sonraki istek kökene gider
- Purge Everything: bölgenin bütün önbelleğini siler. Bütün ziyaretçiler bir süre kökene gider; sunucu yükü kısa süre artar
- Custom Invalidation ve Invalidate Everything (Eylül 2026'da geldi): içeriği silmez, "bayat" diye işaretler. Cloudflare kökene "değişti mi?" diye sorar; değişmeyen dosyayı yeniden indirmez. Köken `ETag` ya da `Last-Modified` göndermeli
- Caching Level [bizde: Standard]
  - No query string: yalnız soru işaretsiz adresleri önbelleğe alır
  - Ignore query string: `?v=2` farkını yok sayar, herkese aynı kopyayı verir
  - Standard: soru işaretinden sonrası farklıysa ayrı kopya tutar (önerilen)
- Browser Cache TTL [bizde: Respect Existing Headers]: tarayıcının dosyayı ne kadar saklayacağı. Bu değerde karar sitenin kendi `Cache-Control` başlığına kalır; bir süre seçersen başlığı ezer
- Crawler Hints [bizde: açık (21 Aralık 2026), beta]: içerik değişince arama motorlarına haber verir (IndexNow). Değişikliği önbellek kaydından (MISS) tahmin eder; ysfdurak.com sayfaları için kesin bildirimi `indexnow.yml` ayrıca gönderir
- Always Online [bizde: kapalı]: köken çökünce Internet Archive'daki eski kopyayı gösterir
- Development Mode [bizde: kapalı]: 3 saat boyunca önbelleği atlar, her istek kökene gider; tasarım değişikliğini anında görmek için. Süre bitince kendiliğinden kapanır
**Senin projelerinde:** Statik siteler Workers Static Assets ile yayınlanıyor; her yayında dosya adları değiştiği için temizlemeye pek gerek kalmıyor.
**Dikkat:** Purge ve Invalidate, Worker'ın kendi önbelleğini (Workers Cache) etkilemez. Onu Worker kodu `ctx.cache.purge()` ile temizler.
**Senaryo:** Siteyi güncelledin ama ziyaretçi eski CSS'i görüyor. Ne yaparsın? → Önce tarayıcıda Ctrl+F5 dene. Değişmiyorsa Custom Purge'e o dosyanın tam URL'sini yaz. Purge Everything son çaredir.
**Anahtar:** Purge, Invalidate, Caching Level, Browser Cache TTL, Development Mode, Always Online

### Caching → Tiered Cache
**Nerede:** ysfdurak.com → Caching → Tiered Cache
**Ne işe yarar:** Açıkken Cloudflare'in veri merkezleri kökene doğrudan gitmez; önce bölgedeki üst bir veri merkezine sorar. Böylece kökene giden istek sayısı azalır.
**Senin projelerinde:** Tiered Cache Topology kapalı. Sitelerin çoğu Workers'ta çalıştığı için kökene giden trafik zaten az; VPS projelerinde trafik arttığında açılabilir.
**Karşılaştırma:** Kapalı (bizde): her veri merkezi kendi başına kökene gider
Smart Tiered Cache: Cloudflare kökene en yakın üst merkezi seçer; ücretsiz planda var
Generic Global / Regional: Enterprise seçenekleri
**Anahtar:** Tiered Cache, Smart Tiered Cache, köken yükü

### Speed → Settings: bütün düğmeler
**Nerede:** ysfdurak.com → Speed → Settings
**Ekran:** ortak/cf-hiz-ayarlari.webp | Speed Settings: üstte önerilen ayarları tek tıkla açan düğme, altında ölçüm, görsel, içerik ve protokol bölümleri
**Ne işe yarar:** Sayfanın daha hızlı açılması için Cloudflare'in yapabileceği iyileştirmeleri açıp kapatır. "Enable recommended" düğmesi önerilen ayarları tek seferde açar.
**Ağaç:** Speed Settings
- Speed Brain [bizde: kapalı]: kullanıcının tıklayacağı sonraki sayfayı tarayıcıya önceden yükletir (Speculation Rules)
- Cloudflare Fonts [bizde: kapalı]: Google Fonts'u Cloudflare'den sunar; ek bağlantı kalkar, ziyaretçinin IP'si Google'a gitmez
- Early Hints [bizde: kapalı]: sayfa hazırlanırken tarayıcıya "şu CSS'i şimdiden al" der (103 yanıtı)
- Rocket Loader [bizde: kapalı]: JavaScript'i sayfa çizildikten sonra yükler. Bazı uygulamaların sırası bozulur; tek sayfa uygulamalarında kapalı kalmalı
- Shared Dictionary Compression [bizde: Off]: tarayıcının daha önce indirdiği sürümle fark sıkıştırması yapar; yeni ve deneysel
- HTTP/2 [bizde: açık, kilitli]: tek bağlantıda birçok dosya taşır
- HTTP/2 to Origin [bizde: açık]: Cloudflare ile köken arasında da HTTP/2 kullanır
- HTTP/3 (with QUIC) [bizde: açık]: UDP üzerinde daha hızlı bağlantı; özellikle mobil ağda fark eder
- 0-RTT Connection Resumption [bizde: kapalı]: daha önce bağlanan ziyaretçinin bağlantısını beklemeden başlatır. Tekrar oynatma (replay) riski yüzünden kapalı kalması güvenli
- Polish: görselleri sıkıştırır; ücretli (Pro)
**Dikkat:** Rocket Loader ve 0-RTT dışındakiler zararsızdır. Açarsan PageSpeed ölçümünü önce ve sonra karşılaştır.
**Anahtar:** Speed Brain, Early Hints, Rocket Loader, HTTP/3, 0-RTT, Polish

### Speed → Smart Shield
**Nerede:** ysfdurak.com → Speed → Smart Shield
**Ne işe yarar:** Kökeni (sunucuyu) aşırı yükten korumaya yönelik özellikleri tek sayfada toplar. "Get started for free" düğmesi ücretsiz başlangıç sürümünü açar.
**Senin projelerinde:** Kurulmamış. VPS'e giden trafik büyürse ilk bakılacak yerlerden biri.
**Anahtar:** Smart Shield, köken koruması

### DNS → Records: kayıt ekleme formu
**Nerede:** ysfdurak.com → DNS → Records → Add record
**Ne işe yarar:** "Add record" düğmesine basınca bir form açılır. Kaydedene kadar hiçbir şey değişmez.
**Ağaç:** Add record
- Type: kayıt türü (A, AAAA, CNAME, MX, TXT, CAA…). Seçtiğin türe göre alttaki alanlar değişir
- Name: alt adres. `@` kök adres demek; `ivme` yazarsan ivme.ysfdurak.com olur
- Content (A için IPv4 address): kaydın gösterdiği yer (IP adresi, başka ad ya da metin)
- Proxy status [varsayılan: açık, turuncu bulut]
  - Turuncu: trafik Cloudflare'den geçer; gerçek IP gizlenir, WAF ve önbellek çalışır
  - Gri (DNS only): yalnız adres söylenir, trafik doğrudan sunucuya gider
- TTL [varsayılan: Auto]: turuncu bulutta hep Auto (300 sn); gri bulutta 1 dakikadan 1 güne seçilebilir
- Comment ve Tags: yalnız senin için not; DNS'i etkilemez
**Dikkat:** MX, TXT ve CAA kayıtları proxy'lenemez, gri kalır. Mail sunucusunun A kaydını turuncu yaparsan e-posta gelmez.
**Anahtar:** Add record, Proxy status, TTL, turuncu bulut, gri bulut

### DNS → Settings: DNSSEC
**Nerede:** ysfdurak.com → DNS → Settings
**Ekran:** ortak/cf-dns-ayarlar.webp | DNS → Settings: Cloudflare'in verdiği iki ad sunucusu (alan adı kaydında bunlar yazılı olmalı), altta DNSSEC, çoklu imzalayıcı ve çoklu sağlayıcı ayarları
**Ne işe yarar:** DNSSEC, DNS yanıtlarını imzalar. Böylece araya giren biri sahte bir IP döndüremez. "Enable DNSSEC" düğmesi imzalamayı başlatır. Alan adı Cloudflare Registrar'da olduğu için gereken DS kaydını Cloudflare kayıt kuruluşuna kendisi ekler.
**Senin projelerinde:** DNSSEC 6 Aralık 2026'da açıldı ve imzalama algoritması 13 (ECDSA P-256) seçildi. Durum bir gün "Pending" kaldı, 7 Aralık'ta "Active" oldu. DNS → Settings sayfası o gün boş yüklendiği için ayar Domains → Registrations → ysfdurak.com → Settings → Enable DNSSEC yolundan yapıldı. Multi-signer DNSSEC ve Multi-provider DNS de kapalı; bunlar DNS'i birden çok sağlayıcıda tutanlar içindir.
**Karşılaştırma:** Kapalı: DNS yanıtı imzasız; zehirleme saldırısına karşı ek koruma yok
Açık (bizde): yanıtlar imzalı; Registrar Cloudflare olduğu için tek tık
Multi-signer / Multi-provider: DNS'i iki sağlayıcıda tutanlar için; bize gerekmez
**Dikkat:** DNSSEC açıkken alan adını başka kayıt firmasına taşıyacaksan önce DNSSEC'i kapat. Yoksa taşıma sırasında site erişilemez olur. Durumu öğrenmek için PowerShell'de `Resolve-DnsName ysfdurak.com -Type DS -Server 1.1.1.1` çalıştır; etkinleşince bir DS kaydı döner.
**Anahtar:** DNSSEC, DS kaydı, Enable DNSSEC, DNS zehirleme

### Security → Settings: bütün düğmeler
**Nerede:** ysfdurak.com → Security → Settings
**Ekran:** ortak/cf-guvenlik-ayarlari.webp | Security → Settings: ayarlar tehdit türüne göre gruplu (API abuse, Bot traffic, Client side abuse, DDoS); Cloudflare'in yönetilen kural seti ücretsiz planda da hep açık
**Ne işe yarar:** Bölgenin bütün güvenlik ayarları burada gruplanmıştır: API abuse, Bot traffic, DDoS attacks, Client-side abuse ve diğerleri. Her grupta "Show all … settings" düğmesi tam listeyi açar.
**Ağaç:** Security Settings
- DDoS koruması [her zaman açık, kilitli]: HTTP ve ağ katmanı DDoS kuralları; kapatılamaz. "Configure overrides" ile yalnız hassasiyeti değiştirilebilir
- Bot fight mode [bizde: kapalı, bilerek]: bilinen botlara zorlu doğrulama gösterir. Açılırsa MCP istemcileri ve izleme servisleri de takılabilir
- AI Labyrinth [bizde: kapalı]: izinsiz yapay zekâ tarayıcılarını sahte sayfalardan oluşan bir labirentte oyalar
- Browser integrity check [bizde: açık]: başlıkları bozuk ya da bilinen kötü yazılımlardan gelen istekleri durdurur
- Email Address Obfuscation [bizde: açık]: sayfadaki e-posta adreslerini botlardan gizler. İnsan ziyaretçi adresi normal görür
- Hotlink Protection [bizde: kapalı]: başka sitelerin senin görsellerini kendi sayfasına gömmesini engeller
- Continuous script monitoring [bizde: kapalı]: sayfadaki JavaScript dosyalarını izler, yeni ya da değişen betiği haber verir
- Leaked credentials detection [bizde: kapalı, panoda değiştirilemiyor]: giriş formuna sızmış bir şifre gelirse işaretler
- Replace insecure JavaScript libraries [bizde: kapalı, kilitli]: bilinen açıklı kütüphaneyi güvenli sürümle değiştirir
- Go to IP lists: hesap düzeyindeki IP listelerine gider; kurallarda "bu listedeki IP'ler" demek için
**Dikkat:** DDoS dışındaki düğmeler varsayılan güvenlik ayarlarıdır ve bölgeyi kapatmaz. Bir düğmeyi açtıktan sonra MCP bağlantısını ve yük testini mutlaka bir kez dene.
**Senaryo:** Bot fight mode'u açtın, ertesi sabah gece yük testi raporu tamamen 403 hatası gösteriyor. Neden? → GitHub Actions'tan gelen test istekleri bot sayılıp engellendi. Ayarı kapat ya da test için bir atlama kuralı yaz.
**Anahtar:** DDoS, Bot fight mode, Browser integrity check, Email Obfuscation, Hotlink, Leaked credentials

### Rules → Settings: Managed Transforms
**Nerede:** ysfdurak.com → Rules → Settings → Managed Transforms
**Ekran:** ortak/cf-yonetilen-donusumler.webp | Managed Transforms: istek başlıkları için hazır düğmeler, hepsi kapalı; "True-Client-IP" düğmesi soluk, çünkü "Remove visitor IP headers" ile birlikte açılamıyor
**Ne işe yarar:** Hazır başlık ekleme ve silme düğmeleridir. Kural yazmadan, istek kökene giderken ya da yanıt ziyaretçiye dönerken başlıkları değiştirir.
**Ağaç:** Managed Transforms (bizde hepsi kapalı)
- İstek başlıkları (kökene giden)
  - Add TLS client auth headers: mTLS sertifika bilgisini kökene ekler
  - Add visitor location headers: şehir, bölge, enlem/boylam başlıklarını ekler
  - Remove visitor IP headers: ziyaretçi IP'sini kökene göndermez (gizlilik)
  - Add "True-Client-IP" header: gerçek IP'yi bu adla da ekler; bazı eski yazılımlar bu adı bekler
  - Add leaked credentials checks header: sızmış şifre tespitinin sonucunu kökene bildirir
- Yanıt başlıkları (ziyaretçiye dönen)
  - Remove "X-Powered-By" headers: sunucunun hangi yazılımla çalıştığını söyleyen başlığı siler
  - Add security headers: X-Content-Type-Options, X-Frame-Options gibi temel güvenlik başlıklarını ekler
**Senin projelerinde:** Güvenlik başlıkları Caddy ve Worker'da kodla gönderiliyor (`GUVENLIK_TEMELI.md`), bu yüzden düğmeler kapalı. Aynı başlığın iki yerden farklı değerle gelmesi de önlenmiş oluyor.
**Anahtar:** Managed Transforms, X-Powered-By, security headers, True-Client-IP

### AI Crawl Control → Security: tarayıcı başına yanıt
**Nerede:** ysfdurak.com → AI Crawl Control → Security
**Ne işe yarar:** Her yapay zekâ tarayıcısı (GPTBot, ClaudeBot, Claude-User…) sahibiyle birlikte bir satırda listelenir ve her satırda bir "Block" düğmesi bulunur. Üstteki "Configure Response → Edit" engellenen tarayıcıya dönecek durum kodunu ve mesajı belirler. "Add filter" ve "Last 7 days" listeyi süzer. "Show inactive crawlers" o dönemde hiç gelmemiş tarayıcıları da gösterir. Kişisel ajanların (Agents) toplu politikası değişirse bütün ajanlar etkilenir; tek tek ayar AI Crawler and Agent access policies sayfasından yapılır.
**Karşılaştırma:** Block kapalı: tarayıcı içeriği alır
Block açık: Configure Response'ta seçilen kod ve mesaj döner, içerik verilmez
Kullanıcı ajanları (Claude-User gibi): bir kişi soruyu sorduğu anda gelir; engellersen MCP ve sohbetten site okuma bozulur
**Senin projelerinde:** Listedeki 37 tarayıcının hiçbirinde Block açık değil (6 Aralık 2026). En çok istenen yol /mcp; bu trafik MCP bağlantılarından geliyor.
**Anahtar:** AI Crawl Control, Configure Response, Block, Claude-User

## Düğme düğme: kalan sayfalar ve hesap sayfaları (Aralık 2026)

Bu bölüm önceki bölümün devamıdır: alan adının geri kalan sayfaları ile hesap düzeyindeki Worker, R2 ve D1 sayfaları. Değerler 6 Aralık 2026'da panodan okundu. Bu sayfalarda hiçbir ayar değiştirilmedi.

### Rules → Overview: kural türleri
**Nerede:** ysfdurak.com → Rules → Overview
**Ne işe yarar:** Bölgedeki bütün kuralları türlerine göre tek sayfada gösterir. "Create rule" boş bir kural açar, "Templates" hazır örneklerden başlatır. Kurallar sırayla, ilkten sona çalışır. İki kural aynı şeyi değiştirirse sonuncunun dediği olur.
**Ağaç:** Kural türleri (bizde 2 kural etkin, gerisi boş)
- Redirect Rules: bir adresi başka bir adrese yönlendirir (301/302). "Go to Bulk Redirects" binlerce yönlendirmeyi listeyle yönetir
- URL Rewrite Rules: ziyaretçi adres değişikliğini görmez, kökene farklı bir yol gider
- Configuration Rules: belirli adreslerde bölge ayarını değiştirir (ör. yalnız /api'de Browser integrity check kapalı)
- Origin Rules: isteği başka bir sunucuya, porta ya da Host başlığına yönlendirir
- Request ve Response Header Transform Rules: başlık ekler, siler, değiştirir; hazır olanlar Managed Transforms'tadır
- Cache Rules ve Cache Response Rules: neyin, ne kadar süre önbelleğe alınacağı
- Compression Rules: hangi sıkıştırmanın (gzip, Brotli, Zstandard) kullanılacağı
- Trace rules: bir isteğin hangi kurallardan geçtiğini izlemek için işaretler
**Senin projelerinde:** İki kural etkin. Redirect Rules'ta "Redirect from WWW to root": `www.` ile gelen her isteği 301 ile ana adrese yönlendiriyor ("Bizim yaptıklarımız" 4. madde). Configuration Rules'ta "pusula-etag": yalnız pusula.ysfdurak.com için Automatic HTTPS Rewrites ve Email Obfuscation'ı kapatıyor; bu ikisi HTML'i değiştirdiği için ETag başlığını siliyordu ("Bizim yaptıklarımız" 5. madde). Başlık ve önbellek işlerinin geri kalanı Worker kodunda ve Caddy'de yapılıyor.
**Ekran:** ortak/cf-kurallar.webp | Rules → Overview: www yönlendirmesi ve Pusula yapılandırma kuralı etkin
**Dikkat:** Aynı işi hem kuralla hem kodla yaparsan hata ararken iki yere bakmak gerekir. Bir yeri seç ve proje dokümanına yaz.
**Anahtar:** Create rule, Templates, Redirect Rules, Origin Rules, Configuration Rules, sıra, son kural kazanır

### Rules → Page Rules, Snippets, Cloud Connector
**Nerede:** ysfdurak.com → Rules → Page Rules / Snippets / Cloud Connector
**Ne işe yarar:** Page Rules eski tip kuraldır: bir adres kalıbına birden çok ayar bağlar ("Create Page Rule"). Ücretsiz planda 3 hakkın var. Snippets, istek sırasında çalışan kısa JavaScript parçalarıdır; Pro ve üstü planlarda açılır. Cloud Connector bir adres kalıbına gelen trafiği bir depolama kovasına yollar. Sağlayıcı olarak Cloudflare R2, Amazon S3, Google Cloud Storage, Microsoft Azure ve Oracle Cloud seçilebilir.
**Senin projelerinde:** 3 Page Rule hakkından 0'ı kullanılıyor; Snippets ücretli olduğu için kapalı; Cloud Connector kurulmamış.
**Karşılaştırma:** Page Rules: eski yöntem; yeni iş için önerilmez
Rules (Redirect, Cache…): yeni yöntem; her iş kendi türünde
Snippets: kod gerekir ama ücretli; ücretsiz planda aynı işi Worker yapar
**Anahtar:** Page Rules 3 hak, Snippets Pro, Cloud Connector, R2 S3

### Caching → Cache Rules ve Cache Reserve
**Nerede:** ysfdurak.com → Caching → Cache Rules / Cache Reserve
**Ne işe yarar:** Cache Rules belirli adresler için önbellek davranışını kuralla değiştirir (süre, atlama, önbellek anahtarı). Cache Reserve önbelleği R2'de daha uzun süre tutar, böylece kökene daha az gidilir. "Activate Cache Reserve" düğmesi bunu açar. Cache Reserve artık Smart Shield paketinin parçası ve kullanıma göre ücretlendirilir.
**Sayılar:** 1.05 GB | son 30 günde önbellekte bulunamayıp kökenden getirilen veri
10.36k | son 30 günde önbellek dışı istek
**Senin projelerinde:** İkisi de boş, Cache Reserve kapalı. Bu boyuttaki trafik için ücret ödemeye değmez.
**Anahtar:** Cache Rules, Cache Reserve, Smart Shield, R2

### Workers Routes: route ile özel alan adı farkı
**Nerede:** ysfdurak.com → Workers Routes
**Ekran:** ortak/cf-worker-rotalari.webp | Workers Routes: rota yok; projeler Worker'a rota yerine özel alan adıyla (Custom Domain) bağlı
**Ne işe yarar:** Bir adres kalıbını (ör. `ysfdurak.com/api/*`) bir Worker'a bağlar. Bu kalıba gelen istekte önce Worker çalışır. "Add route" yeni bağlantı ekler, "Manage Workers" Worker listesine gider.
**Senin projelerinde:** Hiç route yok. Bütün siteler Worker'ın "Custom domain" özelliğiyle bağlı.
**Karşılaştırma:** Custom domain (bizim yol): alt adresin tamamı Worker'ındır; DNS kaydını ve sertifikayı Cloudflare kendisi kurar
Route: yalnız kalıba uyan yollar Worker'a gider; geri kalanı kökene gider; DNS kaydı senin işin
Route ne zaman: var olan bir sunucunun önüne yalnız bir yol için Worker koyacaksan
**Anahtar:** Workers Routes, Add route, Custom domain, adres kalıbı

### Traffic ve Web3: ücretli trafik ürünleri
**Nerede:** ysfdurak.com → Traffic (Argo Smart Routing, Load Balancing, Health Checks, Waiting Room); Web3
**Ekran:** ortak/cf-saglik-kontrolu.webp | Health Checks: ücretsiz planda hak sıfır (Pro gerekir); artık Smart Shield'in parçası
**Ne işe yarar:** Argo Smart Routing trafiği Cloudflare ağında en hızlı yoldan taşır. Load Balancing birden çok sunucu arasında yük dağıtır. Health Checks sunucu çökünce haber verir. Waiting Room ani kalabalıkta ziyaretçiyi sıraya alır.
**Ağaç:** Traffic (bizde hiçbiri açık değil)
- Argo Smart Routing: kullanıma göre ücretli; panoda ilk GB için ayda 5 dolar, sonraki her GB 0,10 dolar yazıyor; "Activate Argo"
- Load Balancing: ücretli eklenti; en az iki sunucu gerekir
- Health Checks: ücretsiz planda 0 hak; "Upgrade to Pro"
- Waiting Room: Business planı
- Web3: Gateways artık yeni kayıt almıyor
**Senin projelerinde:** Tek VPS olduğu için yük dengeleme anlamsız. Kesinti izleme Health Checks yerine GitHub Actions ile yapılıyor: her 10 dakikada bir bütün canlı adresler dışarıdan açılıyor ve sorun varsa GitHub'da issue açılıyor (`docs/IZLEME.md`).
**Anahtar:** Argo, Load Balancing, Health Checks, Waiting Room, Smart Shield

### Email Routing (Email Service)
**Nerede:** ysfdurak.com → Email → Email Routing (hesapta Email Service → Email Routing'e açılır)
**Ne işe yarar:** `ad@ysfdurak.com` adresine gelen postayı kendi kutuna yönlendirir. Posta sunucusu kurman gerekmez. Sayfada dört bölüm var. Routing status yönlendirmenin açık olup olmadığını gösterir. DNS records, Cloudflare'in eklediği MX ve SPF kayıtlarını gösterir. Routing rules hangi adresin nereye gideceğini belirler. Destination addresses doğrulanmış hedef kutuları listeler.
**Senin projelerinde:** Routing status Enabled, DNS kayıtları Locked (Cloudflare kendisi yönetiyor), 1 alan adı bağlı. Worker'a posta gönderen kural yok.
**Dikkat:** Locked kayıtları DNS sayfasında elle değiştirirsen yönlendirme durur. Değişikliği Email Routing'in kendi ayarlarından yap.
**Senaryo:** `iletisim@ysfdurak.com`'a giden postalar gelmiyor. Nereye bakarsın? → Önce Routing status Enabled mı, sonra hedef adres doğrulanmış mı (Destination addresses), sonra DNS'te MX kayıtları yerinde mi. Gönderen taraf SPF/DMARC hatası alıyorsa DMARC Management raporuna bak.
**Anahtar:** Email Routing, MX, Locked, Destination addresses, Routing rules

### Agent Readiness: Markdown for Agents ve WebMCP
**Nerede:** ysfdurak.com → Agent Readiness → Markdown for Agents / WebMCP
**Ne işe yarar:** Markdown for Agents, `Accept: text/markdown` başlığıyla gelen yapay zekâ ajanına sayfanın HTML yerine Markdown sürümünü verir; ajan daha az token harcar. Pro plan gerektirir. Sayfada Analytics, Logs ve Playground sekmeleri var. WebMCP (beta), tarayıcıdaki yapay zekâ asistanının sitedeki araçları kullanmasını sağlayan yeni bir standart. Cloudflare bunu "tool pack" adlı paketlerle açıyor.
**Ağaç:** WebMCP tool pack'leri (bizde ikisi de kapalı, WebMCP kapalı)
- Content Credentials (C2PA): ajan görsellerin kaynak bilgisini (kim üretti, düzenlendi mi, yapay zekâ mı) okur
- Site MCP server: sitenin kendi MCP sunucusundaki araçları tarayıcıdaki ajana aktarır
- Advanced MCP settings: hangi MCP adresinin kullanılacağı gibi ayrıntılar
**Senin projelerinde:** Projelerin MCP sunucuları zaten `/mcp` adresinden sunuluyor ve Claude gibi istemciler doğrudan bağlanıyor. Site MCP server paketi açılırsa aynı araçlar tarayıcı içindeki ajanlara da açılır. Beta olduğu için şimdilik kapalı.
**Anahtar:** Markdown for Agents, text/markdown, WebMCP, tool pack, C2PA, Site MCP server

### Security → Security rules
**Nerede:** ysfdurak.com → Security → Security rules
**Ekran:** ortak/cf-guvenlik-kurallari.webp | Security rules: ücretsiz planda 5 özel kural ve 1 hız sınırı kuralı hakkı; yönetilen kurallar ücretli plan ister. Aralık 2026'da hiç özel kural yok.
**Ne işe yarar:** Kendi güvenlik kurallarını yazdığın yer. "Create rule" yeni bir kural açar. Kural türleri dört grupta toplanır. Custom rules belirli bir koşulda engeller ya da doğrulama gösterir. Rate limiting rules bir IP'den belli süredeki istek sayısını sınırlar. Managed rules Cloudflare'in hazır WAF kurallarıdır; tam set ücretli planda açılır ("Upgrade plan"). Response rules yanıta göre işlem yapar. "Go to detection settings" ve "Go to web application exploits settings" ilgili ayar gruplarına gider.
**Senin projelerinde:** Custom rules 0/5, rate limiting 0/1. Hız sınırı uygulamaların kendi kodunda tutuluyor (`docs/GUVENLIK_TEMELI.md`).
**Senaryo:** Bir IP giriş sayfasını dakikada yüzlerce kez deniyor. Panoda ne yaparsın? → Create rule → Rate limiting rule. Yol `/api/giris`, eşik dakikada 20 istek, işlem Block. Ücretsiz plandaki tek rate limit hakkı bu iş için ayrılır.
**Anahtar:** Custom rules, Rate limiting, Managed rules, Create rule, 0/5 hak

### Worker ayarları: ysfdurak-com → Settings
**Nerede:** Compute → Workers & Pages → ysfdurak-com → Settings
**Ekran:** ortak/cf-worker-ayarlar.webp | ysfdurak-com Worker'ının Settings sekmesi: sağda bölümler (Variables and secrets, Bindings, Observability, Runtime, Builds, Trigger events, General, Danger zone); günlükler (Logs) kapalı
**Ne işe yarar:** Bir Worker'ın çalışma ayarlarının hepsi bu sayfadadır. Production ve Previews sekmeleri canlı sürümle önizleme sürümünü ayrı ayarlatır.
**Ağaç:** Worker Settings
- Runtime variables and secrets: "Add variable" ile ortam değişkeni ya da gizli değer (Secret) ekler. Secret bir kez yazılır ve bir daha okunamaz
- Bindings [bizde: yok]: "Add binding" Worker'ı D1, R2, KV, kuyruk ya da başka bir Worker'a bağlar
- Observability: Logs (Invocation logs, panoda saklama), Traces, Exports (dışarı aktarma hedefi), Sampling yüzdesi. Bizde kayıtlar panoda saklanmıyor
- Runtime: Placement [Default: ziyaretçiye en yakın yerde çalışır; Smart: veritabanına yakın yerde], Compatibility date [2026-11-01], Compatibility flags, Cache [Disabled]
- Builds: Git repository [ysfdurak/ysfdurak.com; Manage, Disconnect], Production branch, Disable builds, Build command, Deploy command, Root directory, Build watch paths [Include `*`], API token ["ysfdurak-com build token"], build değişkenleri, Deploy Hooks, Build cache → Clear Cache
- Trigger events: Cron triggers (zamanlanmış çalışma), Queues (kuyruk tüketicisi), Email triggers (gelen postayı Worker'a verir); bizde üçü de yok
- General → Name; Danger zone → Delete Worker (geri alınamaz)
**Dikkat:** Compatibility date'i ileri almak çalışma ortamının davranışını değiştirebilir. Bu tarih `wrangler.jsonc` ile birlikte değiştirilir ve önce önizlemede denenir. Build watch paths'i daraltırsan (ör. yalnız `src/*`) yalnız belge değiştiren gönderimler derleme başlatmaz.
**Senaryo:** Siteyi GitHub'a gönderdin ama yayına çıkmadı. Bu sayfada nelere bakarsın? → Builds bölümünde depo bağlı mı (Disconnect edilmemiş mi), Production branch `main` mi, Build watch paths değişen dosyayı kapsıyor mu. Sonra Deployments sekmesinde derleme kaydına bak.
**Anahtar:** Variables and secrets, Bindings, Observability, Compatibility date, Builds, Build watch paths, Deploy Hooks, Cron triggers

### R2 Object Storage: kovalar
**Nerede:** Storage & databases → R2 Object Storage → Overview
**Ekran:** ortak/cf-r2.webp | R2: bu ayki işlem sayıları ve toplam 743 kB depolama, faturalanan kullanım 0 $; hesap kimliği gizlendi
**Ne işe yarar:** Dosya ve nesne deposudur; dışarı veri çıkışına ücret alınmaz. "Create bucket" yeni kova açar. "Manage API Tokens" S3 uyumlu erişim anahtarı üretir; S3 API adresi hesap kimliğiyle başlar. "Add Budget Alert" belirlenen harcama aşılınca e-posta gönderir.
**Sayılar:** 3 | kova: aday-atolyesi-dosyalar, aday-atolyesi-onizleme, ysfdurak-yedek (EU bölgesinde)
55 | ysfdurak-yedek'teki nesne sayısı (toplam 743 kB)
0 dolar | bu dönemdeki faturalı kullanım
**Senin projelerinde:** ysfdurak-yedek, VPS'te her gece 03:30'da alınan veritabanı yedeklerini 30 gün tutuyor (`sunucu/README.md`). Aday Atölyesi kovaları uygulamanın dosyaları ve önizlemesi için.
**Dikkat:** Kovada "Public access" açarsan içindeki her dosya bağlantıyı bilen herkese açık olur. Yedek kovasında hep kapalı kalmalı.
**Anahtar:** R2, Create bucket, S3 API, API token, yedek kovası, Budget Alert

### D1 SQLite Database: veritabanları ve sınırlar
**Nerede:** Storage & databases → D1 SQLite Database
**Ekran:** ortak/cf-d1.webp | D1: 6 veritabanı (ücretsiz planda 10), okunan ve yazılan satır, toplam boyut ve faturalanan kullanım
**Ne işe yarar:** Worker'ların kullandığı SQLite veritabanlarıdır. "Create Database" yeni veritabanı açar. "Daily" ve "This month" kullanımı gün ya da ay olarak gösterir. Bir satıra tıklayınca tablolar, sorgu konsolu, Time Travel (geçmiş bir ana dönme) ve ayarlar açılır.
**Sayılar:** 6 / 10 | veritabanı sayısı ve ücretsiz plan sınırı
26 / 5M | bugün okunan satır ve ücretsiz günlük sınır
436 / 100k | bugün yazılan satır ve ücretsiz günlük sınır
1.03 MB / 5 GB | toplam boyut ve ücretsiz sınır
**Senin projelerinde:** ivme-db, ivme-en-db ve aday-atolyesi-db canlı veritabanları. `-onizleme-db` ile bitenler dal önizlemeleri için açılan boş kopyalar ("Bizim yaptıklarımız" 7. madde).
**Dikkat:** Ücretsiz planda 10 veritabanı sınırı var ve her yeni proje için canlı ve önizleme olmak üzere 2 veritabanı gerekiyor. 4 boş yer kaldı. Yeni projede ilk iş bu sayıya bakmak olmalı.
**Anahtar:** D1, Create Database, Time Travel, 10 veritabanı sınırı, satır okuma ve yazma sınırı

## Düğme düğme: genel bakış, analiz ve izleme sayfaları (Aralık 2026)

Bu bölüm önceki iki bölümden geriye kalan alan adı sayfalarını anlatır. Bu sayfaların çoğu ayar değil gösterge içerir. Her birinde neye bakılacağını ve bir sayı garip görünürse ne anlama geldiğini yazdım. Değerler 6-7 Aralık 2026'da panodan okundu.

### Overview: alan adının ana sayfası
**Nerede:** ysfdurak.com (alan adına tıklayınca açılan ilk sayfa)
**Ekran:** ortak/cf-alan-ozet.webp | ysfdurak.com Overview: solda alan adı düzeyindeki menü, ortada son 24 saatin ziyaretçi, istek ve önbellekten karşılanma oranı (%69)
**Ne işe yarar:** Alan adının son 24 saat, 7 gün ya da 30 günlük özetini gösterir: tekil ziyaretçi, toplam istek, önbellekten verilen yüzde, sunulan veri. Altında hızlı ayarlar, bağlı Worker'lar, alan adı kaydı ve DNS kurulum türü (Full) bulunur.
**Sayılar:** 963 | 24 saatte tekil ziyaretçi (5-6 Aralık)
7.43k | 24 saatte istek
%69 | önbellekten verilen istek oranı
**Ağaç:** Overview hızlı ayarları (bizde hepsi kapalı)
- Under Attack Mode: her ziyaretçiye birkaç saniyelik tarayıcı denetimi gösterir. Yalnız saldırı sırasında açılır; açık kalırsa MCP istemcileri ve izleme betikleri takılır
- Development Mode: 3 saat önbelleği atlar (Caching → Configuration'daki düğmenin aynısı)
- Enable Bot Preference Sync: AI Crawl Control ayarlarını robots.txt dosyasının başına ekler
- Precursor: otomasyonu davranışa bakarak zaman içinde tespit eder
- Markdown for Agents ve Search for Agents: yapay zekâ ajanlarına özel sunum; Pro gerektirir
**Senin projelerinde:** Bağlı Worker'lar listede görünüyor ("Show all connections" hepsini açar). Kayıt kuruluşu Cloudflare, yenileme 11 Ekim 2027.
**Senaryo:** Bir sabah istek sayısı birden on katına çıkmış. İlk nereye bakarsın? → Security → Analytics'te isteklerin hangi IP'den ve hangi yoldan geldiğine. Gerçek bir saldırıysa Under Attack Mode'u geçici olarak aç, geçince kapat.
**Anahtar:** Overview, Under Attack Mode, Unique Visitors, Percent Cached, Bot Preference Sync

### Analytics ve Observability → Logs
**Nerede:** ysfdurak.com → Analytics; ysfdurak.com → Observability → Logs
**Ne işe yarar:** Analytics sayfasında sekmeler var: Requests, Visitors, Performance, Security, Cache, Origin, DNS ve Rules. "Add filter" ile tek bir alt adres, ülke ya da durum kodu seçilir. Logs sayfası istekleri tek tek gösterir: zaman, yöntem, alt adres, yol, durum kodu, önbellek durumu ve ülke. Arama kutusu kendi sorgu dilini kullanır ("Query language help").
**Sayılar:** 7.54k | 24 saatte istek (önceki güne göre %51 az)
%0,05 | 5xx (sunucu hatası) oranı
1.4k | 24 saatte 4xx yanıt; çoğu olmayan adresleri deneyen tarayıcılar
**Senin projelerinde:** Logs sayfası, bir kullanıcının "hata aldım" dediği anı bulmak için en hızlı yerdir: alt adresi ve saati süz, durum koduna bak.
**Senaryo:** Kullanıcı saat 14:05'te Pusula'da hata aldığını söylüyor. Ne yaparsın? → Observability → Logs → Add filter → Host = pusula.ysfdurak.com, zamanı 14:00-14:10 seç. 5xx varsa sorun sunucuda; 4xx ise istek ya da yetki tarafında.
**Anahtar:** Analytics sekmeleri, Logs, Add filter, Query language, 4xx, 5xx

### DNS → Records: kayıt listesi
**Nerede:** ysfdurak.com → DNS → Records
**Ekran:** ortak/cf-dns.webp | DNS → Records: sunucu projelerinin A kayıtları turuncu bulutla (Proxied); 200 kayıt hakkından 34'ü kullanılıyor; üstte DMARC kaydı eksik uyarısı. IP adresleri gizlendi.
**Ne işe yarar:** Alan adındaki bütün DNS kayıtlarının listesi. Her satırda tür, ad, içerik, proxy durumu ve TTL görünür. Satıra tıklayınca "Edit" ile düzenlenir. Üstteki Recommendations kutusu eksik ya da riskli kayıtları önerir. "Add record" formu "DNS → Records: kayıt ekleme formu" maddesinde anlatıldı.
**Sayılar:** 35 / 200 | kullanılan DNS kaydı ve ücretsiz plan sınırı
All set | Recommendations kutusunun durumu (öneri yok)
**Senin projelerinde:** VPS projelerinin A kayıtları turuncu bulutla (Proxied) duruyor.
**Dikkat:** Liste içerik sütununda sunucu IP'sini gösterir. Ekran görüntüsü paylaşmadan önce bu sütunu maskele.
**Anahtar:** DNS Records, Proxied, 200 kayıt sınırı, Recommendations

### Email → DMARC Management: rapor ekranı
**Nerede:** ysfdurak.com → Email → DMARC Management
**Ekran:** ortak/cf-dmarc.webp | DMARC Management (6 Aralık 2026, kayıt eklenmeden önce): DMARC kaydı yok (N/A), SPF "soft fail" uyarısı, DKIM kullanılıyor, BIMI yok; rapor toplamak için Enable DMARC Management
**Ne işe yarar:** Alan adı adına kimlerin e-posta gönderdiğini gösterir. "Email record overview" bölümünde dört kutu var: DMARC politikası, SPF, DKIM ve BIMI. "View analysis" ayrıntıya gider. Alttaki raporlar gönderen servise ya da tarihe göre süzülür.
**Ağaç:** Email record overview (7 Aralık 2026)
- DMARC policy: None (uyarı). Rapor topluyor, sahte postayı engellemiyor; raporlar temiz gelince quarantine yapılacak
- SPF policy: Soft fail (uyarı). Listede olmayan gönderen "şüpheli" sayılır ama reddedilmez
- DKIM in use: Yes. Postalar imzalı
- BIMI in use: No. Gelen kutusunda logo göstermek için; DMARC en az quarantine olmadan çalışmaz
**Senaryo:** Raporlarda tanımadığın bir servisin ysfdurak.com adına posta gönderdiği görünüyor. Ne anlama gelir? → Ya unuttuğun bir servis (form, bülten) ya da sahte gönderim. Senin servisinse SPF'e ekle; değilse quarantine'e geçmenin zamanı gelmiştir.
**Anahtar:** DMARC Management, SPF soft fail, DKIM, BIMI, View analysis

### SSL/TLS → Custom Hostnames ve Security → Account Abuse Protection
**Nerede:** ysfdurak.com → SSL/TLS → Custom Hostnames; ysfdurak.com → Security → Account Abuse Protection
**Ne işe yarar:** Custom Hostnames, "Cloudflare for SaaS" özelliğidir. Müşterilerinin kendi alan adını (ör. `destek.firma.com`) senin uygulamana bağlamasını sağlar; Cloudflare her biri için sertifika üretir. İlk 100 alan adı ücretsiz. Account Abuse Protection sahte hesap açma ve hesap ele geçirme davranışlarını işaretler; şimdilik yalnız Enterprise müşterilerine açık ("Request access").
**Senin projelerinde:** İkisi de kapalı. Custom Hostnames, projeleri kurumlara kendi alan adlarıyla sunmak istediğinde açılacak özelliktir.
**Anahtar:** Cloudflare for SaaS, Custom Hostnames, 100 ücretsiz, Account Abuse Protection

### Security → Overview ve Analytics
**Nerede:** ysfdurak.com → Security → Overview / Analytics
**Ekran:** ortak/cf-guvenlik-ozet.webp | Security Overview: henüz tarama yapılmamış; öneriler listesinde Bot Fight Mode'u açmak (orta) ve AI Labyrinth (düşük) bekliyor
**Ne işe yarar:** Overview'da "Scan now" düğmesi alan adının güvenlik açıklarını tarar. "Security action items" listesi önerileri öncelik etiketiyle gösterir. Altında son 30 günün trafik özeti ve "Detection tools" bölümünde hangi korumanın çalıştığı yer alır. Analytics sayfasında Traffic, Events ve Sessions sekmeleri var. Hangi isteklerin engellendiği, en çok gelen IP'ler ve örnek istek kayıtları burada görünür. "Create security rule" düğmesi süzdüğün trafikten doğrudan kural yazar.
**Sayılar:** 308.21k | son 30 günde istek
%0,72 | Cloudflare'in engellediği oran
22 | son 24 saatte engellenen istek
**Ağaç:** Security action items (7 Aralık 2026)
- Bot Fight Mode öner (orta): bilerek kapalı; MCP ve izleme betikleri yüzünden
- AI Labyrinth öner (düşük): AI Crawl Control'de tarayıcı başına engel tercih edildi
- No DMARC record (düşük): artık geçersiz, kayıt 6 Aralık'ta eklendi; listede bir süre kalıyor
- Security.txt öner (düşük): güvenlik araştırmacılarının sana ulaşacağı `/.well-known/security.txt` dosyası
**Senin projelerinde:** Detection tools'ta "Bot traffic 0/1" ve "Precursor 0/1" çalışıyor; bunlar Bot Fight Mode ile Precursor'un kapalı olmasından. Web app exploits, DDoS, API abuse ve Fraud protection çalışıyor.
**Anahtar:** Security Overview, Scan now, action items, Detection tools, Security Analytics, Create security rule

### Security → Web assets
**Nerede:** ysfdurak.com → Security → Web assets
**Ne işe yarar:** API uçlarını (Operations) tanıyıp korumak için kullanılır. Operations sekmesi uçları listeler; "Discovery" trafikten uçları kendisi bulur. Schema validation, gelen isteğin API şemasına uyup uymadığına bakar. Client-side resources sayfadaki betikleri izler ve ücretli plandadır.
**Senin projelerinde:** Hiç uç eklenmemiş. İstek doğrulama uygulamaların kendi kodunda yapılıyor.
**Anahtar:** Web assets, Operations, Discovery, Schema validation, Client-side resources

### Speed → Observatory, Real user monitoring, Synthetic monitoring
**Nerede:** ysfdurak.com → Speed → Observatory / Real user monitoring / Synthetic monitoring
**Ne işe yarar:** Observatory hız özetini ve önerileri tek sayfada toplar. Gösterdikleri: Core Web Vitals (LCP, INP, CLS), ilk bayta kadar geçen süre (TTFB) ve önbellek oranı. Real user monitoring (RUM) bu ölçüleri gerçek ziyaretçilerin tarayıcısından toplar. Synthetic monitoring seçtiğin adresi Cloudflare'in bir makinesinden açıp ölçer. "Run browser test" tek sefer çalıştırır; tekrarlı test de kurulabilir.
**Sayılar:** 50 | ayda çalıştırılabilecek sentetik test
5 | kurulabilecek tekrarlı test
%70,9 | 7 günde önbellekten verilen oran (Observatory)
**Senin projelerinde:** Speed → Settings'te RUM (Web analytics) "Enabled" görünüyor, ama hiç ölçüm gelmiyor; Core Web Vitals "No data". 7 Aralık 2026'da nedeni incelendi ve iki ayrı engel bulundu. Birincisi, Cloudflare ölçüm betiğini (`static.cloudflareinsights.com/beacon.min.js`) sayfalara eklemiyor; ne ysfdurak.com'un ne de Pusula'nın HTML'inde bu betik var. İkincisi, eklense bile sitelerin güvenlik başlığı (CSP) yalnız kendi adresine ve `olcum.ysfdurak.com`'a izin veriyor, bu yüzden tarayıcı betiği engellerdi. Ziyaretçi sayımı zaten kendi ölçüm servisimizle (`olcum.ysfdurak.com`) yapılıyor. Sayfa hızı da GitHub Actions'taki `istemci-performans` işiyle ölçülüyor: Lighthouse telefon taklidi ve yavaş 4G ile, her gün yalnız değişen siteleri, pazartesi bütün siteleri ölçüyor. Bu yüzden Cloudflare RUM'u çalıştırmak için CSP'ye üçüncü taraf adresi eklemek gerekmiyor. Ayar açık kalsa da zararı yok, sadece bir şey ölçmüyor.
**Karşılaştırma:** RUM: gerçek ziyaretçi, gerçek cihaz; ziyaretçinin tarayıcısına küçük bir betik ekler
Synthetic: tek makine, tekrar edilebilir; değişiklik öncesi ve sonrasını kıyaslamak için
Bizim yol (GitHub Actions + ölçüm servisi): Lighthouse her gün aynı koşulda; gerçek ziyaret sayısı kendi servisimizde
**Anahtar:** Observatory, Core Web Vitals, RUM, Synthetic monitoring, Run browser test

### Speed → Origin Analytics
**Nerede:** ysfdurak.com → Speed → Origin Analytics
**Ekran:** ortak/cf-koken-analizi.webp | Origin Analytics (7 gün): kökene bağlantı %99,5, P95 yanıt süresi yaklaşık 700 ms, tek bir 502; sağda yanıt sınıflarının dağılımı
**Ne işe yarar:** Cloudflare'in senin sunucuna (kökene) bağlanırken ne yaşadığını gösterir: bağlantı başarısı, yanıt süresi, hata oranı. Altında TCP/TLS bağlantı süreleri ve en çok istenen uçların tablosu var. Bu sayfa yalnız turuncu bulutlu, kökene giden trafiği gösterir; Worker'ları kapsamaz.
**Sayılar:** %99,5 | 7 günde kökene bağlantı başarısı
697 ms | yanıt süresi P95 (isteklerin %95'i bundan hızlı)
1 | 7 günde 502 (Bad Gateway) yanıtı
**Senin projelerinde:** En çok istenen uçlar Pusula ve Emanet'in `/mcp` adresleri. Diyalog'da `/index.php` isteklerinin yarısı 4xx alıyor; bu istekler PHP sitesi arayan otomatik tarayıcılardan geliyor, siteyle ilgili bir sorun değil.
**Senaryo:** Origin Analytics'te 502 sayısı birden artmış. Ne anlama gelir? → Cloudflare sunucuya ulaştı ama Caddy arkasındaki uygulama cevap vermedi. Sunucuda `docker ps` ile kabın çalışıp çalışmadığına bak.
**Anahtar:** Origin Analytics, P95, 502 Bad Gateway, TCP/TLS handshake, Top endpoints

### AI Crawl Control → Optimization
**Nerede:** ysfdurak.com → AI Crawl Control → Optimization
**Ekran:** ortak/cf-ai-optimizasyon.webp | Optimization: solda en çok okunan yollar (/mcp uçları), sağda erişilemeyen istekler; /.env.bak ve /.git/HEAD arayan tarayıcılar
**Ne işe yarar:** Yapay zekâ asistanlarının içeriğini nasıl kullandığını gösterir. "AI Answer retrievals" bir asistanın cevap verirken sayfayı kaç kez okuduğunu sayar. "Demand signals" asistanların erişmek isteyip erişemediği yolları listeler. "Check your site" ajan uyumluluğunu test eder, "Setup AI Search" içeriği doğal dilde aranabilir yapar.
**Sayılar:** 4k | AI cevap çekimi
278 | erişilemeyen istek (Demand signals)
**Senin projelerinde:** En çok okunan yollar `/mcp` uçları. Demand signals'ta `/.env.bak`, `/backup.sql.gz` ve `/wp-config.php` gibi yollar da var. Bunlar gizli dosya arayan tarayıcılardır; sitelerde bu dosyalar yok, istekler 404 alıyor.
**Dikkat:** Demand signals'ta bir projenin gerçek sayfası çıkıyorsa, ajanların o sayfaya ulaşamadığını gösterir. Yetki ya da yönlendirme ayarına bak.
**Anahtar:** AI Answer retrievals, Demand signals, Check your site, AI Search

### Agent Readiness → Overview ve Rules → Rule simulator
**Nerede:** ysfdurak.com → Agent Readiness → Overview; ysfdurak.com → Rules → Rule simulator
**Ne işe yarar:** Agent Readiness Overview siteyi yapay zekâ ajanları açısından tarar ("Rescan") ve öneriler verir. Cloudflare önerilerin yapay zekâ ile üretildiğini ve yanlış olabileceğini not düşüyor. Rule simulator (beta) bir adres ve istek koşulları girdiğinde, Cloudflare'in o isteğe hangi kural ve ayarları uygulayacağını gösterir; gerçek trafiğe dokunmaz.
**Senin projelerinde:** Kural olmadığı için simülatör bugün yalnız bölge ayarlarını gösterir. Kural eklendiğinde yayına almadan önce burada denenmeli.
**Anahtar:** Agent Readiness, Rescan, Rule simulator, kural denemesi

### Caching → Overview ve Access
**Nerede:** ysfdurak.com → Caching → Overview; ysfdurak.com → Access
**Ne işe yarar:** Caching Overview önbellek performansını gösterir. Ayrıntılı Cache Analytics (eksik, süresi dolmuş, hiç önbelleğe alınamayan dosyalar) ücretli planlarda açılır. Access, uygulamanın önüne giriş ekranı koyar: kimlik sağlayıcısı (Google, Microsoft vb.) ile giriş, çok adımlı doğrulama, cihaz kontrolü. Uygulamada kod değişikliği gerekmez.
**Senin projelerinde:** Access kurulmamış. Yönetim sayfaları uygulamaların kendi girişiyle korunuyor.
**Karşılaştırma:** WAF: isteğin içeriğine bakar, kimin geldiğini bilmez
Access: kimin geldiğini doğrular; giriş yapmayan kökene hiç ulaşamaz
Bizim yol: her uygulamanın kendi girişi; kurum kurulumunda Access bir seçenek olabilir
**Anahtar:** Cache Analytics, Access, kimlik sağlayıcı, Zero Trust

## Düğme düğme: hesap sayfaları (Aralık 2026)

Bu bölüm alan adına değil hesabın tamamına ait sayfaları anlatır. Değerler 7 Aralık 2026'da okundu.

### Workers & Pages: uygulama listesi
**Nerede:** Compute → Workers & Pages
**Ekran:** ortak/cf-workers.webp | Workers & Pages: her proje bir uygulama, yanında bağlı GitHub deposu ve son derleme; üstte günlük 100.000 istek hakkından kullanılan
**Ne işe yarar:** Hesaptaki bütün Worker'ları listeler. Her satırda uygulamanın adı, alan adı, bağlı GitHub deposu ve son yayının commit mesajı görünür. "Create application" yeni Worker açar. Sayfanın altında hesap kimliği ve workers.dev alt alanı yazar. "Set up Zero Trust" ile Worker'lara giriş zorunluluğu konabilir.
**Sayılar:** 15 | Worker sayısı
61 / 100,000 | bugünkü istek ve ücretsiz günlük sınır
38 / 200,000 | bugünkü gözlem kaydı ve ücretsiz günlük sınır
**Senin projelerinde:** Her satırda yayını tetikleyen commit görünüyor. Bir yayının çıkıp çıkmadığını anlamak için ilk bakılacak yer burası.
**Dikkat:** Günlük 100.000 istek sınırı bütün Worker'ların toplamıdır. MCP trafiği artarsa ilk dolacak sınır bu olur.
**Anahtar:** Workers & Pages, Create application, 100k istek, workers.dev

### KV, Queues, Hyperdrive, Workers AI, AI Gateway, Turnstile
**Nerede:** Storage & databases → Workers KV / Postgres & MySQL (Hyperdrive); Compute → Queues; AI → Workers AI / AI Gateway; Protect & connect → Turnstile
**Ne işe yarar:** Bunlar Worker'lara bağlanabilen yapı taşlarıdır. Hiçbiri kullanılmıyor, ama ne zaman işe yarayacaklarını bilmek gerekir.
**Ağaç:** Yapı taşları (bizde hepsi boş)
- Workers KV: anahtar-değer deposu; çok okunan, az değişen veri (ayar, önbellek) için. "Create a KV namespace"
- Queues: kuyruk; uzun işleri (e-posta gönderme, rapor üretme) arka plana atmak için. Ücretsiz planda günde 10.000 işlem
- Hyperdrive: var olan PostgreSQL ya da MySQL veritabanına Worker'dan hızlı bağlanmak için. Günde 100.000 sorgu ücretsiz. VPS'teki ortak PostgreSQL'e Worker'dan erişmek gerekirse yol bu
- Workers AI: Cloudflare'in kendi makinelerinde çalışan yapay zekâ modelleri (metin, ses, görüntü)
- AI Gateway: yapay zekâ isteklerini tek yerden geçirip kaydeder, önbelleğe alır, sınırlar; ilk istekte "default" adıyla kendiliğinden kurulur
- Turnstile: CAPTCHA yerine geçen, ziyaretçiye çoğu zaman bir şey çözdürmeyen bot doğrulaması. "Add widget manually" ile kurulur
**Senaryo:** Bir projenin form sayfasına bot kayıtları yağıyor. Hangisini kullanırsın? → Turnstile. Widget oluştur, formun sayfasına ekle, sunucuda `siteverify` ile doğrula.
**Anahtar:** KV, Queues, Hyperdrive, Workers AI, AI Gateway, Turnstile

### Hesap üyeleri, iki adımlı doğrulama ve API token'ları
**Nerede:** Manage account → Members; profil menüsü → Access Management → Authentication; profil menüsü → API Tokens
**Ne işe yarar:** Members sayfası hesaba kimlerin girebildiğini ve rollerini gösterir; "Invite members" ile kişi eklenir. Authentication sayfasında iki adımlı doğrulama yöntemleri seçilir: donanım anahtarı, telefon uygulaması (TOTP) ya da e-posta kodu. API Tokens sayfası betiklerin ve derlemelerin Cloudflare'e erişmek için kullandığı anahtarları listeler. "Create token" yeni anahtar üretir; her satırdaki menüden anahtar yenilenir ya da silinir.
**Sayılar:** 1 | hesap üyesi (Super admin)
15 | API token: 14'ü Workers Builds'in her proje için kendi açtığı derleme token'ı, 1'i `caddy-sunucu-dns`
**Senin projelerinde:** Giriş Google hesabıyla (Social login) yapılıyor. **Cloudflare'in kendi iki adımlı doğrulaması kapalı (Inactive).** `caddy-sunucu-dns` token'ını VPS'teki Caddy, Let's Encrypt sertifikası alırken DNS kaydı yazmak için kullanıyor.
**Dikkat:** Google hesabında iki adımlı doğrulama açık olsa bile Cloudflare'inkini de açmak önerilir. Hesapta alan adı, DNS ve bütün yayınlar var. Açmak için telefonun gerekir; yol: Authentication → Mobile App Authentication → Set up. Gösterilen kurtarma kodlarını güvenli bir yere kaydet.
**Senaryo:** `caddy-sunucu-dns` token'ını yanlışlıkla sildin. Ne olur? → Siteler hemen bozulmaz. Ama Caddy sertifikayı yenileyemez; sertifikanın süresi dolunca (en geç 90 gün) siteler sertifika hatası vermeye başlar. Yeni token oluştur (yalnız Zone.DNS Edit yetkisiyle) ve sunucudaki Caddy ayarına yaz.
**Anahtar:** Members, Super admin, 2FA, TOTP, Social login, API Tokens, build token, caddy-sunucu-dns

### Zero Trust (Cloudflare One): menü haritası
**Nerede:** Hesap menüsü → Protect & connect → Zero Trust (adres `…/one/overview`)
**Ne işe yarar:** Zero Trust, bir şirketin çalışanlarını, iç uygulamalarını ve ağını VPN kullanmadan korumak için kullanılan ürün ailesidir. Temel fikir şudur: kimse ağın içinde diye güvenilir sayılmaz, her istek kimlik ve cihaz kontrolünden geçer. Alan adı menüsündeki Access ve Workers'taki "Set up Zero Trust" düğmesi de buraya bağlanır.
**Ağaç:** Zero Trust menüsü (panodaki adlarıyla)
- Insights & Logs: kim, ne zaman, hangi uygulamaya girdi; panolar ve kayıtlar
- Team & Resources: Application library, Devices (WARP istemcisi kurulu cihazlar), Users
- Access controls: Applications (korunacak uygulamalar), Policies (kim girebilir kuralları), MCP Portals, Targets (SSH/RDP hedefleri), Service credentials (makineler arası erişim anahtarları), Access settings
- Traffic controls: Resolvers & Proxies, Firewall policies, Resolver policies (DNS süzme), Egress policies (çıkış IP'si), Traffic settings
- Data loss prevention: hassas verinin (kart numarası, kimlik no) dışarı çıkmasını yakalayan profiller ve tarama
- Cloud Workload Security ve Cloud & SaaS findings: bulut hesaplarındaki yanlış ayarları bulur
- Email security: kurumsal e-postadaki oltalama ve zararlı ekleri yakalar
- Browser isolation: riskli siteleri Cloudflare'in sunucusunda açıp kullanıcıya yalnız görüntüsünü gösterir
- Reusable components ve Integrations: listeler, etiketler, cihaz kontrolleri, kimlik sağlayıcıları (Google, Microsoft Entra, GitHub)
- Networking → Tunnels: sunucuyu internete port açmadan bağlayan `cloudflared` tünelleri
**Senin projelerinde:** Kurulmamış. Her alt sayfa "Welcome to Cloudflare Zero Trust → Get started" ekranına yönlendiriyor, bu yüzden düğme düzeyinde okunamadı. "Get started" bir takım adı (`<ad>.cloudflareaccess.com`) ve plan seçtirir. Ücretsiz plan var; kurulum hesapta bir organizasyon oluşturur.
**Alternatifler:** Tunnel: VPS'in 80/443 portlarını kapatıp trafiği yalnız Cloudflare'den almak için en güçlü yol. Tunnel kurmadan aynı korumaya yaklaşmanın yolu `sunucu/cloudflare-kaynak.sh` betiği: 80/443'ü yalnız Cloudflare IP aralıklarına açar (isteğe bağlı adım, `sunucu/README.md`).
**Karşılaştırma:** Bugünkü yol: sunucu portu açık (isteğe bağlı olarak yalnız Cloudflare'e), Caddy ve uygulama girişi korur
Access eklenirse: yönetim sayfalarının önüne Google girişi; uygulamada kod değişmez
Tunnel eklenirse: sunucuda açık port kalmaz; `cloudflared` kabı çalışmak zorunda
**Dikkat:** Kurum kurulumlarında (kurulum kiti) şirketin kendi Zero Trust'ı varsa uygulamayı Access arkasına koymak, ayrı bir giriş sistemi kurmaktan daha ucuzdur. Bu yüzden kurulum belgesinde seçenek olarak yazılmalı.
**Senaryo:** Bir kurum, Pusula'nın yönetim ekranına yalnız kendi çalışanlarının girmesini istiyor. En az kodla nasıl yapılır? → Zero Trust → Access controls → Applications → Self-hosted: alan adı `pusula.firma.com/yonetim`, politika "e-postası @firma.com ile bitenler", kimlik sağlayıcı Microsoft Entra.
**Anahtar:** Zero Trust, Cloudflare One, Access, Tunnel, cloudflared, Gateway, WARP, DLP, Get started

## Bizim yaptıklarımız: Cloudflare'de adım adım

### 1. Alan adını almak (Kasım 2026)
**Nerede:** domains.cloudflare.com → arama → satın alma
**Ne işe yarar:** ysfdurak.com Cloudflare Registrar'dan alındı. Seçim nedeni: Cloudflare fiyata kâr eklemiyor ve yenileme fiyatı ilk yılla aynı kalıyor; GoDaddy gibi firmalar ilk yılı ucuz verip yenilemede iki katından fazla istiyordu. Ayrıca DNS zaten Cloudflare'de olacağı için ayrı bir taşıma gerekmedi.
**Dikkat:** Alan adını hosting firmasından değil ayrı bir kayıt firmasından almak, hosting değişince adresin yerinde kalmasını sağlar.
**Anahtar:** Cloudflare Registrar, maliyet fiyatı, yenileme aynı, hosting ayrı

### 2. Sitenin ilk yayını: GitHub Pages ve gri bulut
**Ne işe yarar:** Site önce GitHub Pages'teydi. ysfdurak.com'u ona bağlamak için DNS'e GitHub'ın dört IP'sine giden dört `A` kaydı (`@`) ve `www` için `ysfdurak.github.io`'ya `CNAME` eklendi. Bütün kayıtlar gri bulut (DNS only) yapıldı, çünkü turuncu bulut açıkken GitHub kendi SSL sertifikasını veremiyordu.
**Senaryo:** GitHub Pages'e bağlı alan adında turuncu bulut açarsan ne olur? → GitHub alan adının kendisine geldiğini doğrulayamaz, sertifika üretemez; site sertifika hatası verir.
**Anahtar:** dört A kaydı, www CNAME, gri bulut, GitHub sertifikası

### 3. Siteyi Workers'a taşımak ve Git'e bağlamak
**Nerede:** Compute → Workers & Pages → Create application → Import a repository
**Ne işe yarar:** Site Astro ile yeniden yazılınca Cloudflare Workers'a taşındı: GitHub hesabı bağlandı (yalnız seçilen depoya izin), derleme `npm run build`, yayın `npx wrangler deploy`. Settings → Domains & Routes'tan `ysfdurak.com` ve `www` özel alan adı olarak eklendi; Cloudflare DNS kaydını ve sertifikayı kendisi oluşturdu.
**Dikkat:** Panodaki proje adı, depodaki `wrangler.jsonc` içindeki `name` ile birebir aynı olmalı; değilse derleme hata verir. Bir projede "Manually deployed" yazıyorsa GitHub'a gönderim yayına çıkmaz: Settings → Build → Git repository'den depo bağlanır.
**Anahtar:** Import a repository, wrangler name aynı, Custom domain, Manually deployed

### 4. www'yi ana adrese yönlendirmek, Google'a tanıtmak
**Ne işe yarar:** `www.ysfdurak.com` ile gelen ziyaretçiyi tek adrese toplamak için yönlendirme kuralı kuruldu. Google Search Console'da "Alan adı" mülkü eklendi, doğrulama Cloudflare üzerinden yapıldı (gerekirse `TXT` kaydıyla), `sitemap-index.xml` gönderildi. Cloudflare Web Analytics çerezsiz ziyaretçi ölçümü için açıldı.
**Anahtar:** www yönlendirme, Search Console TXT, site haritası, Web Analytics

### 5. VPS alt alan adları, Full (strict) ve DNS token'ı
**Ne işe yarar:** Sunucu kurulunca her proje için bir `A` kaydı açıldı (`app`, `pusula`, `diyalog`, `olcum` ve diğerleri), hepsi turuncu bulutlu. SSL/TLS modu Full (strict) yapıldı. Caddy'nin sertifikayı DNS doğrulamasıyla alabilmesi için Profil → API Tokens → "Edit zone DNS" şablonuyla, yalnız ysfdurak.com'a yetkili bir token üretildi; token sohbete yazılmadan doğrudan sunucuya yapıştırıldı.
**Akış:** DNS'e A kaydı (turuncu) → SSL/TLS Full (strict) → Edit zone DNS token → sunucuda kurulum betiği token'ı sorar → Caddy geçici TXT kaydıyla sertifika alır → site açılır
**Dikkat:** Turuncu bulut SSH'yi geçirmez: sunucuya alan adıyla değil IP'yle ya da `~/.ssh/config` kısayoluyla bağlanılır.
**Anahtar:** proje başına A kaydı, Full strict, Edit zone DNS token, token sohbete yazılmaz

### 6. Pusula için Configuration Rule: ETag'i korumak
**Nerede:** ysfdurak.com → Rules → Configuration Rules → Create rule
**Ne işe yarar:** Yük testinde Pusula'nın sayfası artık sunucuda önceden sıkıştırılıp ETag ile gönderiliyordu, ama dışarıdan bakınca ETag görünmüyordu. Neden: Cloudflare'in Email Obfuscation ve Automatic HTTPS Rewrites özellikleri HTML'i değiştirdiği için ETag'i siliyordu. `pusula-etag` adlı kural, Hostname `pusula.ysfdurak.com` için bu iki ayarı kapattı; sonra `curl` ile `etag:` satırının geldiği doğrulandı.
**Nasıl:**
```bash
curl -s -o /dev/null -D - -H 'Accept-Encoding: br' https://pusula.ysfdurak.com/ | grep -i etag
```
**Dikkat:** Ayarı bütün alan adında değil, yalnız gereken alt alan adında kapatmak için Configuration Rule kullanılır.
**Anahtar:** Configuration Rule, Email Obfuscation ETag siler, yalnız bir alt alan adı, curl ile doğrula

### 7. Önizleme derlemeleri neden kırmızıydı?
**Ne işe yarar:** İvme ve Aday Atölyesi'nde `main` derlemesi başarılıyken dal derlemeleri hep başarısızdı. `main`'in son adımı `wrangler deploy`, dallarınki önizleme yüklemesiydi; Cloudflare önizlemeleri yeni yönteme geçirince `wrangler.jsonc`'de `previews` bölümü ve önizleme için ayrı D1 veritabanları ile R2 kovası gerekti.
**Alternatifler:** Önizleme gerekmiyorsa Settings → Build → Branch control'den "Builds for non-production branches" kapatılır; testler zaten GitHub'da çalışıyor.
**Anahtar:** main deploy dal preview, previews bölümü, önizleme D1 ve R2, Branch control

### 8. DMARC kaydı (6 Aralık 2026)
**Nerede:** ysfdurak.com → Email → DMARC Management → Enable DMARC Management
**Ne işe yarar:** Panodaki güvenlik önerisi ve DMARC ekranı alan adında DMARC kaydı olmadığını gösteriyordu: başkası `@ysfdurak.com` adına posta gönderse alıcı sunucuya ne yapacağı söylenmiyordu. Enable DMARC Management sihirbazı kayıt olmadığını gördü ve varsayılan kaydı önerdi; içerik kontrol edildi (p=none, raporlar Cloudflare'e) ve eklendi.
**Akış:** DMARC Management → Enable → sihirbaz bölgeyi tarar → kayıt yok → önerilen `_dmarc` TXT kaydı (p=none) → Add → 24 saat içinde ilk rapor → birkaç hafta izle → quarantine → reject
**Dikkat:** p=none ile başlamak bilinçli: doğrudan reject yapılsaydı SPF'te unutulmuş bir gönderen (ör. bir form servisi) varsa o servisin postaları kaybolurdu.
**Anahtar:** _dmarc TXT, p=none izleme, rapor Cloudflare'e, kademeli sıkılaştırma

### 9. Düğme düğme okuma ve üç düzeltme (6 Aralık 2026)
**Nerede:** SSL/TLS → Edge Certificates; Domains → Registrations → ysfdurak.com → Settings
**Ne işe yarar:** Panodaki bütün sayfalar düğme düğme okununca üç eksik çıktı ve hepsi aynı gün düzeltildi. Always Use HTTPS kapalıydı, açıldı. En düşük TLS sürümü 1.0'dı, 1.2 yapıldı. DNSSEC kapalıydı, açıldı. Bir bulguya dokunulmadı: Cloudflare'in HSTS düğmesi kapalı kaldı, çünkü HSTS başlığını Caddy ve Worker zaten gönderiyor.
**Akış:** Sayfayı oku → bulguyu listele → kullanıcı onayı → ayarı değiştir → sayfayı yenileyip değeri tekrar oku → siteleri aç (ysfdurak.com, ivme, pusula) → kitapçığa yaz
**Dikkat:** DNSSEC'in DNS → Settings sayfası o gün boş yüklendi. Aynı ayar alan adı kayıt sayfasında da bulunur. Panoda bir sayfa açılmıyorsa ayarın ikinci yerini ara.
**Senaryo:** TLS 1.2'ye geçtikten sonra eski bir el terminali siteyi açamıyor. Ne yaparsın? → Önce terminalin işletim sistemi güncellenebilir mi, ona bak. Güncellenemiyorsa ve bu cihaz şartsa ayarı geçici olarak 1.1'e indir ve bunu karar olarak yaz.
**Anahtar:** Always Use HTTPS açık, TLS 1.2, DNSSEC Active, HSTS kodda, ikinci yol

