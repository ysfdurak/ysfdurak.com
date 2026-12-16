# Birleştirilmiş adaylar

### M1 · [Blocker] · Karar verici
Claim: İngilizce arayüzde "First response, median" değeri boş ("-", "measured on 0 calls"); aynı veride Türkçe arayüz "11 dk · 127 çağrıda ölçüldü" diyor.
Repro: /?lang=tr#olcum ve /?lang=en#olcum · 1366x900, temiz oturum · 1) İki dilde Ölçüler’i aç 2) "Diğer ölçüler / Other metrics" bölümünü aç.
Look for: TR: "İlk tepki, ortanca (~127 çağrıda ölçüldü)" 11 dk; EN: "First response, median (measured on 0 calls)" "-"; kişi tablosunda First response sütununun hepsi "-".
Source: P C1

### M2 · [Blocker] · Karar verici
Claim: Kişi ayrıldı kaydedilince Sipariş dalgası konusunda "Çağrıların %100'ünü Murat Özkan çözüyor" yazıyor; oysa aynı ekrandaki tabloda Murat 1, Derya Güneş 1 çözüm gösteriyor (%50).
Repro: /#giderse · 1366x900, temiz oturum · 1) Elif Kaya seç, son gün 2027-01-06, "Devri başlat" 2) "İzledi olarak işaretle" 3) DEMO "2 hafta ilerlet" 4) "Devri tamamla…" düğmesine iki kez bas 5) Riskler’e git, "Kim hangi işi biliyor?" aç.
Look for: Risk satırı "90 günde 2 çözüm · Çağrıların %100'ünü Murat Özkan çözüyor"; matris satırında Murat 1, Derya 1. /api/risk DALGA: toplam_cozum 2, en_cok_cozen.adet 1, yogunlasma 1.0. "Biri yoksa"da Murat için aynı konu "%50’sini çözüyor".
Source: P C2, P C3
Also (P3):  Kendi dökümünü analiz ederken 2 kişinin 1’er çağrı çözdüğü konuda "Çağrıların %100'ünü Ali çözüyor" yazıyor. | Look for: "100 Yazıcı · 90 günde 2 çözüm · Çağrıların %100'ünü Ali çözüyor".

### M3 · [Major] · Karar verici
Claim: Kişi ayrılınca Ölçüler’deki kişi tablosunun "Kapattığı" toplamı üstteki "kapanan" sayısından eksik kalıyor; ayrılan kişinin çağrıları açıklamasız kayboluyor.
Repro: /#olcum · C2 adımlarından sonra · 1) Ölçüler (30 gün) 2) Kişi tablosundaki "Kapattığı" sütununu topla.
Look for: Üstte kapanan 219, kişi toplamı 188; Elif Kaya satırı yok. Ayrılıktan önce toplam 215 = 215.
Source: P C4

### M4 · [Major] · Karar verici
Claim: Ölçüler’deki tesis satırlarının açık çağrı toplamı genel açık sayısını tutmuyor: demo senaryosuyla açılan çağrıların tesisi yok.
Repro: /#otomasyon · 1366x900, temiz oturum · 1) "Kurulum, eksik bilgiyle"de Çalıştır, Teams kutusunda "Başka bir cihaz" 2) "Toplu arıza"da Çalıştır 3) Çağrılar > Ölçüler, "Tesisler" aç; Kuyruk’ta Tesis süzgecini dene.
Look for: "16 Şu an açık" ama tesisler 10 + 1 + 1 = 12; kuyrukta bu satırlarda tesis adı yok ("Kablosuz ağ kopması · Atanan: Onur Yıldız").
Source: P C5

### M5 · [Blocker] · Karar verici
Claim: Plan kaydedilip uygulanınca "Risk zaman içinde" grafiğinin geçmiş noktaları da değişiyor: 23 Eylül ortalaması 28’den 26’ya, 7 Ekim 30,2’den 28,2’ye iniyor.
Repro: /#risk · 1366x900, temiz oturum · 1) Riskler > "Risk zaman içinde nasıl değişti" > "Tablo olarak": değerleri yaz 2) Eğitim: "Bu planı kaydet", "30 gün sonrasını simüle et" 3) Aynı tabloyu yeniden aç.
Look for: Önce: 2026-09-23 28 · 2026-10-07 30,2 · 2026-10-21 28,5. Sonra: 26 · 28,2 · 26,5; Sorter "İlk" 98 → 78. Açıklama: "Her nokta o tarihten geriye 90 günün çağrılarıyla hesaplandı".
Source: P C6

### M6 · [Major] · Alan uzmanı
Claim: Riskler "12 vardiyada yerinde kimse yok, 4 vardiyada tek kişi" diyor; oysa 3 tesis × 3 vardiya = 9 vardiya var. Sayılan şey vardiya × alan (Ağ/Donanım) hücreleri.
Repro: /#risk · 1366x900, temiz oturum · "Tesislere göre yerinde kapsama" bölümünü aç, tablodaki "yok" ve "tek" hücrelerini say.
Look for: Başlıkta 12 ve 4; tabloda 18 hücrenin 12’si "yok", 4’ü "tek"; toplam vardiya 9.
Source: P C7, F C33
Also (F33):  “12 vardiyada yerinde kimse yok” deniyor, ama 3 tesis × 3 vardiya = 9 vardiya var; sayı vardiya × iş türü hücresi. | Look for: Gebze 2 + Tuzla 5 + İzmir 5 = 12 hücre (Ağ ve Donanım ayrı).

### M7 · [Major] · Alan uzmanı
Claim: Aynı kişi bir ekranda ağ işini bilen, diğerinde bilmeyen sayılıyor: Onur Yıldız Kablosuz ağ konusunu "bilen" (4 çözüm) ama Tuzla akşam "Ağ: yok"; Burak Şahin (1) ve Selin Koç (2) bilen değil ama Gebze’de Ağ’ı kapsıyor görünüyor.
Repro: /#risk · 1366x900, temiz oturum · 1) Tesis kapsama tablosunu aç 2) Matriste "Kablosuz ağ kopması" satırına bak.
Look for: Matris: Burak 1, Tolga 15, Selin 2, Onur 4, fiilen 2 (Tolga, Onur). Kapsama: Gebze gündüz Ağ "Burak Şahin, Tolga Demir", akşam "Selin Koç tek"; Tuzla akşam Ağ "yok". Ölçüler: Tuzla "Yerinde cihaz/ağ işine bakan: Onur Yıldız (Akşam)".
Source: P C8

### M8 · [Major] · Karar verici
Claim: "Nasıl çalışır" altı ayda "yaklaşık 1500 Usta çağrısı ve 650 kayıtlık bakım dökümü" diyor; uygulamada Usta çağrısı 912 (900 kapalı + 12 açık).
Repro: /#nasil ve /#ogrenme · 1366x900, temiz oturum · 1) Nasıl çalışır > Veri paragrafı 2) Model nasıl öğreniyor: "900 Öğrenilen kapalı çağrı" 3) Otomatik çözümler: "Son 180 günün 896 sistemsel çağrısı".
Look for: "yaklaşık 1500 Usta çağrısı" ile 900/896 yan yana.
Source: P C9, F C38
Also (F38):  Veri büyüklüğü iki ekranda farklı: Nasıl çalışır “yaklaşık 1500 Usta çağrısı” diyor, indirilen dosyada 900, otomasyon ekranında 896 çağrı var. | Look for: “altı aylık yaklaşık 1500 Usta çağrısı ve 650 kayıtlık bir bakım dökümü”; “900 Öğrenilen kapalı çağrı”; “896 sistemsel çağrısının”.

### M9 · [Major] · Alan uzmanı
Claim: Matriste "Kâğıtta / fiilen" sütunu bakım, idari ve İSG konularında "0 / 6", "0 / 7" gibi görünüyor: yetkinlik beyanı girilmemiş olması 0 kişi biliyor diye gösteriliyor.
Repro: /#risk · 1366x900, temiz oturum · "Kim hangi işi biliyor?" bölümünü aç, Bakım/İdari/İSG tablolarının son sütununa bak.
Look for: Konveyör durması "0 / 6", Forklift "0 / 7", Servis ve yemek "0 / 4" (14 konunun 13’ü 0 / n).
Source: P C10, F C36
Also (F36):  Bakım, İdari İşler ve İSG konularında “Kâğıtta / fiilen” sütunu çoğunlukla “0 / 6”, “0 / 4” gösteriyor; kâğıt verisinin olmadığı yazmıyor. | Look for: Konveyör durması 0 / 6; Giriş kartı 0 / 4; Hasarlı ürün 0 / 4.

