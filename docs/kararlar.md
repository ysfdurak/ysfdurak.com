# Kararlar

Tarihli karar kaydı: kararın kendisi, gerekçesi, değerlendirilen seçenekler ve sonucu. Yeni kayıt en üste.

## 25 Aralık 2026: İvme'de çalışan Raporlar'ı görmez

- **Karar (Yusuf):** İvme'de çalışan rolü Raporlar ekranını (etki ve kazanç, rapor oluşturucu) görmez. Rol × ekran testinin yayılımında (ivme#123) çalışanın menüsünde Raporlar olduğu ve bunun hiçbir yerde karar olarak yazılı olmadığı görüldü.
- **Gerekçe:** Genel yetki ilkesi: çalışan yalnız kendi açtığını ve kendine atananı görür. Kişiyi değerlendiren ve toplu sonuç gösteren ekranları yönetici ve kendi ekibi için ekip lideri görür ([ROLLER.md](ROLLER.md)).
- **Kim görür:** Ekip lideri (yöneticisi olduğu etkin çalışanı olan çalışan), bölüm sorumlusu, müdür, direktör, genel müdür, sistem yöneticisi (değişmedi). Akış rolleri (ön değerlendirici, kazanç, puanlama, destek, İK) web'de zaten görmüyordu; aynı raporu veren MCP `kazanc_ozeti` aracını da artık görmez. Yeni bir rol açıkça eklenmedikçe görmez.
- **Değişmeyen:** Çalışanın ana sayfasındaki kendi öneri ve kazanç kutuları yerinde kalır; kazanç kutusu Raporlar yerine kendi tamamlanan önerilerini açar.
- **Uygulama (Claude):** ivme#126 (acil kutusu, yetki): menü, yönlendirici, ekran çizimi ve MCP aynı işlevi kullanır (`lib/model.ts` › `raporGorur`). Hata defteri: "Çalışan Raporlar'ı görüyordu; rol × ekran listesi koddan yazılınca hata onaylandı".

## 19–24 Aralık 2026: Açık işler listesinin ve yayının otomatikleşmesi

