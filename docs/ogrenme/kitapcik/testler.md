# Testler el kitabı

Bir projenin çalıştığını nereden biliyorsun? Birim testleri kodu, duman testi kurulumu, Playwright ekranları, yük testi kapasiteyi, istemci performansı hızı, sağlık kontrolü canlıyı denetler. Her biri farklı bir soruya cevap verir. Kaynaklar: ysfdurak.com `.github/workflows/`, `sablonlar/kurum-paketi/yuk/ortak/calistir.sh`, proje depolarının `tests/` klasörleri ve proje rehberleri.

## Sıfırdan: test ne işe yarar?

### Test neden yazılır?
**Ne işe yarar:** Test, "bu kod şu girdide şu sonucu vermeli" cümlesinin çalıştırılabilir hâlidir. Bugün elle denediğin şeyi yarın kimse elle denemez; test her değişiklikte otomatik dener. Asıl değeri yeni özellik eklerken eski özelliğin bozulmadığını (gerileme, regression) yakalamasıdır.
**Akış:** Kodu değiştir → testleri çalıştır → hepsi yeşilse güvenle birleştir → biri kırmızıysa ya kod bozuldu ya beklenti değişti → nedeni bul, düzelt → tekrar çalıştır
**Anahtar:** çalıştırılabilir beklenti, gerileme yakalar, yeşil kırmızı

### Bir testin üç adımı: hazırla, yap, doğrula
**Ne işe yarar:** İyi bir test tek bir davranışı sınar ve üç bölümden oluşur (Arrange, Act, Assert).
**Nasıl:**
```python
def test_izinli_kisi_atanmaz():
    # Hazırla: izinli bir uzman ve bir çağrı
    kisi = Kisi(ad="A", izinde=True)
    cagri = Cagri(konu="WMS")
    # Yap
    sonuc = ata(cagri, [kisi])
    # Doğrula
    assert sonuc is None
```
**Dikkat:** Test adı ne beklendiğini söylemeli ("test_1" değil). Test başka testin bıraktığı veriye dayanmamalı; her biri kendi verisini hazırlar.
**Anahtar:** hazırla yap doğrula, tek davranış, anlamlı ad, bağımsız test

### Test türleri bir bakışta
**Ne işe yarar:** Her test türü farklı bir soruyu cevaplar; biri ötekinin yerini tutmaz.
**Karşılaştırma:** Birim: tek fonksiyon doğru mu; milisaniye; çok sayıda
Bütünleşme ve uçtan uca: parçalar birlikte, tarayıcıda gerçek akış; yavaş; az sayıda
Yük: 1000 kişi aynı anda gelince ne olur; ayrı ortamda; zamanlanmış
Kullanıcı gözüyle: ekran anlaşılır mı, iş gerçekçi mi; insan bakışı; yeni ekranda
**Anahtar:** birim hızlı, uçtan uca gerçek akış, yük kapasite, kullanıcı gözü

### İyi test kötü test
**Ne işe yarar:** Her zaman yeşil olan test hiçbir şey sınamıyordur; ara sıra kırmızı olan test (kararsız, flaky) güveni öldürür.
**Karşılaştırma:** İyi test: davranışı sınar; her seferinde aynı sonuç; kırılınca nedenini söyler
Kötü test: kodun iç yapısına bağlı; saat, ağ ya da sıraya bağlı; hata mesajı belirsiz
**Senaryo:** Bir test gece yarısı çalışınca kırılıyor, gündüz geçiyor. Neden olabilir? → Test "bugün" tarihine bağlı (gün değişimi, saat dilimi). Tarihi test içinde sabit ver.
**Anahtar:** davranışı sına, kararsız test, sabit tarih, net hata mesajı

## Kod testleri

