# Birleştirilmiş adaylar

### M1 · [Blocker] · Şef
Claim: Nabız'da kaydedilen duruş Kayıp ve OEE ekranına hiç yansımıyor: 600 dakikalık duruş kaydından sonra ekipmanın duruşu, kullanılabilirliği, depo OEE'si ve Pareto aynı kalıyor; oysa kayıt formu "OEE ve Pareto bunlardan hesaplanır" diyor.
Repro: http://localhost:8081/ · 390×844 · 1) Kişi seç: Operatör, Cem Öz. 2) #/kayip 30 gün: FL-02 satırını ve "Duruş" saatini not et. 3) #/durus/FL-02: ilk tür, 600 dk, Kaydet. 4) #/kayip aç, yenile.
Look for: FL-02 hâlâ %79,2 · K %100 ile en iyi ekipman; "23,4 sa duruş" ve Pareto değişmiyor. API /v1/kayip?gun=7: FL-02 durusDk 0→0, depo 463→463.
Source: P C1, F C4
Also (F4):  Uygulamadan kaydedilen 600 dakikalık duruş, Kayıp sayfasındaki OEE, 6 büyük kayıp ve Pareto değerlerini değiştirmiyor; form ise "OEE ve Pareto bunlardan hesaplanır" diyor. | Look for: FL-06 satırı hâlâ K %100, OEE %78,3; "23,4 sa duruş"; "Kurulum ve ayar 0 dk · 0". Kartta "Fren ayarı bozuk 10 sa" görünüyor.

### M2 · [Blocker] · Şef
Claim: "Ekipman çalışamıyor/Duruyor" işaretli kırmızı etiketlerin süresi kullanılabilirliğe girmiyor: son 7 günde kapanan 20 duruş etiketi toplam 81,3 saat, Kayıp ekranı 7 günde yalnız 7,7 saat duruş gösteriyor.
Repro: http://localhost:8081/ · 390×844 · 1) #/etiketler Kapalı → Excel'e aktar. 2) Duruş=evet satırlarında kapanış−açılış topla. 3) #/kayip 7 gün.
Look for: CSV toplamı ≈81 saat (20 satır); ekranda "7,7 sa duruş", K %99,6.
Source: P C2, F C5
Also (F5):  "Ekipman çalışamıyor" işaretli etiketlerin süresi kullanılabilirliğe yansımıyor: son 7 günde kapanan 20 duruşlu etiket toplam 81,3 saat, Kayıp ise aynı 7 gün için 7,7 saat duruş gösteriyor. | Look for: CSV toplamı ≈81,3 sa; ekran "Kullanılabilirlik %99,6 / 7,7 sa duruş".

### M3 · [Blocker] · Şef
Claim: RT-02 15.12 14:50'den beri "Duruyor" iken Kayıp ekranında (7 gün) kullanılabilirliği %100.
Repro: http://localhost:8081/ · 390×844 · 1) Ana liste: RT-02. 2) #/kayip → 7 gün → Ekipman OEE tablosu RT-02.
Look for: Listede "Duruyor", tabloda "RT-02 %78,1 %100 …". 24 saatten uzun duruş.
Source: P C3, F C6
Also (F6):  FL-07 16.12'de 16:43–21:04 "duruyor" etiketliyken (4 sa 21 dk) son 7/30 gün kullanılabilirliği %100 ve duruşu 0 dk. | Look for: Etiket: "Ekipman çalışamıyor", 16:43 → 21:04. OEE CSV: FL-07;…;Duruş (dk)=0;Kullanılabilirlik=100.

### M4 · [Blocker] · Şef / yönetici
Claim: Özet ekranında 30 gün seçilince kontrol uyumu %20 (312/1530) görünüyor; 7 günde 312/357 (%87). Yapılan kontrol sayısı iki dönemde aynı: kayıt yalnız 7 gün var ama payda 30 gün alınıyor.
Repro: http://localhost:8081/ · 390×844 · #/ozet → 7 gün, sonra 30 gün.
Look for: "30 gün uyum %20 · 312/1530 kontrol"; ekipman tablosunda FL-01 19/90 %21 (7 günde 19/21 %91).
Source: P C4, F C10
Also (F10):  Özet 30 gün görünümü kontrol uyumunu %21 gösteriyor; demo kontrol kaydı yalnız son 7 günde var, 30 günlük bütün vardiyalar paydaya giriyor. | Look for: "30 gün uyum %20 ya da %21, 312/1530 kontrol"; 7 gün görünümü "%87, 312/357" (aynı 312 kayıt).

### M5 · [Major] · Şef
Claim: "N ekipman duruyor" ekipman değil etiket sayıyor: aynı RT-01 için iki "çalışamıyor" etiketi açılınca sayı 2'den 4'e çıkıyor.
Repro: http://localhost:8081/ · 390×844 · 1) Operatör Cem Öz. 2) #/ozet "Açık kırmızı" alt yazısını not et. 3) #/etiket-ac/RT-01: Kırmızı, 1. madde, "Ekipman çalışamıyor", aç. 4) 2. maddeyle tekrarla. 5) #/ozet.
Look for: "2 ekipman duruyor" → "4 ekipman duruyor"; gerçekte 3 ekipman.
Source: P C5

### M6 · [Major] · Şef
Claim: Devam eden duruş kaydı açılınca ekipman ne ana listede "Duruyor" oluyor ne Özet'teki duran ekipman sayısı artıyor.
Repro: http://localhost:8081/ · 390×844 · 1) Operatör. 2) #/durus/FL-03, bir tür seç, "Duruş hâlâ devam ediyor" işaretle, Kaydet. 3) #/ ve #/ozet.
Look for: FL-03 kartında yalnız "Kontrol 16:08"; "2 ekipman duruyor" aynı. Oysa #/e/FL-03 "Devam ediyor" gösteriyor.
Source: P C6, F C17
Also (F17):  Başlatılmış ve süren bir duruş kaydı olan ekipman, ekipman listesinde "Duruyor" görünmüyor ve Özet'teki duran ekipman sayısına girmiyor. | Look for: Kartta "Devam ediyor"; listede FL-03 için "Duruyor" yok; Özet hâlâ "1 ekipman duruyor" (RT-02).

### M7 · [Blocker] · Operatör
Claim: Etiket formunda elle seçilen "Kırmızı", ardından kontrol maddesi seçilince uyarısız "Beyaz"a dönüyor; "Ekipman çalışamıyor" kutusu da kayboluyor.
Repro: http://localhost:8081/ · 390×844 · 1) #/etiket-ac/KV-01. 2) Etiket rengi: Kırmızı. 3) Kontrol maddesi: "Bant ortada, kayma ve yırtık yok". 4) Renge bak.
Look for: Seçili renk Beyaz; kırmızı etiket bakım ekibine gitmez.
Source: P C7

