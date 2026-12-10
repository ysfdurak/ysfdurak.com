# Güvenlik el kitabı

Her projede baştan uygulanan güvenlik temeli: neye karşı, nasıl, senin projende nerede. Ana kaynak ysfdurak.com `docs/GUVENLIK_TEMELI.md`; her pazartesi aynı kurallarla tarama yapılıyor (`araclar/guvenlik/tara.py`).

## Sıfırdan: güvenlikte düşünme biçimi

### Gizlilik, bütünlük, erişilebilirlik (CIA)
**Ne işe yarar:** Güvenliğin üç hedefi vardır; her önlem bunlardan birini korur. **Gizlilik:** veriyi yalnız yetkili görür (şifreleme, yetki). **Bütünlük:** veri izinsiz değişmez (imza, işlem kaydı, parametreli sorgu). **Erişilebilirlik:** sistem gerektiğinde çalışır (yedek, hız sınırı, DDoS koruması).
**Karşılaştırma:** Gizlilik: kim görebilir; HTTPS, yetki, şifreli yedek
Bütünlük: kim değiştirebilir; denetim kaydı, CSRF koruması, imzalı paket
Erişilebilirlik: ayakta mı; yedek, izleme, hız sınırı
**Anahtar:** gizlilik görmek, bütünlük değiştirmek, erişilebilirlik ayakta

### Tehdit modeli: kimden, neyi koruyorum?
**Ne işe yarar:** Her şeyi her saldırgana karşı korumak mümkün değildir. Tehdit modeli dört soruyla önceliği belirler; böylece emek en olası ve en zararlı riske gider.
**Akış:** Neyi koruyorum (kişisel veri, anahtarlar, hizmetin ayakta kalması) → Kimden (meraklı ziyaretçi, otomatik bot, kötü niyetli çalışan) → Nasıl gelebilir (form, yükleme, API, çalınan parola, bağımlılık) → Ne yapıyorum (önlem, izleme, kurtarma planı)
**Senaryo:** Ziyaretçi demosu herkese açık ve her gece sıfırlanıyor. En olası tehdit nedir? → Gerçek kişisel verinin demoya girilmesi ve otomatik botların formları doldurması; önlem: demoda gerçek veri uyarısı, hız sınırı, gece sıfırlama.
**Anahtar:** neyi, kimden, nasıl, ne yapıyorum

### Derinlemesine savunma ve en az yetki
**Ne işe yarar:** Tek bir önleme güvenilmez; her katman bir öncekinin kaçırdığını yakalar. En az yetki ilkesi: her kullanıcı, servis ve anahtar yalnız işinin gerektirdiği kadar yetki alır; ele geçirilirse zarar sınırlı kalır.
**Ağaç:** Bir isteğin geçtiği katmanlar
- Cloudflare: DDoS, WAF, bot, hız sınırı
- Sunucu güvenlik duvarı: yalnız 22, 80, 443 ve yalnız Cloudflare'den
- Ters vekil: güvenlik başlıkları, gövde sınırı
- Uygulama: oturum, yetki, girdi doğrulama, parametreli sorgu
- Veritabanı: proje başına ayrı veritabanı ve kullanıcı
- Yedek: şifreli ve sunucu dışında
**Anahtar:** katman katman, tek önleme güvenme, en az yetki, zarar sınırlı

### En sık saldırı türleri (OWASP Top 10'un özü)
**Ne işe yarar:** OWASP, web uygulamalarındaki en yaygın açıkların listesini yayımlar. Ezberlemek yerine her birinin karşı önlemini bilmek yeter.
**Karşılaştırma:** Erişim denetimi hatası: başkasının kaydını açmak; her istekte sahiplik denetimi
Enjeksiyon (SQL, komut): girdinin kod gibi çalışması; parametreli sorgu, kaçışlama
XSS: sayfaya başkasının betiği girmesi; çıktıda kaçışlama, CSP
Zayıf kimlik doğrulama ve yanlış ayar: varsayılan parola, açık hata ayrıntısı, güncel olmayan bağımlılık; sertleştirme, Dependabot
**Anahtar:** OWASP, erişim denetimi, enjeksiyon, XSS, yanlış ayar

## Tarayıcı tarafı

