# Emanet + Usta proje dosyası

Emanet + Usta iki fikrin tek üründe birleşmesi. **Usta**, destek çağrılarını geçmiş çağrılardan öğrenerek doğru kişiye yönlendirir ve benzer çağrının nasıl çözüldüğünü gösterir. **Emanet**, aynı çağrılardan "bir işi kaç kişi biliyor, o kişi giderse ne kırılır" haritasını çıkarır ve bunu eğitim planına, devir sürecine çevirir. Kaynaklar: emanet `docs/PROJE.md`, `docs/HAKIMIYET.md`, `docs/VAKA_NOTU.md`. Canlı: emanet.ysfdurak.com (kurgusal veri, her gece sıfırlanır).


## Bir bakışta

### Emanet + Usta tek ekranda
**Nerede:** emanet.ysfdurak.com → Bugün
**Ne işe yarar:** Açılış ekranı günün işini gösterir: açık çağrılar, bekleyen kararlar ve en riskli konular. Üst menü kullanıcının sorusuyla adlandırıldı: Bugün, Çağrılar, Riskler, Eğitim, Daha fazla.
**Ekran:** emanet/genel-bakis.webp | Bugün ekranı: günün işi ve en riskli konular
emanet/risk-haritasi-tel.webp | Telefonda risk haritası (390 px)
**Sayılar:** Yüksek riskli konu = 4 (demo, 5.12.2026); Konu tahmini = %91 (eski kural %64); Çözen ilk üçte = %92 (eski kural %69); Model eğitimi = 0,77 sn (900 çağrı)
**Anahtar:** Bugün ekranı, kullanıcının sorusuyla menü, risk ve çağrı birlikte

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Destek çağrıları zamanla hep "en iyi bilen" kişiye gider; bilgi birkaç kişide toplanır. O kişi izne çıkınca, ayrılınca ya da sistem değişince iş durur. Çağrı sistemleri çağrıyı sınıflandırır ama bu bağımlılığı göstermez.
**Senin projelerinde:** Kendi depo operasyonundan gelen gözlem: sipariş dalgası gibi kritik bir konuyu çağrıların %97'sinde tek kişi çözüyor (demo verisinde risk puanı 99).
**Anahtar:** bilgi birkaç kişide, kişi gidince iş durur, çağrı sistemi göstermez

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Çağrıyı açan çalışan (iki aşamalı form: sorunu yazar, sistem konu önerir, gerekli soruları sorar), çözen uzman (benzer çağrıların çözüm yolu), destek ekibi yöneticisi (risk haritası, "biri yoksa" analizi), İK ve eğitim birimi (eğitim planı, devir).
**Ekran:** emanet/cagri-ac-tel.webp | Telefonda çağrı açma: önce sorun, sonra konuya özel sorular
emanet/cagri-kuyrugu.webp | Çözen için kuyruk
**Anahtar:** çağrı açan, çözen, yönetici, İK eğitim

### Rakiplerden farkı
**Ne işe yarar:** Klasik çağrı sistemleri (ServiceNow, Jira Service Management, Freshservice) çağrıyı yönlendirir ve ölçer ama kişiye bağımlılığı bir risk olarak ölçmez. Yetkinlik matrisleri ise beyana dayanır ("kâğıtta 5 kişi biliyor"). Emanet yetkinliği gerçek çözüm kayıtlarından çıkarır ("haritada 1 kişi çözüyor") ve sonucu eğitim planına bağlar.
**Senaryo:** Mülakatçı "bu bir yetkinlik matrisi değil mi?" diyor. → Hayır: matris beyandır, Emanet davranıştır. Kim gerçekten çözüyor sorusunu son 90 günün çağrılarından cevaplar; kâğıttaki 5 kişiyle sahadaki 1 kişi arasındaki farkı gösterir ve "bu kişi 21 gün yoksa ne olur" sorusunu sayıyla cevaplar.
**Anahtar:** beyan değil kayıt, kâğıt ile saha farkı, eğitim planına bağlanır

## Çalışma mantığı