### M8 · [Major] · Operatör
Claim: Beyaz sınıfındaki bir madde (ör. KV-01 bant) seçilince renk Beyaz olur ve "Ekipman çalışamıyor" kutusu gizlenir; renk yeniden elle Kırmızı yapılmadan duran ekipman bildirilemez ve bunu söyleyen bir metin yok.
Repro: http://localhost:8081/ · 390×844 · #/etiket-ac/KV-01, madde "Bant ortada…" → "Ekipman çalışamıyor" kutusunu ara.
Look for: #durus etiketi "gizli" sınıfında.
Source: P C8

### M9 · [Major] · İlk kez gelen
Claim: Kişi seçmeden doldurulan etiket formu, "Etiketi aç" sonrası gelen kişi seçimi yapılınca boşalıyor (açıklama siliniyor).
Repro: http://localhost:8081/ · 390×844 (temiz oturum) · 1) Kişi penceresini Kapat. 2) #/etiket-ac/KV-01, açıklama yaz, Etiketi aç. 3) "Önce kim olarak çalıştığını seç" → Operatör → Cem Öz.
Look for: Form yeniden çizilir, Açıklama boş.
Source: P C9

### M10 · [Blocker] · Operatör / emniyet
Claim: Kontrolde emniyet maddesi "Sorun var" ile kaydedilip etiket açılmadan çıkılırsa ekipman "duruyor/kullanma" sayılmıyor; kayıt yalnız "2 sorun" yazısında kalıyor.
Repro: http://localhost:8081/ · 390×844 · 1) Operatör. 2) #/kontrol/ST-02: bariyer/fotosel maddesine Sorun var, diğerleri Tamam, Kaydet. 3) Etiket açmadan "Ekipman listesi". 4) #/ , #/ozet, #/etiketler.
Look for: ST-02 kartında kırmızı/Duruyor yok, "Açık etiket yok", şef özetinde açık emniyet sorunu yok.
Source: P C10, F C2
Also (F2):  Emniyet maddesinde (fren) "Sorun var" kaydedilip etiket açılmadan çıkılınca ekipman listesinde ve kartta "Duruyor", "Emniyet" ya da "etiket açılmadı" uyarısı çıkmıyor. | Look for: RT-01 satırı yalnız "Kontrol HH:MM · 1 sorun"; kartta "AÇIK ETİKETLER (0)"; Özet "1 ekipman duruyor" olarak değişmeden kalıyor.

### M11 · [Major] · Emniyet
Claim: Aynı vardiyada ikinci kontrol, açık emniyet sorununu siliyor: 2 sorunlu kontrolden sonra başka operatör 1 saniyede hepsini Tamam yapınca "Ekipman vardiyaya hazır" ve kart "sorun yok".
Repro: http://localhost:8081/ · 390×844 · C10'dan sonra: kişi Derya Tekin, #/kontrol/ST-02 hepsi Tamam, Kaydet; #/e/ST-02.
Look for: "1 saniye sürdü. Ekipman vardiyaya hazır." ve "Bu vardiyanın kontrolü yapıldı … sorun yok".
Source: P C11

### M12 · [Major] · Şef
Claim: 2 saniyede bitirilen kontrol uyarısız kabul ediliyor; ekran bunu "hazır" diye onaylıyor, oysa uygulama madde başına 6 sn altını "bakılmadan işaretlenmiş olabilir" sayıyor.
Repro: http://localhost:8081/ · 390×844 · Operatör, #/kontrol/ST-02 hepsini hızla Tamam, Kaydet.
Look for: "1-2 saniye sürdü. Ekipman vardiyaya hazır."
Source: P C12

### M13 · [Major] · Operatör
Claim: Açık iki kırmızı etiketi (ezilmiş akü kablosu, gevşek zincir) olan RT-04'ün kontrolü "sorun yok"; kontrol ekranı açık etiketi hatırlatmıyor.
Repro: http://localhost:8081/ · 390×844 · #/e/RT-04; sonra #/kontrol/RT-04.
Look for: "16:29 … sorun yok" ile "AÇIK ETİKETLER (2)" yan yana; kontrol ekranında açık etiketten söz yok.
Source: P C13, F C1
Also (F1):  "Ekipman çalışamıyor" işaretli açık kırmızı etiketi olan RT-02'de vardiya kontrolü uyarısız yapılıyor ve sonuç ekranı "Ekipman vardiyaya hazır." diyor. | Look for: Sonuç metni "1 saniye sürdü. Ekipman vardiyaya hazır."; aynı anda #/e/RT-02 "AÇIK ETİKETLER (1) … Direk zinciri bir tarafta gevşek … Duruyor".

### M14 · [Major] · Teknisyen
Claim: Kişi penceresi teknisyenin "bakımı kaydeder" dediği hâlde bakım kaydı girilecek ekran yok: geciken ST-02 kartında yalnız Kontrol, Etiket aç, Duruş kaydet var.
Repro: http://localhost:8081/ · 390×844 · Teknisyen Murat Kaya; #/bakim → ST-02.
Look for: "Bakım yapıldı" benzeri bir eylem yok; gecikme uygulamadan kapatılamaz.
Source: P C14, F C8
Also (F8):  Teknisyen rolü "bakımı kaydeder" diye tanıtılıyor, ama geciken ST-02 kartında ve Bakım sayfasında bakım yapıldı kaydı girilecek hiçbir düğme yok. | Look for: Karttaki eylemler yalnız "Vardiya kontrolünü başlat", "Etiket aç", "Duruş kaydet"; rol metni "Etiketleri üstlenir, onarır, bakımı kaydeder."

### M15 · [Major] · Yönetici
Claim: Aynı ekranda "En büyük kayıp hız (%22)" yazarken "6 büyük kayıp" listesinde "Hız düşüklüğü 0 dk · 0".
Repro: http://localhost:8081/ · 390×844 · #/kayip 30 gün.
Look for: İki ifade birlikte; hız kaybı 120.609 dk (API) listede 0.
Source: P C15, F C13
Also (F13):  Kayıp sayfası en büyük kaybın "hız (%22)" olduğunu söylerken aynı sayfadaki "6 büyük kayıp" listesinde "Hız düşüklüğü 0 dk · 0" yazıyor. | Look for: "En büyük kayıp hız (%22)" ve "Hız düşüklüğü / 0 dk · 0".

### M16 · [Major] · Yönetici
Claim: Duruş toplamı iki yerde farklı: kartta 23,4 sa; "6 büyük kayıp (duruş süresi)" toplamı 24,5 sa (16,3+7,1+1,1). 90 günde 71,7'ye karşı 78,9 sa.
Repro: http://localhost:8081/ · 390×844 · #/kayip 30 ve 90 gün, satırları topla.
Look for: 976+427+67=1470 dk = 24,5 sa; kart 1403 dk = 23,4 sa.
Source: P C16