### M10 · [Major] · Alan uzmanı
Claim: "Bilen" kuralı "90 günde 3 çağrı" diye yazılı ama Raf hasarı konusunda yalnız 2’şer çözümü olan iki kişi bilen sayılıyor; ekranda istisna açıklanmıyor.
Repro: /#risk · 1366x900, temiz oturum · Matriste Raf hasarı satırı; kural metni: Değişimler "son 90 günde 3 çağrı çözünce bilen sayılır".
Look for: Raf hasarı: 1,2,1,1,1,2 → "0 / 2". API: yetkinler Barış Şimşek, Fatih Erdem; adet 2; yetkin_esigi 3.
Source: P C11, F C35
Also (F35):  Formül “bilen”i en az 3 çözüm diye tanımlıyor, ama hiç kimsenin 3 çözümü olmayan “Raf hasarı” için “fiilen 2” kişi biliyor sayılıyor. | Look for: Hücreler 1,2,1,1,1,2 (en çok 2) ve “0 / 2”; metin: “konuyu en az 3 kez çözmüş kişi sayısına göre”.

### M11 · [Major] · Alan uzmanı
Claim: "Biri yoksa" hesabı ERP için çağrı başına 60 dk temel süre kullanıyor; Ölçüler aynı konunun ortancasını 14 dk (30 gün) ve 30 dk (90 gün) gösteriyor. Kullanılan süre ekranda yazmıyor.
Repro: /#giderse · 1366x900, temiz oturum · 1) Murat Özkan 21 gün, ERP satırını oku 2) Ölçüler > Konulara göre ERP ortancası.
Look for: "6,5 çağrı, süre ×2,5 → +588 dk"; varsayımda yalnız "konunun temel çözüm süresi" yazıyor.
Source: P C12

### M12 · [Major] · Alan uzmanı
Claim: "Beklenen ek bekleme" vardiya beklemesini hiç katmıyor: gece vardiyasının tek BT kişisi Gizem Arslan 21 gün yoksa sonuç 0 yedeksiz konu ve 0,4 saat.
Repro: /#giderse · 1366x900, temiz oturum · 1) Gizem Arslan · 21 gün · Hesapla 2) Riskler > Tesis kapsama: İzmir gece Donanım "Gizem Arslan tek" 3) Ölçüler: "toplam sürenin %42'i vardiya beklemesi".
Look for: "7 konu etkilenir, 0 konu yedeksiz kalır; beklenen ek bekleme 0,4 saat". Aynı şekilde Elif için 6,9 saat; oysa Elif buradayken bile Sipariş dalgası 30 günde 36 saat vardiya bekledi.
Source: P C13, F C28
Also (F28):  Yokluk simülasyonu aynı uygulamanın ölçümüyle çelişiyor: Elif yokken çağrı başına yaklaşık 52 dk ek bekleme hesaplanıyor, oysa Elif çalışırken ölçülen vardiya beklemesi çağrı başına 2,6 saat. | Look for: “7,5 çağrı, süre ×2,5 → +392 dk”: 392/7,5 = 52 dk; “geride bilen yok”.

### M13 · [Major] · Karar verici
Claim: İzin kontrolü vardiyaya bakmıyor: Selin Koç akşam izni "Uygun · bütün konuların yedeği var" çıkıyor; Riskler aynı kişi için "Selin Koç tek" ve "o kişi izindeyken … arıza uzaktan yönlendirilir" diyor.
Repro: /#izin · 1366x900, temiz oturum · 1) Selin Koç · Akşam, 2026-12-17 – 2026-12-17, Kontrol et 2) Riskler > Tesis kapsama, Gebze akşam satırı.
Look for: İzin: "Uygun … kişinin bildiği bütün konuların yedeği var"; Riskler: Gebze Akşam Ağ ve Donanım "Selin Koç tek".
Source: P C14

### M14 · [Blocker] · Alan uzmanı
Claim: Eğitim planı kayıtlı izinleri dikkate almıyor: Kemal Yılmaz 15–28 Aralık izinli kayıtlı olduğu hâlde 21 ve 22 Aralık’a oturum veriliyor.
Repro: /#izin sonra /#plan · 1366x900, temiz oturum · 1) İzin sayfasında "Kayıtlı izinler": Kemal Yılmaz 2026-12-15 – 2026-12-28 2) Eğitim sayfası, 1. hafta.
Look for: 1. haftada "21 Ara Pzt … Sorter arızası 1 sa · 1/6 Kemal Yılmaz çözümü adım adım karta yazar" ve 22 Ara 2/6; CSV’de de 21.12.2026 Kemal Yılmaz.
Source: P C15, P C16, F C1
Also (P16):  Yeni kaydedilen izin de plana yansımıyor: Elif Kaya 21–30 Aralık izni kaydedilince plan onu yine 21 Aralık’a yazıyor. | Look for: İzin sayfası "Kaydedilen izin atamaları, risk haritasını ve diğer kontrolleri etkiler" diyor; plan "21 Ara Pzt Sipariş dalgası açılmıyor · Elif Kaya çözümü … yazar".
Also (F1):  Eğitim takvimi kayıtlı izinleri dikkate almıyor: 15–28 Aralık arasında izinli olan Kemal Yılmaz’a 21, 22 ve 28 Aralık’ta oturum yazıyor. | Look for: “21 Ara Pzt … Sorter arızası 1 sa · 1/6 … Kemal Yılmaz çözümü adım adım karta yazar”; sayfada izin uyarısı yok.

### M15 · [Blocker] · Alan uzmanı
Claim: Devir takvimi ayrılan kişinin kayıtlı iznini yok sayıyor: Elif 21–30 Aralık izinliyken 21, 22, 23, 24 Aralık’a ortak oturum koyuyor.
Repro: /#izin, /#giderse · 1366x900, temiz oturum · 1) Elif için 21–30 Aralık iznini kaydet 2) Biri yoksa > Elif Kaya, son gün 2027-01-06, Devri başlat 3) Devir takvimi 2. hafta.
Look for: "21 Ara Pzt … Elif Kaya ile Derya Güneş taslağı birlikte okur", "23 Ara Çar … Elif Kaya öğretir".
Source: P C17

### M16 · [Blocker] · Karar verici
Claim: Devri süren kişi eğitim planında ayrılış tarihinden sonra da öğretmen olarak kalıyor: Elif’in son günü 6 Ocak, plan 8 Mart’a kadar Elif’e öğretim yazıyor.
Repro: /#giderse · 1366x900, temiz oturum · 1) Elif Kaya, son gün 2027-01-06, Devri başlat 2) Eğitim sayfasını aç, sonraki haftalara bak.
Look for: "Takvim 12 hafta sürer, 8 Mart tarihinde biter. Süreyi Elif Kaya belirliyor"; Ocak–Mart haftalarında "Elif Kaya öğretir, Zeynep Aydın öğrenir."
Source: P C18, F C2
Also (F2):  Süren devirde son günü 25 Aralık olan Elif Kaya’yı eğitim planı 8 Mart’a kadar 23 saat öğretmen olarak planlıyor. | Look for: “Takvim 12 hafta sürer, 8 Mart tarihinde biter. Süreyi Elif Kaya belirliyor: toplam 23 saat eğitimde (23 saat veriyor).”

### M17 · [Major] · Karar verici
Claim: Devir "tamamlandı" denince kişi son çalışma gününü beklemeden hemen pasif oluyor; ekranda "21 gün kaldı · Tamamlandı" birlikte yazıyor.
Repro: /#devir · C2 adımları (16 Aralık’ta, son gün 6 Ocak).
Look for: Mesaj: "Elif Kaya ayrıldı olarak kaydedildi, 2 açık çağrısı yeniden yönlendirildi"; başlık "son çalışma günü 6 Ocak · 21 gün kaldı · Tamamlandı"; kuyruk, risk, izin listelerinde Elif yok.
Source: P C19

### M18 · [Major] · Günlük kullanıcı
Claim: Devir kapatılınca yazılmamış çözüm kartı maddesi kontrol listesinden siliniyor: 1/5 olan sayaç 2/4 oluyor.
Repro: /#devir · C2 adımları; kapatmadan önce ve sonra Kontrol listesine bak.
Look for: Önce "Sipariş dalgası açılmıyor: çözüm yolları karta yazılsın … Kart yaz" var (1/5 madde); sonra madde yok, "2/4 madde tamam".
Source: P C20

### M19 · [Major] · Günlük kullanıcı
Claim: Devir ekranında bilgi aktarım görüşmesine yazılan kaydedilmemiş cevap, kontrol listesinden bir kutu işaretlenince siliniyor.
Repro: /#giderse · 1366x900, temiz oturum · 1) Elif için devri başlat 2) "Bilgi aktarım görüşmesi"ni aç, 1. soruya yaz (Cevapları kaydet’e basma) 3) "Cihazlar, anahtarlar ve kartlar teslim alınsın" kutusunu işaretle 4) Görüşmeyi yeniden aç.
Look for: 1. soru alanı boş; uyarı yok.
Source: P C21

