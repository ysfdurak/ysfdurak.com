# Kullanıcı hesabı ve kimlik el kitabı

"Uygulamaya kullanıcı hesabı ekleyelim" cümlesi küçük görünür ama beraberinde parola saklama, oturum, parola sıfırlama, roller, kişisel veri, hesap silme ve destek yükü getirir. Bu el kitabı seçenekleri ve bedellerini anlatır.

## Sıfırdan: kimlik ve yetki

### Kimlik doğrulama ile yetkilendirme farkı
**Ne işe yarar:** İki ayrı soru: **Kimlik doğrulama** (authentication) "sen kimsin?" sorusunu cevaplar: parola, kod, Google ile giriş. **Yetkilendirme** (authorization) "bunu yapmaya iznin var mı?" sorusunu cevaplar: rol, sahiplik, bölüm. Önce kim olduğun anlaşılır, sonra her istekte ne yapabileceğine bakılır.
**Karşılaştırma:** Kimlik doğrulama: kimsin; giriş anında; hatası 401
Yetkilendirme: izin var mı; her istekte; hatası 403
**Senaryo:** Giriş yapmış bir çalışan, başka bölümün önerisini adresteki numarayı değiştirerek açabiliyor. Hangisi eksik? → Yetkilendirme: sunucu, kaydın bu kullanıcının görebileceği bir kayıt olup olmadığını denetlemiyor (IDOR açığı).
**Anahtar:** authentication kimsin, authorization izin, 401 ve 403, IDOR

### Giriş akışı baştan sona
**Ne işe yarar:** Bir hesap sisteminin bütün parçaları tek akışta.
**Akış:** Kayıt: e-posta ve parola → parola özetlenip (hash) saklanır → Giriş: girilen parola aynı yöntemle özetlenip karşılaştırılır → eşleşirse sunucu rastgele bir oturum kimliği üretir → HttpOnly çerezle tarayıcıya verilir → sonraki her istekte çerez gelir → sunucu oturumdan kullanıcıyı bulur → çıkışta oturum silinir
**Dikkat:** Hata mesajı "e-posta yok" ya da "parola yanlış" diye ayrılmaz: "e-posta veya parola hatalı" denir; yoksa kimin kayıtlı olduğu sızar.
**Anahtar:** hash sakla, oturum kimliği, HttpOnly çerez, tek tip hata mesajı

### Kendi hesabın mı, dış sağlayıcı mı?
**Ne işe yarar:** Parolayı sen saklarsan sıfırlama, iki adımlı doğrulama, kilitleme, sızıntı sorumluluğu da sende. Google, Microsoft ya da kurumun kimlik sistemi (OIDC) ile girişte parola hiç sana gelmez; kurum çalışan ayrılınca hesabı tek yerden kapatır.
**Karşılaştırma:** Kendi parolan: bağımsız; her şeyi sen yaparsın; küçük ve kurum dışı
Google/Microsoft ile giriş: kolay; hesap onlarda; herkese açık uygulama
Kurum kimliği (OIDC, SAML): tek giriş; BT yönetir; kurum kurulumu
Parolasız (e-posta bağlantısı, passkey): parola yok; e-postaya ya da cihaza bağlı; yeni uygulamalar
**Anahtar:** parola sorumluluk, OIDC kurum, passkey, dış sağlayıcı

## Hesap eklemek

### Hesap gerçekten gerekli mi?
**Nerede:** Proje başı
**Ne işe yarar:** Hesap şunlar için gerekir: kişiler arası paylaşım, cihazlar arası eşitleme, yetki (kim neyi görür), denetim izi (kim ne yaptı). Gerekmiyorsa hesapsız çalışmak hem kullanıcı hem güvenlik için daha iyi: kayıt formu yok, sızacak parola yok, kişisel veri yok.
**Senin projelerinde:** Aday Atölyesi ve Kesit uygulamaları hesapsız (kayıt tarayıcıda). İvme, Pusula, Emanet'in kurum kullanımı hesaplı. Canlı demolar hesap yerine ziyaretçiye özel alanla çalışıyor.
**Senaryo:** Hesapsız bir aracına "kullanıcı hesabı ekleyelim" dendi. Ne değişir? → Sunucu ve veritabanı gerekir (statikten VPS'e ya da Workers'a); parola özeti, oturum çerezi, parola sıfırlama e-postası, hesap silme (KVKK), giriş deneme sınırı, gizlilik metni; destek yükü ("şifremi unuttum"). Çoğu zaman hafif yol: hesap yerine dışa/içe aktarma dosyası ya da paylaşım bağlantısı; ya da kendi parolanı tutmayıp Google/Microsoft ile giriş.
**Ağaç:** Hesap eklemek ne getirir?
- Sunucu ve veritabanı (statikten çıkış)
- Parola özeti ya da Google/Microsoft ile giriş
- Oturum çerezi, çıkış, süre
- Parola sıfırlama e-postası
- Roller ve yetki
- Hesap silme ve KVKK metni
- Destek yükü (şifremi unuttum)
**Anahtar:** paylaşım eşitleme yetki iz, hesapsız daha güvenli, bedeli