### M17 · [Minor] · Yönetici
Claim: 90 günde OEE çarpımı ekrandakini vermiyor: %99,7 × %78,2 × %99,6 = %77,7; kartta %77,8.
Repro: http://localhost:8081/ · 390×844 · #/kayip 90 gün; #/kayip altındaki "OEE nasıl hesaplanıyor?".
Look for: Ham değerle: 0,99714×0,7822×0,99601=0,7769; gösterilen 0,778.
Source: P C17

### M18 · [Minor] · Yönetici
Claim: Süre dağılımında "Duruş %0" yazıyor, 23,4 saat duruş varken; Kalite ise ondalıklı (%0,3).
Repro: http://localhost:8081/ · 390×844 · #/kayip 30 gün, "Planlı süre nereye gitti?".
Look for: "Duruş %0" "Kalite %0,3"; 1403/559596=%0,25.
Source: P C18, F C41
Also (F41):  "Planlı süre nereye gitti?" göstergesinde duruş payı "%0", onunla neredeyse eşit olan kalite payı ise "%0,3" yazıyor; aynı sayfada 23,4 saat duruş var. | Look for: "Duruş %0 … Kalite %0,3".

### M19 · [Minor] · Yönetici
Claim: Ekipman tablosunda K sütunu tam sayıya yuvarlandığı için duruşu olan ekipmanlar %100 görünüyor (RT-02 176 dk duruş, %100).
Repro: http://localhost:8081/ · 390×844 · #/kayip 30 gün; CSV ile karşılaştır.
Look for: Ekranda RT-02 K %100, CSV'de 99,5 (99,5→100).
Source: P C19, F C42
Also (F42):  Ekipman OEE tablosunda kullanılabilirlik tam sayıya yuvarlandığı için 176 dk duruşu olan RT-02 ile hiç duruşu olmayan FL-02 aynı "%100" görünüyor. | Look for: İkisi de "%100"; CSV 99,5 ve 100.

### M20 · [Minor] · Yönetici
Claim: "8.115 hatalı iş" farklı birimleri topluyor: konveyör/sorter kolileri ile forklift işleri tek adet; kalite oranı fiilen konveyör ve sorterin oranı.
Repro: http://localhost:8081/ · 390×844 · #/kayip 30 gün, CSV Üretilen/Hatalı sütunları.
Look for: Forklift 81.125 iş, konveyör 1.140.209; toplam 2.034.461.
Source: P C20

### M21 · [Major] · Şef
Claim: Duran ekipmanın hedef kuralı tutmuyor: form "ekipman duruyorsa 1 gün" diyor; RT-02'nin duran kırmızı etiketinin hedefi 3 gün sonra (15.12 → 18.12).
Repro: http://localhost:8081/ · 390×844 · #/etiket-ac/RT-02 alt notu; #/etiketler RT-02.
Look for: "15.12 14:50 … Hedef 18.12 · Duruyor". Operatörün yeni açtığı duran etikette hedef ertesi gün.
Source: P C21, F C33
Also (F33):  RT-02 etiketi "Ekipman çalışamıyor" iken hedefi 3 gün sonra (15.12 → 18.12); etiket formu "ekipman duruyorsa 1 gün" diyor. Bu yüzden duran ekipman "geciken" sayılmıyor. | Look for: "Hedef 18.12"; form: "Boş bırakırsan: ekipman duruyorsa 1 gün, kırmızı 3 gün, beyaz 7 gün."

### M22 · [Minor] · Şef
Claim: Emniyet maddesinde hedef aynı gün oluyor ama formdaki kural metni bunu saymıyor ("duruyorsa 1 gün, kırmızı 3 gün, beyaz 7 gün").
Repro: http://localhost:8081/ · 390×844 · Operatör, #/etiket-ac/FL-04 Kırmızı + fren maddesi, aç.
Look for: Hedef = bugün.
Source: P C22

### M23 · [Major] · Teknisyen
Claim: Aynı ekipman, aynı madde ve aynı açıklamayla ikinci kırmızı etiket uyarısız açılıyor.
Repro: http://localhost:8081/ · 390×844 · #/etiket-ac/RT-01, Kırmızı, 2. madde, "yağ var"; iki kez.
Look for: İki ayrı açık etiket; sabah özetinde "RT-01, RT-01".
Source: P C23, F C21
Also (F21):  Aynı ekipman ve aynı kontrol maddesi için açık etiket varken ikinci etiket uyarısız açılıyor. | Look for: Kartta "AÇIK ETİKETLER (2)" ve iki özdeş "Kırmızı FL-01 yağ damlası".

### M24 · [Major] · Operatör
Claim: Aynı ekipman ve tür için aynı anda iki "devam eden" duruş açılabiliyor.
Repro: http://localhost:8081/ · 390×844 · #/durus/FL-02, tür + "devam ediyor", Kaydet; tekrarla; #/e/FL-02.
Look for: İki satır "Devam ediyor", iki "Bitir".
Source: P C24, F C18
Also (F18):  Aynı ekipman için aynı anda iki "devam eden" duruş açılabiliyor. | Look for: İkisinde de "Duruş kaydedildi."; kartta iki duruş aynı saatle (16.12 21:35).

### M25 · [Minor] · Operatör
Claim: Duruş kaydında bitmiş duruşun başlangıç saati sorulmuyor; bitiş "şimdi" sayılıyor, sabahki arıza yanlış saate ve vardiyaya yazılıyor.
Repro: http://localhost:8081/ · 390×844 · 21:35'te #/durus/FL-02, 600 dk, Kaydet; #/e/FL-02.
Look for: Kayıt "11:35" ile başlıyor; formda saat alanı yok. Aynı ekipmana 16:39'da "sorun yok" kontrolü var.
Source: P C25, F C32
Also (F32):  Biten duruş kaydında başlangıç saati girilemiyor; kayıt "şimdi eksi süre" olarak yazılıyor ve en çok 600 dk kabul ediliyor. | Look for: Kartta başlangıç "16.12 11:35"; #sure max=600; formda tarih/saat alanı yok.

### M26 · [Minor] · Teknisyen
Claim: Kapanmış etiketin başlığında hâlâ "Ekipman çalışamıyor", listede "Duruyor" yazıyor.
Repro: http://localhost:8081/ · 390×844 · #/etiketler → Kapalı → FL-08 "Sol çatalın ucunda eğilme".
Look for: "Kapandı 16.12 18:37 … Duruyor".
Source: P C26, F C25
Also (F25):  Kapatılmış etikette kırmızı "Ekipman çalışamıyor" rozeti kalıyor; kapalı listede ve ekipman kartında da "Duruyor" yazıyor. | Look for: "Kapandı 13.12 02:45 · Oğuz Demir / Duruyor"; ayrıntıda "Kapalı" ile "Ekipman çalışamıyor" yan yana.

