# Hata defteri

Projelerde yapılan hatalar ve çıkan dersler. Amaç aynı hatayı ikinci kez yapmamak: her yeni işe başlarken ilgili bölüm okunur, her yeni hata düzeltilince buraya yazılır. Her kayıtta bir **Kural** (bir daha nasıl önlenir) ve mümkünse bir **Koruma** (o kuralı insan hafızasına bırakmayan test, tarama ya da beceri adımı) vardır. Bir hata ikinci kez görülürse kaydın başlığına "(tekrar)" eklenir ve koruma güçlendirilir: kural yetmedi demektir.

Yeni kayıt biçimi: `### Kısa başlık` altında **Nerede**, **Ne oldu**, **Kök neden**, **Nasıl yakalandı**, **Düzeltme**, **Kural**, **Koruma**, **Anahtar**. Mülakatta "bir hatanı anlat" sorusunun cevapları da burada.

## Ürün ve iş mantığı

### Kişi modeli bağımlılığı besliyordu
**Nerede:** Emanet · `emanet/ogrenme.py`
**Ne oldu:** Usta'nın kişi modeli çağrıyı hep aynı uzmana öneriyordu; Emanet'in azaltmaya çalıştığı tek kişiye bağımlılığı artırıyordu.
**Kök neden:** Model "kim çözdü" etiketinden öğreniyordu; geçmişte kimin çözdüğü, kimin iyi çözdüğü değil kime verildiğiydi.
**Nasıl yakalandı:** Tasarım incelemesinde: "Usta ile Emanet birbirine karşı mı çalışıyor?" sorusu.
**Düzeltme:** Eğitim örnekleri çözüm kalitesiyle (süre) ağırlıklandırıldı; kime verileceğine açık kural (iş yükü, paylaştırma) karar veriyor.
**Kural:** Geçmiş davranıştan öğrenen her modelde sor: etiket gerçekten istediğim şeyi mi ölçüyor, yoksa geçmişteki alışkanlığı mı? Model yetkinliği söylesin, karar okunabilir kuralda kalsın.
**Koruma:** `HAKIMIYET.md` 2b bölümü; paylaştırma kuralı Öğrenme ekranından açılıp kapatılabiliyor.
**Akış:** Hata bulunur (test, kullanıcı, ajan, denetim) → kök neden yazılır → düzeltme → genel kural → otomatik koruma (test, tarama, CI) → aynı kök neden tekrar ederse koruma bir basamak güçlenir
**Anahtar:** etiket yanlılığı, kalite ağırlığı, model ve kural ayrı

### Eğitim planı yanlış amaca göre en iyiliyordu
**Nerede:** Emanet · `risk.py` → `egitim_plani`
**Ne oldu:** Plan ucuz ve önemsiz konulara dağıldı; en riskli konu (sorter) 120 saatlik bütçeye kadar eğitim alamadı.
**Kök neden:** Amaç işlevi "toplam puan düşüşü"ydü; birçok küçük düşüş tek büyük riskten değerli göründü.
**Nasıl yakalandı:** Alan uzmanı gözüyle sonucu okurken: "en kritik konu neden planda yok?"
**Düzeltme:** Amaç yeşil sınırının üzerindeki riski düşürmeye öncelik verecek şekilde değişti; 60 saatle kırmızı konu kalmıyor.
**Kural:** Bir eniyileme yazınca sonucu sayıyla değil anlamıyla oku: "bir uzman bu planı onaylar mı?" Amaç işlevi iş hedefini birebir yansıtmalı.
**Anahtar:** amaç işlevi, sonucu anlamla oku, uzman onayı

### Kişi gidince risk düşüyordu
**Nerede:** Emanet · `risk.py` → `ya_giderse`
**Ne oldu:** En çok çözen kişi çıkarılınca kalanlar arasında pay dengeli göründüğü için risk puanı düşüyordu.
**Kök neden:** Yoğunlaşma oranı, kimse kalmadığında ya da tek uzman gittiğinde anlamını yitiriyordu.
**Nasıl yakalandı:** "Ya giderse" sonucunun sağduyuya aykırı çıkması.
**Düzeltme:** Konuyu düzenli çözen kimse kalmadıysa yoğunlaşma 1; bir kişinin gidişi yoğunlaşmayı gidiş öncesinin altına indiremiyor.
**Kural:** Her formülü uç durumlarla dene: sıfır kişi, tek kişi, herkes aynı. Sonuç sağduyuya aykırıysa formül yanlıştır.
**Koruma:** Bunu bir test koruyor (`VAKA_NOTU.md` → "Yolda değişen dört şey").
**Anahtar:** uç durum, sağduyu testi, formül