### Birim testi
**Nerede:** Emanet `python -m pytest -q`; Measure Sieve `cd mcp && npm test`; İvme `./scripts/test.sh`
**Ne işe yarar:** Küçük bir parçayı (bir işlevi) bilinen girdilerle çalıştırıp beklenen sonucu karşılaştırır. Hata kodu değişikliğinden hemen sonra yakalanır.
**Senin projelerinde:** Measure Sieve'de `tests/explain.test.mjs` 20 ölçülük doğruluk setiyle DAX açıklayıcısını sınar. İvme'de `tests/anonimlik.test.ts` anonim önerenin adının hiçbir yerde görünmediğini denetler.
**Ağaç:** Test piramidi
- Uçtan uca (az): Playwright ile gerçek tarayıcı
- Entegrasyon (orta): API ve veritabanı birlikte
- Birim (çok): tek işlev, milisaniyeler
- Ek katmanlar: yük testi, duman testi, kaynak denetimi, güvenlik taraması
**Anahtar:** işlev, beklenen sonuç, pytest, npm test

### CI: her PR'da testler
**Nerede:** `.github/workflows/test.yml`; PR sayfasındaki Checks
**Ne işe yarar:** Her gönderimde testler GitHub'ın makinesinde temiz ortamda koşar; kırmızıysa birleştirme yapılmaz.
**Senin projelerinde:** İvme'nin test iş akışı: `pnpm install --frozen-lockfile`, `./scripts/test.sh`, soru bankası kaynak denetimi, Docker imajı ve duman testi.
**Senaryo:** Testler bilgisayarında geçiyor ama CI'da düşüyor. İlk neye bakarsın? → İki ortamın farkına: kilit dosyası güncel mi (frozen-lockfile), ortam değişkeni ve sürümler (Node, Python) aynı mı, test bir yerel dosyaya mı dayanıyor. CI'ın günlüğünde ilk kırmızı satırı oku.
**Anahtar:** temiz ortam, Checks, frozen-lockfile, ilk kırmızı satır

### Duman testi (smoke test)
**Nerede:** İvme `bash kurulum/duman-testi.sh ivme:deneme`
**Ne işe yarar:** Her ayrıntıyı değil, "açılıyor mu, ana yol çalışıyor mu" sorusunu sınar. Kurulum paketi için: imaj kurulur, kap açılır, sağlık ucu ve ilk açılış denetlenir.
**Senin projelerinde:** İvme'nin kurum ilk açılışı testi: yalnız yönetici var; öneri, kişi, bölüm, destek birimi ve atama yok; ilk öneri 0001 numarasını alıyor.
**Anahtar:** açılıyor mu, kurulum paketi, ilk açılış

### Doğruluk ölçümü (model başarısı)
**Nerede:** Emanet `ogrenme.degerlendir`; Hâkimiyet belgesindeki tablolar
**Ne işe yarar:** Öğrenen bir modelin ne kadar doğru tahmin ettiğini ölçer. Zaman bazlı değerlendirme: model yalnız bugünden önceki çağrılarla eğitilir, sonrakiler üzerinde sınanır; geleceği görerek kendini kandırmaz.
**Senin projelerinde:** Emanet'in konu ve kişi önerisi başarı oranları üç farklı tarihte yeniden ölçüldü ve aynı çıktı; belgeler bu ölçülen değerlerle güncellendi.
**Anahtar:** zaman bazlı, geleceği görmez, yeniden ölçüm

## Ekran ve kapasite

### Playwright: tarayıcıyı programla gezmek
**Nerede:** Python ya da Node betikleri; ysfdurak.com `araclar/guvenlik/zehir_gezgin.py`
**Ne işe yarar:** Gerçek bir tarayıcıyı (Chromium) açıp tıklar, yazar, ekran görüntüsü alır. Kullanıcı gibi gezen testler ve otomatik denetimler için.
**Senin projelerinde:** Zehir gezgini tarayıcı kaydındaki her metne betikli değer koyup uygulamayı gezer; "tetiklenen yok" çıkmalı. Yük testinin ilk katmanı da Playwright'la gerçek tarayıcıları rol senaryolarıyla gezdiriyor.
**Anahtar:** Chromium, tıkla, ekran görüntüsü, zehir gezgini