### M27 · [Minor] · Şef
Claim: Etiket listesinde emniyet rozeti "Duruyor" rozetinin yerine geçiyor: çalışamıyor işaretli FL-04 etiketi listede yalnız "Emniyet", ana ekranda "Duruyor".
Repro: http://localhost:8081/ · 390×844 · FL-04 fren için kırmızı + çalışamıyor etiketi aç; #/etiketler.
Look for: FL-04 satırında "Emniyet" var, "Duruyor" yok.
Source: P C27

### M28 · [Minor] · Şef
Claim: Açık etiketler en yeniden eskiye sıralı; geciken ve sorumlusuz etiketler altta, kapalı liste de kapanış saatine göre sıralı değil.
Repro: http://localhost:8081/ · 390×844 · #/etiketler; sonra Kapalı.
Look for: Açık: gecikenler 3-5. sırada; Kapalı: 21:04, 16:54, 17:09, 18:37.
Source: P C28, F C37
Also (F37):  Kapalı etiket listesi kapanış tarihine göre değil açılışa göre sıralı, ama satırda yalnız kapanış saati yazdığı için sıra karışık görünüyor; 61 kayıtta arama ya da ekipman süzgeci de yok. | Look for: Sıra: 21:04, 16:54, 17:09, 18:37, 08:56; sayfada arama kutusu yok.

### M29 · [Minor] · Operatör
Claim: Etiket sayfasında kapatılan etiketin sorumlusu "Atanmadı" kalıyor; açanın sahada çağırdığı teknisyen (Murat Kaya) da sorumlu yapılmıyor.
Repro: http://localhost:8081/ · 390×844 · Operatör: FL-04 kırmızı, çağrılan Murat Kaya. Özet "Sorumlusuz kırmızı". Teknisyen Murat: "Bana atanan".
Look for: Etiket sorumlusuz sayılıyor, Murat'ın "Bana atanan" listesinde yok.
Source: P C29, F C35
Also (F35):  Sorumlusu atanmadan kapatılan etikette sorumlu "Atanmadı" kalıyor; kapatan teknisyen sorumlu olarak yazılmıyor. | Look for: "Sorumlu: Atanmadı / Kapatan: Murat Kaya".

### M30 · [Minor] · Teknisyen
Claim: Yarım kalan vardiya kontrolü yenilemede, geri tuşunda ve dil değişiminde siliniyor, uyarı yok.
Repro: http://localhost:8081/ · 390×844 · #/kontrol/FL-06: 2 madde işaretle (2/6) → yenile; tekrar işaretle → "English".
Look for: Sayaç 0/6'ya dönüyor.
Source: P C30, F C53
Also (F53):  Yarım kalan kontrol işaretleri saklanmıyor: başka sekmeye dokunup geri dönünce sayaç 0/6'ya iniyor, uyarı çıkmıyor. | Look for: "0/6".

### M31 · [Minor] · Operatör
Claim: Dil değişimi yarım etiket ve duruş formunu da boşaltıyor.
Repro: http://localhost:8081/ · 390×844 · #/etiket-ac/FL-01 açıklama yaz → English. #/durus/FL-01 için de.
Look for: Alan boş.
Source: P C31

### M32 · [Major] · Operatör
Claim: Bağlantı yokken kontrol telefonda saklanıyor ama duruş kaydı saklanmıyor: "Bağlantı yok, kaydedilmedi".
Repro: http://localhost:8081/ · 390×844 · Çevrimdışı yap; #/durus/FL-06 doldur, Kaydet.
Look for: "Bağlantı yok, kaydedilmedi. Bağlantı gelince tekrar dene". Kontrol için "telefonda saklandı".
Source: P C32

### M33 · [Minor] · Operatör
Claim: Fotoğraf alanına resim olmayan dosya (.txt) konunca etiket uyarısız açılıyor, fotoğraf yok.
Repro: http://localhost:8081/ · 390×844 · #/etiket-ac/FL-03, Beyaz, açıklama, Fotoğraf=x.txt, Etiketi aç.
Look for: "Etiket açıldı", etikette fotoğraf yok, hata yok.
Source: P C33

### M34 · [Major] · Bakım uzmanı
Claim: RT-MAS güvenilirlik grafiği eksende kırpılıyor: β 5,49 (aralık 3,84–7,39) noktası yaklaşık β 3 yerinde çiziliyor ve güven çizgisi görünmüyor.
Repro: http://localhost:8081/ · 390×844 · #/bakim → Arıza türleri → Reach truck RT-MAS; SR-TRY ile karşılaştır.
Look for: SR-TRY β 2,19, β=1 çizgisinden ≈53 px; RT-MAS ≈94 px (doğrusal ölçekte ≈200 px olmalı).
Source: P C34

### M35 · [Minor] · Karar verici
Claim: Forklift önerisi (30 → 78 gün) arızanın yılda 7,72'den 10,37'ye (%34) çıkacağını söylemiyor; yalnız "%21 az" duruş maliyeti yazıyor.
Repro: http://localhost:8081/ · 390×844 · #/bakim Forklift kartı; http://localhost:8093/v1/ozet.
Look for: API ariza_yil_mevcut 7.72, ariza_yil_onerilen 10.37; ekranda yok.
Source: P C35, F C11
Also (F11):  Forklift bakımını 30 → 78 güne uzatma önerisinde yıllık arıza sayısının arttığı yazmıyor; analiz servisi ekipman başına 7,72 → 10,37 arıza/yıl veriyor. | Look for: Ekranda yalnız "Duruş maliyeti … 8 → 6,4 (%21 az)"; API: ariza_yil_mevcut 7.72, ariza_yil_onerilen 10.37.

### M36 · [Minor] · Bakım uzmanı
Claim: Forklift metni "aralık biraz uzatılınca" diyor; öneri 30 → 78 gün, yani 2,6 kat.
Repro: http://localhost:8081/ · 390×844 · #/bakim Forklift.
Look for: "aralık biraz uzatılınca toplam duruş azalıyor" + "30 gün → 78 gün".
Source: P C36

### M37 · [Minor] · Bakım uzmanı
Claim: Takvim aralıkları açıklamasız farklı: forklift mevcut 30 gün iken FL-05 sıradaki bakım 16 gün, FL-07 20 gün sonra; RT-04 18 gün.
Repro: http://localhost:8081/ · 390×844 · #/bakim "Zamanında olan 15 ekipman".
Look for: FL-05 13.12→29.12, FL-07 01.12→21.12, RT-04 08.12→26.12; FL-06 12.12→11.01 (30).
Source: P C37, F C14
Also (F14):  Aynı tipte, aynı gün (01.12) bakımı yapılan iki forkliftin sıradaki bakımı 10 gün farklı: FL-07 21.12, FL-03 31.12; nedeni yazmıyor. | Look for: FL-07 "Son bakım 01.12 · sıradaki 21.12"; FL-03 "Son bakım 01.12 · sıradaki 31.12"; aralık 30 gün. RT-04 da 08.12 → 26.12 (18 gün).

