# Duruş: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** durus-ergonomi #80

**Kaynak:** yayımlanmış 12 çözümlü örnek (ErgoPlus REBA ve RULA, NIOSH kılavuzu 1–6).
**Bağımsız doğru:** kaynaktaki puan.
**Bulunan:** REBA 9 ve RULA 7 aynı; NIOSH sınırları %2–4 düşük (metrik yuvarlama, temkinli yönde). CI'ya girdi.
**Açık kalan:** videodan açı okuma, uzmanın ölçtüğü açılarla karşılaştırılmadı.
**İngilizce ve masaüstü (22 Aralık 2026):** Masaüstü uygulaması gerçek kaldırma videosuyla TR ve EN uçtan uca: REBA 9, kayıt, Excel. Ekran kartsız bilgisayarda eklem bulma ve yanıltıcı ileti düzeltildi (#83).
**Gerçek Windows, TR ve EN (23 Aralık 2026):** kurulu 2.0.12 ile SAFELIFT'in iki gerçek kaldırma videosu. Eklemler doğru bulundu; REBA 6 (TR) ve 8 (EN), tablodan elle hesapla aynı. 2.0.14 kuruldu: eski kayıtlar yerinde, aynı kare İngilizcede yine REBA 6.
**Büyük veri (24 Aralık 2026):** 1280 piksel fotoğraflı duruş kaydı üst üste eklendi (örnek fotoğrafın kırpılmış hâlleri; saha verisi değil). 523 kayıtta tarayıcı deposu doldu: yeni kayıt alınmadı ve bu ekranda yazdı, öncekilerin tamamı yenilemeden sonra yerinde, 522 tam kareden 522'si okundu. Bu boyutta açılış 0,3 saniye, en yavaş ekran 41 ms. Sınır küçük resimlerden geliyor (kayıt başına yaklaşık 10 bin harf). Küçük resimler durus-ergonomi#91 ile büyük depoya taşındı: aynı deneme 1.200 kayıtta 0,7 milyon harfte kaldı, 1.199 tam karenin hepsi okundu, açılış 0,2 saniye.
**Gerçek Windows, güncelleme (24 Aralık 2026):** 2.0.14 açılınca "Yeni sürüm var: 2.0.17" dedi. Üstüne kuruldu: iki istasyon ve beş kayıt yerinde, küçük resimler görünüyor, iş türü seçili kaydın tam fotoğrafı ve REBA 6 aynı. Kurulumdan önce yedek alınırken "bugün alındı" yazısının erken çıktığı görüldü (#91). Öteki dört kayıttan açılan biri iş türü seçilmediği için birinci adımda kaldı; tam karesi görülmedi.
**2.0.18, gerçek Windows (25 Aralık 2026):** üstüne kuruldu, ana ekrandaki dört kayıt ve küçük resimleri yerinde. Eski kayıtlarda üç yöntemin puanı birlikte çıkıyordu; düzeltme (#94) kullanıcının beş kayıtlı yedeğiyle TR ve EN denendi.
**2.0.19, gerçek Windows (25 Aralık 2026):** kurulu programda üç eski kayıtta puan yerine "İş türünü seç", iş türü seçili kayıtta yalnız REBA 6; dört küçük resim yerinde.
**Yayımlanmış çalışmalarla (28 Aralık 2026):**
- LiFFT: Gallagher ve ark. 2017 makalesindeki iki örnekte birikimli hasar aynı (0,0042 ve 0,0112). Risk yüzdesi farklı: makaledeki program ekranında %25,4 ve %35,3, Duruş'ta %32,7 ve %42,8. Resmî web aracının örneği (30 lb, 16 inç, 760 kaldırma) %40, Duruş %40,6; bu yüzden hata sayılmadı, makaledeki ekranın eski sürüm olduğu varsayılıyor.
- RULA tablosu: Agostinelli ve ark. 2024 (Scientific Reports) açık verisindeki 50 duruşta uzman toplam puanlarının hepsi, ek puanlar verildiğinde Duruş'un C tablosundan çıkabiliyor; REBA'da 46'sı. Ek puanlar ve açılar veride olmadığı için bu bir tutarlılık denemesidir, puan doğrulaması değildir.
- Otomatik nokta: Girvan ve ark. 2026 makalesinin Şekil 3(a) karesi (113×199 piksel, yüz kapatılmış) çözüldü. Gövde 9°, şekilde çizilen noktalardan yaklaşık 10°. Kulak noktası kapatılmış yüz yüzünden kaydı. Tek kare; doğruluk ölçüsü sayılmaz.
**Yöntemler asıl kaynaklarla (28 Aralık 2026):**
- **Hata:** HAL eylem sınırı yanlıştı (ACGIH 2018; Yung ve ark. 2019 aynı denklem). Düzeltme #102.
- **Tutanlar:** OWAS'ta yayımlanan 21 kodun eylem sınıfı; DUET'in iki örneği (%26,5 aynı; makalede %60,5, bizde %60); RSI denklemleri; QEC, ROSA, KIM kaldırma ve KIM itme-çekme tabloları (resmî formlarla göz ile karşılaştırma); Liberty Mutual itme, çekme ve taşıma katsayıları.
- **Sınanmadı:** OCRA (bizdeki klasik sürüm; 2011'de toparlanma çarpan oldu), gürültü, titreşim, WBGT, aydınlatma.
- **Açık soru:** boyun açısı omuz-kulak çizgisinden okunuyor. Bir çalışma bu çizginin düşeyle 12°'ye kadar açısını normal sayıyor; RULA'nın 10° sınırında dik duran kişi bir puan fazla alabilir. Ölçülmeden değiştirilmedi.
**Makale fotoğraflarıyla (28 Aralık 2026, taslak sürüm 2.0.23):**
- Kocaeli OWAS çalışması (Fığlalı ve ark. 2026, CC BY): açık verideki 252 kodun eylem sınıfı aynı. Altı görüntüde otomatik kod 1'inde tam, eylem sınıfı 5'inde aynı; D2'nin yan karesinde 3. sınıf duruş 1. sınıf çıktı. Dönme ve tek bacak kendiliğinden okunmuyor.
- Pratiwi ve Romadhoni 2025 (CC BY): makaledeki açılarla üç duruşta RULA 6, 5, 6; hepsi aynı. Üstü çizili fotoğraflarda otomatik nokta başarısız.
- Zhang ve ark. 2024 (QCES, CC BY): RULA 7 = 7; REBA onlarda 9, bizde 8. Fark 7° geriye eğik gövdenin puanında (onlarda 3, REBA formunda 2).
- Öteki makalelerin fotoğrafları kareye ait değer vermediği için doğrulama sayılmadı.
**Açısı bilinen karelerle (28 Aralık 2026, taslak sürüm 2.0.23):** gerçek veri değil, üretilmiş veri. Rocketbox insan modelleri bilinen açıda çizildi. Kural 432 karede yazıldı, başka 3 kişinin 216 karesinde sınandı.
- 20°'den büyük hata, eski → yeni: gövde %17 → %16, boyun %23 → %17, dirsek %32 → %25, bilek %11 → %6, diz %16 → %14, üst kol %26 → %26.
- Programın kendisinde 38 karede (yayındaki 2.0.22 → taslak): gövde %26 → %5, boyun %35 → %16, diz %26 → %11.
- Büyük model, ortalama alma ve videoda komşu kare ortancası denendi; belirgin yarar vermediği için alınmadı.
**Gerçek videoyla (29 Aralık 2026, 2.0.23):** Stanford OpenCap'in açık sınama verisi; iki kişi, çömelme, kol kaldırma, yürüme; çok kameralı 3B hesapla karşılaştırma, 805 kare. Lisansı belirtilmediği için depoya konmadı.
- Gövde ortalama hata, eski → yeni: yandan 5,0° → 4,3°, çaprazdan 4,6° → 5,2°, önden 7,8° → 5,2°. Üst kol (değişmedi): 7°, 12°, 16°. Diz: 9°, 9°, 12°.
- İlk hesapta referansın resimdeki kalça noktası kullanılmıştı; dik duran kişi 9° geriye yatık çıkınca anatomik kalça merkezine geçildi ve kural yeniden yazıldı.
- Önden bakışta çizim, 30°'den çok bükülü 275 dizin 219'unu düz gösterdi; diz kuralı bu yüzden iki okumanın büyüğü.
- **Sınanmadı:** boyun ve bilek (veride baş ve parmak yok), işyeri ortamı, işaretleyicili hareket yakalama. MOPED25 (25 işyeri görevi) en uygun veri, ama sayfasında indirme bağlantıları kalkmış. Fransız Lyon veri deposu 4 Ocak 2027'ye kadar bakımda.
**Ortam ölçümleri ve OCRA (29 Aralık 2026):** gürültü (HSE L108), titreşim (AB rehberi, dört örnek), ısı (ISO 7243) ve OCRA puan tabloları 69 karşılaştırmada tuttu; CI'da. Isıya alışık olmayan, çok ağır işte denklem 21,6 °C, tablo 20 °C: 2.0.24'ten beri ikisinden düşük olanı kullanılıyor (kullanıcı kararı). OCRA'da tam bir vakanın puan dökümü bulunamadı.
**Kalan yöntemler, ikinci tur (29 Aralık 2026, 2.0.25):**
- NIOSH çok görevli: kılavuzun 7–10. örnekleri, bileşik indeks %3–6 yüksek (metrik yuvarlama, temkinli yönde). 10. örnek formda tek yük olduğu için ortalama yükle denendi.
- Aydınlatma: depo değerleri eski baskıdandı; EN 12464-1:2021 değerleri üretici ve aydınlatma kaynaklarının tablolarından alındı, standardın kendisi okunmadı.
- OCRA: toparlanma çarpanlı güncel hesap eklendi; çarpanlar iki kaynakta aynı, sonuç bir çözümlü örnekle aynı (12 puan × 1,33 = 16,0).
- İki yönden fotoğraf: açısı bilinen karelerde REBA farkı değişmedi (1,14 → 1,12; sınamada 0,79 → 0,79), özellik yapılmadı.
- Boyun: gerçek videoda dik duran bir kişide 14–17°, ötekinde 6° okundu; RULA sınırı 10°. İki kişiyle kural değiştirilmedi.
**Şüpheli kalanlar için başka yöntem (29 Aralık 2026, taslak 2.0.26):** üretilmiş 30 kişiyle küçük ağ eğitildi, görülmemiş 9 kişide ve gerçek videoda sınandı.
- Boyun 11,3° → 8,3°; gerçek videoda dik duranda 10° üstü okuma %81 → %14 (bir kişi), ötekinde %2 → %2. Eğik boynun gerçek videoda karşılaştırması yok.
- Dönme yakalama %28 → %42, yana eğilme %26 → %47; yalnız üretilmiş karelerde ölçüldü, gerçek videoda dönen kişi yok.
- Alınmadı: gövde (gerçekte 5,0° → 8–9°), üst kol, diz; kişinin dik karesini sıfır sayma (8,6° → 12,1°).
- İşyeri verisi: açık ve indirilebilen, açısı ölçülmüş işyeri videosu bulunamadı; kullanıcının nokta düzeltmesinden hesaplanan fark eklendi.
**KAIST çalışmasıyla (30 Aralık 2026, taslak 2.0.32):** Huang, Kim, Zhang ve Xiong 2020 (CC BY, doi 10.3390/ijerph17176050); 17 hareket sensörü, 20 kişi, 15 iş.
- Şekil 4'teki ekran: aynı açılar ve aynı gözlemlerle 14 ara puanın hepsi, RULA 7 ve REBA 10 aynı. Kolun ek puanı, bileğin yana bükülmesi ve dönmesi elle işaretlendi; işaretlenmezse RULA 6, REBA 9.
- Şekil 6'daki 15 küçük fotoğraf (yaklaşık 160×215 piksel): 14'ünde kişi bulundu, önden diz çökmüş kaynakçı (T11) bulunamadı. Makale kareye ait açı vermediği için doğruluk ölçülmedi.
- Bulunan hata: dört boya karesinde boştaki kol ölçülüyordu. 2.0.32 üçünde soruyor ve doğru kola geçiyor; T6'da öteki dirsek güvenilir görünmediği için sormuyor. T7'de dirsek bulunamıyor.
