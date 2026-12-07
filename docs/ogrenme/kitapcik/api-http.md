# API ve HTTP el kitabı

Ekrandaki her düğme arkada bir HTTP isteği atar: tarayıcı sunucuya "şunu getir" ya da "şunu kaydet" der, sunucu bir durum koduyla cevap verir. API, bu isteklerin kurallı kapısıdır. Emanet'te FastAPI uçları, İvme'de tek komut ucu, MCP'de aynı kapının yapay zekâya açılan hâli var. Kaynaklar: emanet `emanet/api.py`, ivme `app/api/command/route.ts`, `lib/server.ts`, `docs/MCP_REHBERI.md`, ysfdurak.com `docs/GUVENLIK_TEMELI.md`.

## Sıfırdan: URL, istek ve cevap

### Bir adresin parçaları (URL)
**Ne işe yarar:** Her web isteği bir adresle başlar; adresin her parçasının bir görevi vardır.
**Ağaç:** https://ivme.ysfdurak.com:443/api/oneriler?durum=acik&sayfa=2#yorumlar
- https: protokol (şifreli HTTP)
- ivme.ysfdurak.com: ana makine; ivme alt alan adı, ysfdurak.com alan adı
- 443: port (https'te varsayılan, yazılmaz)
- /api/oneriler: yol (hangi kaynak)
- ?durum=acik&sayfa=2: sorgu parametreleri (süzgeç, sayfa)
- #yorumlar: parça; sunucuya gitmez, sayfadaki yere atlar
**Dikkat:** Sorgu parametreleri sunucu kayıtlarına ve tarayıcı geçmişine yazılır; parola ya da anahtar adreste taşınmaz.
**Anahtar:** protokol, alan adı, yol, ?sorgu, # sunucuya gitmez

### Bir isteğin ve cevabın içi
**Ne işe yarar:** HTTP metin tabanlı bir konuşmadır. İstek: yöntem + yol, başlıklar, isteğe bağlı gövde. Cevap: durum kodu, başlıklar, gövde. Tarayıcıda F12 → Network sekmesi her isteği bu parçalarla gösterir.
**Nasıl:**
```http
POST /api/oneriler HTTP/1.1
Host: ivme.ysfdurak.com
Content-Type: application/json
Cookie: oturum=...

{"baslik":"Raf etiketi","bolum":"Sevkiyat"}

HTTP/1.1 201 Created
Content-Type: application/json

{"id":42}
```
**Anahtar:** yöntem ve yol, başlık, gövde, durum kodu, F12 Network

### REST: kaynak ve yöntem mantığı
**Ne işe yarar:** REST bir API'yi kaynaklar (isimler) ve yöntemler (fiiller) üzerine kurma alışkanlığıdır. Adres "ne", yöntem "ne yapılacak" der.
**Karşılaştırma:** GET /oneriler: liste; GET /oneriler/42: tek kayıt
POST /oneriler: yeni kayıt; cevap 201
PATCH /oneriler/42: kısmi güncelleme; PUT tamamını değiştirir
DELETE /oneriler/42: silme; cevap 204
**Alternatifler:** GraphQL: tek adres, istemci hangi alanları istediğini sorguyla söyler; RPC tarzı: `/komut` ucuna işlem adı gönderilir (İvme'nin tek komut ucu böyle). Hangisi seçilirse seçilsin tutarlılık önemlidir.
**Anahtar:** kaynak isim, yöntem fiil, 201 oluşturuldu, GraphQL, RPC

### CORS: başka siteden istek
**Ne işe yarar:** Tarayıcı, bir sayfadaki JavaScript'in başka bir alan adına istek atıp cevabı okumasını varsayılan olarak engeller (aynı köken politikası). Sunucu `Access-Control-Allow-Origin` başlığıyla hangi kökenlere izin verdiğini söyler. Bu bir tarayıcı kuralıdır; curl ve sunucudan sunucuya istekleri etkilemez.
**Senaryo:** a.ysfdurak.com'daki sayfa, b.ysfdurak.com'daki API'den JSON okumaya çalışıyor ve konsolda CORS hatası çıkıyor. Ne yapılır? → b'deki API cevabına izinli köken listesindeki adresi `Access-Control-Allow-Origin` olarak yazar; `*` herkese açar, kimlik bilgisi taşıyan istekte kullanılamaz.
**Anahtar:** aynı köken, Allow-Origin başlığı, yalnız tarayıcı, * dikkat

### Çerez ve önbellek başlıkları
**Ne işe yarar:** `Set-Cookie` sunucunun tarayıcıya bir değer bırakmasıdır; tarayıcı onu aynı siteye her istekte geri gönderir (oturum böyle sürer). `Cache-Control` cevabın ne kadar süre saklanabileceğini söyler: `no-store` hiç, `max-age=3600` bir saat, `immutable` hiç değişmez.
**Nasıl:**
```http
Set-Cookie: oturum=abc; HttpOnly; Secure; SameSite=Lax; Path=/
Cache-Control: public, max-age=31536000, immutable   # adında sürüm olan dosya
Cache-Control: no-store                              # kişisel veri
```
**Anahtar:** Set-Cookie, her istekte geri gelir, Cache-Control, no-store kişisel

## İstek ve cevap

### HTTP yöntemleri: GET ve POST
**Nerede:** Tarayıcı geliştirici araçları (F12) → Network (Ağ) sekmesi
**Ne işe yarar:** GET bir şeyi okur ve sunucuda hiçbir şeyi değiştirmemelidir; POST veri gönderir ve durum değiştirir (kayıt açar, günceller). PUT ve DELETE de vardır ama projelerinde çoğunlukla GET ve POST kullanılıyor.
**Senin projelerinde:** Emanet'te `GET /api/ozet` ana sayfa sayılarını getirir, `POST /api/cagri` yeni çağrı açar, `POST /api/cagri/onizle` çağrıyı açmadan önce yönlendirmeyi gösterir.
**Dikkat:** Durum değiştiren bir işi GET ile yapma: bağlantı önizlemesi ya da tarayıcının ön yüklemesi bile o işi tetikleyebilir.
**Anahtar:** GET okur, POST değiştirir, Network sekmesi

### Durum kodları: 200, 401, 403, 404, 413, 429, 500
**Nerede:** Cevabın ilk satırı; Network sekmesinde Status sütunu
**Ne işe yarar:** 200 tamam. 401 kim olduğunu bilmiyorum (giriş ya da anahtar yok, süresi dolmuş). 403 seni tanıyorum ama izin yok. 404 yok (ya da bilerek yokmuş gibi). 413 gönderdiğin gövde çok büyük. 429 çok sık istek attın. 500 sunucuda beklenmeyen hata.
**Senin projelerinde:** İvme'de MCP kapalıysa `/api/mcp` 404 döner (uç yokmuş gibi); geçersiz anahtar 401. Komut ucunda yabancı `Origin` 403. Güvenlik temelinde gövde sınırı 413 ve hız sınırı 429 her sunucu uygulamasında var.
**Senaryo:** Kullanıcı "kaydet'e bastım, olmadı" diyor; Network sekmesinde 429 görüyorsun. Ne oldu, ne yaparsın? → Hız sınırına takıldı: kısa sürede çok istek gitmiş (çift tıklama, döngüye giren betik ya da gerçekten yoğun kullanım). Önce istemcide tekrar eden isteği bul; gerçek kullanımsa sınırı ve yük testini yeniden değerlendir.
**Karşılaştırma:** 2xx başarılı: 200 tamam, 201 oluşturuldu, 204 içerik yok
3xx yönlendirme: 301 kalıcı, 302 geçici, 304 değişmedi
4xx istemci hatası: 400 bozuk, 401 kimlik, 403 izin, 404 yok, 409 çakışma, 413 büyük, 422 geçersiz, 429 çok sık
5xx sunucu hatası: 500 beklenmeyen, 502 arkadaki uygulama cevap vermedi, 503 geçici kapalı
**Anahtar:** 401 kimlik, 403 izin, 413 büyük gövde, 429 hız sınırı

### JSON gövdesi ve Content-Type
**Nerede:** İsteğin ve cevabın gövdesi; `Content-Type: application/json` başlığı
**Ne işe yarar:** API'ler veriyi JSON olarak taşır: `{"konu": 12, "aciklama": "Yazıcı basmıyor"}`. Content-Type başlığı sunucuya gövdenin nasıl okunacağını söyler.
**Senin projelerinde:** Emanet'in hata cevapları `{"detail": "…"}` biçiminde ve `charset=utf-8` ile döner; böylece Türkçe ileti bozulmaz. MCP de JSON-RPC mesajlarını JSON gövdede taşır.
**Anahtar:** JSON, Content-Type, detail, utf-8

### Başlıklar (headers)
**Nerede:** Network sekmesi → bir istek → Headers
**Ne işe yarar:** İsteğin ve cevabın üst bilgisi. İstekte kim olduğun (`Authorization`, çerez), nereden geldiğin (`Origin`); cevapta tarayıcıya talimatlar (`Content-Security-Policy`, `Cache-Control`).
**Senin projelerinde:** Emanet `/api/` ve `/mcp` cevaplarına `Cache-Control: no-store` ekliyor; kişisel veri tarayıcı ya da ara önbellekte kalmasın diye.
**Anahtar:** Authorization, Origin, Cache-Control: no-store

## Senin API'lerin

### Emanet'in FastAPI uçları
**Nerede:** `emanet/api.py` içinde `@api.get(...)` ve `@api.post(...)` satırları
**Ne işe yarar:** FastAPI, Python'da her işlevi bir adrese bağlayan çatı. Gelen JSON'u türüne göre denetler, yanlışsa 422 döner.
**Senin projelerinde:** `/api/ozet`, `/api/tanimlar`, `/api/cagri/oneri`, `/api/cagri`, `/api/cihaz/{no}`, `/api/olcumler` gibi uçlar. Belge sayfaları (`/docs`) güvenlik temeli gereği kapalı.
**Anahtar:** FastAPI, @api.get, 422, docs kapalı

### İvme'nin tek komut ucu ve iyimser eşzamanlılık
**Nerede:** `app/api/command/route.ts`; komutlar `lib/workflow.ts` → `applyCommand`
**Ne işe yarar:** Her iş için ayrı uç yerine tek uç: istemci komutu, verisini ve elindeki kaydın sürüm numarasını gönderir; sunucu yetkiyi ve aşamayı denetleyip uygular. Yazarken `UPDATE ... WHERE version=?` kullanılır: iki kişi aynı öneriyi aynı anda değiştirirse ikincisinin sürümü eski kalır ve 409 (çakışma) alır.
**Senin projelerinde:** Kabul, ret, devir, kazanç gibi 50'ye yakın komut bu tek kapıdan geçer; oturum, origin ve boyut denetimi tek yerde.
**Senaryo:** İki değerlendirici aynı öneriyi aynı anda açtı, ikisi de karar verdi. Ne olur? → İlk yazan kazanır; ikincinin isteğindeki sürüm artık eski olduğu için sunucu 409 (çakışma) döner ve kullanıcıya kaydın değiştiği söylenir. Kimsenin kararı sessizce ezilmez.
**Akış:** İki kişi aynı öneriyi sürüm 41'de açar → A kaydeder: WHERE version=41 tutar, sürüm 42 olur → B kaydeder: WHERE version=41 tutmaz → B'ye 409 çakışma → B sayfayı yeniler, A'nın değişikliğini görür
**Anahtar:** tek uç, applyCommand, version|sürüm, 409

### Sağlık ucu (/healthz)
**Nerede:** `https://<proje>.ysfdurak.com/healthz`
**Ne işe yarar:** Uygulamanın ayakta olup olmadığını söyleyen küçük adres. Docker HEALTHCHECK, Caddy ve kesinti izleme buna bakar.
**Senin projelerinde:** ysfdurak.com'daki Sağlık kontrolü iş akışı 10 dakikada bir projelerin adreslerini yoklar; düşerse haber verir.
**Anahtar:** healthz, HEALTHCHECK, 10 dakika

### curl ile API denemek
**Nerede:** Terminal ya da PowerShell
**Ne işe yarar:** Arayüz olmadan bir uca istek atar: `curl -s <adres> -H "Authorization: Bearer …" -H "Content-Type: application/json" -d '{…}'`. `-d` verilince istek POST olur.
**Senin projelerinde:** İvme MCP rehberindeki deneme komutu `tools/call` ile `bekleyen_islerim` aracını çağırıyor.
**Anahtar:** curl, -H, -d, Bearer

## Dış servisler

### Bearer anahtarı ve Authorization başlığı
**Nerede:** `Authorization: Bearer <anahtar>`
**Ne işe yarar:** Çerez yerine anahtarla kimlik: programdan programa erişimde kullanılır. Sunucu anahtarı düz saklamaz, özetini (SHA-256) saklar ve gelen anahtarın özetini karşılaştırır.
**Senin projelerinde:** İvme MCP anahtarları `ivme_…` ile başlar, 90 gün geçerli, kişi başına en fazla 3. Emanet `_mcp_yetkili` işlevinde özetleri `hmac.compare_digest` ile karşılaştırıyor.
**Karşılaştırma:** Oturum çerezi: tarayıcıdaki insan; HttpOnly; çıkışla biter
Bearer anahtar: program ve yapay zekâ; Authorization başlığı; süreli, iptal edilebilir
OAuth erişim belirteci: başka hizmetin senin adına; kısa süreli, yenilenir
Web kancası imzası: gelen isteğin gerçekten o hizmetten geldiğini kanıtlar
**Anahtar:** Bearer, SHA-256 özet, compare_digest, 90 gün

### Web kancası (webhook)
**Nerede:** İvme: Tanımlar → E-posta bildirimleri → E-posta ayarları → web kancası
**Ne işe yarar:** Uygulamanın bir olay olunca başka bir adrese POST atması. Karşı taraf (Teams, Power Automate, kendi servisin) bu isteği alıp işini yapar.
**Senin projelerinde:** İvme e-postayı Microsoft 365 yerine web kancasıyla da gönderebiliyor; Emanet'in otomasyonunda Teams akışı var.
**Anahtar:** webhook, POST, Teams|Power Automate

### Microsoft Graph
**Nerede:** Azure portalı → Uygulama kaydı → API izinleri
**Ne işe yarar:** Microsoft 365 verisine (posta, kullanıcılar, Teams) açılan API. Uygulama kaydı bir istemci kimliği ve gizli değer alır; izinler (ör. `User.Read.All`, Application) yönetici onayıyla verilir.
**Senin projelerinde:** İvme 1.2.0: e-posta Graph ile gönderilebiliyor ve "Microsoft 365'ten getir" kişileri rehberden alıyor; bunun için User.Read.All (Application) izni gerekiyor. Gizli değerler cevaplarda hiç dönmüyor.
**Anahtar:** Graph, uygulama kaydı, User.Read.All, yönetici onayı

## Bizde gerçekte ne var (Aralık 2026)

Canlı sitelere ve sunucu projelerinin sağlık uçlarına 7 Aralık 2026'da Windows'tan istek atıldı.

### Sağlık uçları: hepsi cevap veriyor, biçimleri farklı
**Nerede:** `https://<proje>.ysfdurak.com/healthz`
**Ne işe yarar:** İzleme ve yük testi bu adrese bakar; 200 dönüyorsa uygulama ayakta.
**Ağaç:** Bizdeki cevaplar
- `{"ok":true}`: Pusula, Diyalog, Emanet, Zimmet, Kalkan, Nabız, Arıza Defteri
- `ok` (düz metin): Destek
- `{"durum":"ok"}`: Termin
- `/saglik`: ölçüm servisi (olcum) farklı yol kullanıyor; `/healthz` 404 döner
**Dikkat:** Dört farklı biçim var. İzleme aracı yalnız durum koduna (200) baktığı için bugün sorun değil; ama yeni projede tek biçim seçmek iyi olur: `GET /healthz` → 200 ve `{"ok":true}`. Öneri; yapılmadı.
**Anahtar:** /healthz, 200, tek biçim, olcum /saglik

### Korunan uç 401 döner
**Nerede:** `https://zimmet.ysfdurak.com/api/durum` · `https://kalkan.ysfdurak.com/api/durum`
**Ne işe yarar:** Giriş gerektiren bir uç, oturum yokken 401 (kimliğini bilmiyorum) döner. Diyalog'un `/api/durum` ucu ise herkese açık; senaryo listesini döner. 404 dönenlerde bu adres hiç yok.
**Senaryo:** Bir uç 401 mi, 403 mü dönmeli? → Kim olduğunu bilmiyorsam 401 (giriş yap); kim olduğunu biliyorum ama yetkin yoksa 403.
**Anahtar:** 401 = giriş yok, 403 = yetki yok, 404 = uç yok

### Cevap süreleri
**Nerede:** Windows'tan, ana sayfa isteği
**Ne işe yarar:** Bir isteğin baştan sona süresi: DNS, bağlantı, Cloudflare ve sunucu birlikte.
**Sayılar:** Cloudflare önbelleğinden gelenler (CF-Cache-Status HIT) = 480–1030 ms; Sunucu projeleri (DYNAMIC) = 530–1240 ms; En yavaş = Sorgu Haritası 2870 ms (ilk istek), Kesit 2280 ms (GitHub Pages)
**Dikkat:** Tek ölçüm; ev internetinden ve ilk istekte bağlantı kurma süresi de dahil. Asıl ölçü gece yük testi ve haftalık istemci performansıdır (testler kitapçığı).
**Anahtar:** CF-Cache-Status HIT/DYNAMIC, tek ölçüm, ilk istek yavaş