### M38 · [Minor] · Bakım uzmanı
Claim: Çalışma saati bakım periyodunu aşan ekipman için sayaç uyarısı yok: FL-01 500 saat (periyot 447), RT-03 459 (448) "Zamanında"/"Yaklaşıyor".
Repro: http://localhost:8081/ · 390×844 · #/bakim; http://localhost:8091/v1/ozet bakim.periyotSaat.
Look for: RT-03 "Zamanında · 459 çalışma saati"; API periyotSaat 448.
Source: P C38

### M39 · [Minor] · Ekip lideri
Claim: A3 karşı önlemi "kontrol listesine erken belirti maddesi eklenmeli" diyor; RT listesinde hidrolik için zaten "yağ izi yok" maddesi var.
Repro: http://localhost:8081/ · 390×844 · #/a3/RT-HID bölüm 6; #/kontrol/RT-03.
Look for: İki metin birlikte.
Source: P C39, F C38
Also (F38):  A3 taslağı, hidrolik türü için "Vardiya başı kontrol listesine erken belirti maddesi eklenmeli" diyor; reach truck listesinde bu madde zaten var. | Look for: Liste: "Zeminde ve direkte yağ izi yok, kaldırma sesi normal".

### M40 · [Minor] · Ekip lideri
Claim: A3 hedefi ölçülemez kurulmuş: "180 günlük duruşu 20,8 saate (yarıya) indirmek; 90 gün içinde ölçülür" iki farklı dönemi karşılaştırıyor.
Repro: http://localhost:8081/ · 390×844 · #/a3/RT-HID bölüm 5.
Look for: 41,6/2=20,8 saat 180 gün içindir; 90 günde hedef 10,4 olmalı.
Source: P C40, F C40
Also (F40):  A3 hedefi 180 günlük duruşun yarısı olarak veriliyor ama "90 gün içinde ölçülür" deniyor; iki dönem karşılaştırılamaz. | Look for: "180 günlük duruşu 20,8 saate (yarıya) indirmek; 90 gün içinde ölçülür."

### M41 · [Minor] · Ekip lideri
Claim: A3'te Türkçe yüzde ekleri yanlış: "%29'i", "%3'i", "%2'i", "%7'i".
Repro: http://localhost:8081/ · 390×844 · #/a3/RT-HID, RT-MAS, ST-AYR, FL-SNS bölüm 2.
Look for: Doğrusu %29'u, %3'ü, %2'si, %7'si.
Source: P C41

### M42 · [Minor] · Ekip lideri
Claim: Tek sorter varken A3 "En çok arıza SR-01 ekipmanında (%100): önce bu ekipmana odaklanılmalı" diyor; aynı A3 "Emanet'te çapraz eğitim planı açılmalı" diye açıklanmayan bir uygulama adı veriyor.
Repro: http://localhost:8081/ · 390×844 · #/a3/SR-TRY bölüm 6.
Look for: İki cümle.
Source: P C42

### M43 · [Minor] · Ekip lideri
Claim: SR-TRY A3'te Murat Kaya için iki farklı pay: "Çözen: Murat Kaya 9, Hakan Yıldız 2" (9/11=%82) ve "en büyük pay tek kişide: Murat Kaya (%89)"; tabanı yazmıyor.
Repro: http://localhost:8081/ · 390×844 · #/a3/SR-TRY bölüm 3 ve 4.
Look for: %82 ile %89.
Source: P C43

### M44 · [Minor] · Okur
Claim: Açıklama metinlerinde kaynak kod yolu kullanıcıya gösteriliyor: "(src/cekirdek/olgunluk.js)".
Repro: http://localhost:8081/ · 390×844 · #/olgunluk → "Ölçütler nereden geliyor?".
Look for: Metnin sonunda dosya yolu.
Source: P C44

### M45 · [Minor] · Şef
Claim: Şefin sabah bildirimi metni kelime ortasında kesiliyor: "Direk zinciri bir tarafta  · Serkan Aydın".
Repro: http://localhost:8081/ · 390×844 · #/ozet → "Şefin sabah bildirimi" aç.
Look for: "gevşek" kelimesi yok, üç nokta yok.
Source: P C45, F C27
Also (F27):  Sabah bildiriminde etiket açıklaması kelime ortasında, işaret konmadan kesiliyor. | Look for: "Direk zinciri bir tarafta  · Serkan Aydın" (tam metin "…bir tarafta gevşek").

### M46 · [Minor] · Şef
Claim: Özet ortalama kapanma süresi yalnız kapanan etiketlerden: "Kapanma (kırmızı) 5,1 sa" yanında 5 güne varan açık kırmızılar var, bu söylenmiyor.
Repro: http://localhost:8081/ · 390×844 · #/ozet.
Look for: "Kapanma (kırmızı) 5,1 sa ortalama"; RT-04 etiketi 11.12'den beri açık.
Source: P C46

### M47 · [Minor] · İlk kez gelen
Claim: "5 dakikada dene" ilk adımı RT-03 kontrolünü yapmayı istiyor; RT-03 bu vardiyada zaten yapılmış (2. vardiyada 16:30).
Repro: http://localhost:8081/ · 390×844 · temiz oturum, ana sayfa.
Look for: Öneri ile "RT-03 · Kontrol 16:30" aynı ekranda; kontrolü eksik FL-06/ST-02 önerilmiyor.
Source: P C47, F C54
Also (F54):  "5 dakikada dene"nin 1. adımı RT-03 kontrolünü yaptırıyor, ama RT-03'ün bu vardiyadaki kontrolü demoda zaten yapılmış (16:30); eksik olanlar FL-06 ve ST-02. | Look for: "RT-03 … Kontrol 16:30"; "FL-06 … Kontrol yok"; başlık "kontrol 16/18".

### M48 · [Major] · İngilizce kullanıcı
Claim: İngilizce arayüzde CSV'ler tamamen Türkçe: sütun başlıkları, renk, durum, açıklamalar ve dosya adı.
Repro: http://localhost:8081/?lang=en · 390×844 · #/etiketler ve #/kayip → Export to Excel (CSV).
Look for: "Etiket no;Ekipman kodu;…;Kırmızı etiket (bakım ekibi);Açık"; "nabiz-etiketler-…csv".
Source: P C48, F C20
Also (F20):  İngilizce arayüzde OEE CSV'si tümüyle Türkçe başlıkla iniyor. | Look for: İlk satır "Kod;Ekipman;Dönem (gün);Planlı süre (dk);…".

