# Kullanıcı hesabı ve kimlik el kitabı

"Uygulamaya kullanıcı hesabı ekleyelim" cümlesi küçük görünür ama beraberinde parola saklama, oturum, parola sıfırlama, roller, kişisel veri, hesap silme ve destek yükü getirir. Bu el kitabı seçenekleri ve bedellerini anlatır.

## Hesap eklemek

### Hesap gerçekten gerekli mi?
**Nerede:** Proje başı
**Ne işe yarar:** Hesap şunlar için gerekir: kişiler arası paylaşım, cihazlar arası eşitleme, yetki (kim neyi görür), denetim izi (kim ne yaptı). Gerekmiyorsa hesapsız çalışmak hem kullanıcı hem güvenlik için daha iyi: kayıt formu yok, sızacak parola yok, kişisel veri yok.
**Senin projelerinde:** Aday Atölyesi ve Kesit uygulamaları hesapsız (kayıt tarayıcıda). İvme, Pusula, Emanet'in kurum kullanımı hesaplı. Canlı demolar hesap yerine ziyaretçiye özel alanla çalışıyor.
**Senaryo:** Hesapsız bir aracına "kullanıcı hesabı ekleyelim" dendi. Ne değişir? → Sunucu ve veritabanı gerekir (statikten VPS'e ya da Workers'a); parola özeti, oturum çerezi, parola sıfırlama e-postası, hesap silme (KVKK), giriş deneme sınırı, gizlilik metni; destek yükü ("şifremi unuttum"). Çoğu zaman hafif yol: hesap yerine dışa/içe aktarma dosyası ya da paylaşım bağlantısı; ya da kendi parolanı tutmayıp Google/Microsoft ile giriş.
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
**Anahtar:** oturum belirteci, HttpOnly çerez, süre, JWT geri çağırma zor

### Google/Microsoft ile giriş (OAuth, OpenID Connect)
**Nerede:** Kimlik sağlayıcıda uygulama kaydı (Google Cloud Console, Azure/Entra ID)
**Ne işe yarar:** Parolayı sen tutmazsın; kullanıcı Google ya da Microsoft'ta giriş yapar, uygulamana kim olduğunu doğrulayan bir kod döner. Kurumda Entra ID ile tek oturum (SSO): çalışan ayrılınca hesabı tek yerden kapanır.
**Ne zaman:** Kurum kullanımı (SSO), parola sıfırlama yükünden kurtulmak.
**Senin projelerinde:** Pusula Google ile giriş kullanıyor; Claude'un Pusula'ya erişimi OAuth 2.1 ile yetkilendiriliyor (PKCE zorunlu, kodlar tek kullanımlık).
**Dikkat:** Kimlik sağlayıcının döndürdüğü hata metnini sayfaya yazma (içerik sahteciliği); yönlendirme adresini sabit listeyle denetle.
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
