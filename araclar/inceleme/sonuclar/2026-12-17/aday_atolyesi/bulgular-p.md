# P incelemecisi · Aday Atölyesi (0.24.2)

Ortam: http://127.0.0.1:8413/, Chromium, 1280×900 ve 360×740, saat dilimi Europe/Istanbul, 17.12.2026. Kaynak kod okunmadı. Betikler ve çıktılar `P/kanit/` altında.
Zihin örneklemi: 231 denemeden 7.082 soru toplandı. 22 hesaplanabilir tür (çıkarım, sıralama, yüzde, küp, kâğıt, robot, Latin kare vb.) ve politika soruları bağımsız çözücüyle çözüldü; diğer sözel metinler elle okundu. 657 ilişki sorusundan yalnız örnekler elle bakıldı. Vaka örneklemi: 20 vakanın tamamı (187 belge, 92 tablo, referans çözümler).

### P1 · Rol Atölyesi sıralama sorusunda ekrandaki sıra ile kaydedilen sıra farklı · Ciddiyet 3
Adım: Rol Atölyesi → Veri analisti, standart paket → 19. senaryo "Birbirine bağlı dört iş". Hiç dokunmadan "Sıralamayı kaydet"e bas.
Görülen: Ekranda "Erişimi sağla / İlk taslak / Kapsamı teyit et / Kontrol" yazıyordu; kaydedince liste ve rapor "Kapsamı teyit et / İlk taslak / Erişimi sağla / Kontrol" oldu. Okla da aynı: 3. adımda bir kez ↑ basınca 3. madde 2. sıraya değil 1. sıraya çıktı. Planlanan ikinci ↑ doğru sırayı bozuyor; ilk oktan sonra kaydet düğmesi kalkıyor ve cevap verilmiş sayılıyor. 131 soruluk geniş pakette 4 sıralama sorusunun 3'ünde dokunmadan kaydetmek sırayı değiştirdi.
Beklenen: Kaydedilen sıra ekranda görülen sıra olmalı. Aday vermediği cevaptan puan ve mülakat yorumu alıyor.

### P2 · Eski cihazdan "hesabıma kaydet", hesaptaki yeni kaydı uyarısız eziyor · Ciddiyet 3
Adım: İki tarayıcıda Aday olarak gir. B'de deneyim örneği ekle, "Bu cihazdaki çalışmayı hesabıma kaydet". Sonra eski kalan A'da başka örnek ekle ve aynı düğmeye bas. Üçüncü temiz tarayıcıda hesaptan yükle.
Görülen: A, Sürüm 6'yı yazdı; onay metni yalnız "hesabına gönderilecek" diyor, değiştirileceğini söylemiyor. Üçüncü cihazda yalnız "A CIHAZ ORNEGI" var, B'ninki yok.
Beklenen: Otomatik kayıt için yazılan "daha yeni kayıt varsa üzerine yazılmaz, sana sorulur" kuralı elle kayıtta da geçerli olmalı.

### P3 · Boş yeni cihazda otomatik kaydı açmak hesaptaki bütün çalışmayı siliyor · Ciddiyet 3
Adım: Hesapta kayıt varken temiz tarayıcıda Aday olarak gir → "otomatik kaydet" kutusunu işaretle, onayla. Başka temiz tarayıcıda hesaptan yükle.
Görülen: "Otomatik kayıt açıldı. Sürüm 7." Yüklenen kayıtta "Arşivin · 0", hedef ve örnek yok. Onay metni hesabın yerine bu cihazın geçeceğini söylüyor, ama cihazın boş olduğunu söylemiyor. Ana sayfa ise aynı düğmeyi "koruyabilirsin" diye öneriyor.
Beklenen: Cihaz boş, hesap doluysa varsayılan yol hesaptan yüklemek olmalı; boş kayıt dolu kaydın üzerine yazılmamalı.

