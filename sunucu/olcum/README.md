# Ortak ölçüm ve geri bildirim (olcum.ysfdurak.com)

Tüm uygulamalar için tek bir servis: kaç kişinin denediği, hangi ekranlarda ne kadar vakit geçirildiği, hangi işlemlerin yapıldığı, nereden gelindiği ve kullanıcıların geri bildirimleri. Pusula'daki ilk ölçümden doğdu; 31 Aralık 2026'dan beri Pusula'nın web kullanımı da buradadır.

## Nasıl çalışır?

```
Uygulama (ivme.ysfdurak.com, durus…)                 Sunucu (VPS)
 ┌──────────────────────────────┐   POST /v1/olay    ┌───────────┐   ┌──────────────┐
 │ olcum.js                     │ ─────────────────▶ │ Caddy     │──▶│ olcum (Node) │──▶ PostgreSQL "olcum"
 │  · ekran("new"), olay("x")   │   POST /v1/geri-   │ (HTTPS)   │   │  depo.js     │     (gece R2 yedeği)
 │  · aktif süre sayacı          │   bildirim         └───────────┘   │  yonetim.js  │
 │  · "Geri bildirim" penceresi  │                                    └──────────────┘
 └──────────────────────────────┘                     https://olcum.ysfdurak.com/yonetim (şifreli)
```

1. **Tarayıcı tarafı (`public/olcum.js`):** Uygulama tek bir `<script>` ile yükler ya da (React gibi) kendisi ekler. Kod olayları biriktirir, 20 saniyede bir ve sekme kapanırken toplu gönderir.
2. **Olay türleri:**
   - `oturum:basla`: yeni oturum, kişinin geldiği site (ör. linkedin.com) bu olayla gelir.
   - `ekran`: bir ekran açıldı (görüntülenme sayısı).
   - `sure`: o ekranda geçen **aktif** süre (sekme görünür ve kişi son 60 sn içinde dokunmuş/yazmış/kaydırmış).
   - Etkileşimsiz ziyaret sayılmaz: olaylar ilk gerçek (`isTrusted`) kaydırma, dokunma, tuş ya da fare hareketine kadar bekletilir; hiç etkileşim olmadan sayfa kapanırsa atılır. Tarayıcı kimliğiyle gelen botlar böyle elenir (Aralık 2026: 300 yeni YDS kelime sayfasında 32 ziyaret, 0 sn).
   - Kurulu uygulama (PWA) penceresinden açılan oturumun kaynağı `pwa` olur; panelde "Kurulu uygulama" bölümünde kişi, oturum ve süre ayrıca görünür.
   - Diğer her şey işlemdir (`islem:create`, `analiz_basladi`…). Yalnızca **adı** gelir, içerik gelmez.
3. **Sunucu (`src/uygulama.js`):** Köken (Origin) izinli mi, proje `projeler.json`'da var mı ve olay kendi adresinden mi geliyor diye bakar; IP başına dakikada 120 istekle sınırlar; sonra `depo.js` ile yazar.
4. **Yönetim (`/yonetim`):** Tüm projelerin özeti; proje sayfasında günlük ziyaretçi, huni, ekran süreleri, işlemler, kaynak/cihaz/dil ve geri bildirimler. Geri bildirime durum ("Uygulandı") ve "ne yaptım" notu girilir: sitedeki "geri bildirimden değişikliğe" bölümünün kaynağı budur.
   - Dönemler: **Bugün**, 3, 5, 7, 30, 90, 180 gün. Hepsi takvim günüdür (Türkiye saati): "Bugün" gece 00:00'dan beri, "7 gün" bugün dahil son 7 gün. Kısa dönemler yeni bir yayının etkisini hemen görmek için. "Geri dönen" (iki farklı günde gelen) "Bugün"de doğal olarak 0'dır.
   - **Eski bot kayıtları (Aralık 2026):** İlk etkileşim kuralından önce gelen etkileşimsiz oturumlar (yalnız `oturum:basla` ve `ekran`, ne 1 sn aktif süre ne işlem) servis ilk açılışta bir kez `olay_bot` tablosuna taşınır; sayımdan çıkar ama silinmez. Son olayı 1 saatten yeni oturuma dokunulmaz. Panelde kaç oturum ayrıldığı yazar. Geri almak için: `INSERT INTO olay SELECT * FROM olay_bot; DELETE FROM olay_bot;`. `olay_bot` da 180 günde silinir.

## Cihaz ayrımı

Her oturum **mobil** (ekran 760 px ve altı) ya da **masaüstü** sayılır, paylar 100'e tamamlanır. **Kurulu uygulama** (kaynağı `pwa` olan oturum) ayrı bir pay değildir: kendi cihazının satırı altında gösterilir, ana sayfada kişi sayısı olarak yazılır (`depo.kanallar`, 31 Aralık 2026; öncesinde üçüncü kanaldı ve mobil ile masaüstü payını düşürüyordu).

