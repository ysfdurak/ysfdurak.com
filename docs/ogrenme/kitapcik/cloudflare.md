# Cloudflare el kitabı

Cloudflare iki iş yapıyor: **alan adının önünde duran kalkan ve hızlandırıcı** (DNS, SSL, güvenlik duvarı, önbellek) ve **kod çalıştıran sunucusuz platform** (Workers, D1, R2). ysfdurak.com'un kendisi, statik ve Workers projeleri burada; VPS'teki projelerin de önünde Cloudflare duruyor.

Panel iki düzeyde: **hesap düzeyi** (Workers & Pages, D1, R2, API anahtarları, Zero Trust) ve **alan adı düzeyi** (ysfdurak.com'u seçince açılan DNS, SSL/TLS, Security, Caching, Rules). Cloudflare menü adlarını ve yerlerini sık değiştiriyor (2025-2026'da gezinme birkaç kez yenilendi). Bir menüyü bulamazsan paneldeki aramaya ürünün adını yaz (ör. "DNS", "D1", "API Tokens").

Bu kitapçıktaki "senin projelerinde" satırları depolardaki belgelere dayanır: `sunucu/README.md`, `docs/NASIL-CALISIR.md`, `docs/IZLEME.md`, `docs/GUVENLIK_TEMELI.md`, `docs/KURUMA_HAZIR.md`.

## Alan adı ve DNS

### DNS kayıtları (A, CNAME, TXT)
**Nerede:** ysfdurak.com → DNS → Records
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
**Ne işe yarar:** Ziyaretçiyle Cloudflare arasındaki sertifikayı Cloudflare kendisi verir ve yeniler. Always Use HTTPS http isteğini https'e çevirir. HSTS tarayıcıya "bu siteye bir daha yalnız HTTPS ile gel" der.
**Senin projelerinde:** HSTS başlığı ayrıca Caddy'de ve Worker yanıtlarında da gönderiliyor (`GUVENLIK_TEMELI.md` 2 ve 4).
**Dikkat:** HSTS bir kez açılıp tarayıcılara yayıldıktan sonra kapatmak aylar sürer; HTTPS'siz alt adres kalmamalı.
**Anahtar:** sertifika, HTTPS, HSTS

### Origin sertifikası ve DNS doğrulaması
**Nerede:** Sunucu tarafında Caddy; Cloudflare'de My Profile → API Tokens
**Ne işe yarar:** Sunucunun kendi sertifikası. Caddy bunu Let's Encrypt'ten DNS doğrulamasıyla alır: Cloudflare API'si üzerinden geçici bir TXT kaydı yazar, sahipliği kanıtlar, sonra kaydı siler.
**Senin projelerinde:** Caddy'nin kullandığı "Edit zone DNS" yetkili token sunucuda `sunucu/altyapi/.env` dosyasında, GitHub'a girmez.
**Dikkat:** Token yalnız ysfdurak.com bölgesine ve yalnız DNS düzenleme yetkisiyle sınırlı olmalı.
**Anahtar:** DNS doğrulama, TXT, token, .env

## Güvenlik

### WAF özel kuralları (Custom rules)
**Nerede:** ysfdurak.com → Security → WAF (Security rules)
**Ne işe yarar:** Gelen isteği koşula göre engeller, doğrular ya da geçirir: ülke, IP, adres, kullanıcı ajanı gibi.
**Senin projelerinde:** `IZLEME.md`'ye göre sağlık kontrolü bir gün bütün adreslerde 403 alırsa, `ysfdurak-saglik-kontrolu` kullanıcı ajanına izin veren bir kural eklenir.
**Senaryo:** Sağlık kontrolü bir sabah her adreste aynı anda HTTP 403 verdi, siteler tarayıcıdan açılıyor. Ne yaparsın? → Kesinti değil, Cloudflare'in bot koruması GitHub sunucularını bot sanmış. Security → WAF'ta ysfdurak-saglik-kontrolu kullanıcı ajanına izin kuralı eklenir.
**Akış:** İstek Cloudflare'e gelir → WAF kuralları sırayla: ülke, yol, kullanıcı ajanı, hız → eşleşen kural: engelle, meydan okuma (challenge) ya da kaydet → geçen istek sunucuya → Security Events'te iz
**Anahtar:** kural, kullanıcı ajanı, izin, 403

### Bot koruması ve Security Events
**Nerede:** ysfdurak.com → Security → Bots; Security → Events (Analytics)
**Ne işe yarar:** Bot Fight Mode bilinen bot desenlerine zorluk sayfası gösterir. Security Events hangi isteğin hangi kural yüzünden engellendiğini listeler; yanlış engeli burada bulursun.
**Senin projelerinde:** Otomatik testler ve ölçüm betiği bot gibi görünebilir; engel olursa Events'te kural adı görünür.
**Anahtar:** Bot Fight, Events|olaylar, engellendi

### Turnstile (insan doğrulaması)
**Nerede:** Hesap → Turnstile
**Ne işe yarar:** CAPTCHA yerine görünmez ya da tek tıklık insan doğrulaması; site anahtarı sayfaya, gizli anahtar sunucuya konur.
**Senin projelerinde:** Henüz yok. Yapılacaklar listende "demo kötüye kullanılırsa Turnstile site anahtarı oluştur, Claude formlara ekler" diye duruyor.
**Anahtar:** site anahtarı, gizli anahtar, form

## Önbellek ve kurallar