### P4 · Mizaç "sunucuya gönderilmez" diyor, hesap kaydı cevapları sunucuya gönderiyor · Ciddiyet 3
Adım: Mizaç'ı doldur → Hesabım → "Bu cihazdaki çalışmayı hesabıma kaydet"; giden isteğe bak.
Görülen: Mizaç onay ekranı: "Yanıtlar bu tarayıcının yerel depolamasında tutulur; sunucuya veya AI servisine gönderilmez." `PUT /api/pilot?op=save` gövdesinde `mizac-v2` altında tek tek cevaplar var. Onay penceresi yalnız CV'nin gitmediğini söylüyor.
Beklenen: Kullanıcı bu cümleyi okuyup onay veriyor. Metin "hesabına kaydetmeyi seçersen gönderilir" demeli ya da Mizaç ayrıca sorulmalı.

### P5 · Kural makinesi sorusunda iki doğru cevap var, basit olan yanlış sayılıyor · Ciddiyet 3
Adım: `kanit/sorular.json` içinde "Aynı kural makinesi…" soruları (107 adet).
Görülen: 2 soruda iki şık da verilen örneklere uyuyor. Örnek: 001000000→100000000, 011001000→110100000, 011110010→?. Yalnız sağ–sol aynalama iki örneği de sağlıyor ve E şıkkını (110011010) veriyor. Anahtar 3 işlemli zincirle 100111010.
Beklenen: Üretici, örneklere uyan bütün dönüşümleri denemeli; birden çok şık çıkıyorsa soruyu atmalı.

### P6 · Desen matrisinde eşit basitlikte iki kural iki ayrı şık veriyor · Ciddiyet 3
Adım: Aynı dosyada "İlk iki satırdaki aynı dönüşüm kuralı…" soruları (300 adet).
Görülen: 10 soruda (%3,3) anahtar kadar basit ikinci bir kural (en çok bir döndürme ya da aynalama, sonra aynı birleştirme) başka bir şıkkı veriyor. Örnek: 111000111 + 000110000 → 111110111; 011100011 + 110101000 → 110101110; 111001101 + 100101110 → ?. "İlk deseni aynala, birleştir" 111101111 (anahtar); "ilk deseni 180° döndür, birleştir" 101101111 (o da şıklarda). Çünkü ilk iki satırın ilk desenleri iki işlemde aynı görünüyor.
Beklenen: Örnek satırlar kuralı tek bırakmalı. Aday doğru akıl yürütüp yanlış alıyor, hata defterine de düşüyor.

### P7 · Kör değerlendirmede dosyanın içindeki yazar adı görünüyor · Ciddiyet 3
Adım: Yazar özelliği "Ayşe Yılmaz" olan xlsx'i Aday ile teslim et. Yönetici "Kör değerlendirme"yi açıp İK'ya atasın. İK dosyayı indirsin.
Görülen: Ekranda "Aday A-4DB451", dosya adı `teslim-A-4DB451.xlsx`; indirilen dosyanın özelliklerinde yazar "Ayşe Yılmaz".
Beklenen: "Değerlendiriciler aday kimliğini görmesin" deniyor. Word ve Excel yazar alanı temizlenmeli ya da yöneticiye ve adaya bu sınır yazılmalı.

### P8 · Çıkıştan sonra önceki kişinin kaydı kalıyor ve başka hesaba gönderilebiliyor · Ciddiyet 3
Adım: Aday olarak çalış, "Çıkış yap". Aynı tarayıcıda İK değerlendiricisi olarak gir, "hesabıma kaydet".
Görülen: Çıkıştan sonra ve İK hesabında ana sayfa hâlâ "Veri analisti · 10 gün kaldı". Kaydetmek Aday'ın hedef ve deneme kaydını İK hesabına Sürüm 1 olarak yazdı; sahip değiştiğine dair uyarı yok.
Beklenen: Çıkışta "bu cihazdaki kayıtlar kalsın mı, silinsin mi" sorulmalı; kayıt başka hesaba aitse gönderilmemeli. Okul ve kurum bilgisayarında kişisel veri sızar.