## Çok sayfalı site (ysfdurak.com, proje "site")

`projeler.json`'da `"site": true` olan projenin sayfasında ek bölümler çıkar (`depo.siteOzeti`):

- **Giriş sayfaları:** oturumun ilk sayfası; oturum sayısı, tek sayfada çıkan oranı, aynı oturumda bir uygulamaya geçen oranı ve en sık kaynak.
- **Sayfa geçişleri:** oturum içinde art arda gezilen sayfa çiftleri (A → B), en sık 20'si.
- **Çıkış sayfaları:** oturumun son sayfası.
- **Uygulamaya geçiş:** sitede bir uygulamaya, GitHub'a ya da LinkedIn'e tıklanınca `gecis:<hedef>` olayı; olayın ekranı tıklanan sayfadır. Huni adımı `*gecis` bütün geçişleri sayar.
- **Site içi arama:** `olcum.ara(kelime, sonuçSayısı)`. Kelime ayrı `arama` tablosuna yazılır; tabloda ziyaretçi ya da oturum kolonu **yoktur**. E-posta, web adresi, 6 ve üzeri rakam içeren metin hiç yazılmaz; kalan kelime küçük harfe çevrilip 40 karakterle sınırlanır (`depo.aramaTerimi`). "Aranıp bulunamayanlar" (en çok 0 sonuç) yeni rehber konusu için kullanılır. 180 gün sonra silinir.

