# Kalkan · Reviewer P bulguları
Taban: http://localhost:8403/ · deneme alanı · 17.12.2026 01:26-01:35 (TR saati). Betikler ve ham çıktı aynı klasörde (a-l.py, a.txt).
"API" yazan adımlar oturum çereziyle doğrudan istekle, diğerleri ekrandan denendi.

### P1 · Bugünün tarihiyle girilen kontrol, öğleden önce durumu değiştirmiyor · Ciddiyet 3
- Adımlar: 01:30'da uzman → Kontroller → Kontrol kaydı gir → Forklift 7, tarih bugün (17.12.2026, varsayılan), Uygun → Kaydet.
- Beklenen: FL-07 "Zamanında", R-14 önerisi kalkar.
- Görülen: kayıt oluşuyor (K-0045, 201) ama bildirim "Kontrol kaydedildi: Uygunsuz." diyor; son kontrol hâlâ 03.12 (K-0044). Aynı şey YT-05'te: "Yaklaşıyor, 20 gün" kalıyor. Dünün tarihiyle (16.12) aynı kayıt hemen "Zamanında" yapıyor. 16.12 kaydının saati 12:00 TR; bugünün kaydı da öğlene yazılıp "gelecekte" sayıldığı için atlanıyor olmalı (çıkarım; öğleden sonrası denenmedi). Sabah ve gece vardiyasında bugünkü "uygunsuz" sonucun da görünmemesi beklenir.
- Öneri: gün karşılaştırmasını tarihle yap; aynı gün birden çok kayıt varsa en son gireni al.

### P2 · Forklift hâlâ "uygunsuz"ken riski "Önemsiz"e düşüyor, uyarı da siliniyor · 3 K
- Adımlar: uzman → D-008'i onayla → R-14 puanı O 1→0,2, dayanak D-008 (API: riskler/R-14/puan).
- Beklenen: bağlı kontrol uygunsuzken (notu: "Onarım sonrası yeniden muayene") düşüş engellenir ya da en az uyarılır.
- Görülen: 90 → 18 "Önemsiz", uyarı listesi boş, R-14'ün kontrol önerisi kayboldu. FL-07 Kontroller'de uygunsuz kaldı. D-008 onayı da yeniden muayene istemedi.
- Öneri: bağlı kontrol uygunsuz ya da gecikmişken puan düşürmeyi durdur; DÖF kapanışında yeni muayene kaydı iste.

### P3 · Kapanan DÖF'e "30. gün" fotoğrafı aynı gün eklenebiliyor, kalıcılık sağlanmış sayılıyor · 3
- Adımlar: API: D-007'yi doğrulamaya gönder, onayla, hemen dof/D-007/kalicilik. D-005'te de beklenen 20.12'den önce denendi.
- Beklenen: yeniden kontrol gününden (16.01.2027) önce kabul edilmez.
- Görülen: ikisi de 200; kalıcılık kapanıştan 2 ms sonra yazıldı, kalicilikBekliyor=false. Ekran da D-005 için "Kalıcılık fotoğrafı ekle (beklenen 20.12.2026)" düğmesini 3 gün önceden açıyor.
- Öneri: sunucuda tarihi denetle; erken fotoğrafı "ara kontrol" olarak kaydet.

### P4 · DÖF yeniden açılıp tekrar kapanınca eski kalıcılık fotoğrafı geçerli kalıyor · 3
- Adımlar (API, uzman): D-008 kapat → kalıcılık ekle → "yapiliyor" ile yeniden aç → gönder → yeniden kapat.
- Beklenen: yeni kapanış için yeni 30 günlük takip.
- Görülen: kapanis 1797460246833, kalicilik 1797460246820 (kapanıştan önce), kalicilikBekliyor=false. DÖF ekranında D-008 için fotoğraf isteği yok.
- Öneri: yeniden açarken kalıcılık alanlarını sıfırla.