### P9 · Sınavda şık üzerinde Enter, şıkkı seçmeden sonraki soruya geçiyor · Ciddiyet 2
Adım: Sınav provası → başlat → Tab ile bir şıkka gel → Enter.
Görülen: 1/36 → 2/36, yanıtlanan soru sayısı 0. Boşluk tuşu doğru seçiyor. "Sınavı bitir" odaktayken Enter de bitirmiyor, sonraki soruya geçiyor. Her seçimden sonra odak sayfa başına düşüyor; seçili şık ekran okuyucuya bildirilmiyor (yalnız renk).
Beklenen: Enter odaktaki düğmeyi çalıştırmalı. Klavyeyle çözen aday soruları fark etmeden boş bırakıyor.

### P10 · Yeni cihazda giriş yapan adaya hesapta kaydı olduğu söylenmiyor · Ciddiyet 2
Adım: Hesapta kayıt varken temiz tarayıcıda Aday olarak gir, ana sayfaya bak.
Görülen: "Hazırlığına buradan başla · Hedefin belli olsun"; hesaptaki kayıttan söz yok. Yükleme düğmesi yalnız Hesap ekranında. Yükleme bitince de başarı iletisi görülmedi.
Beklenen: "Hesabında … tarihli kayıt var, yükle" kartı. Bugün kullanıcı sıfırdan başlar ve P2/P3 ile eski kaydını ezer.

### P11 · Adımları tamamlamak haftalık planı ilerletmiyor · Ciddiyet 2
Adım: Günde 90 dk, hedef 27.12 → planda 3 adımı "Çalıştım" diye işaretle.
Görülen: "Bugünün planı tamam 3/3" yazıyor, ama 18–23 Aralık'ın altı gününde de aynı üç iş (başlangıç denemesi, 96 ifadelik Mizaç, yetkinlik paketi) 85 dk olarak duruyor. Ana sayfa aynı anda sıradaki iş olarak "Şirket dosyasını incele" diyor. 90 dakikalık planın 7 gününde hiç vaka yok; 15 dakikalık planda 7 günün 5'i "Sınav yönergesini incele".
Beklenen: Bir kez yapılan işler ertesi günden düşmeli, yerine vaka ve tekrar gelmeli.

### P12 · Görüşmeye bir gün kala plan prova değil ilk vakayı öneriyor · Ciddiyet 2
Adım: Hedef tarihi yarın (18.12) seç, günde 30 dk.
Görülen: 17.12 "Sınav yönergesini ve örnekleri incele, yetkinlikleri çalış"; 18.12 "Şirket dosyasını incele ve ilk çıktını başlat". Aynı sayfa "Son günlere yaklaşırken … deneyim örneklerini sesli anlat" diyor.
Beklenen: Son 1–3 gün kendi yazdığı kurala uyup deneyim örneği, mülakat dosyası ve prova önermeli.

### P13 · "Hazırlık başlangıcı" tarihi plana yansımıyor · Ciddiyet 2
Adım: Hedef ve kayıtlar → başlangıç 20.12, hedef 27.12 → kaydet.
Görülen: Tablo yine 17, 18, 19 Aralık'a 85'er dakika yazıyor.
Beklenen: Plan 20.12'den başlamalı ya da alan kaldırılmalı.

### P14 · Hedef tarihi geçince plan sayfası bunu söylemiyor · Ciddiyet 2
Adım: Hedef 27.12 iken saati 28.12'ye al.
Görülen: Ana sayfa "Hedef tarihi geçti" diyor; plan sayfası "Bugün bir adım daha hazır" ve "Günde 90 dakika · 2026-12-27" ile başlangıç denemesini öneriyor.
Beklenen: Plan sayfası da yeni tarih istemeli veya görüşme sonrası notuna yönlendirmeli.