### Usta: çağrı nasıl yönlendiriliyor?
**Nerede:** `emanet/ogrenme.py`, `emanet/usta.py`
**Ne işe yarar:** Çağrı metni harf 3–5'li TF-IDF ile sayılara çevrilir, lojistik regresyon konuyu ve olası çözenleri tahmin eder. Sonra açık kurallar devreye girer: izinli ve vardiyada olmayan kişi atlanır, çırak modu açıksa öğrenen kişiye yönlendirilir, paylaştırma kuralı işi tek uzmana yığmaz.
**Alternatifler:** Kural listesi (eskiyor, alt sorunları ayıramıyor: yazıcının ağ sorununu başka, ribon sorununu başka kişi çözüyor); derin öğrenme (veri az, açıklanamaz); büyük dil modeli (veri dışarı çıkar, maliyet).
**Dikkat:** Model "kim çözebilir"i söyler, "kime verilsin"i kural söyler; kural okunabilir ve kapatılabilir.
**Akış:** Sorunu kendi cümlenle yaz → harf 3–5'li TF-IDF ile sayılara çevir → lojistik regresyon konu ve çözen olasılığı verir → kurallar: izin, vardiya, çırak, iş yükü, paylaştırma → çözen kişi + çözüm kartı + geçmişte nasıl çözüldü
**Ekran:** emanet/cagri-oneri.webp | "Yazıcı çevrimdışı" yazılınca: konu tahmini, çözüm kartı ve benzer çağrıların çözüm yolları
**Anahtar:** TF-IDF harf n-gram, lojistik regresyon, izin vardiya çırak paylaştırma, model ve kural ayrı

### Kişi modeli: "kime verilirdi" değil "kim iyi çözer"
**Nerede:** `ogrenme.py` → kalite ağırlıklı eğitim
**Ne işe yarar:** Geçmiş atamalardan öğrenen model uzmanı tekrar tekrar önerir ve Emanet'in azaltmaya çalıştığı bağımlılığı besler. Bu yüzden her eğitim çağrısı `konunun ortanca süresi / bu çağrının süresi` kadar ağırlık alır (0,5–1,5; açan "çözüldü" dediyse ×1,1): yavaş çözülenler az sayılır. İş yükü kuralı: seçilen kişinin 3 ya da daha fazla açık çağrısı varsa konuyu bilen daha boş biri seçilir. Paylaştırma: vardiyada konunun %60'ından fazlasını tek kişi çözüyorsa çağrı konuyu bilen başka birine gider (acil ve kritik çağrıda yapılmaz).
**Senin projelerinde:** Kurallardan öğrenmeye geçince kişi tahmininde ilk üçte isabet %69'dan %92'ye çıktı (demo verisi, zaman bazlı değerlendirme).
**Ekran:** emanet/ogrenme.webp | Model nasıl öğreniyor: zamana göre ayrılmış testte model ve eski kural
**Anahtar:** kalite ağırlığı, bağımlılığı beslememek, zaman bazlı ölçüm

### Emanet: risk puanı
**Nerede:** `emanet/risk.py` → `puan_hesapla`
**Ne işe yarar:** `puan = 100 × (0,45 × yoğunlaşma + 0,35 × yedek riski + 0,20 × yazısızlık) × kritiklik çarpanı`. Yoğunlaşma: son 90 günde en çok çözenin payı; yedek riski: konuyu en az 3 kez çözmüş kişi sayısından; yazısızlık: çözüm kartı yoksa 1. 60 ve üzeri kırmızı, 35–59 sarı.
**Dikkat:** Ağırlıklar bir tercihtir, veriyle kanıtlanmış gerçek değil: "önceliği bağımlılığa verdim; kurum isterse tek satırda değişir." Seyrek konularda yetkinlik eşiği 2'ye iner, yoksa nadir ama kritik konuda herkes yetkinsiz görünür.
**Ekran:** emanet/risk-haritasi.webp | Risk haritası: "kâğıtta 3 kişi, fiilen 1 kişi" farkı her satırda
**Anahtar:** yoğunlaşma 0,45, yedek riski 0,35, yazısızlık 0,20, kritiklik, ağırlık tercih