### Seyrek ama kritik konuda kimse yetkin görünmüyordu
**Nerede:** Emanet · risk puanı
**Ne oldu:** "En az 3 çözüm" eşiği yangın alarmı, raf hasarı gibi nadir konularda herkesi yetkinsiz gösterdi.
**Kök neden:** Tek bir eşik bütün konulara uygulanmıştı; az çağrı alan konuda 3 çözüme kimse ulaşmıyor.
**Nasıl yakalandı:** Alan uzmanı bakışı: "bu konuları biliyoruz ama sistem bilmiyor diyor."
**Düzeltme:** 90 günde 9'dan az çağrı alan konularda eşik 2.
**Kural:** Sabit eşik koyarken dağılıma bak: seyrek ve sık durumlar aynı eşiği kaldırıyor mu?
**Anahtar:** sabit eşik, seyrek konu, dağılıma bak

### Sahada uygulanamayan eğitim takvimi
**Nerede:** Emanet · `takvim.py`
**Ne oldu:** İlk plan eğitim saatlerini kişilere sınırsız dağıtıyordu.
**Kök neden:** Depo çalışanı iş varken eğitime çekilemez; bu saha kısıtı modelde yoktu.
**Nasıl yakalandı:** Kullanıcının saha bilgisi.
**Düzeltme:** Kişi başı haftalık ve günlük sınır, hem veren hem alan için.
**Kural:** Kullanıcının söylediği saha kısıtı hesaba ve ekrana yansımalı; kapsam belgesinde "saha kısıtları" listesi tutulur.
**Koruma:** `kullanici-gozuyle-inceleme` becerisinde alan uzmanı adımı.
**Anahtar:** saha kısıtı, kişi başı sınır, alan uzmanı

### Sorgu Haritası: kendi tablosundaki sütun "olmayan alan" sayıldı
**Nerede:** Sorgu Haritası 0.7.1 · Power BI model kuralları (7 Aralık 2026)
**Ne oldu:** Microsoft'un Store Sales örneğinde 13 "yüksek" önemde "Modelde olmayan alana başvuru" bulgusu çıktı. Hepsi yanlış alarmdı; ölçüler Power BI'da çalışıyor.
**Kök neden:** Ölçüde tablo adı yazılmadan kullanılan sütun (`AVERAGE([SellingAreaSize])`) yalnız ölçü adlarında arandı. Power BI böyle bir adı ölçünün kendi tablosunda da arar.
**Düzeltme:** 0.7.2: sütun ölçünün tablosunda aranıyor; bulunursa bilgi düzeyinde "tablo adını yazın" önerisi çıkıyor (`pbiUnqualifiedCol`). Regresyon testi eklendi.
**Kural:** Yeni bir gerçek dosyada "yüksek" bulgu çıkınca önce birini elle modelle (TMDL) karşılaştır. Aynı alan raporun soy ağacında görünüyorsa kural yanlış alarm veriyordur.
**Anahtar:** yanlış alarm, tablo adsız sütun, ölçünün tablosu, TMDL ile karşılaştır

## Güvenlik ve gizlilik

### Yönetici anonim önerenin ödülünü görebiliyordu
**Nerede:** İvme · `lib/model.ts` (denetim GH-009)
**Ne oldu:** Anonim önerinin ödül kaydında alıcı sistem yöneticisine görünüyordu; devir kayıtları da kimliği ele verebiliyordu. KVKK bilgilendirmesi "yalnız İK" diyordu.
**Kök neden:** Görünürlük kuralı öneri kaydına uygulanmış, yan kayıtlara (ödül, devir) uygulanmamıştı.
**Nasıl yakalandı:** Proje denetimi.
**Düzeltme:** `redactSideRecords` yan kayıtları da süzüyor; alıcı yalnız İK'ya ve önerenin kendisine görünüyor.
**Kural:** Gizlilik kuralı ana kayıtla bitmez: aynı bilgiyi taşıyan her yan kayıt (geçmiş, bildirim, ödül, rapor, MCP) aynı süzgeçten geçmeli. Söz verilen metin (KVKK) ile kod karşılaştırılır.
**Koruma:** `tests/anonimlik.test.ts` (öneri kopyası, ödül, devir, pano, rapor, tanınma).
**Anahtar:** yan kayıtlar, tek süzgeç, KVKK metni ile kod

### Docker portları güvenlik duvarını atlıyordu
**Nerede:** VPS · Docker ve ufw
**Ne oldu:** ufw'de kapalı görünen bir port, Docker kabı yayınladığı için dışarıdan erişilebilir olabiliyordu.
**Kök neden:** Docker kendi iptables kurallarını yazar; ufw bunları süzmez.
**Düzeltme:** Uygulama kapları port yayınlamıyor, yalnız Caddy 80/443 dinliyor; 80/443 `DOCKER-USER` zincirinde yalnız Cloudflare IP'lerine açık.
**Kural:** "Güvenlik duvarında kapalı" demek yetmez; dışarıdan gerçekten deneyerek doğrula. Kaplarda `ports:` yazılmaz.
**Koruma:** Haftalık tarama `compose-port` kuralı (port tüm arayüzlere açıksa YÜKSEK); `sunucu/cloudflare-kaynak.sh`.
**Anahtar:** Docker ufw'yi atlar, ports yazma, dışarıdan dene