### P15 · Boş bırakılan 6 soruluk deneme "başlangıç denemesi" sayılıyor · Ciddiyet 2
Adım: Temiz kayıt, hedef kurulu → "Kendi sınavını oluştur", 6 soru → hiç yanıtlamadan bitir → Planım.
Görülen: 36 soruluk başlangıç denemesi plandan kalktı. Yerine "Sayısal veri analizi çalış · Son denemede yeterli yanıt bulunan alanlar arasındaki daha düşük orana göre" geldi; oysa 0 yanıt var.
Beklenen: Yanıt yoksa odak önerilmemeli, başlangıç denemesi planda kalmalı.

### P16 · Gelişim raporu en zayıf ölçütü değil ilk iki çıktıyı öne alıyor · Ciddiyet 2
Adım: İK olarak ölçütlere sırayla 3, 2, 1, 0 ver, yayımla. Aday: Gelişimim → "Dosya geri bildirimlerimi getir".
Görülen: "Önce bu iki çalışma" altında 1. ve 2. çıktı var. "Henüz gösterilmedi" alan "Uygulanabilir iletişim" ve "Kısmen" alan ölçüt hiç geçmiyor. Başlık "önce hangi iki alana çalışman gerektiğini gösterir" diyor; küçük not çıktı sırası olduğunu kabul ediyor.
Beklenen: En düşük iki ölçüt öne gelmeli ya da başlık değişmeli.

### P17K · Bağımlılığı bozan sıralama 2,5/3 ve "güçlü destekliyor" alıyor · Ciddiyet 2
Adım: P1'deki kayıttan sonra raporda "İş ve öncelik yönetimi".
Görülen: Cevap "teyit → taslak → erişim → kontrol". Soru "Taslak erişimden sonra hazırlanabilir" diyor. Puan 2,5/3 (5/6 ikili sıra), alan 92/100, yorum "2 tanesinde … güçlü biçimde destekliyor".
Beklenen: Açıkça verilen bir ön koşulu çiğneyen plan sahada yürümez; güçlü dayanak sayılmamalı, yorum bozulan bağı adıyla söylemeli.

### P18 · İki sözel türde doğru cevap her zaman en uzun şık · Ciddiyet 2
Adım: "Cümlenin kapsamını…" ve "Sonucu en güçlü biçimde zayıflatan…" sorularında şık uzunluklarını karşılaştır.
Görülen: 252/252 ve 251/251. Havuzda 6 ve 16 farklı metin var; çoğu çeldirici konu dışı ("Anketin yazı tipi değişti").
Beklenen: Metni okumadan çözülen soru muhakeme ölçmez ve sözel puanı şişirir. Çeldiriciler benzer uzunlukta ve inandırıcı olmalı.

### P19 · Politika sorularında "Belirlenemez" hiç doğru değil, bir metin de eksik koşullu · Ciddiyet 2
Adım: 256 politika sorusunun anahtarına bak.
Görülen: 179 Yanlış, 77 Doğru, 0 Belirlenemez. "Kritik talepler ile evrakı tamamlanan talepler işleme adaydır" metninde onay yokken "Talep işleme geçebilir" 13 soruda Doğru. Aynı ailenin başka metni adaylığı işleme geçmekten ayırıyor ("ayrıca onay gerekir"), çözüm de "adaylık ve onayı ayrı denetle" diyor.
Beklenen: Metin adaylığın yettiğini yazmalı; üçüncü şıkkın doğru olduğu durumlar da üretilmeli.