### Parola saklamak: özet (hash)
**Nerede:** Kullanıcı tablosu
**Ne işe yarar:** Parola asla düz ya da geri çevrilebilir şifreyle saklanmaz. Yavaş ve tuzlu özet algoritmasıyla (bcrypt, scrypt, Argon2, PBKDF2) özetlenir; girişte girilen parolanın özeti karşılaştırılır. Tuz (salt) aynı parolaların aynı özeti vermesini engeller.
**Dikkat:** SHA-256 gibi hızlı özetler parola için yetmez (milyarlarca deneme/saniye); anahtar ve belirteç (token) içinse uygundur, çünkü onlar zaten rastgele ve uzun.
**Anahtar:** düz saklanmaz, yavaş özet, tuz, SHA-256 parola için değil

### Oturum: çerez ve belirteç
**Nerede:** Girişten sonraki her istek
**Ne işe yarar:** Giriş bir kez yapılır; sunucu rastgele bir oturum belirteci üretir, veritabanına (özetini) yazar, tarayıcıya HttpOnly çerez olarak verir. Sonraki isteklerde çerez kimliği taşır. Çıkışta ve süre dolunca belirteç geçersiz olur.
**Alternatifler:** JWT: imzalı, sunucuda kayıt gerektirmeyen belirteç; ölçekte pratik ama geri çağırmak (anında çıkış) zor. Tek sunuculu uygulamada veritabanı oturumu daha basit ve güvenli.
**Senin projelerinde:** İvme: HttpOnly + Secure + SameSite=Strict çerez, belirteç veritabanında özetle.
**Akış:** Giriş: kullanıcı adı + parola → sunucu parola özetini karşılaştırır → rastgele oturum belirteci üretir, özetini veritabanına yazar → HttpOnly çerez olarak tarayıcıya → sonraki isteklerde çerez → çıkışta ya da süre dolunca belirteç silinir
**Anahtar:** oturum belirteci, HttpOnly çerez, süre, JWT geri çağırma zor

### Google/Microsoft ile giriş (OAuth, OpenID Connect)
**Nerede:** Kimlik sağlayıcıda uygulama kaydı (Google Cloud Console, Azure/Entra ID)
**Ne işe yarar:** Parolayı sen tutmazsın; kullanıcı Google ya da Microsoft'ta giriş yapar, uygulamana kim olduğunu doğrulayan bir kod döner. Kurumda Entra ID ile tek oturum (SSO): çalışan ayrılınca hesabı tek yerden kapanır.
**Ne zaman:** Kurum kullanımı (SSO), parola sıfırlama yükünden kurtulmak.
**Senin projelerinde:** Pusula Google ile giriş kullanıyor; Claude'un Pusula'ya erişimi OAuth 2.1 ile yetkilendiriliyor (PKCE zorunlu, kodlar tek kullanımlık).
**Dikkat:** Kimlik sağlayıcının döndürdüğü hata metnini sayfaya yazma (içerik sahteciliği); yönlendirme adresini sabit listeyle denetle.
**Karşılaştırma:** Kendi parolan: tam kontrol; parola saklama, sıfırlama ve sızıntı riski sende
Google/Microsoft ile giriş: parola tutmazsın; kurumda tek oturum (SSO); sağlayıcıya bağımlılık
Sihirli bağlantı (e-postaya kod): parola yok; e-posta erişimi şart
Passkey: parola yok, cihazdaki anahtar; en güçlü, destek yeni
**Anahtar:** parolayı tutmazsın, SSO, PKCE, yönlendirme adresi

