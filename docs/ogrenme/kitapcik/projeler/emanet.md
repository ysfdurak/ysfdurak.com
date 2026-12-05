# Emanet + Usta proje dosyası

Emanet + Usta iki fikrin tek üründe birleşmesi. **Usta**, destek çağrılarını geçmiş çağrılardan öğrenerek doğru kişiye yönlendirir ve benzer çağrının nasıl çözüldüğünü gösterir. **Emanet**, aynı çağrılardan "bir işi kaç kişi biliyor, o kişi giderse ne kırılır" haritasını çıkarır ve bunu eğitim planına, devir sürecine çevirir. Kaynaklar: emanet `docs/PROJE.md`, `docs/HAKIMIYET.md`, `docs/VAKA_NOTU.md`. Canlı: emanet.ysfdurak.com (kurgusal veri, her gece sıfırlanır).

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Destek çağrıları zamanla hep "en iyi bilen" kişiye gider; bilgi birkaç kişide toplanır. O kişi izne çıkınca, ayrılınca ya da sistem değişince iş durur. Çağrı sistemleri çağrıyı sınıflandırır ama bu bağımlılığı göstermez.
**Senin projelerinde:** Kendi depo operasyonundan gelen gözlem: sipariş dalgası gibi kritik bir konuyu çağrıların %97'sinde tek kişi çözüyor (demo verisinde risk puanı 99).
**Anahtar:** bilgi birkaç kişide, kişi gidince iş durur, çağrı sistemi göstermez

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Çağrıyı açan çalışan (iki aşamalı form: sorunu yazar, sistem konu önerir, gerekli soruları sorar), çözen uzman (benzer çağrıların çözüm yolu), destek ekibi yöneticisi (risk haritası, "biri yoksa" analizi), İK ve eğitim birimi (eğitim planı, devir).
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
**Anahtar:** TF-IDF harf n-gram, lojistik regresyon, izin vardiya çırak paylaştırma, model ve kural ayrı

### Kişi modeli: "kime verilirdi" değil "kim iyi çözer"
**Nerede:** `ogrenme.py` → kalite ağırlıklı eğitim
**Ne işe yarar:** Geçmiş atamalardan öğrenen model uzmanı tekrar tekrar önerir ve Emanet'in azaltmaya çalıştığı bağımlılığı besler. Bu yüzden her eğitim çağrısı `konunun ortanca süresi / bu çağrının süresi` kadar ağırlık alır (0,5–1,5; açan "çözüldü" dediyse ×1,1): yavaş çözülenler az sayılır. İş yükü kuralı: seçilen kişinin 3 ya da daha fazla açık çağrısı varsa konuyu bilen daha boş biri seçilir. Paylaştırma: vardiyada konunun %60'ından fazlasını tek kişi çözüyorsa çağrı konuyu bilen başka birine gider (acil ve kritik çağrıda yapılmaz).
**Senin projelerinde:** Kurallardan öğrenmeye geçince kişi tahmininde ilk üçte isabet %69'dan %92'ye çıktı (demo verisi, zaman bazlı değerlendirme).
**Anahtar:** kalite ağırlığı, bağımlılığı beslememek, zaman bazlı ölçüm

### Emanet: risk puanı
**Nerede:** `emanet/risk.py` → `puan_hesapla`
**Ne işe yarar:** `puan = 100 × (0,45 × yoğunlaşma + 0,35 × yedek riski + 0,20 × yazısızlık) × kritiklik çarpanı`. Yoğunlaşma: son 90 günde en çok çözenin payı; yedek riski: konuyu en az 3 kez çözmüş kişi sayısından; yazısızlık: çözüm kartı yoksa 1. 60 ve üzeri kırmızı, 35–59 sarı.
**Dikkat:** Ağırlıklar bir tercihtir, veriyle kanıtlanmış gerçek değil: "önceliği bağımlılığa verdim; kurum isterse tek satırda değişir." Seyrek konularda yetkinlik eşiği 2'ye iner, yoksa nadir ama kritik konuda herkes yetkinsiz görünür.
**Anahtar:** yoğunlaşma 0,45, yedek riski 0,35, yazısızlık 0,20, kritiklik, ağırlık tercih