### M20 · [Major] · Karar verici
Claim: Devir takvimi haftalık sınır yükseltilse de günde bir oturumla sınırlı kalıyor; ekran "haftada 12 saatle en az 2 hafta" derken bitiş 14 Ocak ve "Haftada 20 saat bile yetmiyor" yazıyor. Günde-bir-oturum sınırı hiçbir yerde yazmıyor.
Repro: /#devir · 1366x900, temiz oturum · 1) Elif, son gün 2027-01-06 devir 2) Haftalık sınırları + ile 12’ye çıkar 3) Uyarı ve takvimi oku.
Look for: "devir 14 Ocak biter … Haftada 20 saat bile yetmiyor"; "21,5 saat, haftada 12 saatle en az 2 hafta"; 2. haftada yalnız 5 oturum (günde 1).
Source: P C22, F C25
Also (F25):  Devir ekranı yalnız 3,5 saat iş kalmışken “Haftada 20 saat bile yetmiyor” diyor. | Look for: “kalan yaklaşık 3,5 saat”, “9 gün kaldı” ve aynı ekranda “devir 29 Aralık biter. Haftada 20 saat bile yetmiyor”.

### M21 · [Minor] · Günlük kullanıcı
Claim: DEMO "2 hafta ilerlet" mesajı iki hafta geçtiğini söylüyor ama geri sayım ve "Bu hafta" değişmiyor.
Repro: /#devir · Devir başlat, "İzledi" işaretle, "2 hafta ilerlet".
Look for: "İki hafta ilerletildi: devralanlar 5 çağrı çözdü"; başlık hâlâ "21 gün kaldı", "Bu hafta 3 oturum (16 Ara Çar – 18 Ara Cum)".
Source: P C23, F C26
Also (F26):  Devirde “2 hafta ilerlet” takvimi ilerletmiyor: hâlâ “9 gün kaldı” ve “Bu hafta 16 Ara – 18 Ara” yazıyor. | Look for: Bildirim “İki hafta ilerletildi: devralanlar 5 çağrı çözdü.”; başlıkta “9 gün kaldı”.

### M22 · [Major] · Alan uzmanı
Claim: Eğitim planı gündüz çalışan Elif ile akşam çalışan Zeynep’i 20 saatlik ortak eğitime eşliyor ama vardiya çakışması uyarısı vermiyor; devir ekranı aynı durumda "vardiyaları çakıştırın" uyarısı veriyor.
Repro: /#plan · 1366x900, temiz oturum · 1) Planda "Elif Kaya öğretir, Zeynep Aydın öğrenir" 2) Sayfada "vardiya" ara 3) İzin listesinde Elif "Gündüz", Zeynep "Akşam".
Look for: Plan metninde vardiya uyarısı yok; devir (Murat → Emre): "Devralan farklı vardiyada … birkaç gün vardiyaları çakıştırın" (EN: "overlap the shifts").
Source: P C24, F C6
Also (F6):  60 saatlik plandaki üç öğretmen-öğrenen eşleşmesinin hepsi farklı vardiyada, ama takvimde saat ya da vardiya çakışması uyarısı yok. | Look for: Elif, Murat, Pınar (G: gündüz 08-16); Zeynep, Emre, Volkan (A: akşam 16-24). Takvimde “29 Ara Sal · 1 sa” var, saat yok.

### M23 · [Major] · Günlük kullanıcı
Claim: Kaydedilmiş izin silinemiyor ya da düzeltilemiyor: "Kayıtlı izinler" listesinde hiç düğme yok.
Repro: /#izin · 1366x900, temiz oturum · 1) Bir izin kaydet 2) Kayıtlı izinler listesinde sil/iptal/düzenle ara.
Look for: Liste yalnız metin; sayfadaki düğmeler: Tarihli izin, Ayrılık…, Kontrol et, İzni kaydet.
Source: P C25, F C20
Also (F20):  Kayıtlı izin silinemiyor ve düzeltilemiyor. | Look for: Satır yalnız metin: <li><span>İzin</span><div>Murat Özkan…</div></li>; sayfadaki düğmeler: Tarihli izin, Ayrılık…, Kontrol et, İzni kaydet.

### M24 · [Major] · Kaos
Claim: Aynı izin iki kez kaydedilebiliyor; liste aynı satırı iki kez gösteriyor.
Repro: /#izin · 1366x900, temiz oturum · Elif Kaya 2026-12-21 – 2026-12-30, Kontrol et + İzni kaydet; aynısını bir daha yap.
Look for: Kayıtlı izinlerde iki "Elif Kaya 2026-12-21 – 2026-12-30".
Source: P C26, F C21
Also (F21):  Aynı kişi ve aynı tarih için izin iki kez kaydedilebiliyor. | Look for: Kayıtlı izinlerde iki özdeş “Murat Özkan 2026-12-21 – 2026-12-24” satırı; ikinci bildirim de “İzin kaydedildi.”

### M25 · [Minor] · Kaos
Claim: Geçmiş tarihli izin uyarısız kabul ediliyor, "İzin kaydedildi" deniyor ama listede görünmüyor.
Repro: /#izin · 1366x900, temiz oturum · Elif Kaya 2020-01-01 – 2020-01-05, Kontrol et, İzni kaydet.
Look for: Mesaj "İzin kaydedildi."; Kayıtlı izinlerde yeni satır yok.
Source: P C27

