# PWA ve mobil uygulama el kitabı

"Telefon uygulaması" üç farklı şey olabilir: telefona eklenen web sitesi (PWA), mağazadan inen yerel uygulama (native) ya da web kodunun yerel kabuğa sarılmış hâli (hibrit). Seçim; dağıtım, donanım erişimi, bildirim, maliyet ve bakım arasında bir takas.

## Sıfırdan: web uygulaması ve telefon uygulaması

### Tarayıcı bir uygulama platformudur
**Ne işe yarar:** Bugünün tarayıcısı yalnız sayfa göstermez: kamera, mikrofon, konum, dosya seçme, çevrimdışı depolama, bildirim, paylaşma menüsü gibi cihaz yeteneklerine izinle erişebilir. Bu yüzden birçok iş uygulaması mağazaya gitmeden web'de yapılabilir. Sınır işletim sistemine göre değişir: iPhone'da Safari bazı yetenekleri daha geç ve kısıtlı verir.
**Karşılaştırma:** Web'de rahat: form, liste, kamera ile fotoğraf, konum, çevrimdışı önbellek
Web'de sınırlı: arka planda sürekli çalışma, Bluetooth (iPhone'da yok), sistem ayarlarına erişim
Yalnız yerel uygulamada: derin sistem bütünleşmesi, ağır 3B ve sürekli arka plan işi
**Anahtar:** tarayıcı platform, izinle cihaz erişimi, iPhone kısıtları

### Mağazaya uygulama koymak ne ister?
**Ne işe yarar:** Google Play için tek seferlik geliştirici ücreti, Apple App Store için yıllık ücret ve Mac ile derleme gerekir. Her sürüm incelemeden geçer (saatler ya da günler); hata düzeltmesi bile bu yoldan gider. Web uygulamasında güncelleme yayına aldığın an herkesteyken mağaza uygulamasında kullanıcının güncellemesini beklersin.
**Akış:** Kod → mağaza için derleme ve imzalama → mağazaya yükleme → inceleme → yayın → kullanıcı güncellemeyi indirir
**Senin projelerinde:** Portföy projeleri web uygulaması olarak yayında; İvme telefona eklenebilen bir PWA. Web'in veremediği bir yetenek gerekirse mağaza düşünülür.
**Anahtar:** geliştirici ücreti, inceleme süreci, güncelleme kullanıcıda, önce PWA

## Seçenekler

### PWA (ilerici web uygulaması)
**Nerede:** Tarayıcı menüsü → Ana ekrana ekle
**Ne işe yarar:** Web sitesi telefona simgeyle eklenir, adres çubuğu olmadan tam ekran açılır, service worker sayesinde internetsiz de çalışabilir, bildirim alabilir. Mağaza yok, güncelleme anında.
**Ne zaman:** Form doldurma, liste, kayıt, sayaç gibi işler; kurumda mağaza onayı ve cihaz yönetimi istemeyen dağıtım.
**Alternatifler:** Native: kamera, Bluetooth, arka planda konum gibi derin donanım erişimi ve mağaza görünürlüğü gerekiyorsa. Hibrit: tek web kodundan mağaza uygulaması çıkarmak gerekiyorsa.
**Senin projelerinde:** İvme'de `manifest.webmanifest` var: telefona eklenip tam ekran açılıyor.
**Dikkat:** iOS'ta PWA bildirimleri yalnız ana ekrana eklenmiş uygulamada ve iOS 16.4 ve sonrasında çalışır; Android'de daha geniş destek.
**Karşılaştırma:** PWA: web kodu; mağaza yok; anında güncelleme; donanım erişimi sınırlı
Native: Kotlin ve Swift; tam donanım; iki kod tabanı; mağaza onayı
Çapraz platform (Flutter, React Native): tek kod iki platform; mağaza gerekli
Hibrit (Capacitor, TWA): web kodu sarılır; mağazaya konur; eklentiyle donanım
**Anahtar:** ana ekrana ekle, service worker, mağaza yok, anında güncelleme

### Web uygulaması bildirimi (manifest)
**Nerede:** `manifest.webmanifest` dosyası ve HTML'de `<link rel="manifest">`
**Ne işe yarar:** Uygulamanın adı, simgeleri, renkleri, açılış adresi ve görünümü (`display: standalone` tam ekran). Tarayıcı bu dosyayı görünce "yükle" önerir.
**Nasıl:**
```json
{ "name": "İvme", "short_name": "İvme", "start_url": "/", "display": "standalone",
  "background_color": "#ffffff", "theme_color": "#0f172a",
  "icons": [{ "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" }] }
```
**Anahtar:** name, start_url, display standalone, icons