### Ya giderse ve eğitim planı
**Nerede:** `risk.py` → `ya_giderse`, `egitim_plani`; `takvim.py`
**Ne işe yarar:** Bir kişi belirli gün yoksa hangi konular yedeksiz kalır, ne kadar ek bekleme olur. Eğitim planı bütçeli seçimdir (dinamik programlama): sınırlı saatle yeşil sınırının üstündeki riski en çok düşüren eğitimler seçilir; takvim bunları haftalara ve günlere kişi başı sınırla yerleştirir.
**Senin projelerinde:** İlk sürüm toplam puan düşüşünü büyütüyordu; plan ucuz ve önemsiz konulara dağıldı. Amaç değişince 60 saatle kırmızı konu 4'ten 0'a indi. Depo çalışanının iş varken eğitime çekilemeyeceği kısıtı takvimde günlük ve haftalık sınır oldu.
**Ekran:** emanet/ya-giderse.webp | Biri yoksa: Murat Özkan 21 gün yoksa etkilenen konular ve ek bekleme
emanet/egitim-plani.webp | Eğitim planı: bütçe, takvim ve plandan sonraki risk
**Anahtar:** yedeksiz konu, dinamik programlama, bütçe, takvim sınırı

### Devir süreci: rapordan sürece
**Nerede:** `devir.py`, `takip.py`
**Ne işe yarar:** "Biri ayrılıyor" bir rapor değil süreçtir: devir başlatılır, kimin neyi öğreneceği planlanır, ilerleme gerçek çağrı kayıtlarıyla izlenir, devir dosyası üretilir. Tamamlanma beyanla değil, öğrenen kişinin konuyu gerçekten çözmesiyle ölçülür.
**Anahtar:** süreç, plan takibi, gerçek kayıtla tamamlanma, devir dosyası

## Mimari ve teknoloji

### Neden Python + FastAPI + scikit-learn?
**Ne işe yarar:** Model, optimizasyon ve analiz Python'da doğal; FastAPI hızlı ve türlü API yazar; scikit-learn küçük veride klasik modeli saniyede eğitir.
**Alternatifler:** Node.js: makine öğrenmesi kütüphaneleri zayıf. Ağır çatı (Django): yönetim paneli ve ORM gereksizdi.
**Anahtar:** Python ML doğal, FastAPI, scikit-learn, Node ML zayıf

### Neden VPS ve Docker, neden Cloudflare değil?
**Ne işe yarar:** Model eğitimi, scikit-learn ve sürekli çalışan arka plan işleri (gece demo üretimi) Workers'ın sınırlarına sığmaz; VPS'te Docker kabı içinde, Caddy arkasında çalışıyor.
**Alternatifler:** Cloudflare Workers (Python ve işlemci süresi sınırlı), yönetilen platform (Render, Railway: kolay ama aylık ücret ve az kontrol).
**Anahtar:** model eğitimi, arka plan işi, Workers sınırı, Docker Caddy

### Neden SQLite ve ziyaretçi başına kopya?
**Nerede:** `/veri/emanet.db`, `/veri/ziyaretci/*.db`
**Ne işe yarar:** Tek süreç ve gece yeniden üretilen demo için SQLite yeterli. Her ziyaretçi yazınca kendi veritabanı kopyasını alır (tek dosya kopyası); ziyaretçiler birbirinin metnini görmez ve uçlar değişmeden (`ContextVar`) doğru kopyaya yönelir.
**Alternatifler:** Ortak PostgreSQL (gece silinen demo için gereksiz), ortak tablo + ziyaretçi sütunu (unutulan bir süzgeç sızıntı demek).
**Senin projelerinde:** Yük testinde bulunan hata: bağlantı sınırı aşılınca kullanımdaki kopyanın bağlantısı kapanabiliyordu; artık kullanımdaki kopya kapatılmıyor ve bir test bunu koruyor.
**Anahtar:** tek süreç, ziyaretçi kopyası, ContextVar, sızıntı yok

### Tek çekirdek, iki kapı: web ve MCP
**Nerede:** `api.py`, `mcp_sunucu.py`
**Ne işe yarar:** Web ekranı ve Claude (MCP, 28 araç; anahtarsız bağlantı yalnız 20 okuma aracını görür) aynı işlevleri çağırır; kural tek yerde. MCP aynı süreçte `/mcp` adresinde, anahtar özetle denetleniyor.
**Akış:** Tarayıcı ya da Claude (MCP) → api.py dış kat: gerçek IP, gövde ve hız sınırı, Origin, MCP anahtarı, güvenlik başlıkları → ziyaretçi kopyası seçimi → FastAPI uçları → usta.py, risk.py, otomasyon.py → SQLite
**Anahtar:** aynı işlev, 28 araç, /mcp, kural tek yerde