### Tarama boş depoyu temiz sayıyordu
**Nerede:** ysfdurak.com · `araclar/guvenlik/tara.py` (denetim D17, D18)
**Ne oldu:** ShiftFlow tarama listesinde yoktu; npm denetimi okunamayınca depo sessizce "temiz" görünüyor, açık güvenlik issue'su kendiliğinden kapanabiliyordu.
**Kök neden:** "Bulgu yok" ile "denetlenemedi" aynı sonuç sayılıyordu.
**Düzeltme:** Rapor beklenen, taranan ve atlanan depoları ayrı sayıyor; denetim okunamazsa çıkış kodu 2 ve issue kapanmıyor.
**Kural:** Bir denetimin sessizliğini başarı sayma: "kaç şeye baktın?" sayısı her raporda yazmalı; yeni depo eklenince tarama listesine de eklenir.
**Koruma:** Taramanın Kapsam bölümü ve çıkış kodu 2.
**Anahtar:** sessizlik başarı değil, kapsam sayısı, çıkış 2

### Cloudflare e-posta gizlemeye güvenmek
**Nerede:** ysfdurak.com · iletişim adresi
**Ne oldu:** E-posta adresi HTML'e düz yazılıp Cloudflare'in "Email Address Obfuscation" özelliğine güvenildi; Workers ve statik sunumda her zaman uygulanmıyor.
**Kök neden:** Bir platform özelliğinin her yolda çalıştığı varsayıldı.
**Düzeltme:** Adres kodlu öznitelik ve küçük betikle yazılıyor (`Eposta.astro`).
**Kural:** Güvenlik ve gizlilik özelliğinin çalıştığını varsayma, çıktıda doğrula.
**Koruma:** CI derlenmiş çıktıda düz adres arıyor.
**Anahtar:** platform varsayımı, çıktıda doğrula, CI arama

## Sunucu, yük ve yayın