- **Karar (kullanıcı, 19 Aralık):** Açık işler listesi elle değil otomatik güncel kalsın; aynı gün üçüncü kez elle kalmış iş görülmüştü. Önerilen beş otomasyondan ilk dördü seçildi: sürüm artınca kurum kiti/paket yayını, 3 günü geçen PR bildirimi (`bekleyen-pr` issue'su), proje dokümanı ve Hâkimiyet kitapçığı eskime denetimi, MCP kaydının kendiliğinden gitmesi (#444, #446, 18 proje PR'ı).
- **Karar (kullanıcı, 20 Aralık):** Canlı liste main'e değil `yapilacaklar` etiketli sabit issue'ya (#453) yazılır (#452). **Gerekçe:** main kuralı PR ve `kontrol` ister; bot PR'ında test onay bekler, dispatch koşusu kurala sayılmaz. **Değerlendirilen:** doğrudan main'e yazmak (ruleset reddetti), bot PR'ı + dispatch (kural saymadı), ruleset'e GitHub Actions istisnası (korumayı gevşetir, seçilmedi). Dosya elle tutulan kaynak olarak kaldı.
- **Karar (kullanıcı, 20 Aralık):** Listeyi değiştiren birleşmemiş PR varsa canlı listenin başında "Bekleyen liste güncellemesi" uyarısı çıkar (#460). Neden: #458 açık beklerken liste "güncel" diye aktarılmıştı.
- **Karar (kullanıcı, 21 Aralık):** Açık PR'lar işe göre gruplanır (aynı dal ya da sürüm öneki atılmış başlık), test durumu özetlenir; grup adıyla toplu onay verilir (#473). **Değerlendirilen:** düşük riskli PR'ları kendiliğinden birleştirmek; seçilmedi (yeşil test çakışmasız birleşme demek değil; Bütçe #47'de görüldü). **Bağlam (kullanıcı):** PR sayısı, farklı sohbetlerde bulunan düzeltmelerin aynı anda çıkmasından artıyor.
- **Karar (kullanıcı, 26 Aralık):** Liste ve canlı issue açık depodan gizli `ysfdurak/yapilacaklar` deposuna taşındı. **Gerekçe:** #453'e bakan bir satış botunun mesajı üzerine liste dışarıdan okundu: parola ya da adres yoktu ama sunucu kurulum adımları, GitHub fatura durumu, gizli depo adları, korumasız demolar ve açık bir kişisel veri hatası tek sayfada duruyordu. **Değerlendirilen:** listeyi ikiye bölmek (her maddede "hangi taraf" kararı ister, seçilmedi), olduğu gibi bırakmak (seçilmedi), eşitlemeyi gizli depoda koşturmak (gizli depoda Actions ödeme sınırına takılıyor, 24 ve 25 Aralık kayıtları), sunucuda koşturmak (elle kurulum ister; açık depoda koşup jetonla uzanmak yetti). **Sonuç:** iş akışı açık depoda koşar, `YAPILACAKLAR_TOKEN` (yalnız o depo: Contents Read, Issues Read+Write, Pull requests Read) ile okur ve yazar; günlüğe madde metni yazmaz. **Açık kalan:** eski liste bu deponun git geçmişinde duruyor (içinde gizli anahtar yok, geçmiş yeniden yazılmadı); jetonun süresi dolunca iş kırmızı biter ve iş izleme bildirir.
- **Karar (kullanıcı, 26 Aralık):** Kalkan, Zimmet, Nabız, Emanet ve Arıza Defteri'nde demo/kurum kipini seçen ayarın varsayılanı kaldırılır: yazılmadıysa sunucu başlamaz; depoyu deneyen için demo komutu eklenir; her projenin sıradaki sürümünde çıkar. **Gerekçe:** ayar unutulunca uygulama girişsiz açılıyordu ve hata vermiyordu. **Değerlendirilen:** varsayılanı kuruma çevirmek (meraklı kullanıcı anlaşılmaz "kurum" hatası görür), olduğu gibi bırakmak (kurum kiti doğru yazıyor ama elle kurulum korumasız). **Bedeli:** `npm start` tek başına açılmaz; karşılığı `npm run demo`. **Sıra:** bu deponun yük kaydı değişikliği (`projeler.json`) proje PR'larından önce birleşir, yoksa gece yük testinde kap açılmaz. Sunucudaki `.env` dosyalarına dokunulmadı: kip her projenin `deploy/docker-compose.ortak.yml` dosyasında.
- **Sunucuya otomatik yayın:** Kullanıcı güncellemelerin mola saatlerinde olmasını istedi (20 Aralık). Başka sohbette `ysf-guncelle` kuruldu (5 dakikada bir; test kapısı, öncesinde yedek, sağlık denetimi, eskiye dönüş). **Açık:** kurulum şu an mola saatini beklemiyor; hangi molalar ve veritabanı yapısını değiştiren sürümlerin onay bekleyip beklemeyeceği henüz kararlaştırılmadı.

## 24 Aralık 2026: İndirilen Windows programlarında yeni sürüm haberi

- **Karar (kullanıcı):** Video İş Etüdü ve ShiftFlow yeni sürümü ekranda bildirir; şimdilik haftada bir. Kör testler bitip projeler oturunca günlüğe iner. Duruş da her açılıştan haftalığa çekildi.
- **Uygulama (Claude):** Video İş Etüdü ve ShiftFlow önce ekrandaki şeritte izin ister. ShiftFlow'un BT belgesi "ağ bağlantısı kurmaz" diyordu; varsayılan davranış bu söze uyar. İzinle GitHub'dan yalnız sürüm numarası okunur. Kurum `guncelleme.json` ile kapatır.
- **Değerlendirilen:** Sormadan denetlemek (belgedeki söz bozulurdu); pencere açmak (ölçümü böler); kendini güncelleyen program (kod imzası yok, Windows uyarısı çıkar).
- **Günlüğe çekerken değişecek tek sayı:** `UpdateRules.IntervalDays` (video-zaman-etudu), `ARALIK_GUN` (ShiftFlow, butce-sapmasi `python/guncelleme.py`), `DENETIM_GUN` (durus-ergonomi).
- **İkinci adım (aynı gün, kullanıcı onayı):** Bütçe Sapma'nın Python sürümü aynı izinli haftalık yolu kullanır (#78). Excel makrosu ve Otopano eklentisi (#32) yalnız indirme sayfasını açan düğme taşır: ağa çıkan makro kurumun güvenlik yazılımına takılabilir. Haberi olmayanlar: Power Query şablonu, Sorgu Haritası `.vsix`, MCP sunucuları, çevrimdışı paketler.

## 23 Aralık 2026: Portföy denetimi sonrası kararlar

Denetim: 35 depo, 223 bulgu (22 kritik). Düzeltmeler yedi pakette (A–G).

- **A paketi (kullanıcı: başla):** Sırdaş sızıntıları, İvme rol kaybı, yedek alarmı, Arıza Defteri Tanımlar sayfası. Öteki paketler ayrıca konuşulacak.
- **Pusula:** Termin ve önceliği yalnız sorumlu ve işi yöneten değiştirir; ekip arkadaşı yorum yazar.
- **Nabız, Arıza Defteri, Nabız Analiz:** Önce hatalar düzeltilir, sonra tek uygulamada birleşir (ilk kurum pilotundan önce).
- **Destek Merkezi:** Access istemcisi kaldırılır. Sahada talep WhatsApp'tan sayıyla geliyor ("5 kişi lazım"), uygun bölüm en çok o kadar kişi gönderiyor. Uygulamaya aynı akış tasarlanacak: sayıyla talep, bir ya da birkaç bölümden gönderim, toplam talebi aşamaz.
- **Kalkan:** Yıllık forklift kontrolünde kontrolü yapan kişi ya da firma ve rapor numarası zorunlu.
- **WDL:** Vardiya bitince ayrıştırma sürer, fazla mesai ayrı yazılır.
- **Yeni özellik:** Toplu durdurma yok; her proje için ayrı ayrı birlikte değerlendirilir.

## 23 Aralık 2026: Kâğıtsız rafta, Netleştir beklemede

### Kâğıtsız ayrı proje olmayacak
- **Karar (kullanıcı):** Rafa kaldırıldı, Rota'dan gizlendi (#591).
- **Gerekçe:** Sahadaki formların çoğu zaten Nabız (vardiya kontrolü), Arıza Defteri, Zimmet (teslim kontrol listesi) ve Kalkan'da (periyodik kontrol, saha turu). Boş formu dijitale çevirmeyi hazır ürünler yapıyor. Tek özgün taraf dolu kâğıdı fotoğraftan okumak; en riskli kısım da o.
- **Değerlendirilen:** Ayrı proje olarak kurmak (kapsam: [kagitsiz.md](kapsam/kagitsiz.md)); çakışma nedeniyle seçilmedi.
- **Öneri (Claude):** Gerçek bir kullanıcı eski kâğıtlarını aktarmak isterse Nabız'a ya da Kalkan'a özellik olarak eklensin; önce kapsamdaki doğruluk testi yapılsın.

### Netleştir beklemede
- **Karar (kullanıcı):** Rota'da "Beklemede" (#591).
- **Gerekçe:** "Bunu zaten yapay zekâya sorarım" itirazı cevapsız; kullanıcı talebi ve kabul ölçütünü kendisi rahat yazıyor.
- **Değerlendirilen:** Hemen yapmak (kapsam: [netlestir.md](kapsam/netlestir.md)). Yeniden açılırsa önce 20 taleplik kör karşılaştırma; öneri 14/20 ve sıfır uydurma, eşik henüz onaylanmadı.

## 21–22 Aralık 2026: sunucuda kendiliğinden güncelleme (ysf-guncelle)

### Elle kurulum bırakıldı; birleşen değişiklik 5 dakikada canlıya çıkar
- **Durum:** Her birleşmeden sonra kullanıcı sunucuda `kurulum-<proje>.sh` çalıştırıyordu; unutulan güncellemeler birikiyordu (21 Aralık'ta 10 proje birden gerideydi).
- **Karar (kullanıcı, 21 Aralık):** Birleşen değişiklik 5 dakika içinde kendiliğinden kurulsun; pilot projeler (Kalkan, Zimmet, Nabız, Arıza) de dahil.
- **Uygulama (#475):** Sunucuda 5 dakikada bir `ysf-guncelle` (cron, root). Projenin kendi kurulum betiğini yusuf olarak çalıştırır; test kapısı (PR testleri ya da main koşusu yeşil), Docker sağlık denetimi, sağlıksızsa eski imaja dönüş, ntfy bildirimi. `sunucu/altyapi/` değişince bütün kurulumlar durur; ilk kurulum elle kalır.
- **Değerlendirilen:** GitHub Actions'tan SSH ile itme. Seçilmedi: SSH anahtarı GitHub'a konurdu, depoya ya da iş akışına sızan biri sunucuda komut çalıştırabilirdi. Bedeli: en çok 5 dakika gecikme. Gece toplu kurulum (03:00) da seçilmedi: düzeltmeler sabaha kalırdı.
- **Sonuç:** 21 Aralık 20:12–20:57 ilk tur 11 servisi kurdu, bozuk çıkan olmadı.

### Güncelleyici kendini de günceller (önce dener, düşerse eskiye döner)
- **Durum:** Güncelleyicinin kendi kodu değişince elle kurulum gerekiyordu; kullanıcı otomatik güncelleme açıkken bunun neden elle olduğunu sordu.
- **Karar (kullanıcı, 22 Aralık):** Güvenli kendini güncelleme kurulsun.
- **Uygulama (#576):** `sunucu/guncelle/` değişince yeni sürüm `python3 -I aday/guncelle.py sinama` ile denenir; geçerse eskisi yedeğe alınıp yerine konur, ilk turu hata verirse yedeğe döner ve o sürüm bir daha denenmez. Sudo/cron (`kurulum-guncelle.sh`) elle kalır.
- **Neden yedek:** Bozuk bir güncelleyici sonraki bütün kurulumları sessizce durdururdu; onu düzeltecek başka otomatik yol yok.
- **Sonuç:** Kullanıcı 23 Aralık'ta son kez elle kurdu; gece takvimi kendiliğinden kuruldu (82 satır).

## 19 Aralık 2026: güncellik radarı, Fabric Apps ve Cloudflare ön izleme derlemeleri

### Radar teknolojiden fazlasını yakalar: yaklaşım ekseni ve geriye dönük tarama
- **Durum:** Microsoft Fabric Apps (Rayfin SDK) hiçbir haftalık raporda geçmedi; kullanıcı haberi kendisi buldu.
- **Karar (kullanıcı):** Radar yalnız teknolojileri değil benzer uygulamalardaki yeni özellikleri, yeni keşifleri, yeni teknolojileri ve yeni yaklaşımları da yakalamalı.
- **Kök neden:** Kaynak listesinde Fabric tek kelimeydi; pencere 7 gündü (radar kurulmadan önce duyurulup sonra önizlemeye geçenler hiç taranmadı); "rapordan uygulamaya" gibi yaklaşımlar için eksen yoktu.
- **Uygulama:** Zamanlanmış görev istemine kaçırmama ekleri: üçüncü eksen (yaklaşım, raporda "Yeni yaklaşımlar"), adıyla resmî kaynaklar (Fabric aylık özeti, yol haritası, yeni öğe türleri), etkinlik takvimi (Build, Ignite, FabCon, re:Invent vb.), her hafta son 90 güne geriye dönük tarama, raporda "Kaçırılan kontrolü". Eklemeden sonraki ilk çalışmada pencere 12 ay. Aynı ekler guncellik-radari becerisi için kartla önerildi.
- **Koruma:** Hata defteri "Haftalık radar Fabric Apps'i kaçırdı" (#426). Otomatik koruma yok (web içeriği); 21 Aralık raporunda Fabric Apps çıkmazsa tarama yetersiz sayılır.

### Kesit Power BI'a Fabric Apps dersi
- **Karar (kullanıcı):** Fabric Apps iş zekâsı tarafında kullanılır; Kesit Power BI'a ders olarak eklensin ve yayımlansın.
- **Uygulama:** `fabric-apps` dersi (kesit-powerbi #60 kaynak, #61 main; 161 ders, 1.459 alıştırma; site sayıları #427). Ana mesaj: iş kuralı anlam modelinde kalır, uygulama ölçüyü yeniden yazmaz.
- **Değerlendirilen:** Kendi Fabric ortamında pilot uygulama; önizleme ve 60 günlük deneme süresi nedeniyle dersten sonraya bırakıldı.

### Kaynak dalı kullanan Kesit projelerinde Cloudflare ön izleme derlemeleri kapalı
- **Durum:** Kesit Power BI, Python ve SQL'de değişiklik önce `kaynak` dalına gider; bu dalda Workers yapılandırması olmadığı için Cloudflare derlemesi her kaynak PR'ında kırmızıydı ve birleştirme aracını durduruyordu.
- **Karar (kullanıcı onayıyla, Claude panelden uyguladı):** kesit-powerbi, kesit-python, kesit-sql Workers ayarlarında "Builds for Preview branches" kapatıldı. Üretim (`main`) derlemesi aynen sürüyor.
- **Bedeli:** `main`'e açılan PR'larda da Cloudflare derleme kontrolü yok; GitHub testleri (doğrulayıcılar, tarayıcı ön testi, paket özeti) sürüyor.
- **Kapsam dışı:** kesit-excel ve kesit-istatistik'te kaynak dalı yok, konu dalları sitenin tamamını içeriyor; oradaki ön izleme derlemesi anlamlı olduğu için açık bırakıldı.

### Türkçe sayfada İngilizce terim büyük harfe Türkçe kuralla çevrilmez
- **Durum:** `lang="tr"` sayfalarda CSS büyük harf "Fabric"i "FABRİC" yapıyordu.
- **Uygulama:** İngilizce modül adı ve üst etiket `lang="en"` ile sarıldı (kesit-powerbi #62, #63). Aynı kural başka Kesit uygulamalarında "i" harfli İngilizce terim büyük harfle gösterilirse geçerli.

## 18 Aralık 2026: rehberler, arama motorları ve trafik

### Rehber örnekleri gerçek veriyle yazılır
- **Karar (kullanıcı):** Rehberlerdeki örnekler ölçülmüş gibi uydurulmuş değerlerle değil, kaynağı belli gerçek veriyle yazılır. Varsayım varsa "varsayım" diye işaretlenir.
- **Gerekçe:** Kaynaksız "ölçüldü" ifadesi okuyucuyu yanıltır, uzman okuyucuda güveni bozar ve arama motorlarının özgün/güvenilir içerik ölçütüne ters düşer.
- **Uygulama:** Gürültü rehberi NIOSH HHE 2021-0111-3391 verisiyle, 7 israf rehberi kullanıcının tekstil dikim hattı iş etüdüyle, titreşim rehberi NIOSH HHE 2012-0182 ve Motmans 2012 verisiyle yazıldı.
- **Koruma:** `scripts/iddialar.test.mjs` "Rehberde ölçüm iddiası kaynaklı ya da senaryo olarak işaretli" testi; hata defterinde "Rehber örneği ölçülmüş gibi yazılmıştı".

### Ana trafik kaynağı arama motorları; LinkedIn kullanılmaz
- **Karar (kullanıcı):** Siteye ziyaretçi arama motorlarından gelmeli. LinkedIn tanıtım kanalı olarak önerilmez.
- **Uygulama:** Google Search Console'da yeni ve yenilenen 11 sayfa için dizine ekleme istendi. Bing Webmaster Tools'a site Search Console'dan içe aktarıldı (18 Aralık). Cloudflare Crawler Hints 21 Aralık'ta açıldı; Yandex Webmaster kullanıcıda bekliyor.
- **İzleme:** 4 Ocak 2027 zamanlanmış görevi Search Console ve Bing Webmaster verisini birlikte değerlendirir.

### Rehberler iki ürüne yığılmasın; konu seçiminde sıralama şansı hesaba katılır
- **Durum:** 29 Türkçe rehberin 18'i Duruş ya da Video İş Etüdü'ne bağlanıyordu.
- **Karar (kullanıcı):** Rehberler başka ürünlere de yayılsın; yeni konu seçilirken o aramada kaçıncı sıraya çıkabileceğimiz düşünülsün.
- **Değerlendirilenler:** Monte Carlo proje süresi (rakip az, akademik), DAX CALCULATE (Türkçe içerik boşluğu), yetkinlik matrisi, kullanılmayan ölçüler (EN), RACI ve SQL JOIN (büyük sitelerin hâkim olduğu aramalar, ertelendi).
- **Uygulama:** Monte Carlo (TR/EN, Termin Olasılığı) ve DAX CALCULATE (TR, Kesit Power BI) rehberleri yayında; yeni "Proje Planlama ve Termin Riski" kümesi açıldı. Sonraki dalga (yetkinlik matrisi, kullanılmayan ölçüler) henüz karara bağlanmadı.

### Formlar tek sayfada; rehberler birbirine bağlı
- **Karar:** Rehberlerdeki indirilebilir formlar `/tr/formlar/` ve `/en/worksheets/` sayfalarında toplanır; her rehbere en az iki rehberden metin içi bağlantı gelir.
- **Gerekçe:** "ücretsiz form" aramaları için tek giriş sayfası; iç bağlantı yeni sayfaların taranmasını ve sıralamasını destekler.
- **Koruma:** `scripts/iddialar.test.mjs` "Her rehbere en az 2 rehberden metin içi bağlantı gelir" testi.

## 21 Aralık 2026: Bing uyarıları

### Arama başlığı sayfadaki başlıktan ayrı yazılır
- **Durum:** Bing Webmaster "başlıklar ve açıklamalar kısa" dedi. 116 sayfanın 31'inde başlık 30 karakterin altında ("Kıyas | Yusuf Durak"), 31'inde 65'in üstünde, 23'ünde açıklama 120'nin altındaydı.
- **Karar:** Arama sonucuna özel başlık ve açıklama `src/data/arama.ts`'te durur; sayfada görünen H1 ve metin değişmez. Proje başlığı marka adından hemen sonra ne işe yaradığını söyler.
- **Neden ayrı dosya:** H1'i uzatmak sayfayı ağırlaştırırdı; bütün arama metinlerini tek yerde görmek tekrarı ve üslup farkını önler.
- **Koruma:** `scripts/arama-kontrolu.mjs` (başlık 30–65, açıklama 110–155 karakter, tekrar yok), her PR'da. Sınırlar Bing'in resmî sayısı değil, sektörde önerilen aralıktır.

### IndexNow: yayından sonra yalnız değişen sayfa bildirilir
- **Karar:** `indexnow.yml`, Cloudflare derlemesi başarılı olunca canlı sayfaların metnini önceki yayınla karşılaştırır, farklı olanları tek istekte bildirir. Crawler Hints de açık kalır.
- **Seçenekler:** Yalnız Crawler Hints (değişikliği önbellekten tahmin eder) ya da her yayında bütün sayfalar (değişmeyeni bildirmek gereksiz yük). İkisi de "gerçekten değişen sayfa"yı bilmiyor.
- **Sınır:** Google IndexNow kullanmaz; orada Search Console ve site haritası geçerli. Alt alan adları (Kesit dahil) bu iş akışında yok, onları Crawler Hints kapsar.

### Site haritasında tarih yalnız biliniyorsa yazılır
- **Durum:** Her derleme bütün adreslere o anın saatini yazıyordu; hiçbir şey değişmese de "hepsi bugün değişti" görünüyordu.
- **Karar:** `lastmod` yalnız rehberlere, ön bilgideki `updated` tarihiyle yazılır; diğer sayfalarda alan yoktur.

## 22 Aralık 2026: İş etüdü rehberlerinin İngilizcesi ve Fine-Kinney örneği

### Dört iş etüdü rehberi İngilizce yayında
- **Karar (kullanıcı):** Dikim hattı vakasıyla yenilenen dört rehberin İngilizcesi de yayınlansın (17 Aralık).
- **Uygulama:** `time-study`, `work-sampling`, `fishbone-5-whys` yeni; `yamazumi-line-balancing` yeniden yazıldı; 11 İngilizce çizim `scripts/en_ceviri.py` ile Türkçesinden üretilir; dört İngilizce form TR ile aynı sayıları verir (test). PR #374. 4 Ocak 2027 değerlendirme görevi yedi İngilizce rehberin hepsine bakar.

### Fine-Kinney rehberine L tipi matris ve altı satırlık örnek
- **Karar (kullanıcı):** Search Console sonrası açık kalan öneri uygulansın: L tipi (5×5) matris ve risk analizi örneği bölümleri (PR #375).
- **Gerçekçilik:** Kullanıcı puanların gerçek örneklerle karşılaştırılmasını istedi. Forklift (720→120) ve raftan düşme (270) yayımlanmış örneklerle aynı; akü şarj 200→720 ve ıslak rampa 63→126 düzeltildi (PR #549). Alçak paletten koli 420 üst sınırda bırakıldı; şiddetin 7 mi 3 mü olacağı kullanıcıya soruldu.

## Rapor Çantası: beş rapor aracı tek kartta (23 Aralık 2026)
- Measure Sieve, Sorgu Haritası, Kıyas, Sırdaş ve Sentetik Veri Atölyesi ana sayfada ve Projeler'de tek karttır; kart `/tr/rapor-cantasi/` (EN `/en/report-toolkit/`) sayfasına gider.
- Kart beş projeyi adıyla ve sorusuyla listeler, bölüm başlığının altında "7 proje: 5 tanesi Rapor Çantası kartında" yazar; yoksa sayı ile kart sayısı uyuşmuyor görünüyordu (kullanıcı bulgusu).
- Araçların kendi proje sayfaları durur: aramadan gelen ziyaretçi onlara gelir. Proje sayıları değişmez (kart süzgeçte beş sayılır).
- Son açılan araç yalnız tarayıcıda hatırlanır ve en üste çıkar. Kaynak: `src/data/canta.ts`.
- **Sıra (24 Aralık 2026, kullanıcı):** Claude Kıyas'ı ilk sıraya almayı önerdi (Excel kullanan daha çok); kabul edilmedi, sıra aynı kalır (Power BI ilk).

## Sürüm düzeni: bulmak ile yayınlamak ayrıldı (24 Aralık 2026)
- **Durum:** Sürekli yeni bulgu çıkıyor, bulgular geldikçe sürüm çıkılıyordu.
- **Karar (kullanıcı):** Bazı geliştirmeler bekletilip başka değişikliklerle birlikte çıksın; yanlış veri gösterme riski olan projeler bunun dışında; kör testlerden sonrası için yol haritası çizilsin.
- **Uygulama:** Acil / sıradaki sürüm / fikir ayrımı, proje başına tek taslak PR ve Aktif / Bakım / Dondurulmuş sınıfları: `docs/YOL_HARITASI.md`.
- **Yorum (Claude):** Yanlış veri riski olan projelerde istisna sonucu etkileyen bulgu içindir; görünüm ve metin düzeltmesi orada da bekler. Tam muafiyet en sık sürüm çıkan projeleri düzenin dışında bırakırdı.
- **Bedel:** Küçük kusurlar bir süre canlıda kalır.

### Türkçe rehberler dizine girmiyor: önce iç bağlantı, sonra dizin isteği (26 Aralık 2026)
- **Bulgu:** Search Console'da (27 Kasım–24 Aralık: 24 tıklama, 1.596 gösterim, ortalama konum 29,4; dizinde 621, dışında 420 sayfa) 33 Türkçe rehberin 22'si "Tarandı, dizine eklenmedi"; İngilizce rehberlerde sıfır. 18 Aralık'taki 11 dizin isteği sonucu değiştirmedi.
- **Rakip karşılaştırması:** Türkçe sorgularda (REBA, NIOSH, 8D) ilk sayfa PDF, akademik makale ve 1.100–3.800 kelimelik şirket yazıları; içerik rekabet edebilir, engel dizin. İngilizce ana sorgularda (CDC, OSHA, ErgoPlus) ilk sayfa gerçekçi değil; uzun sorgular hedeflenir.
- **Karar (kullanıcı):** Birinci dalga uygulansın: ana sayfadan her rehbere bağlantı, gezinti yolu işaretlemesi, eski adres yönlendirmeleri. Rehberlere ayrı yazar kutusu eklenmez.
- **Karar (kullanıcı, yazar satırı):** Rehberlerde kişi adı yerine site adı yazılır (görünen satır ve işaretlemede yazar/yayıncı: ysfdurak.com). Hakkımda ve proje sayfaları değişmedi.
- **İkinci dalga (uygulandı):** REBA, NIOSH, OWAS ve Fine-Kinney rehberlerine SSS bölümü (cevaplar sayfadaki tablo ve örnekten); SSS bölümü olan 19 rehberde FAQPage işaretlemesi yazıdan üretilir. Google SSS kutucuğunu çoğu siteye göstermiyor; amaç soru sorgularıyla eşleşme. 10 Türkçe rehber için dizin isteği gönderildi.
- **Üçüncü dalga (uygulandı, 26 Aralık):** 8D rehberinin İngilizcesi (`/en/guides/8d-problem-solving/`) ve iki dilli 8D formu; NIOSH rehberine üst rafa yerleştirme örneği (iki dilde, varış noktası hesabı); NIOSH ve REBA'ya mevzuat bölümü (Elle Taşıma İşleri Yönetmeliği m. 5, 6, 8 ve Ek-1; Risk Değerlendirmesi Yönetmeliği). Yönetmelikte kilogram sınırı olmadığı açıkça yazıldı.
- **Form PDF'leri (uygulandı, 26 Aralık):** 30 PDF'te rehber adresi tıklanır bağlantı oldu; belge bilgisinde yazar `ysfdurak.com`, konu rehberin adresi, başlıktan kişi adı çıktı. `scripts/pdf_baglanti.py` üreticilerin son adımı; `scripts/test_form_pdf.py` her PDF'te bağlantıyı, hedef rehberin varlığını ve o rehberin formu sunduğunu denetler. Görünüm değişmedi (40 sayfa piksel karşılaştırması).
- **Bakıldı, değişiklik gerekmedi:** Arıza Defteri API uçları (`X-Robots-Tag: noindex` dönüyor; robots.txt engeli eklenmez). İvme manifest ve Pusula `.well-known` adresleri zararsız.
- **İngilizce Atölyesi (100 dizin dışı sayfa):** bağlantı yapısı sağlam (ana sayfa → konu dizini → 197 konu, her konudan komşularına bağlantı). 193 konu sayfasının hepsi 284–513 kelime ve aynı şablondan; dizine giren ile girmeyen arasında uzunluk farkı yok. Yapısal düzeltme yok; kaldıraç içerik derinliği.
- **Karar (kullanıcı, 26 Aralık):** İngilizce Atölyesi'nde önce gösterim alan konular derinleşir, sonuç ölçülür, sonra yayılır. İlk grup sekiz konu (can, must / have to, have got, past continuous, subject pronouns, although / however / despite, discourse markers, nominalisation): aranan sorulara göre ek bölümler, 400–570 kelimeden 700–1.000 kelimeye (ingilizce-ogrenme-atolyesi#72; kaynak `tools/konu-ek.mjs`, ölçüm tabanı o deponun `docs/PROJE.md` 5.15). Üç hafta sonra aynı sekiz sayfanın konumu ve dizin durumu karşılaştırılır.
- **Karar (kullanıcı, 26 Aralık):** Duruş'un ürettiği raporlarda yazar adı kalır (program ürün, rapor onun çıktısı); site adına çevrilen yalnız sitedeki rehberler ve form PDF'leri. Kesit için o gün yazılan "752 sayfadan 21'i dizin dışı, işlem gerekmez" yanlıştı (düzeltme aşağıda).
- **Ana sayfa bağlantısı varsayımı zayıfladı:** İngilizce Atölyesi'nde aynı derinlikteki sayfaların yarısı dizinde. Türkçe rehberlerdeki sonucu 4 Ocak ölçümü gösterecek.
- **Yeniden okuma (28 Aralık; rapor 25 Aralık tarihli):** dizinde 630, dışında 787. Artış Kesit'ten: 355 adres "Keşfedildi", 24 adres "Tarandı" (752'nin yaklaşık yarısı). Türkçe rehber sayısı 22'de kaldı; 18'i 26 Aralık'ta yeni hâliyle yeniden tarandı ve yine alınmadı. Yani bu rehberlerde engel keşif ya da tarama değil, Google'ın sayfayı dizine almaya değer bulmaması; iç bağlantı ve dizin isteği tek başına yetmiyor.
- **İngilizce Atölyesi aramadan düştü (29 Aralık):** günlük gösterim 12 Aralık'ta 45, 14'ünde 4, 16'sından sonra 0; denetlenen altı sayfanın altısı dizin dışında. Yukarıdaki "bağlantı yapısı sağlam" cümlesi yanlıştı: uygulama açılınca ana sayfada konu bağlantısı kalmıyordu. Düzeltildi (ingilizce-ogrenme-atolyesi#74); 300 tek kelime sayfasının hepsi dizine kapatıldı. Google'ın gerekçesi bilinmiyor; tarih Aralık spam ve çekirdek güncellemeleriyle örtüşüyor.
- **Karar (kullanıcı, 29 Aralık):** kelime sayfaları kapatılır, 16 Ocak ölçümünün tabanı düzeltilir. Rehber başlıklarına ve metinlerine 2–3 hafta dokunulmaması ve dış bağlantıya ağırlık verilmesi öneridir.
- **İzleme:** 4 Ocak 2027 görevi "Tarandı, dizine eklenmedi" listesindeki Türkçe rehber sayısını 22 ile karşılaştırır.
- **Koruma:** `scripts/ic-baglanti.test.mjs`; hata defterinde "Türkçe ana sayfa rehberlere doğrudan bağlanmıyordu".

## Kullanım yolları: her projede aynı üç kapı (26 Aralık 2026)
- **Durum:** Portföyde gerçek kullanıcı yok. İnceleme üç engel gösterdi: (1) büyük şirkette çalışan kişi izinsiz program kuramıyor, makro çalıştıramıyor ve şirket dosyasını dış bir siteye koyamıyor; (2) Windows programları imzasız olduğu için "Tanınmayan yayımcı" uyarısıyla açılıyor; (3) depoların açılış sayfaları tutarsız: biri "Kurulumsuz dene" ile, öteki teknik karşılaştırma tablosuyla başlıyor.
- **Karar (kullanıcı):** Her projede aynı üç kapı, aynı adla ve aynı sırada durur:
  1. **Dene** (EN: *Try it*): sitede, örnek veriyle; kurulum ve hesap yok.
  2. **Kendi bilgisayarında çalıştır** (EN: *Run it on your own computer*): kurulum izni gerektirmeyen en hafif yol. Tarayıcı araçlarında tarayıcıdan "Yükle" (çevrimdışı çalışır); masaüstü sürümü olanlarda tarayıcı uygulaması ile Windows programı yan yana.
  3. **Kurumda kur** (EN: *Deploy it in your organisation*): kurum kiti.
- **Karar (kullanıcı, iki sürüm):** Tarayıcı ve Windows sürümleri aynı işi yapar ve eşit sunulur; amaç kişinin hangisini kullanabiliyorsa onu kullanmasıdır. Biri öne alınmaz. Fark varsa seçim satırında tek cümleyle yazılır. İki sürümlü projede eşdeğerlik denetimi zorunludur (Duruş `tools/masaustu-esit.mjs`, Zaman Etüdü `Shared/esdeger-ornekler.json`).
- **Karar (kullanıcı, mağaza):** Microsoft Store'a girilmez. İki program için ayrı hesap, inceleme süreci ve istatistik kaynağı değmez.
- **Öneri (Claude; kullanıcı ayrıca karar vermedi):** Kod imzalama sertifikası alınmasın. Windows'un uyarısı imzaya değil dosyanın indirilme geçmişine bakıyor (2024'ten beri pahalı sertifika da uyarıyı kaldırmıyor); indirme sayısı azken sertifika uyarıyı gidermez. Uyarının nedeni ve dosyayı doğrulama yolu indirme bağlantısının yanında yazılır.
- **İlke:** Site demoyu gösterir; gerçek veriyle çalışmak isteyen ikinci ya da üçüncü kapıyı kullanır. Kimseden şirket dosyasını siteye koyması istenmez.
- **Uygulama (ilk tur, taslak):** Ölçü Eleği (measure-sieve #58) ve Sorgu Haritası (sorgu-haritasi #69) uygulama olarak yüklenir ve çevrimdışı çalışır hâle geldi, açılış sayfaları üç kapıyla başlıyor; Duruş'ta açılış sayfası (durus-ergonomi #97). Kullanıcı bu üç projeyi LinkedIn'de tanıdıklarına özel mesajla gösterecek; yapı öteki depolara o denemenin sonucuna göre yayılır.
- **Yayılırken:** tarama kuralı (açılış sayfasında üç kapı var mı, bağlantılar açılıyor mu), çevrimdışı testinin ortak şablona alınması, her kapının ayrı sayılması, "verin nereye gidiyor, neden imza yok" için tek ortak sayfa.
- **Bulundu:** dört projenin kurulum belgesi olmayan çevrimdışı çalışmayı vaat ediyordu; hata defterinde "Kurulum belgesi uygulamada olmayan çevrimdışı çalışmayı vaat ediyordu". Düzeltmeler: measure-sieve #58 (özellik eklendi), kiyas #53, tesvik-laboratuvari #39, sentetik-veri-atolyesi #51 (belge düzeltildi).
- **Bedel:** İki sürümü eşit tutmak her değişiklikte çift iş. Windows kapısında uyarı kalır. Çevrimdışı çalışan her projede önbellek adını güncelleme yükü gelir (CI denetler).
- **Koruma:** `araclar/kurulum/statik_paket.py` (`cevrimdisi_iddiasi`); depolarda `tools/sw-liste.mjs`, `tools/sw-kontrol.mjs`, `tests/ekran/cevrimdisi_testi.py`.

## Portföy turu kararları (1 Ocak 2027)
- **Karar (kullanıcı):** "Her şeyi sıfırlama" düğmesinin ortak adı **Sıfırla** (EN: *Reset*); `araclar/portfoy/sozluk.json`. "Baştan başla" diyen Kesit Power BI ve Otopano bu ada geçer.
- **Karar (kullanıcı):** 19 tanıtım videosu (15–43 gün eski, sonrasında 40–191 commit) kör testler bitince toplu yeniden çekilir; o zamana kadar tek tek çekilmez.
- **Karar (kullanıcı):** Başarı ölçütü: her yayındaki projeye ortak başlangıç ölçütü "ayda ≥ 3 arama motoru yönlendirmesi"; ayrıntı `docs/BASARI_OLCUTLERI.md`, Nisan 2027'de proje bazında ayrılması sorulur.
- **Karar (kullanıcı):** Ünite Atölyesi gizli depo olduğu için PR'da ortak kural iş akışı eklenmez (Actions dakikası); bulguları elle `tara.py` ile düzeltilir. Envanterde `kurallar` muafiyeti.
- **Karar (kullanıcı):** İngilizce Atölyesi ortak tura girer (`klon` muafiyeti kalktı); Otopano yayında sayılır, istemci ve ajan listelerine girdi.
- **Karar (kullanıcı):** Ocak önceliği: kurum kipi PR testleri (Aday, İvme, Destek, Diyalog, Termin, Arıza Defteri) ve zaman matrisi (İvme, Nabız).