### Browser Cache TTL ve önbellek ayarları
**Nerede:** ysfdurak.com → Caching → Configuration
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
**Nerede:** ysfdurak.com → Rules; sitede `public/_redirects`
**Ne işe yarar:** Bir adresi başka adrese 301/302 ile gönderir.
**Senin projelerinde:** ysfdurak.com yönlendirmeleri panelden değil depodaki `_redirects` dosyasından yapılıyor; böylece kodla birlikte sürümlenir ve bağlantı kontrolü bunları da sınar. Kök adresteki dil seçimi ise `worker/kok.js`'te.
**Anahtar:** _redirects, 301, depoda|kodla

### E-posta adresi gizleme (Email Address Obfuscation)
**Nerede:** ysfdurak.com → Security ya da Scrape Shield ayarları
**Ne işe yarar:** Sayfadaki e-posta adreslerini botlardan gizlemek için HTML'i değiştirir.
**Senin projelerinde:** Kullanılmıyor: Workers ve statik sunumda uygulanmayabiliyor, uygulandığında ETag'i bozuyor (Pusula'da bu yüzden kapalı). Adres bunun yerine `Eposta.astro` ile kodlu yazılıyor.
**Anahtar:** ETag, Eposta.astro, kapalı

## Workers & Pages (kod çalıştırma)

### Worker oluşturma ve depoya bağlama (Workers Builds)
**Nerede:** Hesap → Workers & Pages → Create → Import a repository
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
**Ne işe yarar:** Kodun okuduğu ayarları kod dışında tutar. Değişken herkesin görebileceği ayar, secret ise bir kez yazılıp bir daha gösterilmeyen gizli değer.
**Senin projelerinde:** İvme kurum kurulumunda `IVME_DEMO=0` ve `npx wrangler secret put IVME_ILK_SIFRE` (en az 12 karakter) gerekiyor; yoksa uygulama açılmıyor. Demo ayarları (`IVME_VITRIN`) `wrangler.jsonc`'de.
**Dikkat:** Gizli değeri `wrangler.jsonc`'ye yazma; açık depoda herkes görür.
**Anahtar:** secret, wrangler secret put, wrangler.jsonc, açık depo

### Derlemeler, yayınlar ve geri alma (Deployments)
**Nerede:** Worker → Deployments (ve Builds)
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
**Nerede:** Hesap → Storage & databases → D1 (ya da Workers & Pages altında)
**Ne işe yarar:** Workers'tan kullanılan sunucusuz SQLite. Panelde Console ile SQL çalıştırılır; Time Travel ile geçmiş bir ana geri dönülebilir.
**Senin projelerinde:** İvme'nin verisi D1'de: `workspace` tablosunda tek satırda JSON (1,9 MB kayıt sınırı, ≈800 öneri). Komut satırında `npx wrangler d1 execute <db> --command "SELECT ..."`.
**Dikkat:** Satır başına boyut sınırı var; büyük veri tek kayıtta tutulmaz.
**Anahtar:** SQLite, Console, Time Travel, 1,9 MB

### R2 (nesne depolama)
**Nerede:** Hesap → R2 → bucket; R2 → Manage API tokens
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

### API anahtarları (My Profile → API Tokens)
**Nerede:** Sağ üstte profil → My Profile → API Tokens
**Ne işe yarar:** Programların Cloudflare'de iş yapması için sınırlı yetkili anahtar. Şablondan ("Edit zone DNS") ya da özel izinle oluşturulur; bölge, süre ve IP kısıtı konabilir.
**Senin projelerinde:** Caddy için "Edit zone DNS" (yalnız ysfdurak.com), R2 yedek için bucket token'ı, Workers Builds'in kendi anahtarı, kurulum bildiriminin e-postası için "Email Sending: Edit".
**Dikkat:** Global API Key kullanma; her iş için ayrı, en dar yetkili token.
**Senaryo:** R2 anahtarının sızdığından şüpheleniyorsun. İlk iki adım? → API Tokens'ta (ya da R2 → Manage API tokens) anahtarı iptal edip yenisini üretmek, sunucudaki /etc/ysf-yedek.env'i güncellemek. Yedekler istemci tarafında şifreli olduğu için sızan anahtarla içerik okunamaz.
**Karşılaştırma:** API Token (önerilen): seçilen hesap ve alan adı; seçilen izin (ör. DNS düzenle); süre ve IP sınırı verilebilir
Global API Key: hesabın her şeyine erişir; sızarsa her şey gider; kullanma
**Anahtar:** en dar yetki, Edit zone DNS, iptal|roll, Global API Key

### Zero Trust Access (giriş kapısı)
**Nerede:** Zero Trust → Access → Applications
**Ne işe yarar:** Bir adresin önüne giriş koyar: yalnız izin verdiğin e-postalar tek kullanımlık kodla girer; uygulamanın kendi giriş sistemi gerekmez.
**Senin projelerinde:** Hâkimiyet Atölyesi kapsamında web girişi için önerildi; şu an Ünite Atölyesi claude.ai hesabıyla açıldığı için gerekmedi.
**Akış:** Kullanıcı korunan adrese gider → Cloudflare Access giriş ister (e-posta kodu ya da kurum hesabı) → kural tutarsa geçiş belirteci → istek uygulamaya ulaşır; tutmazsa uygulama isteği hiç görmez
**Anahtar:** e-posta, tek kullanımlık kod, kapı|giriş

### E-posta gönderimi (Email Service)
**Nerede:** Hesap → Email (Email Sending)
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