### İçerik güvenlik politikası (CSP)
**Nerede:** Cevap başlığı `Content-Security-Policy`; statik sitede `_headers`, Worker'da kodda, VPS'te uygulama ya da Caddy
**Ne işe yarar:** Tarayıcıya sayfanın hangi adreslerden betik, stil, bağlantı yükleyebileceğini söyler. `default-src 'self'` yalnız kendi adresine izin verir; `object-src 'none'`, `base-uri 'self'`, `form-action 'self'`, `frame-ancestors 'none'` ek kapılar.
**Senin projelerinde:** İvme'de CSP yalnız kendi adresine izin veriyor; vitrinde ölçüm servisi (`olcum.ysfdurak.com`) için tek istisna `script-src` ve `connect-src`'ye ekleniyor.
**Dikkat:** CSP XSS'i önlemez ama olursa verinin dışarı gönderilmesini engeller; asıl önlem kaçışlamadır.
**Senaryo:** Yeni bir grafik kütüphanesini CDN'den ekledin, sayfa boş geliyor ve konsolda "Refused to load the script" var. Neden, ne yaparsın? → CSP yalnız kendi adresine izin veriyor. Kural gereği dış CDN kullanılmaz: kütüphaneyi depoya (`vendor/`) koyup kendi adresinden yüklersin.
**Ağaç:** Güvenlik katmanları
- Cloudflare: WAF, bot, DDoS
- Ters vekil (Caddy): HTTPS, başlıklar, yalnız Cloudflare'den
- Uygulama: Origin, hız ve gövde sınırı, oturum, yetki
- Tarayıcı: CSP, kaçışlama, HttpOnly çerez
- Veri: parametreli sorgu, özetli anahtar, şifreli yedek
- Süreç: haftalık tarama, Dependabot, gizli anahtar taraması
**Anahtar:** default-src 'self', connect-src, frame-ancestors, CDN yok

### Güvenlik başlıkları (HSTS ve diğerleri)
**Nerede:** Cevap başlıkları; Network sekmesi ya da `curl -I`
**Ne işe yarar:** `Strict-Transport-Security` tarayıcıyı hep HTTPS'e zorlar; `X-Content-Type-Options: nosniff` dosya türü tahminini kapatır; `X-Frame-Options: DENY` sayfanın başka sitede çerçeve içinde açılmasını engeller; `Referrer-Policy` ve `Permissions-Policy` (kamera, mikrofon, konum kapalı) sızıntıyı azaltır.
**Senin projelerinde:** Cloudflare Worker cevapları başlıkları kodda alır, çünkü `_headers` yalnız statik dosyalara uygulanır. İvme'de bu iş `worker/index.ts`'te.
**Anahtar:** HSTS, nosniff, X-Frame-Options, Worker kodda

### Kaçışlama ve XSS
**Nerede:** Ekrana metin yazan her yer; `esc()` ya da `textContent`
**Ne işe yarar:** Kullanıcının yazdığı `<script>` gibi metin HTML olarak değil düz metin olarak gösterilir. Ham metin `innerHTML`'e girmez; özniteliğe giden her değer (kimlikler dahil) de kaçışlanır.
**Senin projelerinde:** Emanet `web/app.js`'te her değer `kac()` ile kaçışlanıyor, satır içi betik yok. Ünite Atölyesi'nde `esc()`.
**Anahtar:** esc|kac, textContent, innerHTML, öznitelik