## Ürün kararları

### Veri dışarı çıkmaz: kendi verinle yerelde
**Nerede:** `emanet/yerel.py`
**Ne işe yarar:** Ziyaretçi kendi çağrı verisini siteye yüklemez; şirket verisiyle denemek isteyen kendi bilgisayarında boş bir veritabanına içe aktarıp rapor alır.
**Senin projelerinde:** Gerçek veriyle kıyas (2 Aralık 2026) bu yolla, veri dışarı çıkmadan yapıldı.
**Anahtar:** siteye yükleme yok, yerel kurulum, şirket verisi içeride

### Neden yapay zekâ (LLM) yok?
**Ne işe yarar:** Görev sınıflandırma; etiketli geçmiş çağrılar var. Klasik model milisaniyede, ücretsiz, kurum içinde ve ölçülebilir çalışıyor; çağrı metni dış servise gitmiyor.
**Alternatifler:** Dil modeli çözüm notlarını özetlemek ya da soru sorup öneri veren bir ajan katmanı için eklenebilir; "bu sürümde olmayanlar" listesinde.
**Anahtar:** sınıflandırma, ucuz ölçülebilir, veri dışarı çıkmaz, ajan sonra

### Kullanıcı hesapları ve roller
**Nerede:** `emanet/yetki.py`; kurum kurulumunda Kullanıcılar ekranı
**Ne işe yarar:** Dört rol var: çağrı açan yalnız kendi çağrılarını, uzman ekibinin kuyruğunu, lider kendi ekibini, yönetici hepsini görür. Kural sunucudadır; ekranda düğme gizlemek yetki sayılmaz. Yazılım ve yetki talebini, çağrıyı açanın bölüm şefi onaylar. Yöneticinin verdiği şifre ilk girişte değiştirilir. Aynı hesaba 15 dakikada 10 yanlış denemeden sonra giriş kilitlenir.
**Alternatifler:** Kurumun Entra ID'siyle tek oturum (OIDC): şifre hiç tutulmaz, ayrılan kişi kendiliğinden kapanır; bu sürümde yok.
**Dikkat:** Risk haritası kişi bazlıdır; çağrı açan onu göremez, Claude bağlantısında ilgili araçların adını bile görmez.
**Senaryo:** Bütün vardiya aynı ağdan giriyor, biri şifresini sürekli yanlış yazıyor. Ötekiler etkilenir mi? → Hayır: hesap kilidi yalnız o hesabı durdurur; ağ sınırı dolsa da doğru şifre girer.
**Anahtar:** dört rol, kural sunucuda, bölüm şefi onayı, ilk girişte şifre değişimi, hesap kilidi

### Aynı çağrı iki kez açılmaz
**Nerede:** `emanet/api.py` → `cagri_ac`; `web/app.js` → `gonderimKimligi`
**Ne işe yarar:** Depoda ağ koparsa çağrı sunucuya ulaşır ama yanıt telefona gelmeyebilir. Kullanıcı yeniden basınca ikinci çağrı açılıyordu. Şimdi her gönderim bir kimlik taşır; aynı kimlik ikinci kez gelirse sunucu ilk çağrıyı döndürür ve ekran "Bu çağrı zaten açılmıştı" der. Claude bağlantısı (MCP) da aynı kişi ve aynı metinle 10 dakika içinde ikinci çağrı açmaz.
**Alternatifler:** Düğmeyi kapatmak yalnız çift tıklamayı önler, kaybolan yanıtı önlemez. Metin benzerliğine bakmak iki gerçek arızayı tek sayabilir.
**Dikkat:** Kimlik hesaba bağlıdır: başkasının kimliğini gönderen onun çağrısını göremez.
**Anahtar:** gönderim kimliği, yeniden deneme, idempotency, tekil dizin