### P20 · Veri yeterliliği yalnız 4 sorudan oluşuyor, aynı denemede tekrar ediyor · Ciddiyet 2
Adım: 240 veri yeterliliği sorusunu sayıları çıkararak karşılaştır.
Görülen: 4 kalıp (dikdörtgen, iki fiyat, indirim, saatlik üretim). "Yalnız II yeterli" ve "Her biri tek başına yeterli" hiç doğru olmuyor. "Zaman baskısı" ve "Sayısal yoğun" denemelerinin 38'er oturumunun 13'ünde aynı metin ya da kalıp iki kez çıktı.
Beklenen: "Aynı örneklerin tekrarı azaltılır" sözü bu türde tutmuyor. Beş şıkkın da doğru olabildiği daha geniş havuz gerekir.

### P21 · Kayıt sayısı sorusunda eksi sayılı şıklar var · Ciddiyet 2
Adım: "Kurala göre kaç kayıt…" soruları.
Görülen: 270 sorunun 160'ında (%59) "-1" ya da "-2" şıkkı var; örnek şıklar: 2, -1, 0, 1, -2.
Beklenen: Kayıt sayısı eksi olamaz; aday bir iki şıkkı okumadan eliyor.

### P22 · "Dayanaklı" adayda 2, değerlendiricide 3 demek · Ciddiyet 2
Adım: Vaka tesliminden sonra öz inceleme ölçeği ile İK geri bildirim ölçeğini karşılaştır.
Görülen: Öz inceleme "2 · Dayanaklı; açıklık var, 3 · Dayanak ve sınırlar açık". İK "2 · Karşılanıyor, 3 · Dayanaklı". Yayımlanınca üçüncü bir dil: "Dayanaklı biçimde karşılanıyor".
Beklenen: Aday kendi puanını İK puanıyla yan yana koyacak; tek ölçek ve aynı sözcükler.

### P23 · Özel sınavda soru ve süre sessizce değişiyor · Ciddiyet 2
Adım: "Kendi sınavını oluştur" → soru/süre gir → başlat.
Görülen: 0 soru → 24; 5 soru → 6; 200 soru → 60; 0 dk → 20 dk; 500 dk → 90 dk. Hiçbirinde ileti yok.
Beklenen: Sınırlar alanın yanında yazmalı ("6–60 soru, en çok 90 dk") ve düzeltme söylenmeli.

### P24 · Teslim saati UTC, 3 saat geri · Ciddiyet 2
Adım: 07.05'te dosya teslim et; Teslimlerim, İK ve yönetici listelerine bak.
Görülen: "2026-12-17 04:05 UTC". Aynı teslimin zincir sayfasında "17.12.2026 07:05:49".
Beklenen: Her yerde Türkiye saati. Gece teslimi bir önceki güne yazılır, 3 günlük hedefi izleyen İK yanılır. Plan sayfasındaki tarihler de 2026-12-17 biçiminde; ana sayfada 27.12.2026.

### P25 · Düzey süzgecinde "Temel" yok · Ciddiyet 2
Adım: Vaka Atölyesi → Düzey listesi.
Görülen: Tüm düzeyler, Orta (8), İleri (8). Dört vakanın kartında "Temel · 60 DK" yazıyor; aramaya "temel" yazınca 0 sonuç.
Beklenen: Yeni mezunun ilk arayacağı düzey listede olmalı.

### P26 · Maya vakasında olayın başlama saati iki yerde farklı · Ciddiyet 1
Adım: Maya Platform — Olay yönetimi; giriş metni ile D07.
Görülen: Giriş: "09.00'da bir ödeme durumu olayı açıldı". D07: "08.52 / İzleme / Olay açıldı".
Beklenen: İlk iki saatlik çizelge başlangıç saatine dayanıyor; tek saat kalmalı ya da "09.00'da koordinasyonu devraldın" denmeli.

### P27 · Yazım: "%" önünde boşluk yok, "başlayırım", "mızaç" · Ciddiyet 1
Adım: Vaka metinleri ve indirilen Word dosyaları; Mizaç senaryo 1; Mizaç logosu.
Görülen: 6 vakada 13 yerde bitişik yazım ("fazla%20", "hedefi%4'tür", "satışın%75'i"), aynısı Word'de. Senaryo 1'in ilk şıkkı "kontrol ederek başlayırım". Logo "mızaç", menü ve başlık "Mizaç".
Beklenen: "fazla %20", "başlarım", "mizaç".