Site dışındaki **bütün projelerde** (1 Ocak 2027'den beri; önce yalnız Kesit) ilk üç bölüm çıkar, ekran adlarıyla: giriş ekranları, ekran geçişleri ve **"Nerede bıraktılar?"** (oturumun son ekranı; örn. `ders:join`). Site arama ve uygulamaya geçiş bölümleri çıkmaz.

Sayfa adları sitede üretilir (`src/layouts/Base.astro`, `olcumSayfa`): rehber `r:<ad>`, İngilizce rehber `g:<ad>`, proje `p:<ad>` / `ep:<ad>`, diğerleri `<dil>:<bölüm>`. Sayfa sırası, sunucunun olayı kaydettiği zamana göredir; ölçüm ilk gerçek etkileşimden sonra başladığı için hiç etkileşim olmadan geçilen sayfa yola girmez.

## Kesit bağlayıcısı (21 Aralık 2026)

Kesit uygulamaları (SQL dışında) ve ~750 ders okuma sayfası ölçüme tek dosyayla bağlanır: `sablonlar/olcum-ders/olcum-ders.js`
(kopyalar `node sablonlar/olcum-ders/uret.mjs <uygulama kökü> <proje>` ile yazılır; aynı betik üretilmiş ders sayfalarına
CSP adresini, etiketi ve alt bilgideki gizlilik bağlantısını ekler). Yalnız `kesit.ysfdurak.com`'da çalışır.

- **Ders okuma sayfası** (`/ders/<ders>/`, Google'dan gelenin indiği yer): `sayfa:<ders>`; "Uygulamada aç" tıklaması `uygulamaya-gecti`.
- **Uygulama** (etikette `data-uygulama`): adresin `#` kısmından `ders:<ders>` ya da ekranın adı; başka Kesit uygulamasına giden bağlantı `gecis:<uygulama>`.
- Huni ders sayfası → uygulamaya geçiş → uygulamada ders. Kurum paketinde bağlayıcı boşaltılır (`statik_paket.py`).

## Hangi derste vakit geçirildi? (24 Aralık 2026)

Beş Kesit uygulamasının panel sayfasında **Ekranlar** tablosu ders ders kişi, görüntülenme ve etkin süre verir. Aynı dersin iki satırı
olabilir: uygulamadaki ders (`ders:<kimlik>`) ve Google'dan gelinen okuma sayfası (`sayfa:<kimlik>`, adının sonunda "(okuma sayfası)").

- **24 Aralık 2026 öncesi Python ve Power BI verisi ders bazında okunmaz.** Bu ikisi adresi `pushState` ile değiştiriyor, bağlayıcı yalnız
  `hashchange` dinliyordu: süre, oturumda ilk açılan derse yazıldı, "tek ekranda çıkan" oranı da şişti. Toplam süre doğrudur.
- **Eski kayıt ayrı satırda (30 Aralık 2026):** `projeler.json` → `dersAyrimi` anından önceki ders kayıtları "Eski ders kayıtları" satırında
  toplanır; hiçbir dersin süresine karışmaz. Aynı okunur adı taşıyan menü ekranları (`ana` ve `home`) tek satırdır. Huni adımının üçüncü öğesi
  `"yan"` ise adım huninin altında ayrı giriş yolu olarak durur. Test: `test/ekran-satirlari.test.js`.
- **Okunur adlar** `ders-adlari.json`'dadır; elle yazılmaz, `python3 araclar/portfoy/ders_adlari.py --depolar <klonlar>` uygulamalardan üretir.
  Haftalık güvenlik taraması eski adı ve şablondan farklı `olcum-ders.js` kopyasını bulgu yapar.
- **Açılış kaydı (olcum.js 14):** dokunmadan başka sekmeye geçilince bekleyen kayıt artık silinmez, ulaşmayan paket yeniden denenir, sekme
  gizlenirken son saniyeler de sayılır. Panel, süresi olup açılışı olmayan oturumu (açılışı dönemden önce kalmış) bir görüntülenme sayar;
  huni, ekran, cihaz ve giriş bölümleri aynı dönemi ve aynı oturumları kullanır. Kaynağı bilinmeyen oturum "bilinmiyor" yazılır.
- **Odaksız pencere (olcum.js 15, 30 Aralık 2026):** fare hareketi yalnız pencere odaktayken etkileşim sayılır. Öncesinde yanda açık duran
  pencerenin (çoğunlukla kurulu uygulama) üstünden geçen fare süreyi sürdürüyordu; 30 Aralık ve öncesinin masaüstü süreleri fazla olabilir.
- **Duran imleç (olcum.js 16):** tarayıcının kendi ürettiği, yeri değişmeyen fare hareketi etkileşim sayılmaz. Öncesinde hiç dokunulmayan
  masaüstü ziyaretlerinin küçük bir kısmı (denemede 130'da 4) kişi olarak kaydedilebiliyordu.
- **Testler:** `test/tutarli-panel.test.js`, `test/tarayici_acilis_test.py`, `sablonlar/olcum-ders/uret.test.mjs`.

## Pusula ortak ölçümde (31 Aralık 2026)

Pusula ziyaretçiyi kendi sunucusunda sayıyordu: demo isteği ulaşınca kişi yazılıyordu. Panelde "3 ziyaretçi" göründü ama hiçbir ekran, işlem ya da
süre yoktu; sayfayı çalıştırmayan robot da aynı kaydı bırakıyor. Artık web kullanımı öteki uygulamalarla aynı kuralla (ilk gerçek etkileşim) sayılır.
Ortak servis tarayıcıdan geçmeyen Claude (MCP) kullanımını göremez; o ve geri bildirim `ek` ile okunur (`src/ek.js`), ziyaretçi sayısına katılmaz.
31 Aralık öncesi Pusula ziyaretleri panelde yoktur.

## Ziyaretler: kim nereyi gezdi? (31 Aralık 2026)

Ekranlar tablosu herkesin toplamıdır; iki kişinin gezdiği yerler tek kişinin yolu gibi okunabiliyordu. Proje sayfasındaki **Ziyaretler** bölümü
dönemin son 40 oturumunu ayrı satırda verir: başlama saati, "Kişi N", cihaz, kurulu uygulama mı, kaynak (1 Ocak 2027; "Nereden geldiler" tablosuyla aynı adlar), süre ve sırayla açılan ekranlar (`depo.ziyaretler`).
"Kişi N" yalnız o sayfadaki sıradır; ziyaretçi ve oturum kimliği HTML'e de JSON'a da yazılmaz. Yeni veri toplanmaz, var olan kayıt oturuma göre dizilir.
Kimliği adreste değişen ekran (`lab-toplam`) `projeler.json`'da `"lab-*"` ile adlandırılır ve tek satırda toplanır. Testler: `test/ziyaretler.test.js`.

## Özet: kaynak × cihaz (1 Ocak 2027)

Proje sayfasının başındaki tablo "nereden, hangi cihazla geldiler, kaldılar mı?" sorusunu cevaplar: kişi, ziyaret, 2. ekrana geçen ve 3 dakikadan
uzun süren ziyaret (`depo.siteOzeti` → `kaynakCihaz`). Kişi **ilk** geldiği kaynağa yazılır; uygulamayı kuranın sonraki `pwa` ziyaretleri onu getiren
kaynaktan düşmez. Dönemin bütün ziyaretlerini kapsar (Ziyaretler listesi son 40'tır). Ekran geçişlerinde **Kişi** sütunu, tek kişinin gidip gelmesini ayırır.

## Sonuç kayıtları (1 Ocak 2027)

Süre tek başına öğrenme ya da iş demek değildir (açık unutulan sekme de süre yazar). Bu yüzden sonuç da sayılır, içerik gitmez:

- **Kesit (beş uygulama):** `alistirma-cozdu` ve `ders-bitti:<ders>`. Uygulama `kesit-ilerleme` olayını yayar, `olcum-ders.js` dinler; SQL kendi bağlayıcısıyla gönderir.
- **Kalkan, Zimmet:** istek başarıyla bitince `islem:<ad>`; yol listesi `web/app.js` → `OLCUM_ISLEM`, sunucudaki uçlarla testte karşılaştırılır.
- **Arıza Defteri:** pano süzgeci, ekipman inceleme, bulgu, tanım. Arıza açma ve kapatma arayüzde yoktur; Nabız'dan gelir ve orada sayılır.

## Uygulamayı kuranlar (olcum.js 16, 30 Aralık 2026)

Kurulabilen uygulamada (PWA) kişi kurulumu bitirince `pwa:kuruldu` olayı gider (tarayıcının `appinstalled` olayı, sayfada bir kez).
Proje sayfasında "Uygulamayı cihazına kurdu" işlemi, ana sayfada "N yeni kurulum"; kurulu uygulamayı açanlar "N kişi kurulu uygulamadan" olarak görünür; huninin "Bir işlem yaptı" adımına girmez.
Safari (iPhone, Mac) ve Firefox bu olayı üretmez: orada yalnız kurulu uygulamanın açılışı (kaynak `pwa`) görünür. Kaldırma ölçülemez.
Ölçümsüz "söz" projelerinde sayılmaz. Testler: `test/pwa-kurulum.test.js`, `test/tarayici_indirme_test.py`.

## İndirmeye gidenler (olcum.js 11, 19 Aralık 2026)

GitHub'ın indirme sayacı (Release dosyası, ghcr imajı) bizim doğrulama indirmelerimizi ve botları da sayar; "organik" sayının
ne kadarının gerçek olduğu oradan anlaşılmaz (`araclar/istatistik/`). Bu yüzden `olcum.js` indirme bağlantısına tıklamayı
kendiliğinden sayar, uygulamanın bir şey eklemesi gerekmez:

- **Ne sayılır:** `github.com/ysfdurak/<depo>/releases…` (sürüm sayfası ya da dosya) → `indir:<depo>`; sayfanın kendi
  indirme bağlantısı (`download` niteliği ya da `.exe .msi .zip .vsix .xlsm .xlam .apk .dmg .appimage .tar.gz`) →
  `indir:<proje>`. Kaynak koduna, başka hesabın deposuna ve sıradan bağlantıya tıklama sayılmaz. Dosya adı gitmez.
- **Kayıp olmaz:** tıklama gerçek etkileşim sayılır ve kuyruk hemen (beacon ile) gönderilir; sayfa GitHub'a geçse de olay ulaşır.
- **Panel:** ana sayfada "İndirmeye gidenler": depo başına kişi, tıklama, hangi projeden (sayfadan) ve oturumun kaynağı
  (google.com, linkedin.com, doğrudan). JSON: `/yonetim/indirme.json?gun=30`. Huni "Bir işlem yaptı" adımına girmez.
- **Kapsamayanlar:** ölçümsüz "söz" projelerinin kendi sayfaları (Duruş, Sırdaş, Measure Sieve, ShiftFlow, Sorgu Haritası,
  Kıyas…) ve GitHub'a doğrudan ya da GitHub aramasından gelenler. Bu projelerin indirmesi sitedeki proje sayfasından sayılır.
  GitHub sayacıyla bu sayının farkı, o yollardan gelen indirme artı bizim ve botların indirmesidir.
- **Testler:** `test/indirme.test.js`, `test/tarayici_indirme_test.py` (gerçek Chromium).

## Otomatik ziyaretler (8 Aralık 2026 güncellemesi)

Tarayıcıdaki (`public/olcum.js` → `OTOMASYON`) ve sunucudaki (`src/uygulama.js` → `OTOMASYON`) otomatik araç listesi **birebir aynıdır**; test farklılaşmayı yakalar. Liste adında "bot" geçmeyen araçları da içerir: Search Console'un "dizine eklenmesini iste" ve "canlı URL'yi test et" denetimi (`Google-InspectionTool`) sayfayı telefon ve masaüstünde açıp etkileşim üretir; 8 Aralık'ta 26 sahte ziyaret ve sıfır süre yazmıştı. Search Console'dan istek gönderilen gün ziyaret sayıları buna göre okunur.

## Geri bildirim haberi (15 Aralık 2026)

Görüş gelince kaydedilmekle kalmaz, haber de gider: "Yeni geri bildirim · Kalkan (İSG) · 4/5 · ekran: Masam · cevap bekliyor".

- **Kapsam:** ortak `olcum.js` düğmesini kullanan bütün projeler ve site; kendi kaydını tutan Pusula iç ağdan `POST /ic/geri-bildirim-haberi` ile haber ister (anahtar: `PUSULA_ISTATISTIK_ANAHTARI`; Caddy `/ic/*` yolunu dışarıya 404 verir). "Veri cihazdan çıkmaz" projelerinde görüş zaten ziyaretçinin kendi e-postasıyla ya da GitHub'dan gelir. Kurum kurulumlarının görüşleri buraya gelmez.
- **Kanal:** `KURULUM_HABER_URL` (ntfy) ve/veya e-posta (`src/haber.js`). ntfy adresi boşsa `kurulum-olcum.sh` nöbetçinin konusunu yazar ve her kurulumda bir deneme haberi gönderir. Elle: `sudo docker exec olcum node src/haber-dene.js`.
- **Haberde ne yok:** görüşün metni ve e-posta adresi (ntfy dış servis). İkisi yönetim sayfasında.
- **Sınır:** günde 20 haber, hata haberlerinden ayrı; sonuncusu sınırın dolduğunu söyler. Otomatik tarayıcı görüşü haber vermez. Kayıt sınırdan etkilenmez.
- **Testler:** `test/geri-bildirim-haberi.test.js`, `sunucu/test/kurulum-olcum.test.sh`.

## Sabah özeti (23 Aralık 2026)

Her sabah 08:00'de (Türkiye saati) dünün sayıları telefona gelir; bildirime dokununca panel açılır:

```
Dün siteye 12 kişi geldi (önceki 7 gün ort. 8,4) · 23 Aralık Çarşamba
En çok açılan: tr:rehber:reba-nasil-hesaplanir (5 kişi)
Uygulamalar: Pusula 3 (ort. 1,1), Kıvılcım 2 (ort. 0,7)
```

- **Kod:** `src/gunluk.js`; kanal geri bildirim haberiyle aynı (`KURULUM_HABER_URL`). Kapatmak: `.env` içinde `GUNLUK_OZET=0`.
- **Kimse gelmese de gider.** Özet gelmediyse servis ya da kanal bozuktur. Ölçüm testi durmuşsa özet bunu ayrıca söyler.
- **Toplam kişi yok:** tarayıcı kimliği her alt alan adında ayrı; toplam aynı kişiyi birkaç kez sayardı.
- **Bir kez gider:** gönderilen gün `ayar` tablosunda durur, yeniden başlatma tekrar göndermez. Gönderilemezse 12:00'ye kadar 5 dakikada bir denenir.
- **Şimdi görmek:** `sudo docker exec olcum node src/gunluk-dene.js` (yalnız gösterir), `--gonder` ile telefona da yollar.
- **Test:** `test/gunluk.test.js`.

## Tarayıcı hataları (Aralık 2026)

Kullanıcının ekranında patlayan JavaScript hatası artık sessiz kalmıyor. `olcum.js` (sürüm 5) pencerenin `error` ve `unhandledrejection` olaylarını dinler ve hatayı `hata` olayı olarak gönderir: `{ a: 'hata', s: ekran, m: ileti, f: 'app.js:120:5' }`.

- **Ne alınmaz:** başka kökenden dosyaların hataları (tarayıcı eklentisi, reklam, "Script error."), ağ kopması (`Failed to fetch`, `AbortError`) ve `ResizeObserver loop` gürültüsü. Bir sayfadan en çok 5 farklı hata gider; aynı hata bir kez.
- **Saklama:** `hata` tablosu (proje, ekran, ileti, dosya:satır:sütun, cihaz, imza); ziyaretçi ya da oturum kolonu **yok**. Olay tablosuna ayrıca iletisiz bir `hata` olayı yazılır; "kaç kişi hatayla karşılaştı" buradan sayılır. 180 günde silinir.
- **İleti temizliği (`depo.hataMetni`):** tırnak içindeki metin yalnız kod adına benziyorsa kalır (`'kayitlar'`), değilse `"…"` olur (JSON.parse hatası girilen metni gösterir); e-posta, adres ve 3+ basamaklı sayı silinir; 160 karakter.
- **Haber:** bir projede daha önce görülmemiş hata (aynı ileti + dosya:satır) ilk kez gelince `KURULUM_HABER_URL` (ntfy) ve e-posta kanalına kısa haber gider; günde en çok 10.
- **Panel:** ana tabloda "Hata" sütunu (farklı ileti sayısı), proje sayfasında "Tarayıcı hataları" bölümü.
- **Kapsamayanlar:** ölçümsüz "söz" projeleri (Duruş, Sırdaş, Measure Sieve, ShiftFlow); `olcum.js` yüklenmeden önce olan hata.
- **Testler:** `test/hata.test.js` (temizlik, saklama, haber, panel) ve `test/tarayici_hata_test.py` (gerçek Chromium: kendi hatası gider; eklenti, başka site ve ağ gürültüsü gitmez; 5 sınırı).

## Gizlilik kararları (neden böyle?)

| Karar | Neden |
|---|---|
| Google Analytics yok, kendi servisimiz | Üçüncü taraf çerez ve çerez onayı gerekmez, veri başka şirkete gitmez |
| Çerez yok; tarayıcıda rastgele kimlik, sunucuda bir kez daha karıştırılır (HMAC) | Aynı kişinin geri dönüşü sayılır ama veritabanından kim olduğu çıkarılamaz |
| Ölçüm kapalıyken (DNT, GPC, `?olcum=kapat`) tarayıcıya kimlik yazılmaz; kapatınca var olan kimlik ve o kimliğin geçmiş ziyaret kayıtları silinir (`/v1/unut`). Geri bildirim kimliksiz gider, her kayıt tek kullanımlık takma ad alır ve huniye girmez | Kapalı demek gerçekten kapalı: tarayıcıda izlenebilir bir iz kalmaz (denetim D09) |
| IP adresi saklanmaz | Yalnızca hız sınırları için bellekte sayılır (olay: 1 dk, geri bildirim: 10 dk, hatalı giriş: 15 dk) |
| İçerik yok | "Öneri gönderdi" yazılır, önerinin metni yazılmaz. Duruş ve Zaman Etüdü'nde video hiçbir zaman gönderilmez |
| Tarayıcı hatasının iletisi | Kişiye bağlanmadan, içindeki kullanıcı metni silinerek saklanır; amaç hatayı kullanıcı yazmadan görmek |
| Tek istisna: site içi arama kelimesi | Ziyaretçiye bağlanmadan, kişisel veri gibi görünen metin elenerek saklanır; amaç aranıp bulunamayan konuyu görmek |
| Do Not Track / Global Privacy Control açıksa ölçüm yok | Kişinin tarayıcıdaki tercihine uyulur; geri bildirim yine çalışır |
| Geri bildirimde e-posta yalnızca "bana dönebilirsiniz" işaretlenirse | Varsayılan anonimdir |
| 180 gün sonra silinir (`SAKLAMA_GUN`) | Veri süresiz tutulmaz |
| Yalnızca vitrin demolarında açık | Şirket kurulumlarında servis hiç yüklenmez, çalışan takibi yapılmaz |

**Kendi denemelerin sayılmasın:** [ysfdurak.com/tr/gizlilik](https://ysfdurak.com/tr/gizlilik/) sayfasındaki **Ölçümü kapat** düğmesine bas ya da herhangi bir ysfdurak.com adresinin sonuna `?olcum=kapat` ekleyip bir kez aç. Ayar üst alan adı çerezine yazılır, bütün ysfdurak.com projelerinde geçerlidir; `?olcum=ac` geri açar. Her tarayıcı ve cihaz için ayrı yapılır. Kapatınca o tarayıcının **geçmiş ziyaret kayıtları da silinir** (`/v1/unut`): kimlik her alan adında ayrı durduğu için silme, o alan adına kapalıyken ilk girişte yapılır. Geri bildirimler silinmez. Kıvılcım (ysfdurak.github.io) ayrı alan adında olduğu için orada ayrıca `?olcum=kapat` gerekir.

**Kalıcılık (olcum.js 8, 9 Aralık 2026):** 30 Kasım'dan önce yapılan `?olcum=kapat` yalnız o alt alanın localStorage'ında kalıyordu; betik eski bayrağı görünce ortak çereze taşır. Chrome çerez ömrünü 400 günle sınırladığı için kapalı tarayıcıda çerez her ziyarette tazelenir. `olcum.durum()` bu tarayıcıdaki durumu verir (`acik`, `kapali`, `dnt`, `otomatik`). Koruma: `test/tarayici_kapatma_test.py` (site kontrolü iş akışı).

## Yeni bir projeyi bağlamak

1. `projeler.json` dosyasına bir kayıt ekle: `ad`, `adres` (uygulamanın kökeni), isteğe bağlı `huni`, `ekranlar`, `olaylar`.
2. Uygulamaya ekle:
   ```html
   <script src="https://olcum.ysfdurak.com/olcum.js" data-proje="durus" data-ekran="otomatik" defer></script>
   ```
   - `data-ekran="otomatik"`: adres ya da `#` değiştikçe ekran kendiliğinden sayılır. Tek sayfalı uygulamada bunun yerine `olcum.ekran("ad")` çağrılır.
   - `data-dugme="yok"`: köşedeki "Geri bildirim" düğmesi çıkmaz; uygulama kendi menüsünden `olcum.geriBildirimAc()` çağırır.
   - `data-konum="sol"`: düğme sol altta durur.
   - Dil `<html lang>` ya da `data-dil` ile seçilir (tr/en).
3. Sunucuda `bash ~/ysfdurak.com/sunucu/kurulum-olcum.sh` (projeler.json değiştiği için yeniden derlenir).

## Kurulum

1. Cloudflare DNS: `olcum` için A kaydı, sunucu IP'si, proxy açık.
2. `ssh ysf` → `bash ~/ysfdurak.com/sunucu/kurulum-olcum.sh`. Betik veritabanını açar, yönetim şifresini üretip bir kez gösterir.

## Test

```bash
cd sunucu/olcum && npm install && npm test
```
Testler gerçek PostgreSQL yerine aynı SQL'i çalıştıran PGlite kullanır: köken ve proje denetimi, ham kimliğin saklanmaması, geri bildirim doğrulaması, şifreli yönetim, hatalı giriş sınırı, CSRF (Origin'siz, `Origin: null`, çapraz site) ve dış yönlendirme koruması, özet hesapları, saklama süresi, olay ve geri bildirim hız sınırları.

## Güvenlik

| Tehdit | Önlem |
|---|---|
| Sahte IP ile hız sınırını atlatma | Caddy (`import uygulama`) `CF-Connecting-IP`'ye yalnızca Cloudflare'den gelen istekte güvenir, servise her zaman doğrulanmış IP'yi iletir |
| Olay seli | IP başına dakikada 120 istek, istekte en çok 50 olay, gövde en çok 16 KB |
| Geri bildirim spam'i | IP başına 10 dakikada 10 geri bildirim (olay sınırından ayrı) |
| Yönetim şifresine deneme-yanılma | IP başına 15 dakikada 10 hatalı giriş; sonra o IP 15 dakika bekler (doğru şifre de) |
| Başka siteden form gönderimi (CSRF) | Basic Auth bilgisi başka siteden gelen isteğe de eklendiği için durum kaydı yalnızca Origin'i bizim adresimiz olan, `Sec-Fetch-Site` başka site demeyen istekte kabul edilir. Yönetim sayfası `Referrer-Policy: same-origin` gönderir; `no-referrer` olsa tarayıcı kendi formumuzda `Origin: null` yollardı |
| Yönetim sayfasında betik (XSS) | Tüm metin kaçışlanır; CSP `default-src 'none'` betiği tamamen kapatır; çerçeveye alınamaz |
| Dış adrese yönlendirme | Kayıttan sonra yalnızca `/yonetim` altına dönülür |
| SQL enjeksiyonu | Tüm sorgular parametreli |

## Mülakatta sorulabilecekler

- **Neden Google Analytics değil?** Çerez onayı ve veri paylaşımı gerektirir; ayrıca uygulama içi olayları (ör. "öneri gönderdi") ve geri bildirimi aynı yerde tutmak istedim.
- **Aynı kişiyi nasıl tanıyorsun, bu kişisel veri değil mi?** Tarayıcı rastgele bir kimlik üretir, sunucu bunu gizli bir anahtarla karıştırır. Kimlik kişiyle eşleştirilemez; yine de takma ad olduğu için gizlilik sayfasında açıklanır ve 180 günde silinir.
- **Süreyi nasıl ölçüyorsun?** Sekme açık kalınca süre şişer; bu yüzden yalnızca sekme görünürken ve son 60 saniyede etkileşim varken sayıyorum.
- **Botları nasıl ayırıyorsun?** Kullanıcı kimliği (user agent) bot diyenleri zaten ayırıyordum; ama gerçek tarayıcı kimliğiyle gelip sayfayı yalnız açan tarayıcılar ziyaret sayısını şişirip ortalama süreyi sıfıra çekti. Çözüm: ilk gerçek etkileşime kadar hiçbir olay gönderilmiyor. Bedeli: sayfayı açıp hiç dokunmadan okuyan nadir kişi de sayılmıyor. Eski kayıtlar aynı kuralla bir kez ayrıldı; silinmedi, ayrı tabloya taşındı (geri alınabilir).
- **Yönetim sayfasını nasıl korudun?** HTTPS üzerinde Basic Auth, hatalı girişe IP başına sınır, CSRF denetimi ve betiği tamamen kapatan CSP. İlk sürümde `Referrer-Policy: no-referrer` yüzünden tarayıcı kendi formumda `Origin: null` gönderiyordu ve kayıt çalışmıyordu; tarayıcıyla uçtan uca denerken bulundu, `same-origin` ile düzeldi.
- **Biri sahte olay gönderirse?** Köken ve proje-adres eşleşmesi, IP başına hız sınırı ve istek boyutu sınırı var. Tarayıcıdan gelen veri her zaman taklit edilebileceği için bu sayılar "kanıt" değil "eğilim" olarak okunmalı.
- **Neden vitrin demolarında açık, şirket kurulumunda kapalı?** Amaç ürünü geliştirmek; çalışanları izlemek değil.

**Kapsam kararı:** her deponun ölçülüp ölçülmeyeceği `kapsam.json`'da (ölçülen / "veri dışarı gitmez" sözü / diğer). Haftalık güvenlik taraması (`araclar/guvenlik/tara.py`) bunu denetler: listede olmayan yeni depo, yükleyicisi ya da `projeler.json` kaydı eksik ölçülen proje ve ölçüm adresi geçen söz verilmiş proje bulgu olarak çıkar.

## Bağlı projeler (25 Kasım 2026)

| Proje | Adres | Nasıl bağlı |
| --- | --- | --- |
| İvme / İvme EN | ivme.ysfdurak.com, ivme-en.ysfdurak.com | `app/olcum.ts`; yalnız `IVME_VITRIN=1` iken, CSP de yalnız o zaman açılır |
| Diyalog Atölyesi | diyalog.ysfdurak.com | `web/olcum.js` yükleyicisi, yalnız bu adreste |
| Video İş Etüdü (tarayıcı) | zaman-etudu.ysfdurak.com | `Web/js/olcum.js`, yalnız bu adreste |
| Kıvılcım | kivilcim.ysfdurak.com | `olcum.js`; `navigate()` geçişleri ekran olarak bildirilir |
| Aday Atölyesi | aday.ysfdurak.com | `web/olcum.js`, yalnız bu adreste; ekran = `#` sonrasının ilk parçası; düğme yerine menüde ve altbilgide "Geri bildirim ver" bağlantısı |
| Destek Merkezi (demo) | destek.ysfdurak.com | Sunucu `public/olcum.js`'i yalnız `DEMO_MODE` iken sayfaya ekler ve CSP'yi o zaman açar; ekran = uygulamanın `page` değeri |
| Emanet + Usta | emanet.ysfdurak.com | `web/app.js` başında yükleyici, yalnız bu adreste; ekran = sayfa adı (`git()` içinden `olc("ekran", sayfa)`) |
| Arıza Defteri | ariza.ysfdurak.com | `web/app.js` başında yükleyici, yalnız bu adreste; tek ekran `pano` |
| Kesit SQL | kesit.ysfdurak.com/sql/ | `index.html` › `olInit` yalnız bu alan adında, `config.js` › `olcum`; ekran = `ders:<kimlik>`, `yol:`, `pratik:`, `arena:` ya da görünüm adı; işlem = `ders-bitti:<kimlik>`, `seviye-testi:<seviye>`. Sorgu, cevap ve ilerleme gitmez. Huni adımları önekle sayılır (`ekran:ders:*`, 21 Aralık 2026). Öteki Kesit uygulamaları sırayla bağlanıyor |
| Nabız (TPM) | nabiz.ysfdurak.com | `web/app.js`; ekran = adresin ilk parçası (`#/e/F-03` → `e`), işlem = POST yolunun sabit parçaları (`islem:etiket_kapat`); kimlik ve ekipman kodu gitmez |
| Bütçe Sapması (tarayıcı demosu) | butce.ysfdurak.com/demo | `demo/olcum.js`, yalnız resmî demo adresinde; `data-page` tıklamaları ekran, rapor üretimi `islem:rapor_uret`. Masaüstü arayüz dosyasına dokunulmadı |
| İngilizce Atölyesi | ingilizce-atolyesi.ysfdurak.com | `olcum.js` (eski GA sarmalayıcısının yerine), yalnız bu adreste; `dkScreen(bölüm)` ile yalnız bölüm adı. Çerez ve izin penceresi yok |
| Pusula | pusula.ysfdurak.com | Sunucu, yalnız bu adreste ve demo kipinde sayfaya `<meta name="olcum">` yazar ve CSP'yi açar; `src/lib/olcum.js` yükler. Ekran = giriş ekranı (`giris`) ya da uygulamanın ekranı, işlem = sunucunun kayıt yanıtında döndürdüğü tür (`is:created`). Yönetici alanı ve şirket kurulumu ölçülmez. **Ek özet:** Claude kullanımı ve geri bildirim Pusula'da durur, panel iç ağdan okur (`projeler.json` → `ek`, `GET http://pusula:8080/ic/istatistik.json`, anahtar `PUSULA_ISTATISTIK_ANAHTARI` ↔ Pusula `ISTATISTIK_OKUMA_ANAHTARI`, `kurulum-olcum.sh` üretir). Caddy `/ic/*` yolunu dışarıya kapatır |

Bilerek bağlanmayanlar: **Sırdaş**, **Duruş**, **Measure Sieve** ve **ShiftFlow** "dosya/veri cihazından çıkmaz" sözü verir (Measure Sieve ve ShiftFlow ayrıca "analitik yok", "dış adrese istek yok" der; ShiftFlow'un uçtan uca testi dış isteği hata sayar); dış adrese bağlantı bu sözü zayıflatır. **İngilizce Atölyesi**'nin kendi izinli ölçümü var. Kesit uygulamaları "dış bağımlılık yok" ilkesiyle yayımlanıyor; eklenmesi ayrı karar.

Yeni bir proje bağlamak: `projeler.json`'a ad ve adres ekle; projede yalnız resmî adreste çalışan küçük bir yükleyici koy (`location.hostname` denetimi), CSP'de `script-src` ve `connect-src`'ye `https://olcum.ysfdurak.com` ekle. Betik stillerini `adoptedStyleSheets` ile verdiği için `style-src 'unsafe-inline'` gerekmez.

## Geri bildirim penceresi erişilebilirliği (olcum.js 2, 23 Kasım 2026)

- Puan tek seçimli **radyo grubu**dur (`role=radiogroup`, her yıldız `role=radio` + `aria-checked`); ekran okuyucu "3 yıldız (3/5), seçili" der. Ok tuşları, Home/End ile değişir; sekme tuşuyla grupta tek durak vardır.
- Seçim yalnız renkle gösterilmez: dolu ★ / boş ☆ biçimi ve yanında "3/5" yazısı. Renklerin zemine kontrastı en az 3:1 (açık temada seçili 5,9:1, boş 4,8:1; koyu temada 9,4:1 ve 5,4:1). Önceki gri/altın renkler beyaz zeminde 1,6:1 ve 2,2:1 idi (denetim D08).