### M49 · [Major] · İngilizce kullanıcı
Claim: İngilizce A3 yarı Türkçe: "Ekipman:", "Vardiya:", "Çarşamba 3", "Bulgu: Sorter onarımlarında…", "Reliability: rastgele".
Repro: http://localhost:8081/?lang=en · 390×844 · #/a3/SR-TRY ve #/a3/RT-HID.
Look for: Bu metinler.
Source: P C49, F C19
Also (F19):  İngilizce A3 taslağında Türkçe metin kalıyor: "Ekipman:", "Vardiya:", "Day: Cuma 9, Pazartesi 2", "Reliability: rastgele", "Bulgu: … arızalarının 9/9 tanesi cuma günü". | Look for: Yukarıdaki dizgeler.

### M50 · [Minor] · İngilizce kullanıcı
Claim: İngilizce bakım ekranında Türkçe kalıntı: "(%21 az)", "setting the interval: yok".
Repro: http://localhost:8081/?lang=en · 390×844 · #/bakim.
Look for: Forklift "(%21 az)", Conveyor "yok".
Source: P C50, P C51, F C44
Also (P51):  İngilizce ana listede "1 beyaz", Özet'te "ortalama", ekipman kartında "355 dk". | Look for: Üç metin.
Also (F44):  İngilizce arayüzde tek tek Türkçe kelimeler kalıyor: RT-03 satırında "1 beyaz", Özet'te "5.1 h / ortalama", Bakım'da "(%21 az)". | Look for: Yukarıdaki dizgeler.

### M51 · [Minor] · İngilizce kullanıcı
Claim: İngilizce OEE tablosunda sütunlar K/P/Ka, altındaki açıklama A/P/Q.
Repro: http://localhost:8081/?lang=en · 390×844 · #/kayip tablo.
Look for: Başlık "OEE K P Ka", not "A: availability · P · Q".
Source: P C52

### M52 · [Minor] · İngilizce kullanıcı
Claim: İngilizcede çoğul ve yüzde biçimi bozuk: "1 days late", "1 problems", "1 items", "%91 (153/168 shifts)".
Repro: http://localhost:8081/?lang=en · 390×844 · #/, #/bakim, #/ozet, #/olgunluk.
Look for: Bu metinler.
Source: P C53, F C45
Also (F45):  İngilizcede tekil ve yüzde biçimi yanlış: "1 problems", "1 items is overdue", "1 days late", "compliance: %91". | Look for: Yukarıdaki dizgeler; Kayıp sayfasında ise doğru biçim "78%".

### M53 · [Minor] · Tasarım
Claim: Günlük OEE grafiğinin eksen yazıları telefonda yaklaşık 7 px yüksekliğinde, okunmuyor.
Repro: http://localhost:8081/ · 390×844 · #/kayip Günlük OEE.
Look for: SVG text yüksekliği 7 px.
Source: P C54, F C50
Also (F50):  Telefonda günlük OEE grafiğinin eksen yazıları 6 px yüksekliğe küçülüyor. | Look for: svg text "%50", "17.11" yüksekliği 6,0 px (viewBox 640, genişliğe göre küçülüyor).

### M54 · [Minor] · Tasarım
Claim: Sabit geri bildirim düğmesi telefonda içeriği örtüyor (Planlı süre çubuğu, Özet kartı, A3 metni).
Repro: http://localhost:8081/ · 390×844 · #/kayip ilk ekran; #/a3/RT-HID.
Look for: Sağ altta yuvarlak düğme çubuğun hız/kalite ucunu kapatıyor.
Source: P C55, F C24
Also (F24):  Yüzen geri bildirim düğmesi telefonda iş düğmelerinin üstüne biniyor: kontrol ekranında 4. maddenin (Emniyet) "Sorun var" düğmesini, etiket ekranında "Kapat"ın sağ ucunu örtüyor. | Look for: Yuvarlak düğme x≈326–374, y≈780–828; "Sorun var" düğmesi aynı alanda.

### M55 · [Minor] · Erişilebilirlik
Claim: Her ekranda sekme başlığı aynı: "Nabız · Depo ekipmanı TPM"; ana sayfadaki öneri bağlantıları 20 px, alt bilgi 15 px yüksekliğinde.
Repro: http://localhost:8081/ · 390×844 · ekranlar arası document.title; ana sayfa bağlantıları.
Look for: Başlık değişmiyor; hedefler 24 px altında.

## Hypotheses
- Nabız
Source: P C56, F C48, F C49
Also (F48):  Bütün sayfaların tarayıcı başlığı aynı: "Nabız · Depo ekipmanı TPM". | Look for: Hepsinde aynı değer.
Also (F49):  Telefonda Bakım'daki arıza türü ve Kayıp tablosundaki ekipman bağlantıları 16–18 px yüksek; eldivenle isabet ettirmek zor. | Look for: FL-AKU 49×16, FL-HID 49×18, RT-03 42×17 px.

### M56 · [Major] · Operatör
Claim: İki sorunlu kontrolde ilk etiket açılınca uygulama o etiketin sayfasına gidiyor ve etiketlenmemiş ikinci soruna dönen bağlantı ya da hatırlatma göstermiyor.
Repro: http://localhost:8081/#/kontrol/FL-01 · 390×844 · 1) Kişi: Operatör → Hüseyin Kılıç. 2) 2. (yağ) ve 4. (fren, emniyet) maddeye Sorun var, diğerleri Tamam, Kaydet 3) "yağ izi" satırı → açıklama → Etiketi aç.
Look for: Açılan etiket sayfasındaki tek bağlantı "← FL-01"; kartta "2 sorunlu madde" ama fren için etiket yok.
Source: F C3

### M57 · [Major] · Bakım teknisyeni
Claim: Kırmızı "duruyor" etiket kapatılırken duruş süresi ya da arıza türü sorulmuyor ve kapanıştan sonra ekipman kartında duruş kaydı oluşmuyor.
Repro: http://localhost:8081/ · 390×844 · 1) Teknisyen Murat Kaya 2) Etiket → RT-02 etiketi 3) not yaz, Kapat 4) #/e/RT-02.
Look for: Kapatma formunda yalnız not alanı var; kartta "Elle kaydedilmiş duruş yok." Duruş 15.12 14:50'den sürüyordu.
Source: F C7

### M58 · [Major] · Vardiya şefi
Claim: Geciken etikete yeni hedef tarih verilince gecikme bütün ekranlardan siliniyor; eski hedef, erteleyen kişi ve erteleme nedeni hiçbir yerde görünmüyor.
Repro: http://localhost:8081/ · 390×844 · 1) Vardiya şefi Ayşe Koç 2) Özet → ST-01 "Döner tablada gıcırtı" (hedef 14.12, 2 gün gecikti) 3) sorumlu Emre Çelik, hedef 20.12, Kaydet 4) Özet.
Look for: "Geciken" 3 → 2; etikette yalnız "Hedef 20.12".
Source: F C9