### P5 · Uzmanın elle yeniden açtığı DÖF'te kapanış tarihi kalıyor, yeniden açılma sayılmıyor · 2
- Adımlar (API): D-006'yı kapat → "yapiliyor" → DÖF CSV'sini indir.
- Beklenen: kapanış boş, yeniden açılma 1 (bildirimle açılan D-005 ve D-008'de böyle).
- Görülen: CSV satırı Durum "Yapılıyor", Kapanış "2026-12-17"; yenidenAcilma 0. R-12'de (D-007) "düşüş geri alınmalı mı" önerisi de çıkmıyor.
- Öneri: iki yeniden açma yolunu aynı işleme bağla.

### P6 · Geri çevirme nedeni amire hiçbir ekranda görünmüyor · 2
- Adımlar: uzman D-008'i "GERICEVIRMENOTU korna testi eksik" notuyla geri çevirir (API; aynı işlem ekrandan da çalıştı) → amir #/bugun, #/dof, #/risk/R-14.
- Beklenen: kartta neden yazar; uygulama kendisi "amir neyi düzelteceğini bilmeli" diyerek notu zorunlu tutuyor.
- Görülen: üç ekranda da (müdür panosunda da) not yok. Kart yalnız "Yapılıyor · termin geçti" diyor. Not API'de sonNot alanında ve CSV "Son not" sütununda var. Denetim kaydında da neden yazmıyor.
- Öneri: kartta "Geri çevrildi: <neden>, tarih, kim" göster; nedeni denetim kaydına ekle.

### P7 · Geri çevrilen iş, yeni fotoğraf eklenmeden yeniden doğrulamaya gönderiliyor · 2
- Adımlar: uzman D-008'i geri çevirir → "İş bitti: doğrulamaya gönder" → fotoğraf seçmeden "Doğrulamaya gönder".
- Beklenen: "sonra" fotoğrafı (ekranda "zorunlu" yazıyor) yeniden istenir.
- Görülen: fotolar [] ile 200, "Doğrulama bekliyor". Reddedilen eski kanıt yeterli sayılıyor.
- Öneri: son geri çevirmeden sonra çekilmiş en az bir fotoğraf iste.

### P8 · Kapanıştan önce verilmiş bildirim, kapanan DÖF'ü yeniden açıyor · 2
- Adımlar (API): 17.12'de D-008'i kapat → 15.12 tarihli B-0103'ü R-14'e bağla.
- Beklenen: olay kapanıştan önce olduğu için yeniden açılmaz (ekran: "Kapanan bir işin konusu 30 gün içinde yeniden bildirilirse").
- Görülen: yenidenAcilanDof D-008, yenidenAcilma 1.
- Öneri: bağlama günü yerine olay tarihini kapanışla karşılaştır; kararsızsa uzmana sor.

### P9 · Yeniden açılan DÖF eski termini taşıyor, açıldığı an "termin geçti" oluyor · 2
- Adımlar (API): B-0102'yi R-08'e bağla (D-005 yeniden açılır). Örnek veride de var: D-004.
- Beklenen: yeni termin istenir.
- Görülen: D-005 termini 07.11.2026, gecikti=true. D-004 28.10'daki bildirimle açılmış ama termini 09.09.2026; amir açılıştan önceki günler için gecikmiş görünüyor.
- Öneri: yeniden açmada uzmandan yeni termin al, eskisini geçmişte tut.

### P10 · Hiç düşmemiş puan için "Puan düşüşü geri alınmalı mı?" deniyor · 2
- Adımlar: P9'daki gibi; R-08 kaydını oku.
- Beklenen: cümle yalnız bu DÖF'e dayanan düşüş varsa çıkar.
- Görülen: R-08 geçmişi ilk değerlendirme 60 ve gözden geçirme 60; öneri yine "Puan düşüşü geri alınmalı mı?" diyor.
- Öneri: düşüş yoksa "Önlem tutmadı, puan yükseltilmeli mi?" yaz.

### P11 · Aynı kapanmış DÖF ile puan tekrar tekrar düşürülebiliyor · 3 K
- Adımlar (API): R-11'i D-003 ile O 0,5, sonra yine D-003 ile O 0,2 yap. R-13'ü daha önce kullanılmış D-002 ile düşür.
- Beklenen: bir önlem bir düşüşe dayanak olur ya da yeniden kullanım uyarılır.
- Görülen: R-11 21 → 10,5 → 4,2; R-13 30 → 15; uyarı yok. D-003 ışık bariyeri içindi; kapandığı 20.07'den sonra bariyerin devre dışı bırakıldığı iki kez bildirildi (B-0069, B-0078), yine de dayanak kabul edildi.
- Öneri: kullanılmış DÖF'ü listeden çıkar ya da ek gerekçe iste; kapanıştan sonra bildirim varsa uyar.

### P12 · "Gözden geçirdim" denince süresi geçmiş kontrol uzmanın kuyruğundan düşüyor · 2 K
- Adımlar (API): R-03 ve R-04 için gerekçeyle gözden geçirildi kaydı → panodaki gözden geçirme kuyruğu.
- Beklenen: RAF-C muayenesi yapılana kadar hatırlatma sürer ya da ertelenir.
- Görülen: kuyrukta R-01, R-14, R-05 kaldı; RAF-C hâlâ "geçti". (Kontroller ekranında ve panonun sorunlu kontrol sayısında görünmeye devam ediyor.)
- Öneri: kontrol kaynaklı öneriyi kontrol girilene kadar tut ya da tarihli ertelet.

### P13 · "Kısmen uygun" ve 3 ayda yeniden ölçüm isteyen pano "Zamanında" · 2
- Adımlar: uzman → Kontroller → Şarj istasyonları panosu (EP-02).
- Beklenen: 21.08.2026 + 3 ay = 21.11.2026 geçtiği için gecikmiş görünür.
- Görülen: "Zamanında", sonraki 21.08.2027; not "3 ay içinde yeniden ölçüm önerildi". Yeni girilen kısmen kaydı da (FL-01) 364 gün veriyor.
- Öneri: kısmen/uygunsuz sonuçta ara kontrol tarihi iste, sonraki tarihi ondan hesapla.

### P14 · Yetkili muayene, yapan kişi yazılmadan kaydedilip uygunsuzluğu kapatıyor · 2 K
- Adımlar (API, amir): FL-07, 16.12.2026, uygun, yapan boş, not boş, fotoğraf yok.
- Beklenen: en az muayeneyi yapan istenir; katalogda bu kontrolü "Makine mühendisi (yetkili)" yapar deniyor.
- Görülen: 201, "zamaninda", yapan null; R-14 önerisi silindi.
- Öneri: "Yapan" ve rapor no alanını zorunlu yap.

### P15 · Yanlış yükseltilen puan düzeltilemiyor · 2 K
- Adımlar: R-01'i 6×10×15=900 yap (API) → ekranda 3×6×15 seç, gerekçe yaz, "Puanı değiştir".
- Beklenen: giriş hatası için izli bir düzeltme yolu.
- Görülen: sistem DÖF ya da fotoğraflı önlem istiyor. Uzman hatayı düzeltmek için olmayan bir önlem uydurmak zorunda.
- Öneri: kısa süre içinde, aynı kişiye, denetim kaydında iz bırakan "girişi geri al".

### P16 · Uygunsuz forklift risk haritasında yok · 2
- Adımlar: uzman → Harita.
- Beklenen: açıklama "kontrol edilen ekipman … kırmızı geçti/uygunsuz" dediği için FL-07 kırmızı görünür.
- Görülen: tek kırmızı kare RAF-C. Toplama alanında yalnız yeşil YT-03 var. Forklift ve reach truck'ların (12 araç) katalogda konumu yok; FL-07'nin eksik olduğu yazmıyor.
- Öneri: bölge köşesinde "araç: 1 uygunsuz" rozeti ya da açıklamaya "araçlar haritada yok" notu.

### P17 · Takip ekranında çıplak "null" yazısı · 1
- Adımlar: çalışan → #/takip (hiçbir şey yazmadan da, yanlış kodla da).
- Beklenen: boş alan.
- Görülen: kartın altında "null" (takip.png).
- Öneri: sonuç yokken düğüm ekleme.

### P18 · Müdür adresle Masam'a girince çalışmayan işlem düğmeleri görüyor · 1
- Adımlar: rol müdür → #/masa → "Düzenlendi, kapat".
- Beklenen: ekran açılmaz ya da salt okunur olur.
- Görülen: "Riske bağla", "Önlem gerekmiyor, kapat", "Düzenlendi, kapat" görünüyor; basınca 403 "Bu işlem için yetkiniz yok." (sunucu doğru engelliyor).
- Öneri: rolün menüsünde olmayan ekranı açma.

### P19 · Örnek veri: havalandırma arızası iki kez bildirilmiş, hiçbir iş açılmamış · 2 K
- Adımlar: uzman → R-07 (hidrojen birikmesi).
- Beklenen: şarj odasında çalışmayan havalandırma acil DÖF doğurur ve puanı etkiler.
- Görülen: B-0086 (26.10) ve B-0092 (13.11) "Şarj odasında havalandırma çalışmıyordu"; 14.11'de "değişiklik gerekmedi", O 0,5, açık DÖF 0. Mevcut önlem "Mekanik havalandırma".
- Öneri: veriye DÖF ekle ya da R-07'yi gözden geçirme örneği yap.

### P20 · Örnek veri: birebir aynı cümle yıl boyu tekrarlanıyor · 1
- Adımlar: uzman → R-10 ve R-06 bağlı bildirimler.
- Beklenen: farklı kişilerden farklı anlatım.
- Görülen: R-10'un görülen 7 bildiriminin hepsi "Yüklü forklift eğimde ileri inerken yük kaydı."; R-06'nın 8'i de aynı cümle. Ayrıca R-10 yılda 7 olaya rağmen O 0,5 "Zayıf ihtimal".
- Öneri: metinleri çeşitlendir, R-10 olasılığını olay sayısıyla uyumlu seç.

### P21 · Geçersiz bildirim denemeleri de saatlik sınırı tüketiyor gibi; sınır alanlar arasında ortak · 2 (kısmen doğrulandı)
- Adımlar (API): bir alanda 9 istek (7'si boş/hatalı diye 400 ya da 403) → 10. geçerli istek → yepyeni deneme alanında bildirim.
- Beklenen: yalnız kabul edilen bildirim sayılır; aynı tesis ağındaki kişiler birbirini kilitlemez.
- Görülen: 10. istek ve yeni alandaki ilk istek 429. Benim kabul edilen bildirimlerim toplam 3'tü. 22:28'de başlayan engel 23:11'de (UTC) sürüyordu. Aynı makinede başka inceleyici de çalıştığı için onun istekleri sayıya karışmış olabilir; kesin eşik bilinmiyor.
- Öneri: sayımı alan + cihaz bazında yap, reddedilenleri sayma, kalan süreyi yaz.

### P22 · Bildirim gelecek ve 400 gün önceki tarihle kabul ediliyor · 2 (yalnız API)
- Adımlar: api/bildirim, tarihMs = şimdi+9 gün; sonra şimdi-400 gün.
- Beklenen: gelecek tarih reddedilir (kontrol kaydında reddediliyor).
- Görülen: ikisi de 201 (B-0105, B-0106). Saklanan tarih okunamadı; sunucu tarihi sessizce düzeltiyor olabilir.
- Öneri: sunucuda aralık denetimi koy.

## Denenemeyen (bildirim sınırı, 429)
- Adsız bildirimde kişinin uzman ekranında, denetim kaydında ve fotoğraf bilgisinde gizli kalması. Yalnız hazır veride bakıldı: bildiren "Anonim", fotoğraf yükleyeni boş. Yeni bildirimle doğrulanmadı.
- Gerçek takip kodunun sorgulanması, işlendikten sonraki durumu ve notu, küçük harfli kod, başka alandan sorgu. (Yanlış kod 404 veriyor.)
- Aynı istemciId ile tekrar gönderim; adımı yazdırarak gönderim; HTML ve "=1+1" metni; 900 karakter; işaretli nokta ile bölge uyuşmazlığı.
- P22'de saklanan tarihin listeye ve aylık grafiğe etkisi.
- Amirin saha turu bulgusu (geçerli ve geçersiz) göndermesi.
- Sınır dışı nedenle: öğleden sonra P1'in davranışı.

## Bakıldı, sorun yok
- 14 riskte O×F×Ş = R; sınıf sınırları 200, 400 ve 420'de doğru. Risk kaydı, CSV, harita bölge rengi ve pano sayıları tutuyor (900'e çıkarınca pano 5 = 1 + 4).
- Rol aşımı: denenen yazma uçlarında yetkisiz roller 403. Çerezsiz veri uçları 401. Tablo dışı O/F/Ş reddediliyor.
- DÖF'te durum atlama, fotoğrafsız ilk gönderim, notsuz geri çevirme, başka riskin ya da açık DÖF'ün dayanak yapılması engelleniyor.
- Ekrandan çift tık: bildirim, DÖF açma, yeni tehlike tek kayıt üretti. Aylık tablo toplamı 104 bildirimle uyumlu.
