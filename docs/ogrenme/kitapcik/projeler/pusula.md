# Pusula proje dosyası

Pusula, operasyon ekiplerinin işini, sorumlusunu, terminini ve işi durduran engeli tek panoda izler. Web'den ve Claude sohbetinin içinden kullanılır. Kaynaklar: pusula-is-takip `docs/PROJE.md`, `docs/kararlar.md`, `docs/YUK_TESTI.md`. Canlı: pusula.ysfdurak.com ("Örnek veriyle dene" hesap istemez, alan 24 saat sonra silinir).

## Bir bakışta

### Pusula tek ekranda
**Nerede:** pusula.ysfdurak.com → Örnek veriyle dene → Benim panom
**Ne işe yarar:** Giriş yapan kişi önce kendi işini görür: geciken, bugün biten ve başlamış işler. Yeni iş tek satırla eklenir.
**Ekran:** pusula/benim-panom.webp | Benim panom, Bugün sekmesi: hızlı iş ekleme satırı ve bugünün işi
pusula/benim-panom-tel.webp | Aynı ekran telefonda; menü altta
**Sayılar:** Yük testi = 1000 kişi (hata 0); Kaydetme = 55 ms (%95'i bundan hızlı); Test = 213 (birim ve sunucu); Claude aracı = 13 iş aracı (7 okur, 6 yazar)
**Anahtar:** kendi işin önce, geciken, hızlı ekleme

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Depoda işler e-posta, WhatsApp ve Excel'e dağılır. Termin ötelenince ilk söz kaybolur, "zamanında bitti" oranı yanıltır. İşi durduran engelin kimde olduğu bilinmez. Pusula ilk termini ve her değişikliğin gerekçesini saklar, engeli çözüm sorumlusuyla işin üstüne yazar.
**Anahtar:** dağınık iş, ilk termin, engelin sahibi

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Saha çalışanı vardiya başında ve sonunda birkaç işine bakar. Saha yöneticisi ekip panosundan gecikeni ve yükü görür. Beyaz yaka projeyi ve terminleri izler.
**Akış:** İş aç → sorumlu ve termin ver → başlat → engel varsa bildir → doğrulat → tamamla → arşiv
**Ekran:** pusula/ekip-panosu.webp | Ekip panosu: açık, geciken, bugün teslim ve tamamlanan sayıları
**Anahtar:** saha çalışanı, saha yöneticisi, ekip panosu

### Rakiplerden farkı
**Ne işe yarar:** Jira ve Asana vardiya ekibine ağır gelir. Planner'da engel ve "neden bitirilemez" kuralı yoktur. Excel'de yetki, geçmiş ve bildirim yoktur. Pusula bunları Türkçe ve kendi sunucunda verir.
**Senaryo:** Mülakatçı "Planner varken neden yazdın?" diyor. → Planner işin bittiğini gösterir. Bana işin neden bitmediği, terminin kaç kez ve hangi gerekçeyle ötelendiği gerekiyordu.
**Anahtar:** engel, termin gerekçesi, kendi sunucun

### Senin koyduğun kurallar
**Ne işe yarar:** Kapanan iş silinmez, arşive gider (7, 30 ya da 90 gün sonra; varsayılan 30). Silmeyi yalnız alan yöneticisi yapar ve kayıt başlığıyla geçmişte kalır. İşin adını, terminini ve içeriğini yalnız sorumlusu ve işi yöneten değiştirir; ekip arkadaşı görür ve yorum yazar.
**Senin projelerinde:** Son kural 24 Aralık 2026'da geldi: ekip arkadaşı geciken işin terminini ileri alabiliyor, iş "zamanında" görünüyordu.
**Anahtar:** arşiv, silme izi, içeriği kim değiştirir

## Çalışma mantığı

### Bir işin yaşamı
**Nerede:** `src/shared/taskRules.js`
**Ne işe yarar:** İş; açık ön koşulu, açık engeli, bitmemiş zorunlu kontrol adımı ya da bekleyen doğrulaması varken tamamlanamaz. Ekran nedenini yazar.
**Ekran:** pusula/is-ayrintisi.webp | İş ayrıntısı: ilk termin, revizyon sayısı, doğrulama ve engeller
**Senaryo:** Usta "işi bitirdim ama Tamamla olmuyor" diyor. → İş ayrıntısına bakılır: açık engel, bitmemiş adım ya da doğrulama yazar. Kural kapatılmaz, eksik tamamlanır.
**Anahtar:** ön koşul, engel, kontrol listesi, doğrulama

### Termin değişince ne olur?
**Ne işe yarar:** Yeni termin gerekçe ister. İlk termin silinmez; iş ayrıntısında "0 revizyon, ilk termin 24 Ara" gibi görünür. Pano ilk termini geçen işleri ayrıca sayar.
**Dikkat:** Yalnız son termine bakan rapor, ötelenen işi zamanında sayar. Bu yüzden iki sayı yan yana durur.
**Anahtar:** ilk termin, revizyon, gerekçe

### Boş "Bugün" ekranı
**Nerede:** `src/lib/taskViews.js` → `nextOpenTask`
**Ne işe yarar:** Bugüne işi olmayan ama açık işi olan kişi "Sıradaki: …" satırında en yakın terminli işini görür.
**Senin projelerinde:** Eskiden "Bu görünümde iş yok" yazıyordu. İşi üç gün sonra olan yeni kişi kendini işsiz sanıyordu.
**Ekran:** pusula/bos-bugun.webp | Bugün boş, sıradaki iş adıyla yazılı
**Anahtar:** boş ekran, sıradaki iş

### Kim neyi görür?
**Nerede:** `src/shared/workspaceModel.js` → `canAccessTask`
**Ne işe yarar:** Üye kendi ekibinin işlerini görür. Ekibi seçilmemiş iş kişiseldir: açan, sorumlular, koordinatör, izleyiciler ve alan yöneticisi görür. Ekran, e-posta özeti, dışa aktarma ve Claude aynı kuraldan geçer.
**Alternatifler:** Üye yalnız kendi işini görsün: ekip panosu boşalır, devralınan iş görünmez. Seçilmedi.
**Anahtar:** ekip panosu, kişisel iş, tek kural

### Pasife alınan kişi
**Ne işe yarar:** Kişinin son erişimi kapanınca açık oturumu ve Claude bağlantısı o anda silinir. Yeniden etkinleşirse yeniden giriş yapar.
**Senaryo:** Bir çalışanın telefonu kayboldu, hesabını pasife alıp hemen açtın. → Telefondaki oturum artık çalışmaz; kişi yeni telefonundan girer. 24 Aralık 2026'dan önce eski oturum canlanıyordu.
**Dikkat:** Kişi başka bir alanda da üyeyse oturumu sürer.
**Anahtar:** anında iptal, kayıp telefon, yeniden giriş

## Mimari ve teknoloji

### Tek çekirdek, iki kapı
**Nerede:** `src/shared/workspaceService.js`
**Ne işe yarar:** Web ve Claude yalnız kapıdır; yetki, bildirim ve geçmiş kuralı tek yerde yazılıdır. Rampaya kamyon da gelse forklift de gelse mal aynı masadan kabul edilir.
**Alternatifler:** Claude için ayrı kod: kural bir yerde değişir, öbüründe unutulurdu.
**Anahtar:** tek kural, web kapısı, Claude kapısı

### Node.js ve SQLite
**Ne işe yarar:** Kural kodu JavaScript ile bir kez yazılır; hem tarayıcı demosunda hem sunucuda çalışır. Veri tek dosyadadır; uygulama yedeğini her gün kendisi alır.
**Alternatifler:** Python (kural iki dilde yazılırdı), PostgreSQL (kurumda ayrı kurulum ister; 1000 kişi testinde gerek çıkmadı), Cloudflare Workers (sürekli çalışan sunucu ve dosya yok).
**Anahtar:** ortak kural kodu, tek dosya, kolay yedek

### Aynı anda iki kişi kaydederse
**Nerede:** `src/shared/statePatch.js`
**Ne işe yarar:** Tarayıcı yalnız değiştirdiği işi, değişmeden önceki hâliyle gönderir. Sunucudaki kayıt hâlâ öyleyse yazar, değilse farkı gösterip sorar.
**Alternatifler:** Bütün alanı kilitlemek ya da tek sürüm numarası: 100 kişilik testte ilgisiz işler 236 kez çakıştı.
**Anahtar:** iyimser kilit, iş düzeyinde çakışma

## Ürün kararları

### Claude neyi yapabilir?
**Ne işe yarar:** Claude iş açar, durum, sorumlu ve termin değiştirir, yorum yazar. Üye yönetimi, silme ve dosya ekleme kapalıdır. Kişi bağlarken alan seçebilir ya da "yalnız okuma" diyebilir.
**Ekran:** pusula/claude-panom.webp | Benim panom Claude sohbetinin içinde
**Alternatifler:** Kopyalanan kalıcı anahtar: çalınırsa süresizdir. Yerine giriş izni (OAuth) kullanıldı.
**Anahtar:** kullanıcının yetkisi, alan seçimi, yalnız okuma

### Hesap, demo ve kurum
**Ne işe yarar:** Ziyaretçi hesapsız dener. Google ile giren 7 günlük alan alır ve Claude'a bağlanır. Kurum aynı paketi Microsoft girişiyle kurar; Claude kapısı orada varsayılan kapalıdır.
**Alternatifler:** Kendi parola sistemi: parola saklamak hem risk hem iş.
**Anahtar:** hesapsız demo, tek paket, kurumda kapalı

## Kalite

### Yük testi ne değiştirdi?
**Ne işe yarar:** Test gerçek kullanıcı gibi kuruldu: %55 saha, tıklamalar arası 5–20 saniye. İlk hâli 500 kişide çöktü. Her kayıtta bütün veri yazılıyordu; her iş ayrı satıra alınınca 1000 kişide hata kalmadı, açılış 26 ms oldu.
**Dikkat:** Sayılar GitHub'ın makinesinden. Kendi sunucunda tek seferlik ölçüm yapılmadı.
**Anahtar:** gerçekçi kullanım, darboğaz, satır düzeni

### Testler ve sınırlar
**Ne işe yarar:** 213 birim ve sunucu testi, tarayıcı testleri ve altı ayrı kişi gibi davranan bir deneme ajanı var.
**Dikkat:** Gerçek ekiple pilot yapılmadı. E-postalar yalnız Türkçe. Eklerde virüs taraması yok. Tek süreç tek çekirdek kullanır; 10.000 kişide bölmek ya da PostgreSQL gerekir.
**Senaryo:** Mülakatçı "kodu yapay zekâ yazdıysa sen ne yaptın?" diyor. → Kuralları ben koydum: ilk termin, engel sahibi, arşiv süresi, Claude'a neyin kapalı olduğu. Yük testindeki kullanım düzenini de saha bilgimle verdim.
**Anahtar:** pilot yok, tek çekirdek, kuralı kim koydu