### Service worker
**Nerede:** Ayrı bir JS dosyası (`sw.js`), sayfa tarafından kaydedilir
**Ne işe yarar:** Tarayıcı ile ağ arasında duran betik: dosyaları önbelleğe alır (internetsiz açılış), push bildirimlerini alır, arka planda eşitleme yapar.
**Dikkat:** En sık hata: eski service worker eski dosyaları sunmaya devam eder, kullanıcı yeni sürümü görmez. Önbellek adına sürüm koymak ve yeni sürümde eskisini silmek gerekir; güvenlik temelinde "önbellek sürümü kapısı" bu yüzden CI'da.
**Anahtar:** ağ ile tarayıcı arası, internetsiz, push, önbellek sürümü

### Native (yerel) uygulama
**Nerede:** Android (Kotlin, Java) ve iOS (Swift) için ayrı kod; Google Play ve App Store
**Ne işe yarar:** İşletim sisteminin bütün yeteneklerine erişim, en akıcı performans, mağaza görünürlüğü.
**Alternatifler:** Çapraz platform (React Native, Flutter): tek kodla iki platform, native'e yakın. Native'in bedeli iki ayrı kod tabanı, mağaza incelemesi, yıllık geliştirici ücreti (Apple) ve her güncellemenin onaydan geçmesi.
**Anahtar:** tam donanım erişimi, iki kod tabanı, mağaza onayı, Flutter React Native

### Hibrit: web kodunu sarmak (Capacitor, TWA)
**Nerede:** Capacitor, Android TWA (Trusted Web Activity)
**Ne işe yarar:** Var olan web uygulamasını mağazaya konabilir bir pakete sarar; gerekirse eklentilerle yerel özellik (kamera, dosya) eklenir.
**Ne zaman:** PWA yetiyor ama kurum "mağazadan indirilsin" diyorsa.
**Senin projelerinde:** Test cihazın Android; Android'de TWA ile bir PWA'yı Play Store'a koymak en kısa yol.
**Anahtar:** web kodu sarılır, Capacitor, TWA, mağaza

## Karar

### PWA mı, mobil uygulama mı? Karar tablosu
**Nerede:** Proje başı
**Ne işe yarar:** Sorulacaklar: Kim kullanacak (kurum çalışanı mı, herkes mi)? İnternetsiz çalışmalı mı? Hangi donanım (yalnız kamera fotoğrafı mı, sürekli konum mu)? Bildirim kritik mi? Bütçe ve bakım kimde?
**Senaryo:** Depo çalışanlarının vardiyada telefonla arıza bildireceği bir uygulama istendi. PWA mı native mi? → Çoğunlukla PWA: fotoğraf çekip form göndermek web'de yapılabiliyor, kurum telefonlarına mağaza ve cihaz yönetimi olmadan dağıtılır, güncelleme anında. Kapsama alanı zayıfsa service worker ile internetsiz kayıt ve sonra gönderme eklenir. Sürekli arka plan konumu ya da barkod okuyucu donanımıyla derin entegrasyon gerekirse native.
**Akış:** Kim kullanacak (kurum içi mi, herkes mi) → internetsiz çalışmalı mı → hangi donanım (fotoğraf mı, sürekli konum mu) → bildirim ne kadar kritik → mağazada görünmek şart mı → bakım bütçesi → çoğu kurum içi iş için PWA, derin donanım için native
**Anahtar:** kim kullanacak, internetsiz, donanım, bildirim, bakım

### Duyarlı (responsive) tasarım
**Nerede:** CSS
**Ne işe yarar:** Aynı sayfanın telefonda (390 px) ve masaüstünde (1350 px) düzgün görünmesi; mobil öncelikli tasarımda önce dar ekran tasarlanır, sonra genişletilir.
**Senin projelerinde:** Kullanıcı gözüyle incelemede her ekran 390 ve 1350 px'te ölçülüyor.
**Anahtar:** 390 ve 1350, mobil öncelikli, tek kod

## Derinlemesine

### Çevrimdışı çalışma: önbellek stratejileri
**Ne işe yarar:** Service worker her isteğin nereden karşılanacağına karar verir. Strateji dosya türüne göre seçilir; yanlış strateji ya bayat veri gösterir ya da çevrimdışında hiçbir şey açmaz.
**Karşılaştırma:** Önce önbellek: uygulama kabuğu, simge, yazı tipi; anında açılır; güncelleme sürüm adıyla
Önce ağ: liste ve kayıt verisi; güncel; ağ yoksa son kopya
Önce eskisini göster, arkada yenile: haber ve pano; hızlı ve bir sonraki açılışta güncel
Yalnız ağ: giriş, ödeme, kişisel işlem; önbelleğe hiç alınmaz
**Dikkat:** Service worker dosyası güncellenmezse kullanıcı eski sürümde kalır. Her yayında önbellek adını değiştir ve eski önbelleği `activate` olayında sil.
**Anahtar:** önce önbellek, önce ağ, arkada yenile, önbellek adı sürümü