### Yük testi: 1000 gerçekçi kullanıcı
**Nerede:** ysfdurak.com → Actions → ortak-yuk-testi (her gece 01:07); `HEDEF=<proje> KULLANICI=1000 bash calistir.sh`
**Ne işe yarar:** İki katman: önce 12 gerçek tarayıcı rol senaryolarıyla gezip trafiği HAR dosyasına kaydeder; sonra bu kayıtlar 1000 sanal kullanıcıya dağıtılıp gerçek düşünme süreleriyle oynatılır. Kullanıcılar 300 saniyeye yayılarak gelir (vardiya başı yığılması). Komşu kipinde VPS'teki diğer projeler de aynı anda yüklenir.
**Senin projelerinde:** Kapların işlemci ve bellek kullanımı 5 saniyede bir kaydedilip özet yazılıyor. GitHub'ın makinesi 4 çekirdek, VPS 6 çekirdek olduğu için sonuçlar VPS'e göre kötümser.
**Senaryo:** Yük testinde tek başına hedef sorunsuz, komşu kipinde yanıt süreleri iki katına çıkıyor. Ne anlama gelir? → Proje kendi başına yetiyor ama ortak sunucuda kaynak paylaşımı (işlemci, ortak PostgreSQL) darboğaz. Hangi kabın tepeye vurduğuna bak: bellek sınırı mı, veritabanı bağlantısı mı, işlemci mi.
**Akış:** 12 gerçek tarayıcı rol senaryolarını gezer → trafik HAR dosyasına kaydedilir → 1000 sanal kullanıcıya dağıtılır → 300 saniyeye yayılarak gelirler (vardiya başı) → düşünme süreleriyle oynatılır → p95, hata, bellek ölçülür → komşu kipinde diğer projeler de yükte
**Anahtar:** HAR, 1000 kullanıcı, yayılma, komşu kipi

### İstemci performansı (Lighthouse)
**Nerede:** ysfdurak.com → Actions → istemci-performans; `araclar/istemci/siteler.json`
**Ne işe yarar:** Sayfanın kullanıcının tarayıcısında ne kadar hızlı açıldığını ölçer (yüklenme, etkileşime hazır olma, kayma). Site başına 3 ölçüm alınır.
**Senin projelerinde:** Statik ve Worker sitelerinin yük testi budur; sunucu yükü olmayan sitede darboğaz kullanıcının tarayıcısıdır. Yeni her site `siteler.json`'a eklenir.
**Anahtar:** Lighthouse, 3 ölçüm, siteler.json

### Sağlık kontrolü ve kesinti izleme
**Nerede:** ysfdurak.com → Actions → Sağlık kontrolü (10 dakikada bir)
**Ne işe yarar:** Canlı adresleri yoklar; düşen proje olursa haber verir. Test değil, canlı ortamın nöbetçisi.
**Senin projelerinde:** `scripts/saglik-kontrolu.mjs` çalışıyor; Cloudflare derleme bildirimi de kırmızı derlemede `derleme` issue'su açıyor.
**Anahtar:** 10 dakika, canlı, derleme issue