### M59 · [Major] · Güvenilirlik uzmanı
Claim: "Duruş maliyeti (dk/gün)" değeri gerçek dakika değil: plansız duruş 2 ile çarpılmış, bu bilgi yalnız sayfa sonundaki kapalı "β nedir" bölümünde.
Repro: http://localhost:8081/#/bakim · 390×844 · 1) Öneri kartını oku 2) en alttaki "β nedir, nasıl okunur?" bölümünü aç.
Look for: Kart: "Duruş maliyeti (dk/gün, ekipman başına): 8 → 6,4"; kapalı metin: "plansız duruş planlıdan 2 kat pahalı sayılır".
Source: F C12

### M60 · [Major] · TPM uzmanı
Claim: Reach truck kontrolünde "Direk zinciri gergin" maddesi emniyet sayılmıyor; operatör gevşek direk zinciri için beyaz ("kendim giderebilirim") etiket açıp 7 gün hedef alabiliyor.
Repro: http://localhost:8081/#/etiket-ac/RT-03 · 390×844 · 1) Kişi: Operatör → Hüseyin Kılıç. 2) madde "Direk zinciri gergin, makaralarda takılma yok" 3) Beyaz 4) "Zincir gevşek" → Etiketi aç.
Look for: Etiket "Beyaz etiket (operatör) Açık", Hedef 23.12, ekipman durmuyor. Forkliftte "zincir gergin" maddesi Emniyet rozetli.
Source: F C15

### M61 · [Major] · Operatör
Claim: Bağlantı yokken etiket kaydedilmiyor, telefonda da kuyruğa alınmıyor; vardiya kontrolü ise aynı durumda saklanıp sonra gönderiliyor.
Repro: http://localhost:8081/#/etiket-ac/FL-03 · 390×844 · 1) Operatör seç 2) tarayıcıyı çevrimdışı yap 3) açıklama → Etiketi aç.
Look for: "Bağlantı yok, kaydedilmedi. Bağlantı gelince tekrar dene"; "#bekleyen-serit" boş. Kontrolde "1 kontrol telefonda bekliyor".
Source: F C16

### M62 · [Major] · TPM uzmanı
Claim: Tekrarlayan arıza öne çıkarılmıyor: RT-02'de "Park freni rampada tutmuyor" 12–15 Aralık arasında 3 kez açılıp "Onarıldı, test edildi" ile kapatılmış, kartta ve Özet'te tekrar uyarısı yok.
Repro: http://localhost:8081/#/e/RT-02 · 390×844 · 1) "Son kapanan etiketler"i oku 2) #/ozet.
Look for: Açılışlar 12.12 11:30, 12.12 22:54, 15.12 23:07; ekranda "tekrar" ibaresi yok.
Source: F C22

### M63 · [Major] · TPM uzmanı
Claim: "Çalışırken fark edildi: Park freni rampada tutmuyor" etiketlerinde fren sorunu emniyet sayılmıyor: hedef 3 gün, Duruş "hayır" ve Emniyet rozeti yok.
Repro: http://localhost:8081/ · 390×844 · 1) Etiket → Kapalı → CSV 2) RT-02 / 15.12 23:07 ve RT-01 / 13.12 18:04 satırları.
Look for: Duruş=hayır, Hedef=18.12 ve 16.12; aynı belirti kontrolden açılınca hedef aynı gün ve Duruş=evet (RT-01 14.12).
Source: F C23

### M64 · [Major] · Vardiya şefi
Claim: Şefin sabah bildirimi duran ekipmanı söylemiyor: RT-02 "Duruyor" iken metinde yalnız geciken etiket, sorumlusuz etiket ve bakım var.
Repro: http://localhost:8081/#/ozet · 390×844 · 1) "Şefin sabah bildirimi" bölümünü aç.
Look for: Metinde "RT-02" ve "duruyor" geçmiyor; Özet kutusunda "1 ekipman duruyor".
Source: F C26

### M65 · [Minor] · Vardiya şefi
Claim: Ekipman uyumunda 19/21 kontrol %91 gösteriliyor; doğru yuvarlama %90.
Repro: http://localhost:8081/#/ozet?gun=7 · 390×844 · 1) "Ekipman başına uyum" tablosu, FL-01, FL-04, FL-08.
Look for: "19/21 %91".
Source: F C28

### M66 · [Minor] · TPM uzmanı
Claim: Sorunlu maddeler olumlu ifadeyle listeleniyor: fren arızası "Fren ve park freni tutuyor · Emniyet: ekipmanı kullanma", Özet'te "3× FL-01 · Korna, far ve ikaz ışığı çalışıyor".
Repro: http://localhost:8081/#/kontrol/FL-06 · 390×844 · 1) Kişi: Operatör → Hüseyin Kılıç. 2) 4. maddeye Sorun var, Kaydet 3) sonuç ekranı ve #/ozet "En sık sorunlu maddeler".
Look for: Yukarıdaki metinler.
Source: F C29

### M67 · [Minor] · OEE uzmanı
Claim: "Fren ayarı bozuk" duruşu "Kurulum ve ayar" kaybına yazılıyor, oysa bir arıza.
Repro: http://localhost:8081/#/durus/FL-06 · 390×844 · 1) Kişi seç 2) "Fren ayarı bozuk", 30 dk, Kaydet 3) kart.
Look for: Kartta "Fren ayarı bozuk … Kurulum ve ayar".
Source: F C30

### M68 · [Minor] · Operatör
Claim: Duruş formu "ayar, küçük duruş, hız ve kalite kayıplarını da kaydet" diyor, ama forklift listesinde yalnız 6 arıza türü var; hız, kalite, batarya değişimi ya da "Diğer" seçeneği yok.
Repro: http://localhost:8081/#/durus/FL-06 · 390×844 · 1) "Duruş türü" listesini aç.
Look for: Seçenekler: akü soketi, hidrolik, lastik, fren ayarı, sensör, çatal.
Source: F C31

### M69 · [Minor] · Bakım teknisyeni
Claim: Emniyet etiketi tek karakterlik "x" notuyla ve yeniden kontrol istenmeden kapatılabiliyor.
Repro: http://localhost:8081/ · 390×844 · 1) Teknisyen Murat Kaya 2) RT-02 kırmızı etiketi 3) not "x" → Kapat.
Look for: "Etiket kapatıldı."; "Yapılan: x".
Source: F C34

### M70 · [Minor] · Bakım teknisyeni
Claim: Teknisyen etiketi tek dokunuşla üstlenemiyor; açılır listeden kendi adını bulup ayrıca "Kaydet"e basması gerekiyor.
Repro: http://localhost:8081/ · 390×844 · 1) Teknisyen Murat Kaya 2) ST-01 "Döner tablada gıcırtı" etiketi.
Look for: Eylemler: Sorumlu listesi, tarih, "Kaydet", "Kapat"; "Üstlen" yok.
Source: F C36