### Ana ekrana ekleme ve kurulum
**Ne işe yarar:** Manifest ve service worker'ı olan bir site telefona uygulama gibi eklenebilir: kendi simgesiyle ana ekranda durur, adres çubuğu olmadan açılır. Android'de Chrome "Uygulamayı yükle" önerir; iPhone'da Safari'de Paylaş → "Ana Ekrana Ekle" elle yapılır.
**Akış:** Kullanıcı siteyi açar → tarayıcı manifest ve service worker'ı görür → kurulum önerisi ya da Paylaş menüsü → ana ekrana simge → tam ekran açılış → güncellemeler site güncellenince kendiliğinden
**Anahtar:** Android yükle önerisi, iPhone Paylaş menüsü, simge ve tam ekran

### Telefonda test etmek
**Ne işe yarar:** Masaüstü tarayıcının telefon görünümü (F12 → cihaz simgesi) yerleşimi gösterir ama dokunma, klavye açılınca küçülen ekran, yavaş ağ ve gerçek performans ancak gerçek cihazda görülür.
**Nasıl:** Android telefonu USB ile bağla → telefonda Geliştirici seçenekleri → USB hata ayıklama → bilgisayarda Chrome'da `chrome://inspect` → telefondaki sayfayı masaüstünden incele (konsol, ağ, ekran).
**Senin projelerinde:** Test cihazı Android; iPhone olmadığı için Safari'ye özgü sorunlar ancak kullanıcı bildirirse görülür.
**Anahtar:** cihaz görünümü yetmez, chrome://inspect, USB hata ayıklama

### Telefona özgü arayüz ayrıntıları
**Ne işe yarar:** Küçük ama sık karşılaşılan sorunlar: parmakla dokunma hedefi en az 44-48 px olmalı; `<input type="number">`, `type="email"` ve `inputmode` doğru klavyeyi açar; çentikli ekranlarda `env(safe-area-inset-bottom)` alt çubuğu kesilmekten korur; iPhone'da 16 px'ten küçük yazılı alana dokununca sayfa yakınlaşır.
**Anahtar:** 44-48 px dokunma, inputmode doğru klavye, safe-area, 16 px giriş yazısı

### Mağaza uygulaması yolları: Kotlin, Swift, Flutter, React Native
**Ne işe yarar:** Mağaza uygulaması gerekirse dört ana yol var; seçim ekibin bildiği dile ve iki platformun gerekip gerekmediğine bağlıdır.
**Karşılaştırma:** Yerel (Kotlin, Swift): en iyi performans ve tam erişim; iki ayrı kod
Flutter: tek kod iki platform; Dart dili; kendi çizim motoru
React Native: tek kod iki platform; JavaScript ve React; web ekibine yakın
Sarmalama (Capacitor, TWA): var olan web uygulaması; en hızlı yol; web'in sınırları kalır
**Anahtar:** yerel en güçlü, Flutter ve React Native tek kod, sarmalama en hızlı

## Bizde gerçekte ne var (Aralık 2026)

Depolar tarandı (7 Aralık 2026). Canlı sayfalardan da okunmak istendi ama ölçüm yanlış çıktı (aşağıda "Dikkat").

### Hangi projeler çevrimdışı çalışır
**Nerede:** Depoda `sw.js` ve `navigator.serviceWorker.register` · `manifest.webmanifest`
**Ne işe yarar:** Service worker, sayfanın dosyalarını önbelleğe alıp internet yokken de açılmasını sağlar. Manifest, telefonda "ana ekrana ekle" ile uygulama gibi açılmasını sağlar.
**Ağaç:** Bizdeki durum
- Service worker + manifest: İngilizce Atölyesi, Kesit; tam PWA, ana ekrana eklenebilir
- Yalnız service worker: Duruş (yalnız web sürümünde; masaüstü sürümde gerek yok), Sırdaş, Video Zaman Etüdü; çevrimdışı açılır ama "uygulama gibi kur" önerisi çıkmaz
- Hiçbiri: diğerleri; sunucu projeleri zaten internet ister
**Dikkat:** Canlı sayfalardaki denetim "hiçbir sayfada yok" dedi; yanlıştı. Windows PowerShell 5.1, Brotli ile sıkıştırılmış sayfayı açamadığı için sayfa içeriğini okuyamadı (hata defteri). Doğru sonuç depodan alındı.
**Senin projelerinde:** Duruş ve Sırdaş'a bir manifest eklemek onları telefonda kurulabilir yapar; ikisi de verisini bilgisayarda tuttuğu için PWA'ya çok uygun. Öneri.
**Anahtar:** service worker, manifest, çevrimdışı, ana ekrana ekle, Brotli