### CSV enjeksiyonu
**Nerede:** Dışa aktarılan CSV ve Excel dosyaları
**Ne işe yarar:** `=`, `+`, `-`, `@` ile başlayan hücre Excel'de formül olarak çalışabilir. Bu karakterle başlayan metnin önüne `'` eklenir; sayılar olduğu gibi kalır.
**Senin projelerinde:** İvme'de eski önerileri içe aktarma ve dışa aktarma `csvSafe` kullanıyor.
**Anahtar:** formül, ', csvSafe

### Dosya yükleme ve zip bombası
**Nerede:** Dosya kabul eden her ekran (PBIX, zip, Excel)
**Ne işe yarar:** Boyut sınırı dosya okunmadan önce uygulanır; zip açılırken açılmış boyut ve parça sayısı sayılarak sınırlanır, beyana güvenilmez. 200 KB'lık dosya 200 MB'a açılabilir.
**Senin projelerinde:** Measure Sieve PBIX ve PBIP'i tarayıcıda açtığı için bu kural orada geçerli.
**Anahtar:** boyut sınırı, açılırken sayma, beyana güvenilmez

## Sunucu tarafı

### Oturum çerezi: HttpOnly, Secure, SameSite
**Nerede:** Girişten sonra `Set-Cookie` başlığı
**Ne işe yarar:** HttpOnly betiklerin çerezi okumasını engeller (XSS olsa bile çerez çalınmaz). Secure yalnız HTTPS'te gönderir. SameSite başka siteden gelen isteğe çerezi eklemez (CSRF).
**Senin projelerinde:** İvme'nin oturum çerezi HttpOnly + Secure + SameSite=Strict; oturum belirteci veritabanında özetle duruyor (`lib/server.ts`).
**Anahtar:** HttpOnly, Secure, SameSite, özet

### Origin denetimi ve CSRF
**Nerede:** Durum değiştiren her istekte `Origin` (yoksa `Sec-Fetch-Site`) başlığı
**Ne işe yarar:** Başka bir site, senin tarayıcındaki oturumla senin adına istek göndermeye çalışabilir (CSRF). Sunucu isteğin kendi adresinden gelip gelmediğine bakar.
**Senin projelerinde:** İvme komut ucunun ilk satırlarından biri `sameOrigin(req)`; tutmazsa 403. MCP ucunda da yabancı Origin reddediliyor.
**Akış:** Kullanıcı İvme'ye girişli → kötü site gizli form gönderir → tarayıcı çerezi ekler (SameSite=Strict ise eklemez) → sunucu Origin başlığına bakar → kendi adresi değilse 403
**Anahtar:** Origin, CSRF, sameOrigin, 403

### Hız sınırı ve gövde sınırı
**Nerede:** Sunucu uygulamasının giriş katı
**Ne işe yarar:** Giriş denemesine ve API'ye dakika başına sınır (429), istek gövdesine boyut sınırı (413), çok yanlış denemede hesap kilidi. Kaba kuvvet ve kaynak tüketimine karşı.
**Senin projelerinde:** Emanet MCP uygulamasında gövde sınırı 256 KB (`max_request_body_size`). İvme vitrininde günde 600 alan ve IP başına saatte 20 alan sınırı.
**Anahtar:** 429, 413, hesap kilidi, 256 KB

### Gerçek istemci IP'si
**Nerede:** `X-Forwarded-For`, `CF-Connecting-IP` başlıkları
**Ne işe yarar:** Arkada Cloudflare ve Caddy olduğu için uygulama istemcinin IP'sini başlıktan okur. Başlık herkes tarafından yazılabilir; yalnız güvenilen vekilden geldiyse kabul edilir.
**Senin projelerinde:** Emanet `emanet/gercek_ip.py` (Python servis şablonundan); uvicorn `proxy_headers=False`, başlığı uvicorn değil uygulama yorumluyor.
**Senaryo:** Hız sınırın hiç tetiklenmiyor; saldırgan her istekte farklı `X-Forwarded-For` gönderiyor. Neden işe yarıyor, çözüm? → Uygulama başlığa kaynağına bakmadan güveniyor. Başlığı yalnız Caddy'den ya da Cloudflare IP aralıklarından gelen istekte kabul et (gercek_ip mantığı).
**Anahtar:** X-Forwarded-For, CF-Connecting-IP, güvenilen vekil, gercek_ip

### Parametreli SQL ve dosya yolu
**Nerede:** Veritabanına giden her sorgu
**Ne işe yarar:** Kullanıcı verisi sorgu metnine yapıştırılmaz, parametre olarak verilir (`WHERE id = ?`). Kullanıcıdan gelen dosya yolu normalize edilip izinli kök içinde mi diye bakılır.
**Senin projelerinde:** Measure Sieve MCP sunucusu izinli klasör dışını reddediyor ("outside allowed folders").
**Anahtar:** parametre, ?, enjeksiyon, izinli kök

### Gizli değerler ve anahtar özetleri
**Nerede:** `.env` (sunucuda `umask 077`), Cloudflare ve GitHub gizli değişkenleri
**Ne işe yarar:** Anahtar ve parola depoya girmez. Veritabanında anahtarın kendisi değil SHA-256 özeti tutulur; karşılaştırma `hmac.compare_digest` gibi sabit sürede yapılır (zamanlama saldırısı).
**Senin projelerinde:** Kurum kurulumunda ilk yönetici parolası gizli değerden gelir; tanımsızsa uygulama açılmaz. Herkesçe bilinen parola yalnız demoda.
**Anahtar:** .env, umask 077, SHA-256, compare_digest

## Depo ve süreç

### GitHub Actions güvenliği
**Nerede:** `.github/workflows/*.yml`
**Ne işe yarar:** Her iş akışında üst düzey `permissions:` (çoğunlukla `contents: read`); `pull_request_target` yok; kullanıcı metni `run:` içine doğrudan yazılmaz, `env:` ile verilir.
**Senin projelerinde:** Tüm depolarda bu kural var ve haftalık tarama denetliyor.
**Karşılaştırma:** permissions: contents: read; yalnız gereken izin
pull_request_target yok: başkasının kodu gizli değerlerle çalışmasın
Kullanıcı metni env ile: run içine doğrudan yazılmaz (enjeksiyon)
Eylem sürümü sabit: actions/checkout@v7 gibi
**Anahtar:** permissions, contents: read, pull_request_target yok, env

### Ziyaretçi demosu ve kişisel veri
**Nerede:** Canlı demolar (`<proje>.ysfdurak.com`)
**Ne işe yarar:** Her ziyaretçiye çerezle ayrı alan, günlük ve IP başına sınır, gece temizliği; ortak tablolar salt okunur. Gizlilik sayfası ne toplandığını ve ne zaman silindiğini söyler (KVKK).
**Senin projelerinde:** İvme vitrini her ziyaretçiye `v:<uuid>` alanı açıyor; Emanet'in demo verisi her gece sıfırlanıyor.
**Anahtar:** ayrı alan, gece temizliği, KVKK

### Haftalık güvenlik taraması
**Nerede:** ysfdurak.com → Actions → guvenlik-taramasi; `python3 araclar/guvenlik/tara.py ../<proje>`
**Ne işe yarar:** `depolar.txt`'deki her depoyu kurallarla tarar (CSP, başlıklar, iş akışı izinleri, pip özetleri, Python tehlikeli kalıpları, npm audit). Çıkış 0 temiz, 1 bulgu, 2 tamamlanamadı; bulgu varsa "guvenlik" issue'su açılır.
**Senin projelerinde:** Yeni proje ilk gönderimden önce taramadan temiz çıkmalı ve `depolar.txt`'ye eklenmeli.
**Dikkat:** Tarama `git ls-files` okur: dosyalar en az `git add` edilmemişse boş depo "temiz" görünür.
**Anahtar:** tara.py, depolar.txt, çıkış 2, guvenlik issue

## Bizde gerçekte ne var (Aralık 2026)

24 canlı sitenin ana sayfası 7 Aralık 2026'da Windows'tan istenip gelen güvenlik başlıkları okundu.

### Canlı sitelerin güvenlik başlıkları
**Nerede:** Tarayıcıda F12 → Ağ → sayfa isteği → Yanıt başlıkları · ya da `curl -sI https://<site>`
**Ne işe yarar:** Başlıklar tarayıcıya "bu sayfayı nasıl koru" der. Hepsinin her sitede olması, tek bir sitede unutulanı kolay fark ettirir.
**Sayılar:** HSTS = 24 sitenin hepsinde (1 yıl; ShiftFlow'da ayrıca includeSubDomains); X-Content-Type-Options nosniff = hepsinde; Permissions-Policy = Kesit dışında hepsinde; CSP başlığı = 22 sitede; X-Frame-Options = Zaman Etüdü ve Kesit dışında hepsinde
**Ağaç:** Farklı olanlar
- Sırdaş: CSP başlıkta değil, sayfanın içinde `<meta http-equiv>` etiketinde. Bilerek: dosya bilgisayardan da açılabilsin diye. Meta etiketi `frame-ancestors`'u desteklemez; onu X-Frame-Options DENY karşılıyor
- Kesit (GitHub Pages): GitHub Pages başlık eklemeye izin vermez; CSP sayfalarda meta etiketiyle var, X-Frame-Options ve Permissions-Policy yok
- Video Zaman Etüdü: X-Frame-Options yok; CSP'deki frame-ancestors aynı işi görüyorsa sorun değil, bakılmalı
- `script-src 'unsafe-inline'`: İvme, Pusula, Aday, İngilizce Atölyesi. Next.js ve tek dosyalık sayfalar satır içi betik kullanır; daha sıkı yol nonce (her istekte değişen anahtar) ya da özet (hash). ysfdurak.com 10 Aralık 2026'da (#276) kaldırdı: derleme sonunda her sayfanın satır içi betiklerinin SHA-256 özeti `_headers`'a yazılıyor
- Cross-Origin-Opener-Policy: Destek, Pusula, Diyalog, Sırdaş ve Kesit'te yok
**Dikkat:** Hiçbir ana sayfa çerez göndermiyor: giriş yapılmadan oturum çerezi oluşmuyor. Doğrusu bu.
**Anahtar:** HSTS 24/24, meta CSP, GitHub Pages başlık koyamaz, unsafe-inline, nonce, COOP