### Toplu arıza mı, ayrı arıza mı?
**Nerede:** `emanet/otomasyon.py` → `toplu_kontrol`
**Ne işe yarar:** Aynı yerden gelen benzer çağrılar tek arızada birleşir, onarım hepsini kapatır. Ama üç ayrı yazıcının üç ayrı arızası da birleşip biri onarılınca üçü kapanıyordu. Şimdi "yalnız ben" diyen ve cihaz numarası yazan çağrı yalnız aynı cihazla birleşir.
**Dikkat:** Toplu arızayla kendiliğinden kapanan çağrı kimsenin çözümü sayılmaz; yoksa risk haritası o kişiyi olduğundan bilgili gösterir.
**Anahtar:** cihaz numarası, yaygın arıza, bağlı kapanış, çözüm sayılmaz

### Bildirim ve Teams
**Ne işe yarar:** Çözen kişi çağrıyı açana eksik bilgiyi sorar, onay alınır, otomasyon kendisi kurar (8 reçete). Bu sürümde Teams, Intune ve Active Directory bağlantıları simülasyon.
**Senin projelerinde:** `PROJE.md` → "Gerçek Teams bağlantısı nasıl kurulur?" bölümü kurulum adımlarını yazıyor.
**Ekran:** emanet/otomasyon.webp | Otomatik çözümler: reçeteler ve onay akışı
**Anahtar:** soru sorma, onay, 8 reçete, simülasyon

### Mobil: neden ayrı uygulama yok?
**Ne işe yarar:** Çağrı açmak bir form; telefonda tarayıcıdan açılıyor. Mağaza uygulaması dağıtım ve bakım yükü getirirdi.
**Anahtar:** form, tarayıcı yeter, mağaza yükü

## Kalite

### Yük testi ve kapasite
**Ne işe yarar:** Rol senaryosu: çağrı açan menüden girer, sorunu yazar, öneriyi bekler, konuyu seçer, soruları cevaplar, çağrıyı açar. 100 etkin kullanıcıda p95 53 ms, 200'de 517 ms, 500'de 4,1 sn; hata yok, bellek en çok 613/768 MB. Darboğaz tek uvicorn süreci.
**Dikkat:** 500 kişinin bu hızla çağrı açması 2,5 dakikada 3.700 çağrı demek; gerçek depoda günde birkaç yüz. Bu bir hata değil kapasite bilgisi; kurum belgesinde `workers=2` önerisi yazıldı.
**Senin projelerinde:** Yük altında kullanıcı gibi deneyen ajan, ekran değişirken geç gelen cevabın yeni ekranı ezdiği bir yarış hatası buldu; `gezinti` numarasıyla tek noktada çözüldü.
**Sayılar:** 100 etkin kullanıcı p95 = 53 ms; 200 kullanıcı p95 = 517 ms; 500 kullanıcı p95 = 4,1 sn; En çok bellek = 613 / 768 MB
**Anahtar:** p95 53 ms 100 kişi, tek uvicorn, kapasite bilgisi, yarış hatası

### Sınırlar ve sonraki adımlar
**Ne işe yarar:** Bakım sistemiyle canlı bağlantı yok (Arıza Defteri kurulumda bir kez okunur, öteki sistemlerin dökümü elle yüklenir), gerçek Teams/kimlik bağlantısı yok, gerçek çağrı metinleriyle model denemesi yapılmadı, kurum kimliğiyle tek oturum (Entra ID, OIDC) yok; hesaplar uygulamanın kendi içinde.
**Dikkat:** Rakamlar kurgusal veriye ait; yöntemi gösterir, gerçek bir kurum hakkında bir şey söylemez. Mülakatta bunu kendin söyle.
**Anahtar:** canlı bağlantı yok, kurgusal veri, yöntem gösterir

### Gerçek veriyle sınama
**Ne işe yarar:** Gerçek kayıtla sınandığında çözüm sürelerinin çok çarpık olduğu görüldü: 30 konunun 27'sinde ortalama, ortancanın en az iki katı. Bir konuda ortanca 0,3 saat, ortalama 87 saat. Bu yüzden ekrandaki ve MCP'deki tipik süreler ortancadır.
**Dikkat:** Demo verisi gerçekten daha düzenlidir (ortanca 0,5 saat, kayıtta 16 saat). Demodaki süreyi hedef gibi anlatma.
**Sayılar:** 24.905 gerçek çağrı; 30 konu; 27 konuda ortalama ≥ 2 × ortanca
**Anahtar:** ortanca, ortalama, uzun kuyruk, ServiceNow, UCI 498