### M71 · [Minor] · Vardiya şefi
Claim: A3 "Mevcut durum" satırlarında yalnız ilk üç değer yazıyor ve bu belirtilmiyor; RT-HID için gün toplamı 13, çözen toplamı 14, toplam arıza ise 15.
Repro: http://localhost:8081/#/a3/RT-HID · 390×844 · 1) 2. ve 3. bölümü topla.
Look for: "15 kez"; "Cuma 9, Pazartesi 2, Cumartesi 2"; "Serkan 7, Hakan 4, Emre 3".
Source: F C39

### M72 · [Minor] · Yönetici
Claim: Bakım sayfasında, "Bakım takvimi"nde hiç kullanılmayan bir durum ("Önerilen aralık aşıldı") açıklanıyor.
Repro: http://localhost:8081/#/bakim · 390×844 · 1) takvimin altındaki notu oku 2) 18 ekipmanın rozetlerine bak.
Look for: Rozetler yalnız "Takvime göre gecikti", "Yaklaşıyor", "Zamanında".
Source: F C43

### M73 · [Minor] · Erişilebilirlik
Claim: Kontrol ekranındaki "Tamam"/"Sorun var" düğmeleri maddeyle programatik bağlı değil: grup adı, aria-label ve aria-describedby yok, ekran okuyucu 6 kez aynı "Tamam"ı okuyor.
Repro: http://localhost:8081/#/kontrol/KV-01 · 390×844 · 1) düğmelerin DOM'una bak.
Look for: <div class="secimler"><button type="button" class="secim tamam" aria-pressed="false">… ; main içinde role=group ya da fieldset yok.
Source: F C46

### M74 · [Minor] · Erişilebilirlik
Claim: Seçili süzgeç (30 gün, Açık, Geciken) yalnız renkle belirtiliyor; aria-current ya da aria-pressed yok.
Repro: http://localhost:8081/#/kayip · 390×844 · 1) DOM.
Look for: <a class="filtre secili" href="#/kayip?gun=30">30 gün</a>
Source: F C47

### M75 · [Minor] · Tasarımcı
Claim: Etiket açma formundaki "Hedef tarih" alanı 21 px yüksek ve biçimsiz; yanındaki alanlar 46 px.
Repro: http://localhost:8081/#/etiket-ac/FL-06 · 390×844 · 1) Operatör, Beyaz seçili 2) formu aşağı kaydır.
Look for: INPUT#hedef 362×21; #sorumlu 362×46.
Source: F C51

### M76 · [Minor] · Tasarımcı
Claim: Masaüstünde içerik 760 px sütunda kalıyor; Kayıp sayfasında dört OEE kutusu 3+1 diziliyor ve Kalite tek başına alt satıra düşüyor.
Repro: http://localhost:8081/#/kayip · 1440×900 · 1) aç.
Look for: main genişliği 760 px; "Kalite" ikinci satırda.
Source: F C52

 MTBF/MTTR'yi ekranda göstermiyor (API'de var). Şef bunu arar mı? Arıza Defteri MTBF'yi takvim saatiyle hesaplıyor (FL-04: (43200−237−69)/60 = 714,9 sa); planlı çalışma süresi ≈533 sa. Hangisi isteniyor?
- Kullanılabilirlik Arıza Defteri'nde takvim, Nabız'da planlı süre tabanlı (RT-03 %99,1 ile %98,8). Kullanıcı iki uygulamayı yan yana görürse hangisine inanacak?
- Planlı bakım süresi planlı süreden düşülüyor gibi; kural ekranda yazmıyor. Sahada böyle mi sayılıyor?
- Depo genelinde %99,7 kullanılabilirlik ve 18 ekipmanda %77–79 arası OEE gerçekçi mi? Ekipmanlar neredeyse hiç ayrışmıyor.
- "Hızlı kontrol" listesinde operatör adları açık yazıyor. Suçlama etkisi yaratır mı; KVKK açısından kim görmeli?
- Her beyaz etiketi her operatör kapatabiliyor (başkasınınki, "x" notuyla da). İstenen davranış mı?
- Fren arızasını gideren teknisyen etiketi tek başına kapatıyor; emniyet maddesinde ikinci bir onay gerekir mi?
- 3. vardiyadaki kişi 2. vardiya kontrolünü yapabiliyor. Vardiya dışı kayıt uyarılmalı mı?
- Tek öneri kaynağı duruş maliyeti: forkliftte yasal periyodik muayene aralığı kartta ayrı satır olmalı mı?

## Bakıldı, sorun bulunmadı
Duruş süresi sınırları (1–600, tam sayı), geçmiş ve 90 günden uzak hedefin reddi, operatörün kırmızı kapatamaması, çift tıkta tek kayıt, 300 karakter açıklama, 390 px taşma, Escape, bilinmeyen adresler, çevrimdışı kontrol kuyruğu, QR adresleri (ilk 4 kod), CSV BOM ve tırnaklama, dil değişiminde ekranın korunması, Pareto kümülatifleri, rastgele gezinti (60 adım, hata yok; ilk adımların çoğunu kişi penceresi engelledi).
adım sayfasında "Bekliyor/Ölçülmüyor" adımları %75 opaklıkla soluk; gri metnin karşıtlığı 4,5:1 altında olabilir (ölçüm opaklığı hesaba katmadı).
- Performans 18 ekipmanın hepsinde %77–80 arasında; gerçek depoda ekipman tipleri arası fark çok daha geniştir. Forklift/reach truck için OEE yerine kullanım oranı daha anlamlı olabilir.
- "Hızlı kontrol" kutusu ve 7 adım sayfası kişi adlarıyla performans gösteriyor; işyerinde isimli teşhir dürüst kaydı azaltabilir. Operatör rolü de bu ekranı görüyor.
- RT-03'te 11.12'de aynı gün iki kez "Hidrolik hortum değiştirildi" (Arıza Defteri 12:08 ve 22:53); tekrar onarım göstergesi (ilk seferde çözüm oranı) yararlı olur.
- RT-MAS için 180 günde 2 arıza varken "yarıya indir" hedefi istatistiksel olarak anlamsız olabilir; düşük adet için uyarı düşünülebilir.
- MTBF ve MTTR adıyla bir gösterge hiçbir sayfada görmedim; yalnız "ort. … dk" ve β var. Yönetici MTBF arayabilir.
- Tek saniyede bitirilen kontrol kabul ediliyor; anında uyarı yerine yalnız Özet'te sonradan sayılıyor.
- Arıza Defteri kullanılabilirliği %99,8 ("ekipman ortalaması"), Nabız %99,7 (toplam süre) gösteriyor; tanım farkı, ama iki ekranı yan yana gören yönetici çelişki sanabilir.
- QR baskısında 18 etiketin 2'si ikinci sayfaya taşıyor; gerçek yazıcı kâğıt/kenar ayarında değişebilir.
- Gerçek telefonda kamera, eldivenle dokunma ve Android "geri" davranışı denenmedi; yalnız Chromium kullanıldı.
