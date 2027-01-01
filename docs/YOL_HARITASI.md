# Portföy kalite yol haritası (18 Aralık 2026)

Bütün projelerde "temel taş" eksiklerini kapatma planı. Yük testi ve yetkilendirme sonradan fark edilince
"başka neyi atladık?" sorusuyla başladı. **Kör test sohbetleri işe bu dosyayı okuyarak başlar**, bulguları
hata defterine (`docs/ogrenme/kitapcik/hata-defteri/`) ve buradaki proje tablosuna işler.

## Aşamalar

| # | Aşama | Kim | Durum |
|---|---|---|---|
| 0 | Acil güvenlik kontrolü | Claude + Yusuf | ✓ 18 Aralık 2026 |
| 1 | Kör test, proje proje | Yusuf (+ Claude'un "bunu da denemedik" testleri) | Sırada |
| — | Kurum kiti standardı (kör testle paralel, aşağıda) | Claude | Sırada |
| — | **Ortak çatı** (19 Aralık 2026 kararı, kör testle paralel, aşağıda; eski aşama 3'teki "ortak çekirdek" öne alındı) | Claude | Paket 1–5 projelerde; 6 (rol, yetki) hazır, projelere takılması konuşulacak |
| — | **Alan haritası**: proje × alan, son bakış (`python3 tools/alan-haritasi.py` üretir; güncel hâli Site kontrolü koşusunun özetinde); sıradaki alanı boş hücreler belirler | Claude | Sürekli |
| 2+ | Karar oturumu, envanter, temel eksikler, doğruluk, düzenli işleyiş: "Kör testlerden sonra" bölümü (24 Aralık 2026'da yeniden sıralandı) | Birlikte | Kör testten sonra |

Yeni aşamaya geçmeden önce birlikte konuşulur.

## Sürüm düzeni (24 Aralık 2026 kararı)

**Neden:** 23–24 Aralık'ta hata defterine 285 kayıt girdi; 268'ini Claude, 12'sini Yusuf buldu, 190'ı orta ya da düşüktü. 18 Aralık'tan beri yalnız site deposunda 205 PR birleşti. Bu hızda kör test edilen program testin altında değişiyor. Bulmak sürer; **bulmak ile yayınlamak ayrılır**.

**Her bulgu üç kutudan birine girer:**

| Kutu | Ne girer | Ne zaman çıkar |
|---|---|---|
| **Acil** | Yanlış sayı ya da sonuç gösterme, veri kaybı, güvenlik ve sızıntı, işin hiç yapılamaması | Beklemez, tek başına çıkar |
| **Sıradaki sürüm** | Öteki hatalar, görünüm, metin, küçük iyileştirme | Projenin tek taslak PR'ında birikir, sırası gelince hepsi birlikte |
| **Fikir** | Yeni özellik, radar önerisi, "şu da olsa" | Projenin deposunda `fikir` etiketli issue; aylık turda konuşulur |

Bir bulgunun sonucu yanlış gösterip göstermediğinden emin olunamıyorsa acil sayılır.

**Yanlış veri riski olan projeler:** Kıyas, Bütçe Sapması, ShiftFlow, Otopano, Ölçü Eleği, Sorgu Haritası, Duruş, Zaman Etüdü, Termin Olasılığı, Teşvik Laboratuvarı, WDL, Sorter Studio, Nabız Analiz, Sırdaş (sızıntı); ayrıca İvme'nin kazanç ve Kalkan'ın risk puanı ekranları. Bunlarda sonucu etkileyen her bulgu ciddiyeti ne yazılırsa yazılsın acildir. Aynı projedeki görünüm ve metin düzeltmesi bekler.

**Taslak PR:** Proje başına bir tane, adı "Sıradaki sürüm". Taslak (draft) açılır; bekleyen PR uyarısı taslakları saymaz. Yeni düzeltme aynı dala eklenir, ikinci PR açılmaz. Birleştirmek yayınlamaktır (sunucudaki projeler birleşince kendiliğinden kurulur), bu yüzden sırası gelmeden birleştirilmez.

**Türdeş düzeltme:** Aynı hata öteki projelerde yine aynı işte aranır ve düzeltilir. Acilse hepsinde hemen çıkar; değilse her projenin taslak PR'ına girer.

**Hata defteri değişmedi:** Kayıt bulunduğu an yazılır, bekletilmez.

**Kural sıkılaşınca önce taban taraması (25 Aralık 2026):** Gece bütün projelerde koşan ortak bir kural (ortak yük testi, ajan, senaryo duman, görsel fark, istemci performansı) keskinleşince önce o dalla bütün hedeflerde bir kez koşar; `pr.sh birlestir` bu koşu yeşil değilse durur (`taban_kapisi`, dosya listesi `araclar/portfoy/taban.py`). Çıkan eski sorun ya düzeltilir ya da sahibi (düzeltecek PR ya da issue) ve en çok 7 günlük son tarihiyle `araclar/portfoy/taban-borcu.json`'a yazılır. Gece özeti onu "BORÇ (bilinen)" diye ayrı gösterir, kırmızıyı yalnız yeni bulgu yapar; son tarih geçince bulgu yine kırmızıdır. Neden: 24 Aralık'ta iki kural PR'ı (#666, #672) birleşti, aylardır süren sorunlar aynı gece bir anda kırmızıya döndü ve sabah her şey bozulmuş gibi göründü.

**Çıkış zamanı:**
- **Kör testler sürerken:** Taslak PR, projenin kör test sırası gelince turdan hemen önce birleşir. Tur boyunca programa yalnız acil düzeltme girer; turun bulguları kapanışta tek sürüm olur. Sırası gelmeyen projeden yalnız acil sürüm çıkar.
- **Kör testlerden sonra:** Aşağıdaki "Kör testlerden sonra" bölümündeki sınıfa göre.

## Kör testlerden sonra (24 Aralık 2026 planı)

Eski sıra önce bütün projeleri ölçüyordu. Karar oturumu öne alındı: bırakılacak projeyi ölçüp düzeltmek boşa iş olur.

| Adım | İş | Bitti sayılır |
|---|---|---|
| 1 | **Karar oturumu** (başlık 7): her proje Aktif, Bakım ya da Dondurulmuş olur | Her projenin yanında sınıfı ve gerekçesi yazılı |
| 2 | **Envanter:** yedi başlık, yalnız Aktif projelerde | Var / kısmen / yok tablosu dolu |
| 3 | **Temel eksikler:** veri bütünlüğü, dayanıklılık, güvenlik (başlık 1–3), yalnız Aktif | Güncellemede veri kaybı ve geri alınamayan işlem kalmadı; geri yükleme denendi |
| 4 | **Doğruluk ve kod sağlığı** (başlık 4–6): bağımsız doğrulama önce yanlış veri riski olan Aktif projelerde | Sonuçlar programdan bağımsız hesapla tutuyor |
| 5 | **Düzenli işleyiş:** yalnız aşağıdaki takvim | Sürekli |

| Sınıf | Kime | Sürüm | Tarama |
|---|---|---|---|
| **Aktif** | Gerçek kullanıcısı olan ya da kullanıcı aranan, aynı anda en çok 5–6 proje | Ayda en fazla bir + acil | Sürümden önce bir tur |
| **Bakım** | Çalışan, yeni özellik planlanmayan | Üç ayda en fazla bir + acil | Yalnız otomatik denetimler |
| **Dondurulmuş** | Vitrin olarak duran | Yalnız acil | Yalnız otomatik denetimler |

Bakım ya da Dondurulmuş proje, gerçek bir kullanıcı geri bildirimiyle Aktif'e döner. Yeni proje, Aktif listede yer açılınca başlar.

**Ölçüt (aylık turda bakılır):** proje başına sürüm sayısı; sürümlerin kaçı acil, kaçı kullanıcı isteği. Kullanıcı isteğinin payı artmıyorsa eksik olan yeni tarama değil, kullanıcıdır.

## Yedi başlık

1. **Veri yapısı ve bütünlüğü:** eşzamanlı düzenleme, çift kayıt, geri alma, denetim izi, durum geçmişi, olay zamanı ile giriş zamanının ayrılması, serbest metin yerine seçmeli alan, projeler arası ortak ana veri.
2. **Dayanıklılık ve sürüm:** deneme ortamı (staging), güncelleme yolu, yedek ve geri yükleme provası, ortak VPS/PostgreSQL'in tek arıza noktası olması, izleme ve alarm, sistem çökünce sahadaki yedek süreç.
3. **Güvenlik:** veritabanı rolleri, başkasının kaydına erişim (IDOR), MCP (yetki, istem enjeksiyonu), hesaplarda 2FA, tedarik zinciri, dosya yükleme, istek sınırı, ortak terminalde açık kalan oturum, hata mesajında sızıntı, ihlal planı.
4. **Doğruluk ve bağımsız doğrulama:** kabul kriterinden (koddan önce, Yusuf yazar) ayrı ajanın yazdığı testler, mutasyon testi, CI'da regresyon, simülasyonda doğrulama (Erlang C, Little yasası, korunum, uç değer, tohum) ve geçerleme (gerçek veri), ısınma süresi / tekrar / güven aralığı, kişiyi değerlendiren modellerde açıklanabilirlik, tahminlerde belirsizlik.
5. **Hata yakalama verimliliği:** hata defteri analizi (hangi aşamada bulundu, hangi kontrol yakalamalıydı), kaçan hata oranı, canlıda kural kontrolleri (sessiz hatalar), kullanıcının hata bildirme düğmesi, kullanım ölçümünün doğruluğu.
6. **Kod sağlığı ve beş yıllık sürdürülebilirlik:** kod bileşimi (`cloc`), tekrar (`jscpd`), ortak çekirdek ve bileşen kütüphanesi, başka bir geliştiricinin devralabileceği belge, bağımlılık ömrü, belgenin koddan kopması.
7. **Portföy yönetimi:** A/B/C sınıfları, emeklilik (aktif / bakım / arşiv), maliyet, dış servis bağımlılık haritası, bağımlılık lisans uyumu, erişilebilirlik.

**Sınıf önerisi (karar oturumunda; bu harfler proje türüdür, sürüm sıklığını Aktif / Bakım / Dondurulmuş belirler):** A = çok kullanıcılı iş uygulamaları (Pusula, Emanet, İvme, Destek, Arıza Defteri, Nabız, Kalkan, Zimmet, Mal Kabul): yedi başlığın hepsi. B = dosya işleyen tek kullanıcılı araçlar (Duruş, Zaman Etüdü, ShiftFlow, Sunum, Sırdaş): dosya güvenliği, model doğrulama, dışa aktarma. C = öğrenme, oyun, vitrin: ortak güvenlik temeli, istek sınırı, erişilebilirlik. Risk türü de not edilir: **genişlik** (çok rol ve özellik, regresyon riski; ör. Emanet) ya da **derinlik** (algoritmanın doğruluğu; ör. Zaman Etüdü).

## Aşama 0 sonucu (18 Aralık 2026)

Acil açık bulunmadı.

| Kontrol | Sonuç |
|---|---|
| 35 depoda, git geçmişi dahil sır | Temiz (eşleşmeler örnek değer, eğitim içeriği, üçüncü taraf kodu) |
| Bağımlılık açıkları | Node canlı bağımlılıkları ve 3 Python projesi: 0 |
| Veritabanı kullanıcıları | Proje başına ayrı rol ve veritabanı (`sunucu/db-olustur.sh`) |
| Yedek | Gece R2'ye, şifreli; geri yükleme provası betiği var |
| Yedeğin silinmezliği | R2 `ysfdurak-yedek` kovasına 28 günlük bucket lock (`yedek-28-gun`). 28, 30 değil: gece betiği 30 günden eskileri siliyor, sınırda çakışmasın |
| Anahtarlar | R2 `sunucu-yedek-2`: yalnız bu kova, nesne yazma. `caddy-sunucu-dns`: yalnız ysfdurak.com, DNS düzenleme |
| 2FA | GitHub, Cloudflare, Contabo açık |
| Başkasının kaydına erişim | Bulunmadı. Pusula'da canlı deneme (yabancı, oturumsuz, başka site reddedildi), MCP aynı yetki katmanından geçiyor. A sınıfı 9 projede 900'ü aşkın test geçti |
| Canlı sunucu | Dışarıya yalnız 22/80/443; SSH yalnız anahtarla, root kapalı; UFW varsayılan red; bekleyen güvenlik güncellemesi 0, otomatik güncelleme açık |

**Ders:** Bu konuşmada "muhtemelen yok" denen birçok şey (denetim kaydı, eşzamanlı düzenleme 409, geri getirme, geri yükleme provası, izleme, SECURITY.md, sürüm geçişi testi) zaten vardı. Eksik varsaymadan önce depoya bakılır; envanter adımı bunu ölçer.

### Sonraki aşamalara not edilenler

- **Temel eksikler adımı (güvenlik):** R2 anahtarına IP sınırı (sunucunun IPv4 ve IPv6 çıkışı doğrulanınca); Workers Builds anahtarlarının geniş yetkileri (Cloudflare kendisi üretiyor, silinirse otomatik yayın durur); 6 projede MCP anahtarının adreste de kabul edilmesi (`/mcp/<anahtar>`, belgelenmiş ödünleşim, risk düşük); 80/443'ü yalnız Cloudflare IP aralıklarına açmak.
- **Kör test:** Arıza Defteri'nde kişi bazlı giriş yok (okuma açık, yazma ortak anahtarla); 18 Aralık yetkilendirme kuralıyla birlikte konuşulacak.

## Kör test kuralları

- **Sıra:** Yusuf seçer. Yeni sohbet: "kör test: <proje>". Bütün projelerin kör testi bitince "Kör testlerden sonra" bölümündeki adımlara geçilir.
- **Hata defteri anında:** Bulunan her hata (kimin bulduğu fark etmez) bulunduğu an `docs/ogrenme/kitapcik/hata-defteri/` klasörüne işlenir; düzeltmeyi beklemez.
- **PR:** "Sürüm düzeni" bölümü geçerli: tur boyunca yalnız acil bulgu ayrı PR olur, ötekiler kapanışta tek sürümle çıkar.

### Ön test ve kör test standardı (18 Aralık 2026)

**Roller:** Yusuf sahayı bilen kişi (iş akışı gerçek mi, hatalı işlemi engelliyor mu, başka yeri etkiliyor mu). Claude alanı bilmeyen yeni kullanıcı (belgeye bakmadan ilk kez gelir) ve tamamlayıcı ("bunu da denemedik").

**Akış (18 Aralık 2026 güncellemesi): ön test bütün projeler için önden, kör test boru hattı.** Claude ön testi A → B → C sırasıyla, günde 3 (büyük) ile 5 (küçük) proje arası yapar. Ön testi biten proje tabloda "kör teste hazır" olur; Yusuf istediği hazır projenin kör testine geçer, hepsinin bitmesini beklemez. Sıra: A = Pusula, Emanet, İvme (ön testi bitti), Destek Merkezi, Arıza Defteri, Nabız, Kalkan, Zimmet; B = Duruş, Zaman Etüdü, ShiftFlow, Sırdaş ve dosya işleyen araçlar; C = Kesit'ler, oyunlar, vitrin.

**Ön test (Claude, Yusuf'un bulgularını görmeden):**

0. **Ön kontrol:** Hata defterindeki **bütün** kayıtların Kural satırları bu projeye uygulanır: aynı hata bu projede de var mı? Kurallar `docs/ogrenme/kitapcik/hata-defteri.json`'dan (önce `python3 tools/hata-defteri-dizin.py` ile üret) projenin türüne göre süzülür (`uygulanir` alanı `hepsi` ya da projenin türlerinden biri olanlar; türler `araclar/portfoy/envanter.json`), kritik ve yüksek olanlardan başlanır. Sonuç (kaç kural süzüldü, kaçı kodda arandı, kaçı bu projede vardı) proje satırına yazılır.
0b. **İşleyiş turu (19 Aralık 2026, kullanıcı kararı):** Testten önce, çok kullanıcılı projede Claude koddan tek sayfalık "kim ne yapar" tablosu çıkarır (`on-test/isleyis/<proje>.md`, şablon `sablonlar/isleyis-turu.md`), Yusuf alan gözüyle düzeltir (proje başına ~10 dk). Sütunlar: iş · sahibi (hat ve rol, `docs/ROLLER.md`) · gece, izin, ayrılışta kim · onaylayan ve onay gecikirse kime çıkar · veri nereden gelir, kim güncel tutar (çift giriş var mı) · ekrandaki sayının tanımı ve kurumdaki karşılığı · tek depo mu, çok depoda nasıl ayrılır. Ders: vardiya amiri üç uygulamada işin sahibi diye kurulmuştu, testler yakalamadı çünkü kod tutarlı biçimde yanlıştı (hata defteri). Düzeltme gerekirse 4. adımdaki gibi önce konuşulur. Sıra: Kalkan, Nabız, Arıza Defteri, Zimmet, Emanet, Pusula, İvme, Destek. **Durum (22 Aralık 2026):** sekizinin tablosu koddan yazıldı, Yusuf'un düzeltmesini bekliyor.
0c. **Kör testte konuşulacak açık sorular (proje satırına geçmeden önce Yusuf'la):**
   - **Zimmet:** Cevaplandı (25 Aralık 2026): ekipmanı takım lideri takip eder (vardiya amiri idari hattır), hasarlı forklift İSG uzmanının onayıyla açılır. Açık kalan: Vardiya başı kontrol listesinde maddeler sahada tek tek bakılıyor mu, "hepsi evet" mi deniyor (kanıt isteyen madde: değer girme ya da QR okutma)?
   - **Nabız:** Vardiya kontrolünde aynı "hepsi evet" sorusu. Gece kapatılan etiketin onayı sabaha kalıyor (mühendislik yöneticisi gündüz): sahada doğru mu?
   - **Kalkan:** Periyodik kontrolde aynı "hepsi evet" sorusu.
   - **Ortak:** Evrende K-EYILDIRIM'in unvanı "Teknik İşler ve Bakım Şefi", uygulamada "Mühendislik yöneticisi": evren 9 projeye yayılıyor, ne zaman eşitlenecek?
1. **Yeni kullanıcı turu:** Alanı hiç bilmeyen biri gibi, belgeye bakmadan 3 görev (ör. ilk kaydı oluştur, birine iş ver, sonucu raporla); takılınan yer, anlaşılmayan kelime yazılır.
2. **Sahaya uygunluk:** İş sahada gerçekten böyle mi yürüyor? Süreler, sıralar, roller gerçekçi mi; sahada olamayacak bir şeye izin veriyor mu; hatalı işlemi engelliyor mu (17 Aralık kuralı).
3. **Değişikliğin başka yerlere etkisi:** Her yazma işlemi (oluştur, değiştir, sil, durum geçişi, toplu işlem) için: hangi ekranlar, sayaçlar, raporlar, dışa aktarımlar, bildirimler ve MCP araçları bundan etkileniyor, hepsi tutarlı güncelleniyor mu? Silinen ya da devredilen kaydın izi (geçmiş, atama, rapor) kopuyor mu?
4. **Yetki, "kim görmeli" gözüyle:** Her ekran, liste, rapor ve MCP aracı için "bunu gerçekten kim görmeli / yapabilmeli?" tablosu çıkarılır ve 18 Aralık kuralıyla karşılaştırılır: çalışan yalnız kendi açtığını ve kendine atananı, ekip lideri kendi ekibininkini, yönetici hepsini görür; kişiyi değerlendiren ekranları yalnız yönetici ve (kendi ekibi için) ekip lideri görür; akışta tek adımı yapan rol yalnız kendi bekleyen işini görür. Kural arayüzde değil sunucuda (API ve MCP) uygulanmış olmalı; en az bir rol için doğrudan istekle denenir.
4b. **Saha cihazı profili (19 Aralık 2026):** Sahada elde kullanılan ekranlarda (Nabız, Zimmet, Kalkan, Arıza Defteri, Emanet'te çağrı açma) beş durum denenir; Pusula ve Destek'te yalnız ortak cihaz ve zayıf ağ:
    - **El terminali:** 360×640 ekran, eski Android tarayıcısı (WebView); dahili barkod okuyucu klavye gibi yazıp Enter'a basar, QR/kod alanı bunu kabul etmeli.
    - **Eldiven:** dokunma alanı en az 48 piksel; sürüklemenin düğme karşılığı var; yanlış dokunuş geri alınabilir.
    - **Ortak cihaz:** kurum kitindeki ortak cihaz ayarları (`docs/KURUMA_HAZIR.md` madde 16) hem açık hem kapalı denenir: kilit kapalıyken kilit çıkmaz; açıkken süre dolunca kilitlenir, yarım form kaybolmaz, aynı kişi kısa girişle devam eder, başka kişi önceki kişinin taslağını görmez; "… olarak işlem yapıyorsunuz" her ekranda görünür; kritik işlem doğrulaması açıkken geri alınamaz adım kimlik sorar. Zimmet'teki kiosk + PIN akışı başlangıç noktasıdır.
    - **Zayıf ağ:** bağlantı koparken yapılan kayıt kaybolmaz; bağlantı gelince yeniden gönderilen kayıt ikinci kez yazılmaz.
    - **Telefon yasağı:** kişisel telefon olmadan sabit tablette (kiosk kipi) iş bitirilebilir.
    Sitede "denendi, geçti" yazılması için test gerçekten geçmiş olmalı; geçmeyen durum bulgu olarak deftere girer.
4c. **MCP turu (19 Aralık 2026; MCP'si olan her projede):** `docs/MCP_TURU.md`. Otomatik denetim (`araclar/mcp/mcp-tur.mjs`: açıklama, şema, salt okunur işareti, yanıt boyutu, hata iletisi), model gözüyle 10 görevlik tur (`tests/mcp/gorevler.json`: 6 okuma, 2 yazma biri tekrar denemeli, 1 belirsiz, 1 yetki) ve elle bakılanlar (istem enjeksiyonu, onay, yetki eşitliği, sayfalama, ad birliği, yük). Sonuç `on-test/mcp/<proje>.md`.
5. **Demo maddeleri:** aşağıdaki liste.
6. **Düzeltme:** Kritik ve yüksek bulgular düzeltilip proje başına tek PR'la birleştirilir; orta ve düşük deftere ve listeye girer. Yetki kuralını değiştirecek düzeltmeler (kim neyi görür) önce Yusuf'a sorulur (18 Aralık: "projeler tek tek, önce birlikte konuşularak").
7. **Hazır işareti:** proje satırı "kör teste hazır".

**Kör test (Yusuf, proje proje):**

8. **Saha turu:** kendi senaryoları, sınırsız.
9. **Tamamlama (Claude):** Yusuf'un bulgularından çıkan "bunu da denemedik" testleri, hoyrat test.
10. **Kapanış:** bulgular deftere işlenmiş, düzeltmeler PR'da, proje satırı dolu. **Belge koşulu (19 Aralık 2026):** projenin dokümanı tek adla `docs/PROJE.md`'dedir (PROJE_REHBERI, GELISTIRME, DEGISIKLIKLER_VE_KOD_REHBERI, kararlar gibi dağınık dosyalar buraya taşınır, eski adlara verilen bağlantılar düzeltilir) ve Hâkimiyet kitapçığı (`docs/ogrenme/kitapcik/projeler/<proje>.md` + `kitapcik-proje-<proje>.json`, yoksa yazılıp `kitap/projeler.json`'a eklenir) ile birlikte günceldir. İkisi güncel değilse kör test "bitti" yazılmaz. 22 Aralık sayımı: kitapçık Duruş, Emanet, İvme, Ölçü Eleği, Nabız, Zimmet, Kalkan ve Arıza Defteri'nde var (`docs/ogrenme/kitapcik/projeler/`); çok kullanıcılılarda kalan Pusula ve Destek. `PROJE.md` adı İvme, Kalkan, Zimmet ve Destek'te düzeltildi. Eski adda: Duruş, Sırdaş (`GELISTIRME.md`), Kıyas, Ölçü Eleği, Sorgu Haritası, Sentetik Veri, Teşvik, Zaman Etüdü, Kesit Excel (`PROJE_REHBERI.md`). Hiç yok: Aday, Kıvılcım, WDL (`05-proje-rehberi.md`), Kesit SQL, Python, Power BI ve İstatistik.

**Deftere yazım:** Her bulgu kayıt olarak girerken başlığın altına `**Etiket:**` satırı alır (`bulan` kör testte `kor-test-saha`, `kor-test-yeni-kullanici`, `tamamlama` ya da `on-kontrol`); biçim defterin girişinde.

**Bulgu biçimi (tek satır):** `Ekran · ne yaptım · ne bekledim · ne oldu · ciddiyet · kim buldu (saha / yeni kullanıcı / tamamlama / ön kontrol)`

**Ciddiyet:** Kritik (veri kaybı, güvenlik, yanlış sonuç; beklemeden ayrı PR) · Yüksek (iş yapılamıyor ya da sahada olamayacak şeye izin veriyor) · Orta (yapılıyor ama kafa karıştırıyor ya da yavaş) · Düşük (metin, görünüm).

**Bitti sayılır:** Kritik ve yüksek bulgular düzeltilmiş ya da bilinçli ertelenmiş (nedeni yazılı). Orta ve düşük bir sonraki PR'a girebilir.

"Kim buldu" sütunu doğruluk adımında (test verimliliği) hangi gözün hangi tür hatayı yakaladığını gösterir.
- **Her projede ayrıca bakılacak (demo):**
  - Ortak demoda bir ziyaretçinin yazdığını herkes görüyor mu? MCP bu metni okuyorsa istem enjeksiyonu riski var (ör. Emanet: ortak veri, gece sıfırlanıyor). Çözüm: ziyaretçiye ayrı alan (Pusula modeli) ya da demoda MCP salt okunur.
  - Demo verisi tarihle yaşlanıyor mu (sabit tarih mi, göreli mi)?
  - Demodan "kurumumda kurmak istiyorum"a tek tıkla geçiliyor mu?
  - Yıldız Ev & Yaşam kişi ve departmanları projeler arasında aynı mı?
  - Hata defterindeki kural: demo kimlik ve yetkide kurumdaki akışın aynısıdır.
- **Her projede not:** Yusuf'un gözünde A/B/C sınıfı, risk türü (genişlik / derinlik).

| Proje | Ön kontrol (kural / bu projede vardı) | Kör test | Bulgu (K/Y/O/D) | Sınıf | Risk türü | PR |
|---|---|---|---|---|---|---|
| İvme | 306 kural süzüldü; kritik ve yüksek 188'inden İvme'nin yapısına uyan 45'i kodda arandı, 10'u İvme'de vardı (2 K, 5 Y, 2 O, 1 D). 9'u ivme #79'da düzeltildi, ekran testi ayrı PR'da. Orta/düşük 118 kuraldan 3'ü vardı, düzeltildi. Yeni kullanıcı turu: 6 bulgu (2 Y, 2 O, 2 D) | Kör test bitti (29 Aralık 2026). İngilizce turu: 90 senaryodan 89'u denendi, geri bildirim servisi kaldı; 23 karardan 22'si iki dilde doğru, Tanımlar'a madde eklemedeki kayıt döngüsünü #161 düzeltir (1 Ocak 2027) | İngilizce turda 10 | | | ivme-oneri-kaizen #79, #80, #81; açık: #161, #162 |
| Pusula | 454 kural; tür uyan 328, kritik/yüksek 202'si okundu, yapısına uyan ~30'u kodda denendi; 2'si vardı (aylık tekrar kayması, sayı alanı tekerleği). Yeni kullanıcı turu (yönetici iş açar, çalışan bugününü bulur, yönetici geciken işi bulur ve Excel'e aktarır): çalışıyor, 1 bulgu (hızlı ekleme ekipten gizli). Yetki adımı, doğrudan istekle: 4 açık (başkasının işini kapatma, kişi bazlı iş yükü, sorumluyu devralma, kendi işini onaylama), kullanıcı kararıyla kapatıldı. Kalan: `tests/ekran/` (ekran testi ayarı) | **Kör teste hazır** (18 Aralık 2026) | 4 K, 3 Y, 1 O (ön test) | A | genişlik | pusula-is-takip #74, #75, #76 |
| Emanet | 335 kural süzüldü; kendi 28 kaydı ve 151 yeni K/Y kaydı okundu, uyan 24'ü denendi, 7'si vardı. Yetki doğrudan istekle 4 rolde; lider başka ekibin otomasyon mesajını ve çalışmasını görüyordu (düzeldi). Demo: ziyaretçi kendi kopyasına yazıyor, MCP ortak veriyi okuyor (enjeksiyon yok). 7 soru | **Kör teste hazır** (18 Aralık 2026) | 7 K, 4 Y, 5 O, 2 D | A | genişlik | emanet #54, #56, #58 |
| Arıza Defteri | 335 kural; kendi 7 kaydı yerinde, uyan ~31'i denendi, 9'u vardı. Kişi girişi yok (soru). 5 soru | **Kör teste hazır** (18 Aralık 2026) | 3 K, 4 Y, 9 O, 3 D | A | derinlik | ariza-defteri #40, #42 |
| Nabız | 335 kural; kendi 21 kaydı yerinde, uyan 36'sı denendi, 8'i vardı. Kendine atayıp kapatma ve kişi bazlı ölçü (soru). 5 soru | **Kör teste hazır** (18 Aralık 2026) | 6 K, 1 Y, 7 O, 3 D | A | genişlik | nabiz #56, #58 |
| Kalkan | 335 kural; kendi 26 kaydı yerinde, uyan 27'si denendi, 7'si vardı. Anonimlik bütün yüzeylerde ad aranarak sınandı, temiz. 5 soru ve dört göz kararı | **Kör teste hazır** (18 Aralık 2026) | 1 K, 2 Y, 7 O, 2 D | A | derinlik | kalkan #33, #36, #37 |
| Zimmet | 335 kural; kendi 10 K/Y kaydından 2'si ana dalda yoktu (PR #33 açık kalmış), uyan 24'ü denendi, 4'ü vardı. 6 soru | **Kör teste hazır** (18 Aralık 2026) | 3 K, 0 Y, 5 O, 1 D | A | genişlik | zimmet #37, #39, #41 (#33 kapandı) |
| Destek Merkezi | 348 kural (MCP yok); 167 yeni K/Y okundu, uyan 24'ü denendi, 4'ü vardı. Kendi kayıtları korunuyor. `tests/ekran/` yok (yüksek, ayrı PR). 4 soru | **Kör teste hazır** (18 Aralık 2026) | 1 K, 5 Y, 3 O, 0 D | A | genişlik | destek-merkezi #43, #45 |
| Ölçü Eleği | 449 kural, 19 denendi, 3 vardı. 16 Aralık'ın 14 kritik düzeltmesi (#29) birleşmemişti; #31 onu da içeriyor. Okunamayan rapor parçası artık uyarı veriyor. 2 soru | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 2 K, 1 Y, 0 O, 1 D | B | derinlik | measure-sieve #31 |
| Sorgu Haritası | 449 kural, 17 denendi, 2 vardı. Ortak okuyucu Ölçü Eleği #31'den güncellendi; "Ortak okuyucu" denetimi #31 birleşince yeşile döner. 2 soru | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 2 K, 0 Y, 1 O, 1 D | B | derinlik | sorgu-haritasi #39 |
| Kıyas | 449 kural, 20 denendi, 3 vardı. Farklı sayı yazımında yanlış "değişti", 200.000 satırda çökme (düzeldi; Python ile birebir). 2 soru | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 2 K, 2 Y, 0 O, 0 D | B | derinlik | kiyas #18 |
| Termin Olasılığı | 477 kural, 18 denendi, 1 vardı. Açık MCP'de büyük proje sunucuyu ~3,5 sn kilitliyordu, tur × iş sınırı kondu. Monte Carlo bağımsız benzetimle %0,1 içinde. 1 soru | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 0 K, 1 Y, 0 O, 0 D | B | derinlik | termin-olasiligi #34 |
| Duruş | 453 kural, 22 denendi, 1 vardı. İki sekmede kayıt kaybı, bozuk yedek, sınırsız değerler (düzeldi). NIOSH, LiFFT, RSI, REBA/RULA elle doğrulandı. 4 soru | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 1 K, 1 Y, 4 O, 3 D | B | derinlik | durus-ergonomi #72 |
| Zaman Etüdü | 453 kural, 18 denendi, 2 vardı. İki sekmede kayıt kaybı; uçtan uca test hiç koşmuyordu, CI'a bağlandı (186/186). 3 soru | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 1 K, 1 Y, 1 O, 1 D | B | derinlik | video-zaman-etudu #53 |
| ShiftFlow | 453 kural, 14 denendi, 1 vardı. Kaynaktaki formül metni Excel çıktısında çalışan formül oluyordu (düzeldi). 520 test geçti. 1 soru (eski #40) | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 1 K, 1 Y, 1 O, 1 D | B | derinlik | ShiftFlow #43 |
| Bütçe Sapması | 453 kural, 12 denendi, ana dal + #49'da hiçbiri yok. 16 Aralık düzeltmeleri #49'da birleşmeden duruyor. 2 soru | **Kör teste hazır** (#49 birleşti) | 1 K, 1 Y, 1 O, 0 D | B | derinlik | butce-sapmasi-rapor-otomasyonu #49 (açık, 16 Aralık) |
| Sırdaş | 410 kural, 11 denendi. 16 Aralık'ın 15 kritik düzeltmesi #32'de çakışık kalmıştı; #35 = #32 + ana dal. Geri açma 200.000 satırda 1171 sn → 12 sn. Sızıntı denemesi temiz. 2 soru | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 2 K, 2 Y, 1 O, 0 D | B | derinlik | sirdas #35 |
| Sentetik Veri Atölyesi | 449 kural, 10 denendi, 2 vardı. Hoyrat testi yoktu, eklendi. Cevap anahtarı 26.739 kayıtla birebir. 1 soru | **Kör teste hazır** (18 Aralık 2026) | 0 K, 1 Y, 2 O, 1 D | B | derinlik | sentetik-veri-atolyesi #22 |
| WDL | 24 kural denendi, 3 vardı. Gizli depo taramaya girmemişti: Windows-1254 CSV, CSV dışa aktarma (düzeldi). Yatırım ve ABC elle doğrulandı. 1 soru | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 1 K, 1 Y, 3 O, 3 D | B | derinlik | warehouse-decision-lab #17 |
| Teşvik Laboratuvarı | 18 kural denendi, 4 vardı. Tekerlek ücreti değiştiriyordu; ekran testi eklendi. Prim Monte Carlo ile birebir. 1 soru | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 0 K, 2 Y, 2 O, 3 D | B | derinlik | tesvik-laboratuvari #12 |
| Nabız Analiz | 14 kural denendi, 2 vardı. Arıza Defteri 0.5.0 çift arıza kuralına uyum, 2000 kayıt kesmesi (düzeldi). Weibull elle doğrulandı. Kör test Nabız'ın Analiz ekranından. 1 soru | **Kör teste hazır** (PR 19 Aralık'ta birleşti) | 0 K, 1 Y, 1 O, 1 D | B | derinlik | nabiz-analiz #21 |
| İstatistik | 8 kural denendi, 1 vardı. Gece arşivi 15 Aralık'tan beri hiç çalışmadı: `TRAFIK_TOKEN` yok (Yusuf'un işi, acil). 1 soru | Arayüz yok, kör test gerekmez | 0 K, 1 Y, 0 O, 1 D | B | derinlik | yok |
| Kesit SQL | 410 kural, 12 denendi. İki sekmede ilerleme kaybı, durmayan özyinelemeli sorgu, geri alınamaz sıfırlama (düzeldi). 10/10 soru doğru. 3 soru | **Kör teste hazır** (18 Aralık 2026; önce kaynak PR'ı) | 1 K, 3 Y, 2 O, 2 D | C | genişlik | kesit-sql #45 → #46 |
| Kesit Python | 410 kural, 12 denendi. İki sekme, geri alınamaz sıfırlama (düzeldi). 10/10 soru doğru | **Kör teste hazır** (18 Aralık 2026; önce kaynak PR'ı) | 1 K, 2 Y, 0 O, 0 D | C | genişlik | kesit-python #44 → #45 |
| Kesit Power BI | 410 kural, 12 denendi. İki sekme; 22 alıştırma görünmeyen toplamla doğru çözümü reddediyordu (düzeldi, 63/63) | **Kör teste hazır** (18 Aralık 2026; önce kaynak PR'ı) | 1 K, 3 Y, 0 O, 0 D | C | genişlik | kesit-powerbi #56 → #57 |
| Kesit İstatistik | 410 kural, 12 denendi. İki sekme; 34 atölye telefonda taşıyordu (düzeldi). 10/10 doğru. 1 soru | **Kör teste hazır** (18 Aralık 2026) | 1 K, 1 Y, 2 O, 0 D | C | genişlik | kesit-istatistik #25 |
| Kesit Excel | 444 kural. İki sekme; yedek geri yükleme ilerlemeyi siliyordu (düzeldi). Taslak yenilemede kayboluyor (Y, soru). 4 soru | **Kör teste hazır** (18 Aralık 2026; taslak kararı bekliyor) | 2 K, 2 Y, 2 O, 1 D | C | genişlik | kesit-excel #15 |
| Aday Atölyesi | Rolü değişen değerlendiricinin teslimleri sahipsiz kalıyordu (düzeldi). Kendi teslimini ve başkası adına değerlendirme (yetki, soru). 2 soru | **Kör teste hazır** (18 Aralık 2026) | 2 K, 1 Y, 1 O, 2 D | C | genişlik | aday_atolyesi #70 |
| Diyalog Atölyesi | Suçlayıcı 5 soru "tarafsız" sayılıyordu (düzeldi). Tek soruluk oturum puanı (soru). 1 soru | **Kör teste hazır** (18 Aralık 2026) | 0 K, 1 Y, 3 O, 1 D | C | genişlik | diyalog-atolyesi #59 |
| Kıvılcım | Anlam Eşi'nde iki doğru cevap, telefonda alt menü taşması; ekran testi eklendi | **Kör teste hazır** (18 Aralık 2026) | 0 K, 2 Y, 1 O, 2 D | C | genişlik | kivilcim-zihin-oyunlari #28 |
| İngilizce Atölyesi | Ekran testi eklendi; belgelerdeki hikâye ve soru sayıları düzeltildi. 10 soru elle doğru | **Kör teste hazır** (18 Aralık 2026) | 0 K, 1 Y, 1 O, 2 D | C | genişlik | ingilizce-ogrenme-atolyesi #44 |
| Ünite Atölyesi | Ekran testi eklendi; 273 Python sorusu çalıştırılarak doğrulandı | **Kör teste hazır** (18 Aralık 2026) | 0 K, 1 Y, 0 O, 1 D | C | genişlik | unite-atolyesi #3 |
| ysfdurak.com (site) | Hesaplayıcı hata iletisi telefonda taşıyordu (düzeldi). Sitedeki sayılar içerikle tutuyor. 1 soru | **Kör teste hazır** (18 Aralık 2026) | 0 K, 0 Y, 2 O, 1 D | C | genişlik | ysfdurak.com #419 |
| (Yusuf'un sırasıyla doldurulur) | | | | | | |

19 Aralık 2026 denetimi: tablodaki bütün PR'lar birleşmiş (Kesit kaynak PR'ları kaynak dalına alındı, ardından ana dal PR'ı birleşti).

**Tur 2 (19 Aralık 2026): her ekran, her göz, kötü niyet.** 32 projede rol × ekran tablosuyla ilk kez gelen, yaramaz, hoyrat kullanıcı, alan uzmanı, rol/yetki, başkasının yerine geçme ve kötü niyetli kişi gözleri. 116 kayıt (ek tur ve saat testleri dahil; en ağırları: Pusula'da üyenin API'den silme/devralma yolları, Sırdaş'ta Office paketinden ve geri açılan formülden sızıntı, Aday'da kör değerlendirmenin takma ad ve dosya meta verisiyle delinmesi, Kalkan'da DÖF fotoğrafı IDOR'u). Bulgu dosyaları `on-test/tur2/`; PR'lar kullanıcı onayıyla birleşir. Ek tur: Zimmet, Aday, Termin, Emanet, İvme ekran düzeyi.

## MCP turu (ön test 4c) sonucu (19 Aralık 2026)

18 projede yapıldı (Kesit Python'da MCP sunucusu yok; envanterdeki "MCP" yanlıştı, silindi). Yöntem `docs/MCP_TURU.md`, proje raporları `on-test/mcp/`. Puan: model gözüyle 10 görevden doğru çözülen (düzeltmeden önce). Yüksek ve Kritik bulgular proje başına tek PR'la düzeltildi; PR'lar kullanıcı onayıyla birleşir.

| Proje | Puan | K / Y / O / D | En önemli bulgu | PR |
|---|---|---|---|---|
| Pusula | 7/10 | 0 / 4 / 1 / 1 | Kısmi proje adında sessiz 0; aynı iş iki kez açılıyordu (çift kayıt koruması eklendi) | pusula-is-takip #82 |
| Emanet | 8/10 | 0 / 3 / 48 / 29 | "kırmızı" (ı ile) 28 konunun hepsini döndürdü; bilinmeyen birimde sessiz boş | emanet #63 |
| İvme | 10/10 | 0 / 2 / 7 / 2 | Müdürlük/bölüm adı eşleşmeyince 0 geciken, 0 TL (doğrusu 144.000 TL) | ivme-oneri-kaizen #90 |
| Diyalog | 4/10 | 0 / 2 / 3 / 5 | Senaryo listesi 158 bin karakter; tekrar gönderim soru hakkı yakıyordu | diyalog-atolyesi #62 |
| Termin | 10/10 | 0 / 1 / 11 / 3 | 500 işte 111 bin karakter yanıt | termin-olasiligi #38 |
| Nabız Analiz | 10/10 | 0 / 2 / 4 / 7 | Hata nedeni dönmüyordu; tip süzgecinde sessiz 0; kurumda "SENTETİK" talimatı (tekrar) | nabiz-analiz #23 |
| Nabız | 10/10 | 0 / 1 / 5 / 1 | 288 etiket 235 bin karakter, 200'de sessiz kesildi | nabiz #63 |
| Zimmet | 10/10 | 0 / 0 / 7 / 2 | MCP her zaman yönetici kapsamında (amir arayüzde 5, MCP'de 14 kişi) | zimmet #46 |
| Kalkan | 10/10 | 0 / 1 / 6 / 2 | 107 bildirimin 50'si dönüp kesildiği söylenmiyordu | kalkan #44 |
| Arıza Defteri | 10/10 | 0 / 1 / 2 / 1 | Parametresiz çağrı 397 bin, 90 günde 1,2 milyon karakter | ariza-defteri #46 |
| Kıyas | 10/10 | 0 / 1 / 7 / 0 | Sarkan sembolik bağla izinli klasör dışına yazdı | kiyas #23 |
| Sorgu Haritası | 10/10 | 0 / 0 / 5 / 1 | Bulunamayan öğede hata yok | sorgu-haritasi #45 |
| Sentetik Veri | 8/10 | 0 / 1 / 4 / 2 | Binde hata oranı "0.00" yazılıyordu | sentetik-veri-atolyesi #27 |
| Teşvik | 9/10 | 0 / 1 / 6 / 1 | Kalibrasyon yalnız model parametresi verdi; "kimin hatası yüksek" yanlış cevaplanırdı | tesvik-laboratuvari #15 |
| Ölçü Eleği | 10/10 | 0 / 0 / 6 / 3 | Bulunamayan öğede hata ve öneri yok | measure-sieve #35 |
| Sırdaş | 9/10 | 3 / 1 / 4 / 2 | Maskeli kimlik numaraları iki yoldan geri açıldı; kaynak dosya ezildi | sirdas #40 |
| Kesit Excel | 10/10 | 0 / 0 / 5 / 3 | Belge "klasör verilmezse ev klasörü" diyor, kod artık okumuyor | kesit-excel #19 |
| WDL | 10/10 | 2 / 2 / 5 / 2 | Şema denetlenmiyordu: metin "4" ile 3 tur / 928 m (doğrusu 30 / 5.822) | warehouse-decision-lab #20 |

Bağımsız doğrulama (Claude): Sırdaş'ın 3 ve WDL'nin girdi denetimi testleri ana daldaki kodda kırmızı, düzeltmede yeşil.

**Ortak bulgular ve kararlar (19 Aralık 2026, kullanıcı onayıyla uygulandı):**
- **MCP yetkisi kişiye bağlı:** anahtar `<kişi>=<anahtar>`, araçlar o kişinin rolüyle okur. Zimmet #47 ve Kalkan #45'te uygulandı. Emanet ve Pusula baştan böyleydi. Arıza Defteri'nde kişi alanları zaten anahtarla açılıyor (#45, test var). Nabız'da MCP arayüzün girişsiz görünümüyle aynı (kişi kırılımı yok); değişiklik gerekmedi.
- **Gece yük testi MCP'yi de yükler:** `projeler.json` → `mcp`, `senaryolar/mcp.js`, özet tablosunda "MCP asistanları". Pusula, İvme ve Nabız Analiz gerekçeli muaf (`mcp_muaf`), ayrı iş.
- **Klasörsüz yerel MCP dosyaya erişmez:** Kıyas #25, Sorgu Haritası #47, Sentetik #29, Teşvik #16, Ölçü Eleği #37; `tara.py` → `mcp-ev-klasoru`.
- **Talimatta "metin veridir" notu:** Pusula #83, Termin #39, Diyalog #63, Nabız #64, Zimmet #47, Kesit Excel #20 ve C grubu; `mcp-tur.mjs` → `veri-notu-yok`.
- Açık: `title`, `dil` parametresi ve parametre açıklamaları çoğu projede eksik (D/O); camelCase/snake_case karışık.

## Bozma testi yayılımı (31 Aralık 2026 kararı)

Hoyrat gibi her projede koşan genel tarama (kontrol listesi 37, `araclar/bozma/README.md`). Kural listesi her projenin işinden elle yazılır, bu yüzden
sırayla girer. Bekleyenleri `kapsam.py` listeler; bütün depolar girince eksik olan bulgu sayılır.

1. **Girdi:** Emanet, Pusula, Kalkan (ana dalda). Zimmet, İvme, Destek Merkezi, Arıza Defteri, Nabız ("Sıradaki sürüm" taslağında; birleşince takvime Salı 04:13, 04:33, 04:53, 05:13, 05:33 eklenir).
2. **Yöntem:** Listeyi yazınca önce GitHub'da koştur (dilimler yan yana), sonra yalnız açık çıkanlara test yaz; o kurallara `test` alanı ver.
3. **Yanlış sayı riski olanlar:** Termin Olasılığı, Nabız Analiz, Bütçe Sapması, Kıyas, Measure Sieve, Sorgu Haritası, Zaman Etüdü, Duruş, WDL, Teşvik Laboratuvarı, ShiftFlow, Otopano, Sırdaş, Sorter Studio.
4. **Ötekiler:** Diyalog, Aday, Kıvılcım, İngilizce, Kesit'ler (soru denetimleri ayrı: `kesit-python/tools/sinir.py`), Sentetik Veri, site.

## Bakış açıları turu (19 Aralık 2026 kararı)

Kullanıcı: "Baktığımız bütün pencerelerdeki bakış açısı doğru, hepsiyle ilgili bir şeyler yapmak lazım; yalın bakış benim için özellikle önemli." Her bakışın alan haritasında bir sütunu var (`docs/ALAN_HARITASI.md`); boş hücreler sırayı belirler. Sütunlar anahtar sözcükle defterden dolar, ilk bakışta kaba bir göstergedir.

| Bakış | Soru | Yapılacak | Ölçüt (otomatik) |
|---|---|---|---|
| **Yalın** (önce) | Uygulama israfı azaltıyor mu, yeni israf mı ekliyor? | 20 Aralık kararı: 3 ana iş değil, yük senaryosundaki **her işin** dokunuş, alan, ekran geçişi ve süresi sayılır (`senaryo_duman.py --yalin`). Kâğıtla karşılaştırılmaz (elle form doldurmak ile sistemde görüp atamak aynı iş değil); karşılaştırma iki yönlü: aynı işin önceki ölçümü (taban `tests/yuk/yalin.json`, artış CI'da kırmızı) ve projeler arası aynı tür iş. Senaryonun adresle açtığı ekranlar işaretli; yazma işlerinde senaryo kullanıcı yolunu izlemeli. İşleyiş turunun "Veri" tablosundan çift giriş envanteri. | Zimmet #48, Kalkan #47, Nabız #66; sonra senaryosu olan öteki projeler (Arıza Defteri, Emanet, Diyalog, İvme, Termin). |
| Operasyon | Sistem çökünce sahada ne olur? | Proje başına "kesinti kartı": kâğıt formu (yazdırılabilir), sistem gelince geriye dönük giriş (olay zamanı ≠ giriş zamanı), kimin karar verdiği. | Kesinti provası: sunucu durdurulup açılır, geriye dönük giriş testi. |
| İK | Yeni gelen nasıl öğrenir, ayrılanın erişimi ne zaman kapanır? | İlk gün kartı (tek ekran, 5 dakika); ayrılışta hesap, PIN, MCP anahtarı ve açık işlerin devri tek komut. | Ayrılış testi: kişi pasifleşince oturum, anahtar ve PIN çalışmaz, açık işi sahipsiz kalmaz. |
| Yazılımcı | Canlıdaki hatayı biz mi öğreniyoruz, kullanıcı mı söylüyor? | Sunucu hatalarının günlük özeti sabah akışına; 5xx ve istemci hatası sayısı eşik aşınca uyarı. | `scripts/is-izleme.mjs` benzeri hata izleme; eşik testi. |
| Analist | Tanım değişince geçmiş sayı da değişiyor mu? | Her ölçünün tanımı ve sürümü (`sayilar.json`'a tanım alanı); tanım değişince "eski tanımla" notu. | Tanım değişikliği olan PR'da tanım sürümü artmadan CI kırmızı. |
| Scrum master | Proje ne zaman "bitti"? | Bitti tanımı tek yerde: kör test kapanışı + belge koşulu + işleyiş turu + yalın ölçüm + kurum kiti. | Proje satırında bitti maddeleri; eksik madde varsa "bitti" yazılmaz (durum denetimi). |
| UI/UX | Uygulamayı ilk açan kişi ilk dakikada ne yapacağını biliyor mu? | İlk açılış ekranı, boş durum metni ve hata dili ortak çatıda (arayüz parçaları paketi). | Yeni kullanıcı turu (kör test 1) süreli: ilk görev 2 dakikayı geçerse bulgu. |

Sıra: yalın ölçüm (şablon + ilk üç saha projesi: Zimmet, Nabız, Kalkan), sonra kesinti kartı (aynı üç proje), sonra öteki bakışlar kör test sırasıyla.

## Ortak çatı (19 Aralık 2026 kararı)

**Neden:** Projeler arttıkça her biri kendi yapısıyla kuruldu; aynı hata farklı kodla durduğu için "türdeşini bul ve düzelt" kuralı işlemedi. Defterde 873 kaydın 35'i tekrar. Hata ortak pakette bir kez düzeltilince bütün projelere gider.

**Yöntem:** Var olan kopya düzeni (çeviri `araclar/i18n`, evren `sablonlar/evren`): tek kaynak, `esitle.sh` ile projeye kopya, kaynaktan ayrılan kopyayı haftalık tarama `kopya-sapma` ile bulur. Yığına göre ayrı küçük paket: Node sunucu, Python, istemci (tarayıcı). Taşıma parça parça: proje kör teste girdiğinde o projenin ilgili parçası ortak pakete geçer; bir seferde yirmi projeyi taşıma yok.

**Sıra (tekrar verisine göre, bugünkü bulgu sayısına göre değil):**

| Sıra | Paket | Tekrar | Kapsadığı |
|---|---|---|---|
| 1 | İçe aktarma | 7 | Türkçe Excel CSV kodlaması ve ayracı, sayı biçimi ("1,500"), başlık eşleme (EMAIL, büyük/küçük, Türkçe harf), sessiz atma yok (fazla satır, uzun metin), şablonun örnek satırı kayıt olmaz |
| 2 | Arayüz parçaları | 7 | Sayı alanı (tekerlek ve kaydırma değeri değiştirmez), geri bildirim düğmesi, alt bilgi, boş durum |
| 3 | Tarih ve saat | 2 | "Bugün" Türkiye günü, ay sonu tekrarı, vardiya günü (gece yarısını aşan vardiya) |
| 4 | Metin katlama ve arama | 2 | I/ı/İ/i katlama, ad karşılaştırma, "bunu mu demek istediniz" |
| 5 | MCP kapısı | 2 | Kişiye bağlı anahtar, veri notu, kesilen yanıtta toplam, bilinmeyen değerde hata, çift kayıt penceresi |
| 6 | Rol ve yetki | – | `docs/ROLLER.md` tablosu, kapsam, PIN doğrulaması |

**Durum (22 Aralık 2026):** Paket 1 (içe aktarma, `sablonlar/ice-aktarma/`, sürüm 1.1.0) tablo okuduğu bilinen 15 projenin hepsine takıldı; JS ve Python aynı vaka dosyasıyla sınanıyor. Modül yükleyemeyen sayfa için klasik betik hali var. Kopyayı `kopya-sapma` kuralı izliyor.

| Proje | Paket 1 |
|---|---|
| Sırdaş, Emanet, Destek | Taşındı (21–22 Aralık) |
| Nabız, Arıza Defteri, Kalkan, Aday | Taşındı (22 Aralık) |
| Termin, Kesit Excel (MCP), İvme, WDL, Kıyas, Teşvik, ShiftFlow, Otopano | Taşındı (22 Aralık; kullanıcı kör testi beklemeden yayılmasını istedi). .xlsx okuyucusu ve projeye özgü doğrulama projede kalır |
| Zimmet, Pusula, Sorgu Haritası, Ölçü Eleği, Duruş, Zaman Etüdü, Sentetik, Kesit SQL/Python/Power BI/İstatistik ve oyunlar | Gerekmiyor: CSV ya da yapıştırılan tablo okumuyor |
| Ünite Atölyesi | Bakılmadı: depo bu oturumda klonlanamadı |

**Durum (22 Aralık 2026), paket 2–6:** `sablonlar/ortak-cati/` yazıldı, sınandı ve parçaları 23 projeye takıldı; üç Kesit projesinde aynı hata satır içinde düzeltildi. Hazır parçaların hangisinin henüz kullanılmadığı paketin README'sinde.

| Paket | Takılı olduğu yer | Kalan |
|---|---|---|
| 2 Arayüz | Sayı alanı koruması 17 projede ortak parçadan | Boş durum: proje kör teste girince. Geri bildirim düğmesi ve alt bilgi zaten `sunucu/olcum`'dan geliyor |
| 3 Tarih | "Bugün" 19 projede ortak parçadan | Ay sonu tekrarı ve vardiya günü projelerin kendi kodunda |
| 4 Arama | Pusula, Destek, İvme, Kıyas, Aday, Nabız, Arıza Defteri, Kalkan, Diyalog | Diğerlerinde ad araması yok ya da kendi sınanmış kodu var |
| 5 MCP kapısı | Anahtar denetimi: Arıza Defteri, Nabız, Kalkan, Zimmet, Diyalog, Pusula | Liste kesme, veri notu ve çift kayıt penceresi projelerin kendi kodunda |
| 6 Rol ve yetki | Hazır, takılmadı | Kim neyi görür kararı proje proje konuşulacak |

**Karar (22 Aralık 2026):** Termin'de "1.500" uyarıyla 1,5 gün okunmaya devam eder; davranış değişmedi.

**Sıradaki:** paket 6 (rol ve yetki), proje proje konuşularak.

**Kural:** Ortak pakette olan bir konuda proje içinde ayrı kod yazılmaz; hata önce pakette düzeltilir, sonra `esitle.sh` ile yayılır.

## Kurum kiti standardı (kör testle paralel)

Kararlar `docs/KURUMA_HAZIR.md` madde 8, 13, 14, 15'te. Uygulama:

1. `araclar/kurulum/sunucu_kit_uret.py`: `${SURUM:-latest}` yerine `${SURUM:?...}`, `.env.ornek`'e o anki sürüm. Kitler yeniden üretilir.
2. Bütün kitlere güncelleme ve geri dönüş bölümü (yedek → güncelle → geri dön) ve kaldırma bölümü.
3. Sürüm kontrolü: şu an yalnız İvme ve Destek'te. İlk girişte seçim kartı + girişte şerit, **ortak küçük paket** olarak bir kez yazılıp projelere eklenir ("ortak çekirdek" kararının ilk denemesi). Yayma sırası `KURUMA_HAZIR.md` bölüm 4.
4. Emanet kitine kurumsal tek oturum (SSO) bölümü; WDL kitinde vekil sunucu / SSO / sağlık kontrolü eksikliği bilinçli mi, sorulacak.
5. **Ortak cihaz ayarları** (`KURUMA_HAZIR.md` madde 16): hareketsizlik kilidi, kritik işlem doğrulaması, her zaman görünen "… olarak işlem yapıyorsunuz". Sürüm kontrolü kartıyla aynı ortak küçük pakette yazılır; önce sahada elde kullanılan projeler (Zimmet, Nabız, Kalkan, Arıza Defteri, Emanet), sonra Pusula ve Destek.
6. **Windows programlarında yeni sürüm denetimi haftalıktan günlüğe** (karar 24 Aralık 2026): kör testler bitince Video İş Etüdü, ShiftFlow, Duruş ve Bütçe Sapma'da (Python) tek sayı değişir (`docs/kararlar.md`).