### Görsel fark testi (ekran görüntüsü karşılaştırma)
**Nerede:** ysfdurak.com → Actions → gorsel-fark (her gün 05:23); `araclar/gorsel/gorsel.py`, liste `araclar/istemci/siteler.json`
**Ne işe yarar:** Sayfanın ilk ekranını bir tarayıcıyla çekip bir önceki çekimle piksel piksel karşılaştırır; değişen pikselleri kırmızıyla gösteren bir fark görüntüsü üretir. Ayrıca iki hatayı görüntüye bakmadan yakalar: telefonda sayfanın ekrandan geniş olması (yatay taşma; hangi öğenin taştığını da söyler) ve konsol hatası.
**Ne zaman:** Arayüz hatası teknik testlerden geçip gözle bulunuyorsa. Birim testi "fonksiyon doğru sonuç veriyor mu" diye sorar; görsel test "ekran hâlâ aynı mı görünüyor" diye sorar.
**Nasıl:**
```bash
pip install playwright pillow && python -m playwright install chromium
python3 araclar/istemci/sec.py araclar/istemci/siteler.json /dev/null 1 > /dev/null   # yayın izleri → sonuc/izler.json
python3 araclar/gorsel/gorsel.py araclar/istemci/siteler.json sonuc/izler.json onceki yeni
python3 araclar/gorsel/test_gorsel.py   # aracın kendi testi: taşan, hata atan, her koşuda değişen sayfa
```
**Alternatifler:** Playwright'ın `toHaveScreenshot` karşılaştırması (her depoda ayrı kurulum ve depoda saklanan referans görüntüler; 30 depo için ağır), Percy/Chromatic gibi ücretli servisler (hesap, ücret, görüntüler başka şirkette). Tek iş akışı bütün canlı siteleri aynı listeden çeker; referans görüntü önbellekte durur, depoya girmez.
**Senin projelerinde:** 28 site × 2 görünüm (390 ve 1280 px). Yeni yayından sonraki değişim bulgu değildir, "gözden geçir" olarak fark görüntüsüyle gelir. Yayın izi (sayfanın HTML'i ve dosyaları) değişmediği hâlde görünüm değişiyorsa bu şüphelidir (dış kaynak, önbellek, bozulan yazı tipi) ve üst üste iki koşuda sürerse bulgudur. Her gün değişen alanlar (tarih, rastgele örnek) `araclar/gorsel/maske.json`'da gizlenir.
**Dikkat:** Telefon taklidinde tarayıcı, taşan içeriği sığdırmak için pencereyi genişletir: `innerWidth` 390 değil 939 olur. Taşma `document.documentElement.clientWidth` ile ölçülür (hata defteri). Animasyonlar kapatılmazsa her çekim farklı çıkar.
**Senaryo:** Fark görüntüsünde bütün metin kırmızı ama yayın değişmemiş. Ne olabilir? → Yazı tipi dosyası yüklenmemiş ve yedek yazı tipine düşülmüş; metin aynı, şekli farklı. Konsolda yazı tipi isteği hatası aranır.
**Anahtar:** fark görüntüsü, yayın izi, yatay taşma, clientWidth, maske, üst üste iki

### Canlıda hata yakalama (tarayıcı hataları)
**Nerede:** `sunucu/olcum/public/olcum.js` (sürüm 5) → `olcum.ysfdurak.com/yonetim` → proje → "Tarayıcı hataları"
**Ne işe yarar:** Kullanıcının ekranında patlayan JavaScript hatasını (`window.onerror`, yakalanmamış Promise reddi) kaydeder; yeni bir hata ilk görüldüğünde telefona haber verir. Testler yalnız denenen yolu kapsar; gerçek kullanıcı denenmemiş yoldan geçer.
**Ne zaman:** Ürün canlıya çıktığı andan itibaren. Bu olmadan hatayı ancak kullanıcı yazarsa öğrenirsin; çoğu kullanıcı yazmaz, çıkar gider.
**Nasıl:** Ölçüm betiği yüklü her projede kendiliğinden çalışır, ek kod gerekmez. Panelde hata satırı: ileti, `dosya:satır:sütun`, ekran, adet, mobil adet, son görülme.
**Alternatifler:** Sentry, Bugsnag gibi hazır servisler (zengin: yığın izi, sürüm, kullanıcı oturumu tekrarı; ama veri başka şirkete gider, gizlilik sayfası ve çerez/aydınlatma yükü büyür, ücretsiz kota sınırlı). Kendi servisimiz yeterince bilgi verir ve kişiye bağlanmaz.
**Senin projelerinde:** Yalnız sitenin ve ölçüm betiğinin (`sunucu/olcum/public/olcum.js`) kendi dosyalarındaki hatalar alınır; eklenti, reklam ve "Script error." atılır, ağ kopması gürültü sayılır. İletideki tırnak içi metin kod adına benzemiyorsa silinir (JSON.parse hatası girilen metni gösterir); e-posta, adres ve uzun sayılar hiç saklanmaz. "veri cihazdan çıkmaz" sözü veren projelerde (Duruş, Sırdaş, Measure Sieve, ShiftFlow) ölçüm de hata kaydı da yoktur.
**Dikkat:** Gizlilik sayfası toplanan veriyi listeler; yeni bir veri türü eklenince sayfa da aynı PR'da güncellenir (bu değişiklikte "Uygulama hataları" maddesi eklendi).
**Senaryo:** Panelde aynı hata 40 kez, hepsi mobil. Ne yaparsın? → Ekran ve satır bilgisiyle telefon görünümünde o ekranı açar, hatayı yerelde yeniden üretir, düzeltir, düzeltmeyi bir testle korur ve hata defterine yazarsın.
**Anahtar:** window.onerror, unhandledrejection, kendi köken, ileti temizliği, ilk görülünce haber

### Geri yükleme provası (yedek gerçekten açılıyor mu?)
**Nerede:** Sunucuda `sudo ysf-prova` (her ayın 1'i 04:17), sonuç `sudo ysf-prova durum`; betik `sunucu/geri-yukleme-provasi.sh`
**Ne işe yarar:** R2'deki en son gece yedeğini geçici, internete kapalı bir PostgreSQL kabına açar; her veritabanındaki her tablonun satır sayısını canlıyla karşılaştırır; açmanın kaç dakika sürdüğünü ölçer. Sonuç telefona gelir.
**Ne zaman:** Yedek alan her sistemde, düzenli olarak. Yedeğin alındığını görmek yetmez: bozuk, eksik ya da şifresi kaybolmuş yedek felaket günü fark edilir.
**Nasıl:**
```bash
bash ~/ysfdurak.com/sunucu/kurulum-prova.sh   # kurulum + ilk prova (bir kez)
sudo ysf-prova --yerel                        # R2 yerine sunucudaki son yedekle
sudo ysf-prova durum                          # son sonuç (tarih, süre, kaç veritabanı/tablo/satır)
bash sunucu/test/geri-yukleme-provasi.test.sh # betiğin testi: gerçek PostgreSQL, sahte docker
```
**Alternatifler:** Yedeği elle ara sıra açmak (unutulur, kanıt kalmaz), yönetilen veritabanı hizmetinin otomatik yedeği (aylık ücret, tek sunucudaki 11 projeyi taşımak gerekir). Aylık otomatik prova ucuz ve kanıt bırakır.
**Senin projelerinde:** Başarısızlık sayılan durumlar: yedek 48 saatten eski (gece yedeği durmuş), gzip bozuk, geri yüklemede SQL hatası, canlıda olan veritabanı ya da tablo yedekte yok, canlıda dolu tablo yedekte boş. Nöbetçi ayrıca gece yedeği 26 saati, prova 35 günü geçerse haber verir: hata veren iş kendini bildirir, hiç çalışmayan iş bildiremez.
**Dikkat:** Prova canlı veritabanına yazmaz; ayrı kapta, `--network none` ile çalışır ve bitince kap ve birimi silinir. Bellek 1 GB ile sınırlıdır.
**Senaryo:** Prova "canlıda dolu, yedekte boş: olcum.public.olay" dedi. Ne olabilir? → Döküm sırasında o tablo kilitliydi ya da döküm yarıda kesildi; gece yedeği kaydına (`/var/log/ysf-yedek.log`) bakılır, yedek elle yeniden alınıp prova `--yerel` ile tekrarlanır.
**Anahtar:** açılamayan yedek yedek değildir, ağsız geçici kap, satır karşılaştırma, felaket süresi, nöbetçi tazelik

### Kaynak denetimi (soru bankaları)
**Nerede:** `node tools/ogrenme-kontrol.mjs`; her depodaki test iş akışı
**Ne işe yarar:** Hâkimiyet sorularındaki her kaynak alıntısının belirtilen dosyada aynen geçip geçmediğine bakar. Kod ya da belge değişip soru eskirse CI kırmızıya döner.
**Senin projelerinde:** Projeler kitabındaki her soru, kart ve dosya eşleştirmesi bu denetimden geçiyor.
**Anahtar:** alıntı aynen, eskiyen soru, CI kırmızı

### Bozma testi (testlerin testi)
**Nerede:** `araclar/bozma/`, projelerde `tests/bozma.json`; her hafta `bozma.yml`
**Ne işe yarar:** Koda bilerek tek bir yanlış yazar ve bütün testleri koşar. Testler kırmızı oluyorsa kural korunuyordur, hepsi yeşilse o kuralı kimse beklemiyordur. Yangın alarmını sınamak gibi: ışığına bakmazsın, duman verirsin. Alandaki adı mutasyon testidir.
**Akış:** Kuralı seç (iznin son günü de izinlidir) → kodda bir kez boz (`<=` yerine `<`) → testleri koş → yeşil kaldıysa tam sınırı deneyen test yaz → kodu geri al
**Senin projelerinde:** Emanet'in 506 testi yeşildi; 50 kural bozulunca 19'unu hiçbir test görmedi (emanet#117, 31 Aralık 2026). Uygulama doğru çalışıyordu, bozulsa haber veren yoktu.
**Dikkat:** Test sayısı güvence değildir. Boşlukların çoğunda test işlevi çağırıyordu ama verisi kuralı zorlamıyordu: "çağrı gönderene dönmez" örneğinde gönderen zaten öteki ekipte değildi.
**Anahtar:** mutasyon testi, kuralı boz, kırmızı bekle, tam sınır değeri, kuralı zorlayan veri

### Örneklem testi
**Nerede:** Proje rehberlerinin test tabloları
**Ne işe yarar:** Her değişiklikte baştan sona tüm senaryoları tekrarlamak yerine riskli noktalardan seçilmiş kısa bir örneklem denenir; otomatik testler geri kalanı korur.
**Senin projelerinde:** İvme rehberinde ilk örneklem testi 27/27 geçti; Measure Sieve rehberinde sürüm tablosu (`npm test` 35/35) aynı mantıkla tutuluyor.
**Anahtar:** seçilmiş örnek, riskli nokta, tablo

## Bilgisayar ve kullanıcı gibi testler

### Windows bilgisayarda yapılan testler
**Nerede:** Kendi Windows bilgisayarın; PowerShell, Görev Zamanlayıcı
**Ne işe yarar:** Sunucuda yapılamayan testler: Power BI Desktop'a bağlanmak, Excel makroları, SQL Server, masaüstü uygulamaları. Uzun süren test zamanlanmış görev olarak kurulur, sonunda rapor açılır.
**Nasıl:**
```powershell
powershell -ExecutionPolicy Bypass -File tools\desktop-e2e-kur.ps1 -Simdi     # Measure Sieve Desktop testi
```
**Senin projelerinde:** Measure Sieve'in Desktop testi oturum açılışından 2 dakika sonra bir kez çalışıp kendini siliyor; Kesit SQL paketi yerel SQL Server 2019'da kurulup kontrol toplamları doğrulandı; Türkçe Excel işlev adları Office dil paketiyle sınandı.
**Dikkat:** Kurum bilgisayarında yapılacak testte gerçek veri kullanılmaz; sentetik veriyle denenir, sonuç kaydı tutulur.
**Akış:** desktop-e2e-kur.ps1 -Simdi → zamanlanmış görev kurulur → oturum açılışından 2 dakika sonra Power BI Desktop açılır → köprü bağlanır, sayılar ölçülür → rapor açılır → görev kendini siler
**Anahtar:** Desktop, Excel, SQL Server, zamanlanmış görev, sentetik veri

### Kullanıcı gibi deneyen ajan
**Nerede:** Pusula `tests/ajan`; yük testinde `AJAN=1`
**Ne işe yarar:** Bir yapay zekâ ajanı uygulamayı farklı kişiliklerle (aceleci, dikkatsiz, kötü niyetli) gerçek bir kullanıcı gibi kullanır, uç durumları dener ve bulguları seviyesiyle yazar. Yük altında koşarsa "çok kullanıcı varken bozulan şeyleri" bulur.
**Dikkat:** Tek gece görülen ve yük kaynaklı olabilecek bulgu yeniden üretilmeden gerçek sayılmaz; iki gece üst üste görülürse gerçek.
**Anahtar:** kişilik, uç durum, yük altında, iki gece kuralı

### Test piramidi
**Nerede:** Test stratejisi
**Ne işe yarar:** Tabanda çok sayıda hızlı birim testi, ortada daha az entegrasyon testi, tepede az sayıda yavaş uçtan uca (tarayıcı) test. Ters piramit (her şeyi tarayıcıyla test etmek) yavaş ve kırılgandır.
**Anahtar:** çok birim, az uçtan uca, hızlı taban

## Bizde gerçekte ne var (Aralık 2026)

Depolardaki `DURUM.md` dosyalarından ve iş akışlarından okunan gerçek sayılar (7 Aralık 2026).

### Hangi projede kaç test var
**Nerede:** Her deponun `DURUM.md`'si ve `.github/workflows/` klasörü
**Ne işe yarar:** Test sayısı tek başına kalite ölçüsü değildir ama hangi projenin ne kadar korunduğunu gösterir. Sayılar her PR'da CI'da çalışır.
**Sayılar:** ShiftFlow = 421; Emanet = 169; Pusula = 119; Sorgu Haritası = 91; Nabız = 49; Kalkan = 44; Arıza Defteri = 35; Nabız Analiz = 34; Zimmet = 32
**Dikkat:** Sorgu Haritası'nda 91 testin hepsi geçerken Store Sales dosyasında 13 yanlış alarm çıktı: testler kurgu veriyle yazılmıştı, gerçek dosyada tablo adı yazılmamış sütun yoktu. Gerçek bir örnek dosyayla bir deneme, en az bir birim testi kadar değerlidir; bulunan hata da hemen regresyon testine dönüştürüldü.
**Anahtar:** test sayısı, DURUM.md, gerçek dosyayla deneme, regresyon testi

### Her depoda aynı iş akışları
**Nerede:** `.github/workflows/`
**Ne işe yarar:** Depolar aynı kalıbı kullanır, böylece bir projede öğrenilen her yerde geçerlidir.
**Ağaç:** Ortak iş akışları
- test.yml / ci.yml / checks.yml: her PR'da testler
- durum.yml: her depoda; DURUM.md'yi günceller
- cf-derleme.yml: Cloudflare'e giden projelerde derleme denetimi
- surum.yml: sürüm paketi (Sorgu Haritası, İvme, Destek)
- windows.yml / masaustu.yml / windows-paket.yml: Windows paketi (ShiftFlow, Video Zaman Etüdü, Duruş, Destek)
- yuk-testi.yml: Pusula'da; ortak gece yük testi ysfdurak.com'dan bütün sunucu projelerine çalışır
- ortak.yml: Sorgu Haritası'nda; Measure Sieve ile ortak Power BI okuyucusunun aynı kaldığını denetler
**Senin projelerinde:** Playwright (tarayıcıyı programla gezen test) Emanet ve Pusula'da var.
**Anahtar:** ortak iş akışı, durum.yml, ortak.yml, yuk-testi.yml, Playwright