### Aynı compose adı başka projeyi durdurabiliyordu
**Nerede:** VPS · Destek ve Pusula `deploy/` klasörleri
**Ne oldu:** İki proje aynı `deploy` compose adını paylaşıyordu; birinde `down` ya da `--remove-orphans` ötekini durdurabilirdi.
**Kök neden:** Compose proje adı klasör adından türetiliyor.
**Düzeltme:** Her compose dosyasında `name:` açıkça yazılı.
**Kural:** Ortak sunucuda her şeyin adı açık ve tekil: compose adı, kap adı, birim adı, veritabanı.
**Koruma:** Haftalık tarama `compose-ad` kuralı (deploy compose'unda `name:` yoksa bulgu).
**Anahtar:** compose name, klasör adı, tekil ad

### Yük altında kullanımdaki veritabanı bağlantısı kapanıyordu
**Nerede:** Emanet · ziyaretçi kopyaları (aynı hata Kalkan ve Zimmet'te de vardı)
**Ne oldu:** Ziyaretçi kopyası bağlantı sınırı (40) aşılınca en eski bağlantı hemen kapatılıyordu; o kopyayı kullanan eş zamanlı istek kapanmış bağlantıya düşebiliyordu.
**Kök neden:** Bağlantının kullanımda olup olmadığı sayılmıyordu; eş zamanlı uçlar iş parçacığı havuzunda çalışıyordu.
**Nasıl yakalandı:** Yük testi.
**Düzeltme:** Bağlantı kullanım sayacı; ara katman yanıt bitince bırakıyor, kullanımdaki kopya kapatılmıyor.
**Kural:** Paylaşılan bir kaynağı (bağlantı, dosya) kapatan her kod "şu an kullanan var mı?" sorusunu sormalı. Bir projede bulunan eşzamanlılık hatası aynı şablonu kullanan diğer projelerde de aranır.
**Koruma:** `tests/test_api.py::test_ziyaretci_baglantisi_kullanimdayken_kapanmaz`; gece yük testi.
**Anahtar:** eşzamanlılık, kullanım sayacı, şablondan yayılan hata

### Geç gelen cevap yeni ekranı eziyordu
**Nerede:** Emanet · `web/app.js`
**Ne oldu:** "Biri yoksa" ekranı sunucuya soru sorarken kullanıcı başka ekrana geçerse eski ekranın kodu cevap gelince olmayan öğeye yazmaya çalışıyor ("Cannot set properties of null") ya da yeni ekranı eziyordu.
**Kök neden:** Eşzamansız cevap, isteğin hangi ekran için yapıldığını bilmiyordu.
**Nasıl yakalandı:** Yük altında kullanıcı gibi deneyen ajan; yük cevapları geciktirdiği için sık görüldü.
**Düzeltme:** Her ekran geçişi bir `gezinti` numarası artırıyor; cevap geldiğinde numara değiştiyse bırakılıyor.
**Kural:** Ekrana yazan her eşzamansız işlem, başlarken hangi ekran için başladığını hatırlamalı. Yavaş ağda hızlı ekran geçişiyle dene.
**Koruma:** Gece yük testindeki ajan.
**Anahtar:** eşzamansız yarış, gezinti numarası, yavaş ağda dene

### Zamanlanmış iş akışları sessizce duruyordu
**Nerede:** GitHub Actions
**Ne oldu:** Depoda 60 gün etkinlik olmayınca GitHub zamanlanmış iş akışlarını kapatır; sağlık kontrolü gibi işler haber vermeden durabilir. Risk izleme kurulurken fark edilip belgeye yazıldı.
**Kök neden:** Platform kuralı bilinmiyordu.
**Düzeltme:** Uyarı e-postası gelince iş akışı Actions'tan yeniden açılıyor (`IZLEME.md`).
**Koruma:** `scripts/is-izleme.mjs` (her gün 07:37 TR): bütün depolardaki zamanlanmış işlerin durumuna ve son çalışma zamanına bakar, duranlar için "⏸ Durdu" issue'su açar.
**Kural:** "Kendiliğinden çalışan" her işin çalıştığını ayrıca izle: son çalışma zamanı da bir ölçüdür.
**Anahtar:** 60 gün, sessiz durma, son çalışmayı izle

### cron saat dilimi karışıklığı
**Nerede:** Sunucu cron ve GitHub Actions
**Ne oldu:** Sunucudaki cron İstanbul saatiyle, GitHub Actions cron UTC ile çalışıyor; aynı "03:00" iki yerde farklı saat demek. Zamanlamalar yazılırken bu karışıklık riski belgelere not edildi.
**Kural:** Her zamanlamanın yanına saat dilimini yaz (`# 03:17 TR = 00:17 UTC`).
**Koruma:** Haftalık tarama `cron-saat` kuralı (yerel saat notu olmayan Actions cron satırı).
**Kök neden:** İki sistemin varsayılan saat dilimi farklı.
**Anahtar:** UTC, yerel saat, yorum satırı

### compose down hiçbir şey yapmadan bitti
**Nerede:** Sunucu · ivme-deneme kaldırma (7 Aralık 2026)
**Ne oldu:** `cd ~/ivme-deneme/ivme-1.0.2-kurulum-kiti && docker compose down -v` hatasız bitti ama kap, ağ ve birim yerinde kaldı.
**Kök neden:** Compose proje adını klasör adından türetir ("ivme-1.0.2-kurulum-kiti"). Kap "ivme-deneme" proje adıyla kurulmuştu. Bu adla çalışan bir şey olmadığı için compose sessizce hiçbir şey yapmadı.
**Düzeltme:** `docker compose -p ivme-deneme -f <yol>/compose.yml down -v`; betik sonrasında kap, ağ, birim ve port ayrıca sayıldı.
**Kural:** compose'u başka klasörden ya da başka adla kurulmuş projede çalıştırırken adı `docker compose ls`'teki NAME sütunundan al ve `-p` ile ver. Silme komutundan sonra "gerçekten gitti mi" sayımı yap; hata vermemek işin yapıldığını göstermez.
**Anahtar:** compose proje adı, -p, docker compose ls, sonrası sayım

## Bağımlılık ve CI

### Dependabot güvenlik güncellemeleri günlerce düştü
**Nerede:** İvme · `pnpm-workspace.yaml`
**Ne oldu:** cross-spawn (kritik) ve minimatch yamaları 4 Aralık'tan beri kurulamadı; 5 güvenlik uyarısı açık kaldı.
**Kök neden:** `minimumReleaseAge: 10080` (7 gün) kuralı yeni çıkan yamalı sürümleri de reddediyordu.
**Nasıl yakalandı:** Başarısız Dependabot PR'ları; nedeni ancak sürüm tarihleri yayın tarihleriyle karşılaştırılınca görüldü.
**Düzeltme:** Yalnız o güvenlik sürümleri için `minimumReleaseAgeExclude`, ve override'lar.
**Kural:** Tedarik zinciri kuralı (bekleme süresi) koyarken güvenlik yamaları için bir istisna yolu tanımla; başarısız Dependabot PR'ı "sonra bakarım" listesine girmez, aynı hafta çözülür.
**Koruma:** Haftalık güvenlik taraması açık uyarı sayısını raporluyor.
**Anahtar:** minimumReleaseAge, istisna, aynı hafta

### Eski Python'da kurulum anlaşılmaz hatayla bitti
**Nerede:** ShiftFlow · `calistir.bat`
**Ne oldu:** Windows denemesinde bilgisayardaki Anaconda Python 3.9 ile kurulum "numpy bulunamadı" hatasıyla bitti; betik "internet bağlantısını kontrol edin" diyordu. Asıl neden ShiftFlow'un Python 3.11+ istemesiydi.
**Kök neden:** Betik yalnız SSL'i ve pip'i denetliyordu, Python sürümünü değil.
**Nasıl yakalandı:** Kullanıcının bilgisayarında yapılan İngilizce denemesi (7 Aralık 2026).
**Düzeltme:** `calistir.bat` önce sürümü denetler, eskiyse açıkça söyler.
**Kural:** Kurulum betiği önkoşulları (dil sürümü, SSL, disk) paket indirmeden önce sırayla denetler ve her birine ayrı, anlaşılır mesaj verir. Bir Windows denemesini yalnız temiz CI makinesinde değil, kullanıcının gerçek bilgisayarında da yap.
**Koruma:** `calistir.bat` sürüm denetimi.
**Anahtar:** önkoşul denetimi, gerçek bilgisayar, açık hata mesajı

### Tarayıcı testi Pyodide yüklemesinde ara sıra düşüyordu
**Nerede:** ShiftFlow · `web/e2e_test.py`
**Ne oldu:** CI'daki tarayıcı testi üç kez sayfa hazır olmadan zaman aşımına düştü; yeniden çalıştırınca geçiyordu.
**Kök neden:** Pyodide ilk yüklemede ara sıra takılıyor (gövdede yalnız "SF" kalıyor); test tek denemeye bağlıydı ve konsol hatasını yazmıyordu.
**Düzeltme:** Sayfa bir kez yeniden yüklenir; ikinci denemede de olmazsa konsol hatalarıyla birlikte düşer.
**Kural:** Aynı test "yeniden çalıştırınca geçti" diye ikinci kez geçiştirilmez: ya kararsızlık giderilir ya da tanı bilgisi eklenir.
**Koruma:** `e2e_test.py` yeniden deneme ve konsol çıktısı.
**Anahtar:** kararsız test, yeniden deneme, tanı bilgisi

## Belge ve içerik doğruluğu

### Belgelerde eskimiş sayılar
**Nerede:** Emanet `README.md`, `VAKA_NOTU.md`; İvme `README.md`, `MULAKAT.md`; Measure Sieve rehberi
**Ne oldu:** Model başarı oranları, öneri kapasitesi (≈600 → ölçülen ≈800) ve PBIX satırı belgelerde eski hâlleriyle duruyordu; site İvme'yi hâlâ "iki sürüm" diye anlatıyordu.
**Kök neden:** Sayılar ölçülüp bir belgeye yazılmış, sonra koddaki değişiklik diğer belgelere yansımamıştı.
**Nasıl yakalandı:** Hâkimiyet soruları yazılırken kodla karşılaştırma.
**Düzeltme:** Sayılar yeniden ölçüldü (üç farklı tarihte aynı sonuç) ve bütün belgelerde eşitlendi.
**Kural:** Bir sayıyı belgeye yazarken nereden ve ne zaman ölçüldüğünü yanına yaz; ürün kararı değişince (tek paket gibi) bütün belgelerde ve sitede ara (`grep`).
**Koruma:** Hâkimiyet kaynak denetimi (alıntılar CI'da); haftalık radarın kitap kontrolü.
**Anahtar:** ölçüm tarihi, grep ile ara, kaynak denetimi

### Doğrulanmamış iddia el kitabına giriyordu
**Nerede:** ysfdurak.com · `docs/ogrenme/kitapcik/`
**Ne oldu:** İlk taslakta İvme'nin çakışmada "kayıt değişti" mesajı verdiği yazıldı (kod 409 döndürüyor); bir projenin yük testinde darboğazın işlemci olduğu yazıldı (ölçüm yoktu); bir Windows testi dersi başka bir dersle karıştırıldı.
**Kök neden:** Akıcı bir metin yazarken bilinen genel kalıp, projenin gerçeği yerine konuldu.
**Nasıl yakalandı:** Yayından önce her iddiayı kodda ve belgede arama.
**Düzeltme:** İddialar kodla düzeltildi ya da çıkarıldı.
**Kural:** "Senin projelerinde" satırındaki her sayı ve davranış kodda ya da belgede bulunmadan yazılmaz; bulunamazsa [doğrulanacak] denir ya da cümle çıkarılır.
**Koruma:** `proje-dokumani` becerisinin dürüstlük bölümü; kaynak denetimi alıntıları.
**Anahtar:** kodda ara, doğrulanacak, uydurma yok

### Yeni ürün kararı bütün belgelere yayılmadı
**Nerede:** İvme · tek paket kararı
**Ne oldu:** "İki sürüm" kararı "tek paket, MCP varsayılan kapalı" olunca site proje metni ve bazı belgeler eski kararı anlatmaya devam etti.
**Kök neden:** Karar değişikliği bir yerde yapılıp diğer kopyalar unutuldu.
**Kural:** Ürün kararı değiştiğinde bir "nerelerde anlatılıyor" listesi çıkar: README, proje rehberi, site (`projects.ts`), mülakat kartı, Hâkimiyet soruları, tanıtım videosu. Eski ifade `araclar/guvenlik/eski-kararlar.json`'a eklenir.
**Koruma:** `eski_karar.py`: site kontrolünde her PR'da ve haftalık taramada bütün depolarda eski ifadeyi arar.
**Anahtar:** karar kopyaları, site projects.ts, liste çıkar

### Ortak kitapçıklar yüzeysel kaldı
**Nerede:** Hâkimiyet Atölyesi · ortak konular (GitHub, sunucu, mimari, kalite)
**Ne oldu:** Kullanıcı ortak konuların genel el kitabı derinliğinde, A'dan Z'ye olmasını istemişti; kitapçıklar yine yalnız projede kullandıklarımızdan başladı, temel kavramlar ve kullanılmayan menüler ancak ayrı ayrı istendikçe eklendi. Ekran görüntüleri de kullanıcıdan beklendi.
**Kök neden:** "Derinlik" isteği bir kerelik iş gibi ele alındı; her yeni kitapçıkta ve genişletmede uygulanacak bir ölçüt olarak yazılmadı. Ekran görüntüsünü bilgisayar bağlıyken Claude'un çekeceği kaydedilmedi.
**Nasıl yakalandı:** Kullanıcı bildirdi.
**Düzeltme:** Her ortak kitapçığa "Sıfırdan" bölümü; ince kitapçıklar genişletildi; çekilecek ekran görüntüleri listesi (`docs/ogrenme/EKRAN_LISTESI.md`).
**Kural:** Ortak konu kitapçığı temelden ileriye bütün konuyu ve aracın bütün menülerini anlatır; kullanmadıklarımız da ne işe yaradığı ve ne zaman gerekeceğiyle yazılır. Ekran görüntüsünü kullanıcıdan isteme; bilgisayar bağlıyken kendin çek, maskele. Konuşmalarda yapılan işlemler (Cloudflare ayarı, sunucu komutu, GitHub ayarı) geçmiş sohbetlerde aranır ve "Bizim yaptıklarımız" bölümüne nedeni ve dersiyle yazılır.
**Koruma:** `tools/ogrenme-kitapcik.py` ortak kitapçık "## Sıfırdan" ile başlamıyorsa, 14 maddeden azsa ya da işlem yaptığımız araçlarda (sunucu, Cloudflare, GitHub, PowerShell, yapay zekâ, kimlik, MCP) "## Bizim yaptıklarımız" bölümü yoksa üretimi durdurur.
**Anahtar:** A'dan Z'ye, Sıfırdan bölümü, en az 14 madde, ekranı Claude çeker

## Arayüz

### Kod bloğu kartı taşırıyordu
**Nerede:** Ünite Atölyesi · kartlar
**Ne oldu:** Uzun komut satırı içeren kart ekranın dışına taştı, metnin başı kesildi.
**Kök neden:** Izgara (grid) içindeki öğenin varsayılan en küçük genişliği içeriği kadar; `white-space: pre` satırı kırmıyor.
**Nasıl yakalandı:** 390 px'te ekran görüntüsüne bakarak.
**Düzeltme:** Kart içeriğine `min-width: 0`, kod bloğuna yatay kaydırma.
**Kural:** Kod, tablo ve uzun kelime içeren her bileşeni 390 px'te dene; ızgara ve esnek kutuda taşan öğeye `min-width: 0`.
**Koruma:** Kullanıcı gözüyle incelemede 390 px ölçümü.
**Anahtar:** min-width 0, 390 px, yatay kaydırma

### Numara dairesi yazının üstüne biniyordu
**Nerede:** Ünite Atölyesi · Tek bakışta (infografik) görünümündeki akış şemaları
**Ne oldu:** Akış adımlarının kırmızı numara daireleri adım yazısının ilk harflerini kapattı; kullanıcı okuyamadığını bildirdi.
**Kök neden:** Numara, adımın sol iç boşluğuna mutlak konumla yerleştiriliyordu. İnfografikte sıkıştırmak için yazılan ek kural iç boşluğu `6px 8px` yaparak o yeri sildi; daire yazının üstüne düştü.
**Nasıl yakalandı:** Kullanıcı bildirdi; Özet görünümünde sorun olmadığı için ekran görüntüsü yalnız Özet'te alınmıştı.
**Düzeltme:** İnfografikteki kural sol boşluğu 42 px bıraktı, daire küçültüldü.
**Kural:** Bir bileşenin sıkıştırılmış sürümünü yazarken `::before` ya da mutlak konumlu süsün yerini koru; her görünümü (Özet, Tek bakışta, Kitap) ayrı ayrı 390 px'te gör.
**Koruma:** Kullanıcı gözüyle incelemede her görünüm sekmesi için ayrı ekran görüntüsü.
**Anahtar:** mutlak konum ve iç boşluk, sıkıştırılmış sürüm, her sekmeyi gör

### Aynı kelime iki ekranda farklı sayılıyordu
**Nerede:** Measure Sieve · Temizle ve Belgele
**Ne oldu:** "Görsel" sayısı iki ekranda farklıydı; ikisi de doğruydu ama kullanıcı "hangisi?" der.
**Kök neden:** Aynı sözcük iki farklı tanımla kullanılıyordu.
**Düzeltme:** Sayı değiştirilmedi, fark adlandırıldı ("metin kutusu, resim ya da şekil").
**Kural:** Ekranda aynı sözcük her yerde aynı tanımla kullanılır; farklı tanım gerekiyorsa farklı ad.
**Anahtar:** tek tanım, farkı adlandır

### Başlıksız iki kart tek görsel sayılıyordu
**Nerede:** Measure Sieve · `visualKey`
**Ne oldu:** Görsel "rapor + sayfa + tür + başlık" ile tanınıyordu; başlıksız iki kart aynı anahtarı alıp birleşti.
**Kök neden:** Benzersiz olmayan alanlardan anahtar üretildi; test verisinde her görselin başlığı olduğu için hiçbir test yakalamadı.
**Nasıl yakalandı:** Gerçek dosyayla Windows testi.
**Düzeltme:** Rapordaki benzersiz ad (`visual.json` › `name`).
**Kural:** Kimlik için kaynakta zaten var olan benzersiz alanı kullan; test verisine "eksik alan" durumunu da koy.
**Koruma:** Gerçek dosya testleri (`GERCEK_DOSYA_TESTLERI.md`).
**Anahtar:** benzersiz kimlik, eksik alanlı test verisi

### İngilizce taraması Türkçe harfsiz metni kaçırdı
**Nerede:** ShiftFlow masaüstü · İngilizce arayüz
**Ne oldu:** Ekransız tarama "Türkçe kalan yok" dedi; kullanıcının bilgisayarında "Temizle" sekmesi, "Rapor paketleri", seçim kutusu seçenekleri, veri kümesi alt satırları ve komut paleti Türkçe çıktı.
**Kök neden:** Tarama yalnız Türkçe harf (ç, ğ, ı…) içeren metni arıyordu; "Temizle", "Tip", "Rapor paketleri" bu harfleri içermiyor. Seçim kutuları ve listeler de taranmıyordu.
**Nasıl yakalandı:** Windows 11'de gerçek kullanımla deneme.
**Düzeltme:** Tarama ekrandaki metni kaynak koddaki metinlerle de karşılaştırıyor, seçim kutularını ve listeleri de geziyor; bulunanlar sözlüğe eklendi.
**Kural:** "Kalan yok" diyen bir taramaya güvenmeden önce onu bilerek bozup (bir sözlük satırını silip) yakaladığını gör. Çeviri denetimi harf değil kaynak metin ölçütüyle yapılır.
**Koruma:** `tools/dil_tarama.py` + `tests/test_ui_dil_tarama.py`: yeni bir arayüz yazısı sözlüğe eklenmezse test düşer (bir satır silinerek denendi, yakalıyor).
**Anahtar:** yanlış negatif, taramayı boz ve dene, kaynak metin ölçütü

### Makro düğme yazıları çevrilmedi
**Nerede:** Bütçe Sapması · Excel makrosu (`MakroPanel`, `MakroMerkez`, `MakroAyarlar`)
**Ne oldu:** Dil düğmesi "mesajlar ve düğmeler İngilizce" diyordu ama panel düğmeleri ve ay listesi Türkçe kaldı; sentetik test iletisi de çevrilmiyordu.
**Kök neden:** Çeviri işlevi `T()` ileti kutularına eklenmiş, düğme yazısı (`.Caption`) ve listeye eklenen aylar unutulmuştu. Makro yalnız Linux'ta statik denetimden geçiyordu; gerçek Excel'de hiç açılmamıştı.
**Nasıl yakalandı:** Windows Excel'de elle kurulumla deneme (7 Aralık 2026).
**Düzeltme:** Düğme yazıları ve ay listesi `T()` ile; eksik rapor başlıkları sözlüğe eklendi.
**Kural:** Bir dil özelliğinde "metin nereden ekrana çıkıyor" listesini çıkar (ileti, düğme, liste, sayfa adı, hücre) ve her birini dene. Mesaj bir şey vaat ediyorsa (düğmeler İngilizce) o vaadi gerçekte gör.
**Koruma:** `tools/vba_araclari.py kontrol`: `T(` olmadan `.Caption =` ve sabit metinli `MsgBox` CI'da hata (bilerek bozularak denendi).
**Anahtar:** metin çıkış noktaları, vaadi doğrula, statik denetim

## Claude'un çalışma ortamı

### Sığ klonda "unrelated histories"
**Nerede:** Claude'un çalışma alanı · git
**Ne oldu:** Bir PR dalı main ile birleştirilemedi: "refusing to merge unrelated histories".
**Kök neden:** Depo sığ (`--depth`) klonlanmıştı; ortak geçmiş yerelde yoktu.
**Düzeltme:** `git fetch --unshallow origin`, sonra birleştirme.
**Kural:** Birleştirme ya da geçmiş gereken işten önce `git rev-parse --is-shallow-repository` bak; true ise unshallow.
**Anahtar:** sığ klon, unshallow, ortak geçmiş

### gh pr create 403 veriyor
**Nerede:** Claude'un çalışma alanı · GitHub CLI
**Ne oldu:** `gh pr create` HTTP 403 ile düştü.
**Kök neden:** Komut GraphQL kullanıyor; bu oturumda GraphQL kapalı.
**Düzeltme:** REST: `gh api repos/<o>/<r>/pulls -f title=... -f head=... -f base=main -F body=@dosya`, birleştirme `PUT .../pulls/<no>/merge`.
**Kural:** PR işleri `gh api` REST ile; açıklama tek tırnaklı kabuk metni yerine dosyadan (`-F body=@dosya`), yoksa kesme işareti kabuğu bozar.
**Anahtar:** GraphQL kapalı, gh api REST, body dosyadan

### Önizlemede tıklamalar çalışmıyordu
**Nerede:** Claude'un çalışma alanı · artifact önizlemesi
**Ne oldu:** Playwright tıklamaları uygulama düğmelerinde etkisizdi, ekran değişmedi.
**Kök neden:** Önizleme çerçevesinde Playwright'ın tıklama olayı uygulamanın dinleyicisine ulaşmıyordu.
**Düzeltme:** Düğmeler sayfa içinden JavaScript ile tıklandı (`el.click()`), sonra ekran görüntüsü alındı.
**Kural:** Önizlemede ilk tıklama etkisizse aynı yolu tekrar etme; JS tıklamasıyla dene ve sonucu sayfadan oku.
**Anahtar:** JS tıklaması, önizleme çerçevesi

### Liste sayfası yüklenmeden "boş" denildi
**Nerede:** Cloudflare paneli · Rules → Overview okuması (6 Aralık 2026)
**Ne oldu:** Kural listesi okunurken yalnız tablo başlıkları geldi ve kitapçığa "bütün kural türleri boş" yazıldı. Gerçekte iki kural etkindi: www yönlendirmesi ve pusula-etag. Hata ertesi gün, eski bir ekran görüntüsünün açıklaması yeni yazıyla çelişince fark edildi.
**Kök neden:** Panel tabloların satırlarını başlıktan sonra yüklüyor. 10 saniyelik beklemeden sonra okunan metinde satırlar henüz yoktu.
**Düzeltme:** Sayfa 15 saniye beklenip satırlar (`tr`) tek tek okundu ve madde düzeltildi.
**Kural:** "Boş" ya da "yok" demek için sayfada açık bir boş durum metni (ör. "No URL Rewrite Rules created", "You do not have any routes") görülmeli. Yalnız başlık satırı gelmesi boş anlamına gelmez. Yeni yazıyı aynı sayfanın eski ekran açıklamasıyla karşılaştır.
**Anahtar:** boş durum metni, geç yüklenen tablo, eski kayıtla karşılaştır

### .cmd dosyasında Türkçe harfli yol
**Nerede:** Windows · çift tıklanan .cmd betikleri (önleyici kayıt, 7 Aralık 2026)
**Ne oldu:** Hata yaşanmadan önce fark edildi: `D:\İndirilenler\...` yolu .cmd içine yazılınca İ harfi konsolun kod sayfasına göre bozulabilir ve klasör bulunamaz.
**Kök neden:** cmd.exe dosyayı OEM kod sayfasıyla (Türkçede 857) okur; dosya UTF-8 yazıldıysa Türkçe harfler farklı bayt olur.
**Düzeltme:** Yol `%~dp0` (betiğin kendi klasörü) ile göreli verildi; .cmd içinde Türkçe harf kalmadı.
**Kural:** .cmd dosyalarında sabit Türkçe yol yazma; `%~dp0` kullan, Türkçe metin gerekiyorsa işi .ps1'e bırak.
**Anahtar:** %~dp0, kod sayfası 857, İ harfi, göreli yol

### Kontrol komutunda yanlış adres verildi
**Nerede:** Pusula · sunucu güncellemesi sonrası kontrol
**Ne oldu:** Kullanıcıya `/saglik` adresiyle sağlık kontrolü verildi; Pusula'nın adresi `/healthz`, sayfa "bulunamadı" döndü. `/mcp` için 401 de hata sanılabilecek şekilde anlatılmadı (anahtarsız istekte 401 doğru cevap).
**Kök neden:** Komut başka bir projenin alışkanlığından yazıldı; kodda adres aranmadı ve beklenen çıktı yazılmadı.
**Nasıl yakalandı:** Kullanıcının ekran görüntüsü.
**Düzeltme:** Doğru komutlar beklenen çıktılarıyla verildi.
**Kural:** Kullanıcıya verilen her kontrol komutundaki adres ve yol kodda aranır (`grep '/healthz'`); her komutun yanına beklenen çıktı yazılır, "4xx doğru cevap mı" ayrıca söylenir.
**Koruma:** `docs/ogrenme/KOMUT_NOTLARI.md` → "Sağlık adresleri" tablosu.
**Anahtar:** adresi kodda ara, beklenen çıktı, 401 doğru olabilir