### Ya giderse ve eğitim planı
**Nerede:** `risk.py` → `ya_giderse`, `egitim_plani`; `takvim.py`
**Ne işe yarar:** Bir kişi belirli gün yoksa hangi konular yedeksiz kalır, ne kadar ek bekleme olur. Eğitim planı bütçeli seçimdir (dinamik programlama): sınırlı saatle yeşil sınırının üstündeki riski en çok düşüren eğitimler seçilir; takvim bunları haftalara ve günlere kişi başı sınırla yerleştirir.
**Senin projelerinde:** İlk sürüm toplam puan düşüşünü büyütüyordu; plan ucuz ve önemsiz konulara dağıldı. Amaç değişince 60 saatle kırmızı konu 4'ten 0'a indi. Depo çalışanının iş varken eğitime çekilemeyeceği kısıtı takvimde günlük ve haftalık sınır oldu.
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
**Ne işe yarar:** Web ekranı ve Claude (MCP, 19 araç) aynı işlevleri çağırır; kural tek yerde. MCP aynı süreçte `/mcp` adresinde, anahtar özetle denetleniyor.
**Anahtar:** aynı işlev, 19 araç, /mcp, kural tek yerde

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

### Kullanıcı hesabı yok: neden, eklenseydi ne olurdu?
**Ne işe yarar:** Demo ziyaretçi alanıyla çalışıyor; kurum kurulumunda OIDC yok çünkü ilk hedef "tek kişinin analiz aracı".
**Senaryo:** Kurum Emanet'i 50 kişilik destek ekibiyle kullanmak istiyor. Ne eklenir? → Kimlik: kurumun Entra ID'siyle tek oturum (parola tutulmaz); roller: çağrı açan, çözen, yönetici, İK (risk haritasını herkes görmemeli: kişi bazlı bilgi hassas); denetim izi; ziyaretçi kopyası yerine tek kurum veritabanı; kişisel veri saklama süresi.
**Anahtar:** tek kişinin aracı, OIDC SSO, roller, risk haritası hassas

### Bildirim ve Teams
**Ne işe yarar:** Çözen kişi çağrıyı açana eksik bilgiyi sorar, onay alınır, otomasyon kendisi kurar (8 reçete). Bu sürümde Teams, Intune ve Active Directory bağlantıları simülasyon.
**Senin projelerinde:** `PROJE.md` → "Gerçek Teams bağlantısı nasıl kurulur?" bölümü kurulum adımlarını yazıyor.
**Anahtar:** soru sorma, onay, 8 reçete, simülasyon

### Mobil: neden ayrı uygulama yok?
**Ne işe yarar:** Çağrı açmak bir form; telefonda tarayıcıdan açılıyor. Mağaza uygulaması dağıtım ve bakım yükü getirirdi.
**Anahtar:** form, tarayıcı yeter, mağaza yükü

## Kalite

### Yük testi ve kapasite
**Ne işe yarar:** Rol senaryosu: çağrı açan menüden girer, sorunu yazar, öneriyi bekler, konuyu seçer, soruları cevaplar, çağrıyı açar. 100 etkin kullanıcıda p95 53 ms, 200'de 517 ms, 500'de 4,1 sn; hata yok, bellek en çok 613/768 MB. Darboğaz tek uvicorn süreci.
**Dikkat:** 500 kişinin bu hızla çağrı açması 2,5 dakikada 3.700 çağrı demek; gerçek depoda günde birkaç yüz. Bu bir hata değil kapasite bilgisi; kurum belgesinde `workers=2` önerisi yazıldı.
**Senin projelerinde:** Yük altında kullanıcı gibi deneyen ajan, ekran değişirken geç gelen cevabın yeni ekranı ezdiği bir yarış hatası buldu; `gezinti` numarasıyla tek noktada çözüldü.
**Anahtar:** p95 53 ms 100 kişi, tek uvicorn, kapasite bilgisi, yarış hatası

### Sınırlar ve sonraki adımlar
**Ne işe yarar:** Bakım sistemiyle canlı bağlantı yok (döküm elle yüklenir), gerçek Teams/kimlik bağlantısı yok, gerçek çağrı metinleriyle model denemesi yapılmadı, İngilizce arayüz ve kullanıcı hesapları yok.
**Dikkat:** Rakamlar kurgusal veriye ait; yöntemi gösterir, gerçek bir kurum hakkında bir şey söylemez. Mülakatta bunu kendin söyle.
**Anahtar:** canlı bağlantı yok, kurgusal veri, yöntem gösterir