### Roller ve yetki
**Nerede:** Uygulamanın kural katmanı
**Ne işe yarar:** Kimlik "kimsin", yetki "ne yapabilirsin". Rol tabanlı (çalışan, değerlendirici, yönetici, İK) en yaygını; kayıt bazlı kurallar (yalnız kendi önerin, yalnız bölümünün işleri) bunun üstüne gelir. Denetim sunucuda ve tek yerde yapılır.
**Senin projelerinde:** İvme'de `canSee` kim neyi görür sorusunu tek yerde cevaplıyor; web, ekler, yorumlar ve MCP aynı kuralı kullanıyor.
**Anahtar:** kimlik ve yetki, rol, kayıt bazlı, tek yerde

### Parola sıfırlama, iki adımlı doğrulama, hesap kilidi
**Nerede:** Hesap akışları
**Ne işe yarar:** Sıfırlama: tek kullanımlık, kısa süreli bağlantı e-postayla; "bu e-posta kayıtlı değil" deme (hesap varlığını sızdırır). İki adımlı doğrulama: ikinci etken (uygulama kodu, passkey). Kilit: çok yanlış denemede geçici bekleme.
**Anahtar:** tek kullanımlık bağlantı, hesap varlığını sızdırma, 2FA, kilit

### Kurulumda ilk yönetici
**Nerede:** Kurum kurulumunun ilk açılışı
**Ne işe yarar:** Herkesçe bilinen "admin/admin" yalnız demoda olur. Kurumda ilk yönetici parolası gizli değerden gelir; tanımsızsa uygulama açılmaz.
**Senin projelerinde:** İvme 1.0.2'den beri kurum kurulumu yalnız yöneticiyle ve tamamen boş başlıyor.
**Anahtar:** varsayılan parola yok, gizli değerden, açılmaz

### Kişisel veri ve KVKK
**Nerede:** Gizlilik metni, veri modeli
**Ne işe yarar:** Hesap = kişisel veri (ad, e-posta, IP). Gerekenden fazlasını toplama, ne kadar süre tuttuğunu yaz, silme isteğini karşıla, kimin görebildiğini sınırla.
**Senin projelerinde:** İvme'de anonim önerenin adı yalnız İK ve önerenin kendisine görünüyor (ödül ödemesi için); ziyaretçi demoları gece siliniyor.
**Anahtar:** en az veri, saklama süresi, silme hakkı, erişim sınırı

## Derinlemesine

### JWT ve sunucu oturumu
**Ne işe yarar:** İki oturum biçimi var. **Sunucu oturumu:** tarayıcıda yalnız rastgele bir kimlik, ayrıntı sunucuda (veritabanı ya da bellek); çıkış ve iptal anında etkili. **JWT (JSON Web Token):** kullanıcı bilgisi imzalı bir metin olarak istemcide taşınır; sunucu her istekte veritabanına bakmadan imzayı doğrular, ama süresi dolmadan iptal etmek zordur.
**Karşılaştırma:** Sunucu oturumu: anında iptal; her istekte sorgu; tek uygulama ve web
JWT: sorgusuz doğrulama; iptal zor, kısa ömür ve yenileme belirteci gerekir; servisler arası ve API
**Dikkat:** JWT şifreli değil, yalnız imzalıdır: içi herkes tarafından okunur. İçine gizli bilgi konmaz; localStorage'da tutulursa XSS ile çalınabilir.
**Anahtar:** sunucu oturumu anında iptal, JWT imzalı ama okunur, kısa ömür

### Passkey: parolasız giriş
**Ne işe yarar:** Passkey cihazda üretilen bir anahtar çiftidir: gizli anahtar telefonda ya da parola yöneticisinde kalır, siteye yalnız açık anahtar verilir. Girişte cihaz parmak izi ya da yüz tanımayla onaylar. Sitede çalınacak parola yoktur ve sahte siteye (phishing) çalışmaz, çünkü anahtar alan adına bağlıdır.
**Anahtar:** anahtar çifti, cihazda gizli, phishing'e dayanıklı, WebAuthn