### P28K · Kalibrasyonda iki değerlendirici aynı ekranda puanlıyor · Ciddiyet 1
Adım: İK → Değerlendirici kalibrasyonu.
Görülen: Metin "önce bağımsız puanlar" diyor; A ve B'nin seçimleri aynı sayfada, B A'nınkini görüyor.
Beklenen: A kaydedince gizlenip B'ye geçilmeli. Kalibrasyonun ölçtüğü şey bağımsızlıktır.

### P29 · Mizaç 360 px telefonda yana taşıyor · Ciddiyet 1
Adım: 360×740, Mizaç ana sayfası.
Görülen: Sayfa genişliği 390 px; üst menü ve "Araştırma merkezi" düğmesi ekranı 30 px aşıyor. Denenen diğer 23 ekran 360 px'e sığıyor.
Beklenen: Menü sarmalı ya da kendi içinde kaymalı.

### P30 · Küçük tutarsızlıklar: yinelenen süzgeç, 0.0 MB, 41:01 · Ciddiyet 1
Adım: Yönetici ekranı; süresi dolmuş sınav.
Görülen: "Pilot deneyim geri bildirimleri" altında teslim süzgeci ikinci kez çıkıyor. 17 KB teslim "0.0 MB dosya". 40 dakikalık sınav sekme kapalıyken dolunca "Toplam süre 41:01".
Beklenen: Süzgeç bir kez; "17 KB"; süre en çok 40:00.

## Denendi, sorun çıkmadı
- Anahtar denetimi: 22 hesaplanabilir türde P5 ve P6 dışında yanlış anahtar yok. 532 sayı dizisinde yayımlanan çözüm dizisi anahtarla tutuyor; polinom, doğrusal yineleme ve iç içe dizi rakipleri başka şık vermedi. 60 doğru/yanlış yargısı elle okundu, anahtarlar doğru.
- Vakalar: Word, Excel, CSV ve metin tabloları birbirini tutuyor. Alt toplamlar ve referans çözümlerdeki hesaplar yeniden yapıldı, hata bulunmadı. 187 belge ve 92 tablo sayısı doğru; Rol Atölyesi'ndeki 187 senaryo da alan toplamıyla tutuyor.
- Yetki: Atanmamış İK teslimi listede görmüyor, dosya adresini bilse de 404 alıyor. Aday ve İK yönetici uçlarında 403, girişsiz kullanıcı 401 alıyor.
- Kalıcılık: Sınav, deneyim taslağı ve Mizaç yenilemeden sonra sürüyor. Yedek al, sil, geri yükle 20 teslimi geri getirdi. Puan, XP ve doğruluk toplamları (32/166, %19, 320 XP) bütün ekranlarda aynı.
- Mizaç: Hepsi 5 ve hepsi 3 cevaplarında uyarı çıkıyor, eksenler ortada kalıyor.

## Denenemeyenler
- Aday A'nın aday B'nin teslimini görmesi: yerel demoda tek aday hesabı var. Yalnız atanmamış İK ile denendi.
- Otomatik kaydın çakışmada durup sorması (dakikalar süren aralık) ve "3 günlük hedefi aşan" sayacı.
- "Mülakat soruları" bağlantısı yerel demoda 404 "Bulunamadı"; canlıda sayfa var mı bakılmadı.
- İngilizce sürüm: arayüzde dil seçimi görülmedi, TR/EN karşılaştırması yapılmadı.
- PDF ve yazdırma çıktıları, revizyon teslimi, gerçek telefon, ekran okuyucu.

Not: İnceleme demo sunucusunda 1 teslim, 1 geri bildirim ve aday hesabında boş bir kayıt bıraktı; kör değerlendirme inceleme sonunda kapatıldı.