### M26 · [Minor] · Günlük kullanıcı
Claim: İzin alınca kişinin açık çağrıları yerinde kalıyor ve uyarı çıkmıyor.
Repro: /#izin · 1366x900, temiz oturum · 1) Selin Koç 2026-12-16 – 2026-12-16 izin kaydet 2) Çağrı kuyruğu.
Look for: Selin’in 3 açık çağrısı (#906, #911, #905) hâlâ "Atanan: Selin Koç"; izin kaydında açık çağrı uyarısı yok.
Source: P C28

### M27 · [Blocker] · Günlük kullanıcı
Claim: Çağrı detayındayken üst menüde "Çağrılar"a basınca kuyruk yerine hata geliyor: "Bu bölüm yüklenemedi: Girdi geçersiz: cagri_id".
Repro: /#kuyruk · 1366x900, temiz oturum · 1) Bir çağrıya tıkla 2) Üst menüden "Çağrılar"a bas.
Look for: Sayfada hata metni; ağda GET /api/cagri/undefined 422.
Source: P C29

### M28 · [Major] · Günlük kullanıcı
Claim: Çağrı detayında sayfa yenilenince Bugün ekranına dönülüyor; çağrının kendine ait bağlantısı yok (adres yalnız "#detay").
Repro: /#kuyruk · 1366x900, temiz oturum · Bir çağrı aç, F5.
Look for: Adres #detay → #genel, başlık "Bugün".
Source: P C30, F C12, F C13
Also (F12):  Çağrı detayı yenilenince (F5) Bugün sayfasına düşülüyor; adres yalnız “#detay”, çağrı numarası taşımıyor. | Look for: Adres “#detay” iken yenilemeden sonra “#genel” ve “Bugün” başlığı. #detay doğrudan açılınca ağda GET /api/cagri/undefined → 422.
Also (F13):  Kuyruktaki çağrı bağlantılarının hepsinin hedefi aynı “#detay”; yeni sekmede açılan çağrı yerine Bugün sayfası geliyor. | Look for: <a href="#detay" data-cagri="908">

### M29 · [Major] · Kaos
Claim: Çağrı kapatırken süreye 0 yazılınca uyarı yok; sistem açılıştan beri geçen süreyi yazıyor: #910 "Çözen: Murat Özkan · 1223 dk".
Repro: /#kuyruk · 1366x900, temiz oturum · 1) #910’u aç 2) Not yaz, Süre (dk) önerisini (ör. 23) sil, 0 yaz 3) Kapat.
Look for: Detayda ~1223 dk; benzer çağrılarda "ortalama 20,4 saatda kapanmış". Önerilen değer 23 idi.
Source: P C31

### M30 · [Major] · Alan uzmanı
Claim: Çözüm kartına yalnız "." yazmak konunun riskini 20 puan düşürüyor: "yazılı çözüm" içerik denetimi olmadan var sayılıyor.
Repro: /#cagri · 1366x900, temiz oturum · 1) Sipariş dalgası açılmıyor çağrısı aç 2) Çağrı detayında "Nasıl çözdün?" alanına "." yaz, "yazılı çözüm kartı yap"ı işaretle, Kapat 3) Riskler.
Look for: Sipariş dalgası 99 → 79, "Yazılı çözüm yok" kalktı; ortalama düştü.
Source: P C32

### M31 · [Major] · Alan uzmanı
Claim: Açan kişi "Hayır, devam ediyor" dese de tutmayan çözümün kartı yayında kalıyor ve risk puanı düşük kalıyor.
Repro: /#kuyruk · 1366x900, temiz oturum · 1) #910’u notla ve kart işaretli kapat (ERP 100 → 80) 2) Teams mesajında "Hayır, devam ediyor" 3) Riskler ve Çözüm kütüphanesi.
Look for: ERP hâlâ 80; kart "Entegrasyon kuyruğunda hatalı kayıtlar birikmiş." kütüphanede.
Source: P C33

### M32 · [Minor] · Günlük kullanıcı
Claim: Çağrıdan yapılan kartın başlığı açanın şikâyet cümlesi, kök nedeni "-" oluyor.
Repro: /#kuyruk · #910’u aç, "Nasıl çözdün?" yaz, kart kutusunu işaretle, başlık ve kök nedeni boş bırak, Kapat; Çözüm kütüphanesi.
Look for: Kütüphanede "Entegrasyon kuyruğunda hatalı kayıtlar birikmiş. … Kök neden: - · Yazan: Murat Özkan".
Source: P C34, F C45
Also (F45):  Çağrıdan yazılan çözüm kartının adı, başlık girilmezse talep edenin yazım hatalı cümlesinin 60 karakterde kesilmiş hâli oluyor. | Look for: Kart adı “Koli etiketi yazıcısında kağıt sıkştı, çıktı alamıyoruz. Yar”; “Kök neden: -”.

### M33 · [Major] · Günlük kullanıcı
Claim: Kuyruk açıklaması "açandan cevap ya da onay bekleyenler sonda" diyor ama varsayılan "Açık (hepsi)" listesi onay bekleyen çağrıyı hiç göstermiyor.
Repro: /#kuyruk · 1366x900, temiz oturum · 1) #910’u kapat (durum "Çözüldü, onay bekleniyor") 2) Kuyruğa dön.
Look for: #910 listede yok; yalnız Durum = "Çözüldü, onay bekleniyor" süzgecinde var.
Source: P C35

### M34 · [Major] · Alan uzmanı
Claim: Aktarma gerekçesi "Vardiyadakiler arasında modelin en uygun bulduğu kişi" diyor ama akşam 20:42’de gece vardiyasındaki Hakan Polat’a veriyor.
Repro: /#kuyruk · akşam 16–24 arası · 1) #907’yi aç (gece açılmış) 2) Doğru ekip WMS, Aktar.
Look for: "12-16 20:42 Aktarıldı: Hakan Polat … Vardiyadakiler arasında…"; İzin listesinde "Hakan Polat · Gece"; akşam vardiyasında Emre Çelik var.
Source: P C36

### M35 · [Minor] · İlk kez gelen
Claim: "Kime gidecek?" kartı "Elif Kaya · WMS ekibi · Akşam vardiyası" yazıyor; Elif gündüz çalışıyor.
Repro: /#cagri · 1366x900, temiz oturum · "Sipariş dalgası açılmıyor, toplama görevleri düşmedi" yaz, Vardiya Akşam.
Look for: "Elif Kaya · WMS ekibi · Akşam vardiyası" ve altında "Bu vardiyada ekipten kimse yok"; İzin listesi "Elif Kaya · Gündüz".
Source: P C37, F C7
Also (F7):  Vardiyası uymayan kişi, atama kutusunda o vardiyadaymış gibi etiketleniyor: gündüz çalışan Murat Özkan “Gece vardiyası”, gündüz çalışan Elif Kaya “Akşam vardiyası” görünüyor. | Look for: “Murat Özkan · ERP ve raporlama ekibi · Gece vardiyası” ve altında “Bu vardiyada ekipten kimse yok … müsait olan en uygun kişiye atandı”.

### M36 · [Minor] · Günlük kullanıcı
Claim: Süre yazımları hatalı: "ortalama 2,6 saatda kapanmış", "42 dkda kapanmış".
Repro: /#cagri · 1366x900, temiz oturum · Sipariş dalgası örneğini yaz, "Geçmişte nasıl çözüldü?" listesine bak.
Look for: "saatda", "dkda".
Source: P C38, F C56
Also (F56):  Süreye eklenen ekler Türkçe’ye uymuyor: “3,2 saatda kapanmış”, “24 dkda kapanmış”. | Look for: “ortalama 2,6 saatda kapanmış”, “ortalama 51 dkda kapanmış”.

### M37 · [Minor] · Tasarımcı
Claim: Yüzde ekleri yanlış: "toplam süresinin %42'i", "çağrısının %27’yi bu otomatik çözümlere uyuyor".
Repro: /#olcum ve /#otomasyon · 1366x900, temiz oturum.
Look for: Doğrusu "%42'si" ve "%27’si".
Source: P C39, F C57
Also (F57):  Yüzde eklerinde ünlü uyumu ve hâl hatası var: “süresinin %42'i”, “%27’yi bu otomatik çözümlere uyuyor”, “Çağrıların %16'yı otomasyonla kapanabiliyor”. | Look for: Doğrusu: %42’si, %27’si, %16’sı.

### M38 · [Major] · Tasarımcı
Claim: Türkçe arayüzde tarih üç ayrı biçimde: kuyrukta ay-gün "12-16 00:37", izinde "2026-12-21", planda "21 Ara", CSV’de "21.12.2026".
Repro: /#kuyruk, /#izin, /#plan · 1366x900, temiz oturum.
Look for: "12-16 00:37", "12-10 12:44" (10 Aralık mı 12 Ekim mi belirsiz), "Son eğitim · 12-16 20:38".
Source: P C40, F C55
Also (F55):  Türkçe ekranda tarihler ay-gün sırasıyla yazılıyor: “12-16 20:39”, “12-16 · Otomatik çözümler devreye girdi”. | Look for: “12-16 00:37”; aynı uygulamada “21 Ara Pzt”, “2026-12-21” ve “21.12.2026” biçimleri de var.

### M39 · [Major] · Erişilebilirlik
Claim: Bilgi matrisinde (G) hem Gündüz hem Gece için kullanılıyor; aynı tabloda iki farklı vardiya aynı harfle.
Repro: /#risk · 1366x900, temiz oturum · "Kim hangi işi biliyor?" aç, BT Destek ve Depo Sistemleri başlıkları.
Look for: "Deniz Aksoy (G)" gündüz, "Gizem Arslan (G)" gece; "Elif Kaya (G)", "Hakan Polat (G)".
Source: P C41, F C34
Also (F34):  Yetkinlik tablosunda gündüz ve gece aynı harfle gösteriliyor: “Burak Şahin (G)” gündüz, “Gizem Arslan (G)” gece. | Look for: Deniz, Burak, Tolga, Gizem, Levent hepsi (G). İngilizcede (D)/(N) ayrık.

### M40 · [Major] · Kaos
Claim: "Kaç gün yok?" alanına 0 yazılınca ya da boş bırakılınca uyarı yerine 21 gün hesaplanıyor ve "yeniden hesaplandı" deniyor.
Repro: /#giderse · 1366x900, temiz oturum · 1) Kaç gün: 0 (sonra boş) 2) Hesapla.
Look for: Mesaj "Murat Özkan için yeniden hesaplandı."; sonuç "21 gün yoksa"; istekte gun:21.
Source: P C42, F C3, F C4
Also (F3):  “Kaç gün yok?” alanına 0 yazılınca hata verilmiyor, sonuç 21 günmüş gibi hesaplanıyor. | Look for: Alanda 0 dururken “Elif Kaya 21 gün yoksa 5 konu etkilenir … 6,9 saat”; bildirim “Elif Kaya için yeniden hesaplandı.”. Boş bırakınca da aynı.
Also (F4):  Geçersiz gün sayısında (-3 ya da 100000) önceki 21 günlük sonuç ekranda kalıyor; alandaki değerle sonuç birbirini tutmuyor. | Look for: Alan “-3”, altında “Elif Kaya 21 gün yoksa … 6,9 saat”. Aynı durum Eğitim bütçesi -5/99999’da da var: önceki planın “329 / 500”ü kalıyor.

### M41 · [Major] · Kaos
Claim: Haftalık sınıra 0 yazınca plan sessizce 2 saatle hesaplanıyor; alanda 0 kalıyor.
Repro: /#plan · 1366x900, temiz oturum · Takvim ayarları > Kişi başı haftada en fazla = 0, Tab.
Look for: "Plan hesaplandı"; alan 0; 1. hafta yine 11 oturum, 11 saat.
Source: P C43

### M42 · [Major] · Kaos
Claim: Oturum süresi 3 saat seçilince hata çıkıyor ama alan 3 saatte, takvim eski 1 saatlik oturumlarda kalıyor.
Repro: /#plan · 1366x900, temiz oturum · Takvim ayarları > Oturum süresi = 3 saat.
Look for: Mesaj "Oturum süresi haftalık sınırdan uzun olamaz"; takvim "11 oturum, 11 saat".
Source: P C44

### M43 · [Minor] · Kaos
Claim: Doğrulama mesajları iç alan adlarını gösteriyor: "Girdi geçersiz: sure_dk", "butce_saat", "haftalik_sinir", "kart_saat", "yeni_ad".
Repro: /#plan · 1366x900, temiz oturum · Eğitim bütçesi = 7.5 ya da −5, Planı çıkar.
Look for: Ekranda "Girdi geçersiz: butce_saat"; izin verilen aralık yazmıyor.
Source: P C45, F C47
Also (F47):  Sunucu hataları kullanıcıya alan kodlarıyla gösteriliyor: “Girdi geçersiz: sure_dk”, “butce_saat”, “gun”, “ad”, “yeni_ad”, “tepki_dk, cozum_dk”. | Look for: Bildirimde “Girdi geçersiz: sure_dk”; alanın yanında hata yok, izin verilen aralık yazmıyor.

### M44 · [Minor] · Alan uzmanı
Claim: Öncelik hedeflerinde ilk tepki süresi çözüm süresinden uzun girilebiliyor (600 dk tepki, 6 dk çözüm).
Repro: /#olcum · 1366x900, temiz oturum · Öncelik hedefleri > Yüksek: 600 ve 0.1, Kaydet.
Look for: "Hedef kaydedildi." ve "bu dönem 70 çağrı çözüm hedefini, 0 çağrı tepki hedefini aştı".
Source: P C46

### M45 · [Major] · Kaos
Claim: Geçersiz döküm analiz edilince eski analizin sonucu ekranda kalıyor; kullanıcı yeni dosyasının sonucu sanabilir.
Repro: /#ekibim · 1366x900, temiz oturum · 1) Örnek dökümle dene 2) Kutuya "merhaba dünya" yaz, Analiz et.
Look for: Hata mesajı çıkar, altta "650 kayıt okundu … Sorter arızası 76" durur.
Source: P C47

### M46 · [Minor] · Alan uzmanı
Claim: Örnek bakım dökümü analizinde Sorter 76 puan ve 33 çözüm; aynı demo verisinin risk haritasında 75 puan ve 32 çözüm.
Repro: /#ekibim ve /#risk · 1366x900, temiz oturum · Örnek dökümle dene.
Look for: "76 Sorter arızası · 90 günde 33 çözüm · %85" / "75 · 32 çözüm · %84".
Source: P C48

### M47 · [Major] · Kaos
Claim: Dökümde 2030 gibi gelecek tarihli kayıt uyarısız okunuyor ve analiz aralığını ileri kaydırıyor.
Repro: /#ekibim · 1366x900, temiz oturum · Başlık tarih;birim;konu;cozen;sure_dk;vardiya;kritiklik ve satırlar 01.12.2026;BT;Yazıcı;Ali;30;gunduz;3 · 02.12.2026;BT;Yazıcı;Ayşe;20;gunduz;3 · 03.12.2030;BT;Yazıcı;Veli;10;gece;2.
Look for: "3 kayıt okundu"; "analiz aralığı 2026-12-01 – 2027-02-28" (bugün 16 Aralık 2026); atlananlar arasında yok.
Source: P C49, F C53
Also (F53):  Yüklenen dökümde gelecekteki kayıtlar uyarısız kabul ediliyor ve analiz aralığı bugünü aşıyor. | Look for: “analiz aralığı 2026-11-13 – 2027-02-10”; atlanan satırlarda gelecek tarih yok.

### M48 · [Blocker] · Karar verici
Claim: Envanterde hurdaya ayrılan cihazların çağrıları modelde sayılmaya devam ediyor: "Zebra TC52 terminal · 1 cihaz · 22 çağrı · cihaz başı 22"; kalan cihaz EL-014’ün 90 günde 7 çağrısı var.
Repro: /#cihaz · 1366x900, temiz oturum · 1) Envanteri içe aktar kutusuna: no;tür;model;tesis ⏎ EL-014;terminal;Zebra TC52;Gebze 2) "Bu tam liste" işaretle, İçe aktar 3) "Modele göre" tablosu.
Look for: "Envanterde 1 aktif cihaz"; tabloda 1 / 22 / 22; EL-014 geçmişi "son 90 günde 7 çağrı".
Source: P C50

### M49 · [Major] · Kaos
Claim: "Bu tam liste" ile tek satırlık CSV içe aktarınca 41 cihaz onay sorulmadan hurdaya ayrılıyor, geri al yok.
Repro: /#cihaz · 1) Envanteri içe aktar kutusuna: no;tür;model;tesis ⏎ EL-014;terminal;Zebra TC52;Gebze 2) "Bu tam liste" işaretle, İçe aktar
Look for: Mesaj "0 eklendi, 1 güncellendi, 41 hurdaya ayrıldı"; onay penceresi yok.
Source: P C51

### M50 · [Major] · Karar verici
Claim: Hurdaya ayrılan cihazlar Bugün ekranında hâlâ "tekrar tekrar arızalanıyor, değişim konuşulmalı" diye çıkıyor.
Repro: /#cihaz · 1) Envanteri içe aktar kutusuna: no;tür;model;tesis ⏎ EL-014;terminal;Zebra TC52;Gebze 2) "Bu tam liste" işaretle, İçe aktar 3) Bugün ekranını aç
Look for: "3 cihaz daha … (EL-029 3, YZ-02 3, YZ-07 3)"; üçü de hurdada.
Source: P C52

### M51 · [Minor] · Kaos
Claim: Envanter içe aktarma var olmayan tesis ve türü uyarısız kabul ediyor.
Repro: /#cihaz · 1366x900, temiz oturum · no;tür;model;tesis ⏎ ZZ 1;bilinmeyen;;Ankara · İçe aktar.
Look for: "1 eklendi"; model tablosunda "(model yok) bilinmeyen 1".
Source: P C53

### M52 · [Major] · İngilizce kullanıcı
Claim: İngilizce arayüzden indirilen eğitim takvimi CSV’si ve devir tutanağı tamamen Türkçe.
Repro: /?lang=en#plan ve /?lang=en#giderse · 1366x900, temiz oturum · 1) Plan sayfasında Excel düğmesi 2) Devir başlat, tutanağı indir.
Look for: CSV ilk satır "Hafta;Tarih;Gün;Konu;Ne yapılacak;Veren;…"; dosya "devir-tutanagi-1.md" "# Devir tutanağı: Murat Özkan".
Source: P C54

### M53 · [Major] · İngilizce kullanıcı
Claim: Dil değiştirince çağrı formuna yazılan metin uyarısız siliniyor.
Repro: /?lang=en#cagri · 1366x900, temiz oturum · Sorun alanına yaz, "Türkçe" düğmesine bas.
Look for: Aynı sayfada metin alanı boş.
Source: P C55, F C48
Also (F48):  Yarım yazılmış çağrı, başka sekmeye geçince siliniyor. | Look for: Sorun alanı boş (“”).

### M54 · [Minor] · İngilizce kullanıcı
Claim: İngilizce devir ekranında başlık ve konu adı Türkçe kalıyor; ana sayfada cümle bozuk.
Repro: /?lang=en#giderse ve /?lang=en#genel · 1366x900, temiz oturum · 1) Murat için devri başlat 2) Today > "3 more items".
Look for: "Devir: Murat Özkan", "ERP entegrasyon hatası: Emre Çelik writes the card draft."; "were transferred 4 times … from the (from 9 calls with the same symptom) WMS team".
Source: P C56, F C62
Also (F62):  İngilizce ana sayfadaki kural önerisi cümlesi bozuk sırayla kuruluyor. | Look for: “transferred 4 times in the last 90 days from the (from 9 calls with the same symptom) WMS team to the Hardware team”.

### M55 · [Minor] · İngilizce kullanıcı
Claim: İngilizce Ölçüler’de ondalık virgül ve baştaki yüzde: "1,4×", "%90", "1 rule suggestions", "1 calls moved".
Repro: /?lang=en#olcum · 1366x900, temiz oturum.
Look for: "1,4×" yanında "1.4 h"; tablo başlığı "%90".
Source: P C57

### M56 · [Minor] · İlk kez gelen
Claim: Eğitim sayfası ilk girişte "28 konudan 28 tanesinin süresini girdin" diyor; ziyaretçi hiçbir şey girmedi.
Repro: /#plan · 1366x900, temiz oturum · Sayfayı aç.
Look for: "Konu süreleri · 28 konudan 28 tanesinin süresini girdin".
Source: P C58

### M57 · [Minor] · Karar verici
Claim: Plan simülasyonu "Bazı satırlar bilerek tutmaz" diyor ama sonuç %100 (9/9) tutuyor.
Repro: /#plan · 1366x900, temiz oturum · 60 saat, Bu planı kaydet, "30 gün sonrasını simüle et".
Look for: Öncesinde "Bazı satırlar bilerek tutmaz."; sonrasında "%100 Planın tutma oranı (9/9)".
Source: P C59

### M58 · [Major] · Kaos
Claim: İşten çıkış paketi onay sormadan çalışıyor ve listede ilk kişi hazır seçili; yanlış tıklama bir çalışanın hesabını kapatıyor.
Repro: /#otomasyon · 1366x900, temiz oturum · "Ayrılan çalışan"a dokunmadan "İşten çıkış paketini çalıştır"a bas.
Look for: Onay yok; Merve Çakır listeden çıkıyor, "Otomasyon çalışması" sayacı artıyor.


## Hypotheses
- Sipariş dalgası gibi "iş ta
Source: P C60, F C42
Also (F42):  İşten çıkış paketi onay sormadan tek tıkla kullanıcının hesabını ve e-postasını kapatıyor. | Look for: Tarayıcı ya da sayfa onayı çıkmadan “Kullanıcı hesabı ve e-posta kapatıldı”, “Roller kaldırıldı”.

### M59 · Major · Yönetici
Claim: Planın “Kullanılan saat 60 / 60” göstergesi yalnız oturum saatini sayıyor; kişilerin işten ayrıldığı toplam 101 saat hiçbir yerde toplam olarak yazmıyor.
Repro: http://localhost:8000/#plan · 1366×800 · 1) Eğitim (60 saat). 2) “Kişi kişi” sekmesi, Toplam sütununu topla.
Look for: 23+20+15+13+11+10+6+2+1 = 101; üstte “60 / 60 Kullanılan saat”. Aynı sekme “Eğitim veren de alan da o saatte işinin başında değildir” diyor.
Source: F C5

### M60 · Major · Vardiya sorumlusu
Claim: Aynı “Sipariş dalgası açılmıyor” çağrısı akşam vardiya dışındaki uzmana (Elif Kaya), gece ise konuyu hiç çözmemiş kişiye (Hakan Polat) atanıyor.
Repro: http://localhost:8000/#cagri · 1366×800 · 1) Sorun: “Sipariş dalgası açılmıyor”. 2) Vardiya = Akşam, atananı oku. 3) Vardiya = Gece, atananı oku.
Look for: Akşam: “Elif Kaya … ekipten kimse yok”; Gece: “Hakan Polat … benzer çağrıları daha önce çözmemiş”.
Source: F C8

### M61 · Major · Vardiya sorumlusu
Claim: “İş tamamen durdu” + “Bütün alan” + sevkiyat bekliyor, Yüksek öncelikli gece çağrısında uzmanı arama, nöbetçi çağırma ya da yükseltme düğmesi yok.
Repro: http://localhost:8000/#cagri · 1366×800 · 1) Gece vardiyası, “Gece vardiyasında dalga açılmıyor, 240 sipariş bekliyor”. 2) İş tamamen durdu, Bütün alan, sevkiyat işaretli. 3) Çağrıyı aç → Çağrı detayı.
Look for: Detaydaki eylemler: İşleme al, Aktar, Kapat. Ekran uzmanın Elif Kaya olduğunu ve “şu an vardiyada değil” olduğunu yazıyor, ama eylem sunmuyor.
Source: F C9

### M62 · Major · Destek uzmanı
Claim: Elle açılan çağrı, “açan onaylar” adımı atlanarak ve not yazılmadan doğrudan “Kapalı” oluyor.
Repro: http://localhost:8000/#cagri · 1366×800 · 1) Yukarıdaki yüksek öncelikli çağrıyı aç. 2) Detay → “Nasıl çözdün?” boş, Süre boş → Kapat.
Look for: “Çağrı #… Kapalı”, “Kapandı.”, geçmişte “Atandı → Kapalı”; bildirim “Not yazılmadığı için çözüm yolu öğrenilmedi.” Oysa Nasıl çalışır: “Açan "çözüldü"yü onaylar”.
Source: F C10

### M63 · Major · Destek uzmanı
Claim: Kapanmış çağrıda yeniden açma düğmesi yok.
Repro: http://localhost:8000/#kuyruk · 1366×800 · 1) Bir çağrıyı notsuz kapat (önceki adım). 2) Detay ekranındaki düğmeleri say.
Look for: Ana alanda tek düğme “← Kuyruk”.
Source: F C11

### M64 · Major · Destek uzmanı
Claim: Kuyruk süzgeçleri, bir çağrıya girip “← Kuyruk”a dönünce sıfırlanıyor.
Repro: http://localhost:8000/#kuyruk · 1366×800 · 1) Tesis = Tuzla Aktarma Deposu (1 çağrı kalır). 2) Çağrıya gir. 3) ← Kuyruk.
Look for: Üç seçim kutusu yeniden “Açık (hepsi) / Hepsi / Hepsi”.
Source: F C14

### M65 · Major · Destek uzmanı
Claim: Kuyrukta arama yok ve kapalı çağrılar yalnız son 50 ile sınırlı; daha eski bir çağrıya numarasıyla ulaşılamıyor.
Repro: http://localhost:8000/#kuyruk · 1366×800 · 1) Kuyruk. 2) Ana alandaki giriş alanlarını say; Durum seçeneklerine bak.
Look for: input sayısı 0; seçenek “Kapalı (son 50)”; Usta 900 kapalı çağrıdan söz ediyor.
Source: F C15

### M66 · Major · BT hizmet yönetimi uzmanı
Claim: Yetki sorunu “Şifre ve hesap kilidi” sayılıyor: “Yeni personelin WMS yetkisi yok, toplama ekranı açılmıyor” metni bu konuya %54, doğru konu “Yetki ve erişim talebi”ne %6 veriyor.
Repro: http://localhost:8000/#cagri · 1366×800 · 1) Bu cümleyi Sorun alanına yaz.
Look for: “Şifre ve hesap kilidi … %54”, “belirleyici sözcükler: personelin, yetkisi”, öneri “Şifre sıfırlama sayfasını dene” ve otomatik çözüm “Hesap kilidi açma”.
Source: F C16

### M67 · Major · Vardiya sorumlusu
Claim: Koridorda Wi-Fi kopması “El terminali bağlanmıyor” (%58) sayılıyor; “Kablosuz ağ kopması” yalnız %14 alıyor.
Repro: http://localhost:8000/#cagri · 1366×800 · 1) Sorun: “Wi-Fi B koridorunda kopuyor, terminaller düşüyor”.
Look for: “El terminali bağlanmıyor · BT Destek olasılık %58 … belirleyici sözcükler: terminaller … Kablosuz ağ kopması %14”; soru sorulmuyor.
Source: F C17

### M68 · Major · BT hizmet yönetimi uzmanı
Claim: Hiç çalışmamış, adımları sistemlere bağlanmamış bir taslağı tek tıkla oluşturmak “Sipariş dalgası açılmıyor” riskini 99’dan 79’a düşürüyor.
Repro: http://localhost:8000/#risk · 1366×800 · 1) Riskler → “Otomatikleştirilebilecek riskli işler”. 2) İlk “Taslak otomatik çözüme çevir”. 3) Kaydedilen planın takibinde puana bak.
Look for: “taslak otomatik çözüm oluşturuldu, risk yeniden hesaplandı”; ortalama 25,2→24,5; plan takibinde Sipariş dalgası 79. Taslak kartı: “Yalnızca insan … Adımlar henüz sistemlere bağlanmadı … Çalıştı 0”.
Source: F C18, F C19
Also (F19):  Bir taslak oluşturulunca eğitim planı o konunun kart yazma adımını bırakıyor, yani taslak uzmanın yazacağı kartın yerine sayılıyor. | Look for: Listede Sipariş dalgası için yalnız “eğitim: Elif Kaya → Zeynep Aydın” var; “kart: Elif Kaya” satırı yok. Taslaktan önceki planda 3 saatlik kart adımı vardı.

### M69 · Major · Yönetici
Claim: Gelecek hafta başlayan izin ana sayfada “Bu hafta izinler yüzünden yedeksiz” diye duyuruluyor.
Repro: http://localhost:8000/#genel · 1366×800 · Bugün 16 Aralık 2026 Çarşamba. 1) Murat Özkan için 21–24 Aralık iznini kaydet. 2) Bugün.
Look for: “Acil · Bu hafta izinler yüzünden yedeksiz: ERP entegrasyon hatası”; 21 Aralık sonraki haftanın pazartesisi.
Source: F C22

### M70 · Minor · Yönetici
Claim: “Bugün neye bakmalı?” listesinde “Acil” rozetli satırlar “Yüksek risk” satırlarının altında sıralanıyor.
Repro: http://localhost:8000/#genel · 1366×800 · 1) Murat Özkan iznini kaydet. 2) Bugün listesinin sırasını oku.
Look for: Sıra: Yüksek risk, Yüksek risk, Acil … (3. sıra).
Source: F C23

### M71 · Major · Yönetici
Claim: Biri yoksa simülasyonu ayrılmakta olan kişiyi hâlâ yedek sayıyor.
Repro: http://localhost:8000/#giderse · 1366×800 · 1) Elif Kaya için 25 Aralık devri başlat. 2) Biri yoksa → Ayrılık ya da uzun süre yok → Murat Özkan, 21 gün.
Look for: Sayfada “Süren devir: Elif Kaya (son gün 25 Aralık)” yazarken “geride Elif Kaya, Hakan Polat, …”; 21 gün 25 Aralık’ı aşıyor.
Source: F C24

### M72 · Major · Yönetici
Claim: Devir takvimi, ayrılan kişiyi ayrıldıktan sonraki 15 oturumda öğretmen olarak yazıyor.
Repro: http://localhost:8000/#devir · 1366×800 · 1) Elif Kaya, son gün 2026-12-25 → Devri başlat. 2) “Sonraki 4 hafta” bölümünü aç.
Look for: “28 Ara Pzt · çıkıştan sonra … Elif Kaya öğretir, Derya Güneş öğrenir” … “20 Oca Çar · çıkıştan sonra … (16/16)”.
Source: F C27

### M73 · Major · Yönetici
Claim: 1 saatlik bütçede plan düşük riskli “Giriş kartı ve turnike”yi seçiyor, altındaki metin ise “Önce en riskli konular ele alınır” diyor.
Repro: http://localhost:8000/#plan · 1366×800 · 1) Eğitim bütçesi = 1 → Planı çıkar.
Look for: “Süreyi Mehmet Bulut belirliyor: toplam 1 saat”; “en ucuz adım genelde çözümü karta yazmaktır (2 saat)”; “konu sayısı 4’ten 4’e … iner”.
Source: F C29

### M74 · Minor · Yönetici
Claim: 500 saatlik planda “32 kişi yeni bir konu öğrenir” yazıyor; şirkette uygulamanın kendi anlatımına göre 28 kişi ve bir BT müdürü var.
Repro: http://localhost:8000/#plan · 1366×800 · 1) Bütçe = 500 → Planı çıkar.
Look for: “9 konunun çözümü karta yazılır, 32 kişi yeni bir konu öğrenir”.
Source: F C30

### M75 · Minor · Yönetici
Claim: Uzun planın bitiş tarihinde yıl yok: 50 haftalık plan “30 Kasım biter” diyor.
Repro: http://localhost:8000/#plan · 1366×800 · 1) Bütçe = 500 → Planı çıkar (bugün 16 Aralık 2026).
Look for: “50 hafta / 30 Kasım biter”.
Source: F C31

### M76 · Minor · Yönetici
Claim: “Excel’e indir” dosyasında Oturum sütunu “1/4”, “2/3” gibi değerlerle geliyor; Excel bu biçimi açılışta tarihe çevirir.
Repro: http://localhost:8000/#plan · 1366×800 · 1) Eğitim → Excel’e indir. 2) CSV’yi aç.
Look for: Satır: 1;21.12.2026;Pazartesi;ERP entegrasyon hatası;Çözümü yazar;Murat Özkan;;1;1/4;…
Source: F C32

### M77 · Minor · Yönetici
Claim: “İş kazası ve ramak kala”nın çağrılarının %52’sini tek kişi çözerken satırda “Belirgin bir bağımlılık yok” yazıyor.
Repro: http://localhost:8000/#risk · 1366×800 · 1) Riskler → Bütün işler (28). 2) İş kazası satırı. 3) Isı tablosunda aynı satır.
Look for: Pınar Uçar 12, Volkan Sezer 6, İsmail Acar 5 → 12/23 = %52; puan 30.
Source: F C37

### M78 · Minor · BT hizmet yönetimi uzmanı
Claim: Yazıcı otomasyonunun aylık kazancı tablodaki toplam işten büyük: 6 çağrı × 19 dk = 1,9 saat iken kazanç 2,1 saat.
Repro: http://localhost:8000/#otomasyon · 1366×800 · 1) Otomatik çözümler → Geçmişe uygulansaydı tablosu.
Look for: “Yazıcı bağlantı ve kuyruk onarımı · 6 · 19 dk · %83 · 2,1”; %83 ile 1,6 saat beklenir. Öbür yönde: Yazılım kurulumu 10,7×49 dk×%85 = 7,4 saat, tabloda 5,3.
Source: F C39

### M79 · Minor · BT hizmet yönetimi uzmanı
Claim: Otomatik çözüm adaylarında aylık sıklık toplamla tutmuyor: 24 kez yazılan “ayda ~4,1”, 23 kez yazılan “ayda ~4,2”.
Repro: http://localhost:8000/#otomasyon · 1366×800 · 1) Otomatik çözümler → Notlardan otomatik çözüm adayları.
Look for: Barkod okunmuyor “24 kez (ayda ~4,1)”; WMS adres “23 kez (ayda ~4,2)”; iki ayrı konuda 31 kez → ~5,5 ve ~5,3.
Source: F C40

### M80 · Major · BT hizmet yönetimi uzmanı
Claim: Hesap kilidi otomasyonu kimliği üç seçenekli çoktan seçmeli soruyla doğruluyor; rastgele tıklayan 1/3 olasılıkla geçer.
Repro: http://localhost:8000/#otomasyon · 1366×800 · 1) “Hesap kilidi” senaryosu → Çalıştır. 2) Teams kutusundaki soru.
Look for: “sicil numaranızın son üç hanesini seçin” ve 3 düğme (696, 866, 871).
Source: F C41

### M81 · Minor · BT hizmet yönetimi uzmanı
Claim: Cihaz iadesi insana kalmışken işten çıkış paketi “Otomatik çözüldü” rozeti alıyor.
Repro: http://localhost:8000/#otomasyon · 1366×800 · 1) Seda Kılıç için çıkış paketini çalıştır. 2) Son çalışma kartı.
Look for: “Otomatik çözüldü” ile aynı kartta “… PC-1128 cihazının teslim alınması insana kaldı (fiziksel iş)”.
Source: F C43

### M82 · Minor · Destek uzmanı
Claim: Çağrı çözülünce bildirim ve Teams iletisi “kapandı” diyor, ekran ise “Çözüldü, onay bekleniyor” gösteriyor.
Repro: http://localhost:8000/#kuyruk · 1366×800 · 1) #908 → İşleme al. 2) Notu ve süreyi yaz → Kapat.
Look for: Bildirim “Çağrı kapandı; çözüm yolu öğrenildi.”; başlık “Çözüldü, onay bekleniyor”; geçmişte “Kapandı: Burak Şahin”.
Source: F C44

### M83 · Minor · Destek uzmanı
Claim: Elle açılan çağrıda “yukarıdan açana soru sor” deniyor ama o ekranda soru sorma alanı yok.
Repro: http://localhost:8000/#cagri · 1366×800 · 1) Yeni çağrı aç → Çağrı detayı. 2) “Bu benim işim değil” açıklamasını oku, “Açana soru sor”u ara.
Look for: Metin: “Bilgi eksikse aktarma; yukarıdan açana soru sor.”; #908’de bulunan “Açana soru sor” bölümü burada yok, açan kişi de yazmıyor.
Source: F C46

### M84 · Minor · BT hizmet yönetimi uzmanı
Claim: “İşimi etkilemiyor” ile “Bekleyen araç ya da yakın sevkiyat saati var” birlikte seçilebiliyor; sevkiyat işareti öncelik hesabında sessizce yok sayılıyor.
Repro: http://localhost:8000/#cagri · 1366×800 · 1) “Sipariş dalgası açılmıyor”. 2) İşimi etkilemiyor + Yalnız ben. 3) Sevkiyat kutusunu işaretle.
Look for: Önce ve sonra “Öncelik: Düşük İşimi etkilemiyor + yalnız ben → Düşük”; gerekçede sevkiyat geçmiyor.
Source: F C49

### M85 · Minor · BT hizmet yönetimi uzmanı
Claim: Kuyrukta işi durduran metinler Düşük öncelikte: “Stok eksi bakiyeye düşmüş, sevk edemiyoruz” (#902) ve “siparişler iki saattir gelmiyor” (#903).
Repro: http://localhost:8000/#kuyruk · 1366×800 · 1) Kuyruğu temiz oturumda aç.
Look for: Her iki satırın rozeti “Düşük”; “klavye bazı tuşlara basmıyor” (#907) “Orta”.
Source: F C50

### M86 · Major · Vardiya sorumlusu
Claim: “Sunucu odasında duman var, yangın alarmı çalıyor” yazılınca acil durum yönlendirmesi çıkmıyor; metin bakım sistemine bildirileceğini söyleyip “Şifre ve hesap kilidi” önerisi veriyor.
Repro: http://localhost:8000/#cagri · 1366×800 · 1) Bu cümleyi Sorun alanına yaz.
Look for: “Bu bir teknik arıza gibi görünüyor (Yangın ve sıcaklık alarmı · İSG ve Kalite) … Yine de sistemsel bir sorunsa konuyu seç: Şifre ve hesap kilidi %15”.
Source: F C51

### M87 · Minor · Yönetici
Claim: Yeni personel 2030-01-01 işe giriş tarihiyle uyarısız ekleniyor ve sonra silinemiyor.
Repro: http://localhost:8000/#degisim · 1366×800 · 1) Daha fazla → Yeni personel ekle: Gül Er, 2030-01-01 → Ekle.
Look for: “Yeni personel eklendi.”; kart “işe giriş 2030-01-01”; kartta Sil/Düzenle yok, kişi “Ayrılan kişi” listesinde.
Source: F C52

### M88 · Minor · Yönetici
Claim: Negatif süreli satırların atlanma nedeni, dosyada kapanış sütunu yokken “kapanış açılıştan önce” diye yazılıyor.
Repro: http://localhost:8000/#ekibim · 1366×800 · 1) tarih;birim;konu;cozen;sure_dk başlığıyla sure_dk = -1 … -9 satırları yapıştır. 2) Analiz et.
Look for: “Atlanan satırlar: kapanış açılıştan önce (9)”.
Source: F C54

### M89 · Minor · İlk kez gelen
Claim: Aynı tahmin için iki farklı yüzde yan yana: başlıkta %97, açıklamada %96.
Repro: http://localhost:8000/#cagri · 1366×800 · 1) Sorun: “El terminali EL-014 donuyor, okutma yapamıyorum”.
Look for: “El terminali bağlanmıyor · BT Destek olasılık %97 / Model bu metni %96 olasılıkla …”.
Source: F C58

### M90 · Minor · Arayüz tasarımcısı
Claim: Vaka metinleri sözcük ortasında üç nokta olmadan kesiliyor: “siparişler serbest bırakılamıy”, “Dün de o”.
Repro: http://localhost:8000/#plan · 1366×800 · 1) Eğitim → Konu konu → Sipariş dalgası → Ne yapılacak?.
Look for: Vaka #802: “Arkadaşlar toplama listesi boş geliyor, siparişler serbest bırakılamıy”; Vaka #113 “… Dün de o”.
Source: F C59

### M91 · Major · İngilizce kullanan ziyaretçi
Claim: İngilizce arayüzde uygulamanın kendi örnek cümlesi bile tanınmıyor: “The order wave does not open, picking tasks were not released” en çok %19 alıyor.
Repro: http://localhost:8000/?lang=en#cagri · 1366×800 · 1) Calls. 2) İlk örnek düğmesine tıkla.
Look for: “I'm not sure (highest probability 19%)”.
Source: F C60

### M92 · Minor · İngilizce kullanan ziyaretçi
Claim: İngilizce sürümde çevrilmemiş ve yarı çevrilmiş metinler var: Requesting unit listesinde “Mal Kabul”, vaka metninde “orders are waiting. Dün de o”.
Repro: http://localhost:8000/?lang=en#cagri · 1366×800 · 1) Calls → Requesting unit. 2) Training → Case #113 ve #802.
Look for: “Mal Kabul” (diğerleri Storage, Picking…); “Case #113: “I create a wave but no tasks are created, orders are waiting. Dün de o””.
Source: F C61

### M93 · Major · Erişilebilirlik
Claim: Klavyeyle menü sekmesine Enter basınca odak sayfanın başına (body) düşüyor.
Repro: http://localhost:8000/ · 1366×800 · 1) Tab ile “Riskler” menü düğmesine gel. 2) Enter. 3) document.activeElement.
Look for: activeElement = BODY.
Source: F C63

### M94 · Major · Erişilebilirlik
Claim: Bütün ana içerik aria-live="polite" bölgesi; her ekran değişiminde sayfanın tamamı duyuru kuyruğuna giriyor.
Repro: http://localhost:8000/#cagri · 1366×800 · 1) Çağrılar. 2) main öğesinin özniteliklerine bak.
Look for: <main id="ana" class="" aria-live="polite">; kısa bildirimler için ayrı bir durum alanı zaten var.
Source: F C64

### M95 · Minor · Erişilebilirlik
Claim: Hiçbir sayfada h1 yok ve tarayıcı başlığı sekme değişince aynı kalıyor.
Repro: http://localhost:8000/ · 1366×800 · 1) document.querySelectorAll("h1").length. 2) Riskler’e geç, document.title’a bak.
Look for: 0; başlık iki sayfada da “Emanet · Bilgi kişide kalmasın”.
Source: F C65

### M96 · Minor · Erişilebilirlik
Claim: Isı tablosunda beyaz yazılı hücrelerin çoğunun karşıtlığı 4,5:1’in altında; en düşüğü 2,23:1.
Repro: http://localhost:8000/#risk · 1366×800 · 1) Riskler → Kim hangi işi biliyor?. 2) Beyaz yazılı hücrelerin zemin alfası: 15 → 0,53, 12 → 0,44.
Look for: Hesaplanan oranlar: 15 → 2,70; 6 → 2,58; 12 → 2,23 ve 2,37; 27 → 4,13.
Source: F C66

### M97 · Minor · Vardiya sorumlusu
Claim: 390 px telefonda yüzen geri bildirim düğmesi liste içeriğinin üstünü örtüyor.
Repro: http://localhost:8000/#risk · 390×844 · 1) Riskler, kaydırmadan. 2) Sağ alt köşe.
Look for: Düğme “fiilen 1 kişi yapıyor” satırının sonunu ve Kuyruk’ta #912’nin konu satırını kapatıyor.

## Hypotheses
- Uygulamada giriş ya da rol y
Source: F C67

mamen durdu" çağrısı vardiyada olmayan kişiye atanıyor; icapçı / telefonla arama ya da BT müdürüne yükseltme var mı? Dalga açılmazsa vardiya sabahı bekleyemez.
- Yangın ve sıcaklık alarmının 2–3 "bilen" kişiyle normal çağrı gibi puanlanması doğru mu; bunlar için yasal sorumlu ayrıca tutulmuyor mu?
- Tazeleme ve öğretme süreleri (ERP 11 saat, Sipariş 20 saat) sahada usta ile doğrulandı mı?
- Kişi bazlı "Konuya göre 2,3×" ve "Yeniden açılan" sütunları yarış tablosu değil dense de performans ölçümü gibi okunur mu; kim görebiliyor?
- Murat Özkan (tek ERP uzmanı) Elif’in devralanı olarak uyarısız seçilebiliyor; devir bağımlılığı başka birine taşımış olmuyor mu?
- Hata ekranı fotoğrafı istenen Teams sorusuna yalnız metin yazılabiliyor; gerçek kurulumda dosya eki olacak mı?
- Plan ve devir takvimi resmî tatilleri (1 Ocak) biliyor mu? Varsayılan planda o güne oturum düşmedi, kural görünmüyor.
- Yazdırma için özel düğme yok; tarayıcı yazdırınca Eğitim planı menü ve ayar alanlarıyla 5 sayfa çıkıyor. Toplantıya basılacak sade bir çıktı isteniyor mu?
- Toplu arızada üç Wi-Fi çağrısı kuyrukta ve Onur’un yükünde ayrı ayrı sayılıyor; "tek olayda birleşir" vaadiyle iş yükü nasıl uyuşmalı?
- Ayrılan kişiden sonra konunun günlük çağrı sayısı 0,37’den 0,02’ye düşüyor (yalnız kalanların çözdükleri sayılıyor); talep tahmini bilerek mi böyle?

## Not: denendi, sorun bulunmadı
Çift tıklamayla çağrı açma (tek kayıt), geri/ileri düğmesi, aynı adla personel ekleme (reddediliyor), çıkış tarihi bugünden önce (reddediliyor), Ölçüler’de başlangıç toplamları (kişi, konu, tesis = 215), 390 px’te sayfa taşması (yok), CSV açılışı (BOM ve ; doğru), demo sıfırlama.
ok; herkes herkesin çağrısını kapatıyor, izin ve ayrılık kaydediyor. Kurum kurulumunda yetki nasıl ayrılıyor, görülmedi.
- Bir çağrıyı hiç bilmeyen kişi kapatınca kişiye “çözdü” kredisi yazılıyor; üç böyle kapanış onu “bilen” yapabilir ve riski yanlış düşürebilir. Uçtan uca denenmedi.
- “Bilen” ölçütü (90 günde 3 çözüm) ayda birkaç kez olan kritik işler için düşük kalabilir; çözüm kalitesi ve yeniden açılma da sayılmalı mı?
- Yüksek öncelikli çağrıda hedef süre varsayılan olarak boş; kurum için başlangıç değeri önerilse daha hızlı anlaşılır mı?
- Haftalık akışta “16 Aralık” haftanın ilk günü mü son günü mü belli değil; son 7 günle aynı sayıyı (63/52) verdiği için son günü gibi duruyor.
- Geçmiş çözüm yolları 6, 2, 4 ya da 8, 4, 8 çağrı sırasıyla geliyor; sıranın neye göre olduğu yazmıyor.
- Kişi bazında hız (“Konuya göre 1,4×”) ekranı, “yarış değil” notuna rağmen performans değerlendirmesinde kullanılabilir; KVKK ve çalışan ilişkileri açısından uyarı gerekebilir.
- Telefon boyunda Riskler sayfası bölümler açıkken 8.080 px, Eğitim 18.596 px; vardiya başındaki kişi için uzun.
- Açık çağrı yokken ya da ilk kurulumda boş ekranların nasıl göründüğü denenmedi.
- Excel’de CSV açılışı bu ortamda doğrulanamadı (C32); BOM ve noktalı virgül ayracı doğru.
- “Envanteri içe aktar” içindeki “listede olmayan cihazları hurdaya ayır” seçeneği denenmedi; onay sorup sormadığına bakılmalı.