### Denetim kaydı (audit log)
**Ne işe yarar:** Kim, ne zaman, neyi, hangi değerden hangi değere değiştirdi? Yetki gerektiren her işlem ayrı ve yalnız eklenebilen bir tabloya yazılır. Hem kötüye kullanımı ortaya çıkarır hem de "bunu kim sildi?" sorusunu cevaplar. Kurum kurulumlarında BT ilk sorulardan biri olarak bunu ister.
**Nasıl:**
```sql
CREATE TABLE denetim (
  id INTEGER PRIMARY KEY, zaman TEXT NOT NULL, kullanici TEXT NOT NULL,
  islem TEXT NOT NULL, kayit TEXT, eski TEXT, yeni TEXT, ip TEXT
);
```
**Dikkat:** Denetim kaydına parola, belirteç ya da gereksiz kişisel veri yazılmaz; saklama süresi belirlenir.
**Anahtar:** kim ne zaman ne, yalnız ekleme, kurum ister, saklama süresi

## Bizde gerçekte ne var (Aralık 2026)

Depolar tarandı ve canlı sayfalar okundu (7 Aralık 2026).

### Projelerde giriş nasıl yapılıyor
**Nerede:** Sunucu projelerinin `server/` klasörü
**Ne işe yarar:** Her projede ihtiyaca göre farklı yol seçildi; hepsinde ortak kurallar aynı: parola özetle saklanır, oturum çerezi HttpOnly ve SameSite.
**Karşılaştırma:**
- Kendi hesabı, parola scrypt ile özetli | Destek, Kalkan, Nabız, Zimmet | Node'un yerleşik scrypt'i; ek kütüphane yok
- Google ile giriş (OAuth) + CSRF belirteci | Pusula | ayrıca asistan bağlantısı için OAuth (MCP)
- Ziyaretçi oturumu (çerezle, parolasız) | Emanet | demo verisini ziyaretçiye ayırır
- Hesap yok | Diyalog, Termin, Arıza Defteri, Cloudflare'deki projeler | giriş gerekmeyen iş için hesap açılmadı; Arıza Defteri'nde asistan bağlantısı anahtarla
**Sayılar:** SameSite=Lax = Pusula, Kalkan, Nabız, Zimmet, Emanet; SameSite=Strict + Lax = Destek; Ana sayfada çerez gönderen site = 0 (24 site)
**Dikkat:** Giriş gerektiren uçlar oturum yokken 401 dönüyor (Zimmet ve Kalkan'ın `/api/durum` ucu). Ana sayfaların hiçbirinin çerez göndermemesi, çerezin yalnız girişte oluştuğunu gösterir: çerez onayı penceresine gerek kalmaz.
**Anahtar:** scrypt, HttpOnly, SameSite Lax, Google OAuth, CSRF, girişten önce çerez yok

## Bizim yaptıklarımız: Pusula'ya Google ile giriş

### Google Cloud'da OAuth istemcisi açmak
**Nerede:** console.cloud.google.com → yeni proje (Pusula) → API'ler ve Hizmetler / Google Auth Platform
**Ne işe yarar:** Pusula'da parola saklamamak için giriş Google hesabıyla yapıldı. Google'a "bu uygulama kullanıcı adına kimlik soracak" diye tanıtmak için bir OAuth istemcisi açıldı.
**Akış:** OAuth izin ekranı: kullanıcı türü Harici, uygulama adı, destek e-postası → kapsamlar: openid, email, profile (temel kapsamlar, Google incelemesi gerekmez) → Kitle: "Test" durumunda yalnız eklenen test kullanıcıları girer, herkes için "Uygulamayı yayınla" → Kimlik bilgileri → OAuth istemci kimliği → Web uygulaması → yetkili yönlendirme adresi https://pusula.ysfdurak.com/auth/callback → istemci kimliği ve gizli anahtar sunucudaki .env'e
**Dikkat:** Yönlendirme adresi bir karakter bile farklıysa Google `redirect_uri_mismatch` hatası verir. İstemci gizli anahtarı parola gibidir: depoya ve sohbete girmez. Pusula'ya eklenmemiş bir Google hesabı giriş yapsa da içeri alınmaz: kimlik Google'da, yetki Pusula'da.
**Anahtar:** OAuth istemcisi, temel kapsamlar, Test ve Yayınla, yönlendirme adresi birebir, kimlik Google yetki uygulama
