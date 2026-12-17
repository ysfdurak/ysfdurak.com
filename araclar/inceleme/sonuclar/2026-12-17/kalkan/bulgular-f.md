# Kalkan inceleme bulguları (F)

Ortam: http://localhost:8403/, Playwright Chromium, 1366 ve 390 px, 17.12.2026 01:29-01:38 (Türkiye saati), üç ayrı deneme alanı.
Ciddiyet: 3 yanlış/kayıp veri, gizlilik ya da güvenlik kuralının atlanması; 2 yanıltan/takılan akış; 1 görünüm. K = ürün kararı.

## Ciddiyet 3

### 1. Bugünün tarihiyle girilen "Uygunsuz" kontrol yok sayılıyor, ekipman "Zamanında" kalıyor
- **Ciddiyet:** 3
- **Adımlar:** Vardiya amiri > Kontroller > Kontrol kaydı gir > Forklift 5, tarihe dokunma (varsayılan 17.12.2026), sonuç Uygunsuz, bulgu "Fren tutmuyor, kullanım dışı" > Kaydet. Saat 01:38.
- **Beklenen:** FL-05 "Uygunsuz" olur, R-10 uzmanın kuyruğuna düşer.
- **Görülen:** Mesaj "Kontrol kaydedildi: Zamanında."; yenilemeden sonra da satır "Zamanında · 01.03.2026 · sonraki 01.03.2027"; R-10 kuyrukta yok. Ters yönde de aynı: süresi geçmiş Raf bloğu C'ye bugün "Uygun" girince "Kontrol kaydedildi: Süresi geçti." ve son kontrol 15.11.2025 kaldı. FL-08'de de üretildi. Dünün tarihiyle girilen kayıt doğru işliyor.
- **Neden (çıkarım):** Sunucu yanıtında tarih, seçilen günün 12:00'si olarak tutuluyor; bugünün kaydı öğlene kadar "gelecekte" kalıyor. Öyleyse gece ve sabah vardiyasındaki her kayıt etkilenir. Öğleden sonrası denenmedi.
- **Öneri:** Durumu gün bazında hesapla ya da bugünün kaydına o anki saati yaz. Saati 08:00'e sabitleyen bir test ekle.

### 2. Anonim bildirimin sahibi Denetim kaydında adıyla yazıyor
- **Ciddiyet:** 3 (gizlilik)
- **Adımlar:** Vardiya amiri > Bulgu / bildirim > Ramak kala seç, gönder (B-0106, B-0111). İSG uzmanı > Masam: "Anonim". Depo müdürü ya da İSG uzmanı > Denetim kaydı.
- **Beklenen:** Kartta anonim olan bildirim her ekranda anonim kalır.
- **Görülen:** Denetim: "17/12 01:35 · Ayşe Koç · Bildirim geldi · B-0106". Masam'da aynı B-0106 "Anonim"; gönderene de "ad vermeden bildiriminin ne olduğunu görebilirsin" deniyor.
- **Sınır:** Amir rolünde üretildi. Çalışan rolünden gönderim bulgu 7'deki sınır yüzünden denenemedi; ayrıca bakılmalı.
- **Öneri:** Adı yazılmayan bildirimde denetim satırına kimlik yazma ("Anonim bildiren"); kimliği sunucuda da saklama.

### 3. Uygunsuz forkliftin riski 90'dan 1,2'ye düşürülebiliyor ve uyarı kayboluyor
- **Ciddiyet:** 3
- **Adımlar:** İSG uzmanı > D-008 > Onayla, kapat (not boş). R-14 > O 0,2, Ş 1, dayanak D-008, gerekçe > Puanı değiştir.
- **Beklenen:** FL-07'nin son kontrolü "Uygunsuz ... Onarım sonrası yeniden muayene" iken onayda ve düşüşte engel ya da belirgin uyarı çıkar.
- **Görülen:** İkisi de uyarısız geçti (yanıtta uyarilar boş): "90 → 1,2 (Önemsiz)". "Forklift 7: son kontrol uygunsuz çıktı" uyarısı karttan ve Masam kuyruğundan silindi; gözden geçirilecek risk sayısı azaldı. Aynı kartın altında Forklift 7 hâlâ "Uygunsuz". D-008'in kendi kaydında da "yeniden muayene randevusu alındı" yazıyor, yani muayene yapılmamış.
- **Öneri:** Riskin bağlı olduğu kontrol uygunsuz ya da süresi geçmişse DÖF kapatmayı ve puan düşürmeyi durdur (ya da gerekçeli istisna iste); uyarı kontrol düzelene kadar kartta kalsın.

### 4. "30. gün" kalıcılık fotoğrafı kapanıştan hemen sonra, aynı fotoğrafla kabul ediliyor
- **Ciddiyet:** 3
- **Adımlar:** D-007'yi kapat (01:33). Aynı dakikada "Kalıcılık fotoğrafı ekle" > "sonra" fotoğrafı olarak kullanılan aynı görsel > kaydet.
- **Beklenen:** Beklenen tarihten önce kabul edilmez ya da "erken" diye işaretlenir; aynı görsel uyarılır.
- **Görülen:** "30. gün fotoğrafı 17.12.2026 tarihinde eklendi." Kapanış da 17.12.2026. DÖF kalıcılık bekleyenlerden çıktı. Giriş sayfasının ana sözü ("uzman onayı ve 30. gün fotoğrafı ister") atlanmış oluyor.
- **Öneri:** Beklenen günden en çok birkaç gün önce kabul et; "sonra" görseliyle aynıysa reddet.

### 5. Geri çevrilen ya da yeniden açılan DÖF, yeni fotoğraf olmadan doğrulamaya gidiyor
- **Ciddiyet:** 3
- **Adımlar:** (a) Uzman D-008'i "Muayene raporu yok" diye geri çevirir; amir hiçbir şey eklemeden "Doğrulamaya gönder". (b) D-008 kapatılır, yeni bildirimle yeniden açılır; amir yine fotoğrafsız gönderir.
- **Beklenen:** Yeni tur için yeni "sonra" fotoğrafı ve açıklama zorunlu.
- **Görülen:** İkisinde de kabul: "D-008: Doğrulama bekliyor", denetimde "foto: 0". Uzmanın önüne reddettiği 14.12 fotoğrafı yeniden geliyor. İlk gönderimde (D-007) fotoğraf zorunluluğu çalışıyor.
- **Öneri:** Zorunluluğu son açılma/geri çevirme tarihinden sonraki fotoğrafa bağla; geri çevirme sonrası notu da zorunlu yap.

### 6. Geç girilen uygunsuz kontrol, risk o arada gözden geçirildiyse uzmana hiç ulaşmıyor
- **Ciddiyet:** 3
- **Adımlar:** FL-04'e 16.12 tarihli Uygunsuz gir (R-10 kuyruğa girer). Uzman R-10'u 17.12'de "Gözden geçirdim" der. Amir FL-04'e 16.12 tarihli ikinci Uygunsuz kaydı girer ("Direksiyon boşluğu da var").
- **Beklenen:** Uzmanın görmediği yeni bulgu R-10'u yeniden kuyruğa alır.
- **Görülen:** Kuyruk R-01, R-03, R-04, R-14, R-05; R-10 yok. FL-08 ve R-14'te de aynı. Kontrol raporları çoğunlukla sonradan girildiği için sık olur.
- **Öneri:** Karşılaştırmayı kontrol tarihiyle değil kaydın girildiği anla yap.

### 7. Çalışan bildirim sınırı ortak: bir kişi hiç bildirim yapmadan engelleniyor
- **Ciddiyet:** 3 (bildirim kaybı)
- **Adımlar:** Yeni tarayıcıda yeni deneme alanı > Çalışan > ilk Gönder.
- **Beklenen:** Yeni kullanıcı bildirim gönderebilir.
- **Görülen:** İki ayrı yeni alanda da ilk denemede 429: "Bu saat içinde çok sayıda bildirim gönderildi. Acil bir durumsa amirinize haber verin." Yaklaşık 8 dakika sonra da sürüyordu. Aynı anda amir rolü 7 bildirim gönderebildi. Sınır oturuma değil büyük olasılıkla IP adresine bağlı (çıkarım; aynı makineden başka denemeler de yapılıyordu). Depoda herkes tek Wi-Fi/IP arkasında olduğundan birkaç bildirim bütün vardiyayı susturabilir.
- **Öneri:** Sınırı alan ve cihaz başına ver, IP sınırını çok yüksek tut; dolunca bildirimi çevrimdışı kuyrukta olduğu gibi telefonda saklayıp sonra gönder, bekleme süresini yaz.

## Ciddiyet 2

### 8. Puan düşürmede şiddet de sorgusuz düşüyor
- **Ciddiyet:** 2 (K)
- **Adımlar:** Bulgu 3'teki gibi R-14: fren onarımına dayanarak Ş 15'ten 1'e.
- **Beklenen:** Onarım olasılığı düşürür; forklift çarpmasının sonucu "ucuz atlatma" olmaz. Şiddet düşüşünde ayrı gerekçe/uyarı.
- **Görülen:** Uyarısız kaydedildi.
- **Öneri:** Ş düşerken "önlem sonucu mu, olasılığı mı azaltıyor?" sorusu ve uyarı.

### 9. Aynı eski DÖF ile puan art arda düşürülebiliyor, sonraki ramak kalalar dikkate alınmıyor
- **Ciddiyet:** 2
- **Adımlar:** R-09 > O 0,5, dayanak D-001 > kaydet; sonra O 0,2, dayanak yine D-001 > kaydet.
- **Beklenen:** Kullanılmış ya da eski kanıt uyarılır. Elle girilen önlemde 90 günden eski tarih zaten reddediliyor.
- **Görülen:** 90 → 45 → 18 (Önemsiz). D-001 28.04.2026'da kapanmış; 27.09.2026'da aynı konuda B-0075 "Sorter çalışırken sıkışan koli elle çekildi" gelmiş. Uyarı yok.
- **Öneri:** Aynı DÖF ikinci kez dayanak olamasın; 90 gün kuralını ve "kapanıştan sonra bildirim geldi" kontrolünü DÖF'e de uygula.

### 10. Kontrol hiyerarşisi uyarısı kayıttan sonra çıkıyor
- **Ciddiyet:** 2
- **Adımlar:** R-01 (270) > O 1 > önlem türü Kişisel koruyucu donanım > Puanı değiştir.
- **Beklenen:** Uyarı kayıttan önce gelir, gerekçe tamamlanır.
- **Görülen:** Puan 90'a indi, sonra "Üst basamak uygulanamıyorsa nedenini gerekçeye yazın" çıktı. Gerekçe artık değiştirilemiyor ("Silinmez").
- **Öneri:** Uyarıyı tür seçilince göster; esaslı ve üstü riskte ek gerekçe alanını zorunlu yap.

### 11. "Gözden geçirdim" süresi geçmiş kontrol uyarısını siliyor
- **Ciddiyet:** 2 (K)
- **Adımlar:** R-03 > gerekçe "Baktım, sorun görmedim, devam." > Gözden geçirdim.
- **Beklenen:** Raf bloğu C'nin muayenesi hâlâ 32 gün gecikmişken uyarı kartta kalır.
- **Görülen:** "Kanıt ne diyor?" bölümü ve Masam satırı kalktı; müdür panosunda R-03'ten "kanıt gözden geçirme istiyor" ifadesi de gitti. Aynı kontrole dayanan R-04 uyarıyı sürdürüyor, iki ekran çelişiyor.
- **Öneri:** Gecikme sürdükçe uyarı kalsın; gözden geçirme yalnız "ertelendi, şu tarihe kadar" desin.

### 12. Uzman işi kendisi gönderip kendisi onaylayabiliyor
- **Ciddiyet:** 2 (K)
- **Adımlar:** İSG uzmanı > D-007 (sorumlu Selin Arslan) > İş bitti, fotoğraf > Doğrulamaya gönder > Onayla, kapat (not boş).
- **Beklenen:** İşi bitiren ile doğrulayan farklı kişidir.
- **Görülen:** Gönderim 01:32, kapanış 01:33, ikisi de Elif Şahin; not istenmedi. Amirin onay denemesi ise doğru biçimde 403 alıyor.
- **Öneri:** Gönderen onaylayamasın ya da istisna denetimde işaretlensin; onay notu zorunlu olsun ("sahada neyi gördüm").

### 13. DÖF'ün termini değiştirilemiyor, yanlış ya da mükerrer DÖF iptal edilemiyor
- **Ciddiyet:** 2
- **Adımlar:** R-02'de aynı DÖF'ü iki kez aç (D-009, D-010); D-010 sayfasına bak. D-008'i yeniden açtır.
- **Beklenen:** Gerekçeli termin uzatma, sorumlu değiştirme, iptal; aynı metinde uyarı.
- **Görülen:** Sayfada yalnız "Başladım" ve "İş bitti" var. Mükerrer uyarısı yok. Yeniden açılan D-008 eski 14.12 terminiyle aynı anda "termin geçti" oldu; D-004 de Ekim'de yeniden açıldığı hâlde Eylül terminini taşıyor. Müdürün gecikme sayısı kirleniyor.
- **Öneri:** Uzmana gerekçeli termin/sorumlu değişikliği ve iptal ver; yeniden açılışta yeni termin iste.

### 14. Yanlış riske bağlanan bildirim düzeltilemiyor, liste sırası yanlış seçime itiyor
- **Ciddiyet:** 2
- **Adımlar:** R-01'in puanı düşükken B-0103'ü (Rampa 3, forklift ve yaya) listedeki ilk riske bağla.
- **Beklenen:** Bağlantı geri alınır ya da taşınır.
- **Görülen:** İlk seçenek puan sırasıyla değiştiği için kanıt R-02'ye (kamyon erken ayrılır) gitti. Risk kartındaki bildirimde hiçbir düğme yok. Kanıt sayıları ve eşik kalıcı olarak yanlış kalıyor.
- **Öneri:** Gerekçeli "başka riske taşı"; listeyi sabit kod sırasıyla ya da bildirim türüne göre sırala.

### 15. 5S + İSG bulgusu riske bağlanınca alan düzenlenmeden 5S listesinden düşüyor
- **Ciddiyet:** 2
- **Adımlar:** Amir hem İSG hem 5S etiketli B-0105'i açar; uzman R-05'e bağlar; Pano > 5S tablosu.
- **Beklenen:** 5S tarafı amir "Düzenlendi" diyene kadar açık kalır.
- **Görülen:** Toplama alanı "Açık" 1'den 0'a indi. Öncesinde de amirin "Açık 5S bulguları" listesinde "Alan düzenlenince kapat" yazmasına karşın bu kartta kapatma düğmesi yoktu.
- **Öneri:** İki etiketi ayrı ayrı kapat.

### 16. Uygunsuz ve kısmen uygun kontrolün sonraki tarihi bir yıl sonrası görünüyor
- **Ciddiyet:** 2
- **Adımlar:** Kontroller > FL-07 ve EP-02 satırları.
- **Beklenen:** Uygunsuzda "onarım sonrası muayene bekliyor"; kısmen uygunda kısa takip tarihi.
- **Görülen:** FL-07 uygunsuz, sonraki 03.12.2027. EP-02 notu "3 ay içinde yeniden ölçüm önerildi" (21.08.2026, yani 21.11.2026'da dolmuş) ama durum yeşil "Zamanında", sonraki 21.08.2027.
- **Öneri:** Kısmen uygun/uygunsuz girişte takip tarihi zorunlu olsun ve durumu o tarih belirlesin.

### 17. Yasal periyodik kontrol, yapan kişi ve rapor bilgisi olmadan "Uygun" kaydediliyor
- **Ciddiyet:** 2 (K)
- **Adımlar:** Kontroller > FL-08, Uygun, "Yapan" ve "Bulgu" boş, rapor fotoğrafı yok > Kaydet.
- **Beklenen:** Kaldırma ekipmanı muayenesi yetkili kişi/kuruluş ve rapor numarasıyla kaydedilir.
- **Görülen:** 201, kabul. Amir kendi adıyla raf muayenesini de "Bakıldı" notuyla girebildi.
- **Öneri:** Yapan, yetki/kuruluş ve rapor no zorunlu; günlük göz kontrolü ayrı tür olsun.

### 18. Gerçek yaralanma ramak kala olarak geçiyor, iş kazası yolu yok
- **Ciddiyet:** 2 (K)
- **Adımlar:** "FL-07 frenleri yine tutmadı ... ayağı ezildi, hastaneye gitti" metniyle ramak kala gönder; uzman R-14'e bağlar.
- **Beklenen:** Formda "yaralanma oldu mu?" sorusu; evetse amire/uzmana acil yönlendirme ve 6331 md. 14'e göre SGK bildirim süresi (3 iş günü) uyarısı.
- **Görülen:** Formda yalnız "Kaza olmadı ama olabilirdi" yazıyor; uzmanın seçenekleri riske bağla, kapat, yeni tehlike. Takipte "Uzman genelde birkaç gün içinde bakar." Olay bir ramak kala sayısı olarak kaldı.
- **Öneri:** Tek evet/hayır sorusu ve ayrı iş kazası akışı ya da en azından açık yönlendirme.

### 19. "Tolerans gösterilemez" risk eklenince hiçbir iş tetiklenmiyor
- **Ciddiyet:** 2 (K)
- **Adımlar:** B-0102 > yeni tehlike, 10 × 10 × 100, mevcut önlem "yok" > ekle.
- **Beklenen:** "İş durdurulur, hemen önlem" yazan risk için DÖF/acil önlem istenir, Masam'da üstte durur.
- **Görülen:** R-15 (10.000) kaydedildi, sayfa Masam'da kaldı; Masam'ın hiçbir bölümünde R-15 yok. Yalnız müdür panosunda "açık DÖF yok" küçük yazısı var.
- **Öneri:** Kayıttan sonra DÖF formunu aç; Masam'a "önlemi olmayan esaslı ve üstü riskler" bölümü ekle.

### 20. Takip sayfasında hata yazarken önceki bildirimin sonucu ekranda kalıyor
- **Ciddiyet:** 2
- **Adımlar:** Takip > 2QEKPK9C sorgula; ardından "2qek pk9c" yaz, sorgula.
- **Beklenen:** Boşluk temizlenir ve bulunur; bulunamazsa eski sonuç silinir.
- **Görülen:** "Bulunamadı." ve altında önceki bildirimin kartı. Aradaki boşluk kodu geçersiz kılıyor (küçük harfle ayrı deneme yapılmadı). Boş sorguda da "Bulunamadı." çıkıyor, "kod yazın" değil.
- **Öneri:** Boşluk ve harf büyüklüğünü düzelt, yeni sorguda sonucu temizle, boş alanda ayrı mesaj ver.

### 21. Ortak telefonda takip kodları sonraki kişiye açık
- **Ciddiyet:** 2 (K)
- **Adımlar:** Amir rolünde bildir, rolü Çalışan yap, "Bildirimim ne oldu?".
- **Beklenen:** Kod listesi silinebilir ya da gizlenebilir.
- **Görülen:** "Bu telefondan gönderdiklerin: ARM9VWD6", tek dokunuşla açılan bağlantı; silme düğmesi yok. Vardiyada paylaşılan el terminalinde anonimliği zayıflatır.
- **Öneri:** "Bu telefondan sil" düğmesi ve gönderimde "bu telefon ortak, kodu saklama" seçeneği.

### 22. Bölge süzgeci Excel'e aktarmaya uygulanmıyor
- **Ciddiyet:** 2
- **Adımlar:** Risk kaydı > Akü şarj odası (ekranda 2 risk) > Excel'e aktar.
- **Beklenen:** 2 satır ya da "bütün kayıt aktarılır" notu.
- **Görülen:** CSV'de 14 risk. "Gözden geçir" durumu da dosyada yok.
- **Öneri:** Süzgeci aktarmaya taşı, durum sütunu ekle.

### 23. DÖF aktarımında geç kapananlar "Gecikti: hayır"
- **Ciddiyet:** 2
- **Adımlar:** DÖF > Excel'e aktar; D-005 ve D-002'ye bak.
- **Beklenen:** Geç kapanış ayırt edilir.
- **Görülen:** D-005 termin 07.11, kapanış 20.11; D-002 termin 15.06, kapanış 16.06; ikisi de "hayır". Yeniden açılma sayısı ve doğrulayan da yok. Müdür zamanında kapanma oranını yanlış hesaplar.
- **Öneri:** "Şu an gecikmiş" ve "geç kapandı (gün)" ayrı sütunlar; yeniden açılma sayısı.

### 24. Müdür "sorunlu kontrol" sayısının ayrıntısına gidemiyor
- **Ciddiyet:** 2
- **Adımlar:** Depo müdürü > Pano.
- **Beklenen:** Kutudan listeye geçiş.
- **Görülen:** "2 sorunlu kontrol" ve diğer kutular bağlantı değil; müdür menüsünde Kontroller yok (adresle açılınca veri geliyor). Hangi ekipman olduğu panoda yazmıyor.
- **Öneri:** Kutuları ilgili listeye bağla, sorunlu ekipmanı panoda adıyla yaz.

### 25. Denetimde anında gönderilen her bildirim "gecikmeli: true"
- **Ciddiyet:** 2
- **Adımlar:** Bağlantı açıkken bildir > Denetim kaydı.
- **Beklenen:** İşaret yalnız çevrimdışı bekleyen bildirimde çıkar.
- **Görülen:** B-0105'ten B-0111'e hepsi "gecikmeli: true"; gerçekten çevrimdışı gönderilen yalnız B-0109. İşaret ayırt edici değil.
- **Öneri:** Cihaz saati ile varış arasındaki farka eşik koy.

### 26. Denetim kaydı denetçinin okuyacağı dilde değil ve gerekçeyi taşımıyor
- **Ciddiyet:** 2
- **Adımlar:** Denetim kaydı.
- **Beklenen:** Türkçe alan adları, yıl, gerekçe, kişi adı.
- **Görülen:** "islem: yeni_risk", "sorumlu: K-TOZTURK · onlemTuru: muhendislik", "eski: yapiliyor · yeni: dogrulama", "yeni: 1.2" (başka yerde 1,2). Tarihte yıl yok, gözden geçirme satırlarının ayrıntısı boş. Son 150 kayıttan eskisine geçiş ve aktarma yok.
- **Öneri:** Etiketleri çevir, yılı ve gerekçeyi ekle, tarih süzgeci ve CSV koy.

### 27. Harita bölgelerine klavyeyle ulaşılamıyor
- **Ciddiyet:** 2 (erişilebilirlik)
- **Adımlar:** Harita sayfasında bölge öğelerini incele.
- **Beklenen:** Bölgeler odaklanır, Enter ile açılır.
- **Görülen:** role="application" içindeki dikdörtgenlerde tabindex ve düğme rolü yok; noktaların anlamı da metin olarak verilmiyor. Ayrıntı yalnız tıklamayla açılıyor. (Bildir formunda bölge listesi bu açığı kapatıyor.)
- **Öneri:** Planın altına bölge düğmeleri ya da seçim listesi ekle.

### 28. Ekran değişince başlık, sayfa adı ve odak değişmiyor
- **Ciddiyet:** 2 (erişilebilirlik)
- **Adımlar:** Menüden ekranlar arasında geç; sekme adına ve odağa bak.
- **Beklenen:** "Risk kaydı · Kalkan" gibi sayfa adı, odak başlıkta.
- **Görülen:** 12 ekranda da ad "Kalkan · Yaşayan İSG risk değerlendirmesi", odak BODY. Ekran okuyucu ekranın değiştiğini duyurmaz; iki sekme ayırt edilmez. Adres yanlışsa (#/yok) hata yerine rol seçme ekranı geliyor.
- **Öneri:** Her geçişte sayfa adını güncelle, odağı h1'e taşı.

### 29. Haritada en ağır sınıf, altındakinden daha soluk
- **Ciddiyet:** 2
- **Adımlar:** R-15'i (10.000) ekle > Harita.
- **Beklenen:** "Tolerans gösterilemez" en dikkat çeken renk; açıklama rengiyle aynı.
- **Görülen:** Bölgeler %32 saydam: Sevkiyat soluk gri-mor, 240 puanlı bölgeler ondan daha kırmızı. Harita renkleri açıklamadaki dolu renklere benzemiyor.
- **Öneri:** Açık tonları ayrı tanımla, bölgeye en yüksek puanı yazıyla koy.

### 30. Çevrimdışı bildirim gönderildikten sonra ekran "Bağlantı yok" demeye devam ediyor
- **Ciddiyet:** 2
- **Adımlar:** Bağlantıyı kes, bildir, bağlantıyı aç.
- **Beklenen:** Kart "gönderildi, kod: ..." olur.
- **Görülen:** Geçici mesajda kod J2TJAJDE çıktı, ana kart "Bağlantı yok: bildirimin telefonda saklandı" kaldı. Kart "Bildirimlerim" ekranını söylüyor; menüde bu ad yok ("Bildirimim ne oldu?").
- **Öneri:** Kartı güncelle, kodu kartta göster, ekran adını eşitle.

## Ciddiyet 1

### 31. Takip sayfasında "null" yazıyor
- **Ciddiyet:** 1
- **Adımlar:** Bildirim göndermemiş tarayıcıda "Bildirimim ne oldu?".
- **Beklenen:** Boş durum cümlesi ya da hiçbir şey.
- **Görülen:** Formun altında "null" (null.png).
- **Öneri:** Boş listede öğe ekleme.

### 32. Telefonda Kontroller satırları dev boşlukla uzuyor
- **Ciddiyet:** 1
- **Adımlar:** 390 px, Vardiya amiri > Kontroller.
- **Beklenen:** Kart görünümü ya da kısa satır.
- **Görülen:** FL-07 satırı yaklaşık 245 px; görünen üç sütunun altı boş, çünkü uzun not sağda görünmeyen sütunda. 29 ekipman çok uzun kaydırma istiyor.
- **Öneri:** Telefonda kart listesi.

### 33. Telefonda Risk kaydı puanı kesik, durum görünmüyor
- **Ciddiyet:** 1
- **Adımlar:** 390 px, Risk kaydı.
- **Beklenen:** Kod, tehlike, puan ve durum ilk bakışta.
- **Görülen:** Puan rozeti "240 · E" diye kesik, "Gözden geçir" ve bildirim sütunu yana kaydırınca geliyor; "R-15" iki satıra bölünüyor, dokunma alanı 16-19 px genişlikte.
- **Öneri:** Kartlı görünüm; kodda satır bölmeyi kapat.

### 34. Haritada işaret bölge adının üstüne biniyor
- **Ciddiyet:** 1
- **Adımlar:** 390 px, Harita.
- **Beklenen:** Ad okunur.
- **Görülen:** "Mal kabul" yazısının üstünde saha bulgusu işareti. "Çıkış" yazıları da çok küçük.
- **Öneri:** Yazıyı üst katmana al, sabit boş köşeye yerleştir.

### 35. Sayfa başlığı sarı uyarı şeridine yapışık
- **Ciddiyet:** 1
- **Adımlar:** Herhangi bir ekran, 390 ve 1366 px.
- **Beklenen:** Üstte nefes payı.
- **Görülen:** "Pano", "Risk kaydı" başlıkları şeridin hemen altında, birkaç piksel boşlukla.
- **Öneri:** Ana bölüme üst boşluk.

### 36. Yanlış ek: "R-02'e bağlandı"
- **Ciddiyet:** 1
- **Adımlar:** Bildirimi R-02'ye bağla.
- **Beklenen:** "R-02'ye".
- **Görülen:** Ek her sayıda "'e" (R-02 için yanlış, R-14 ve R-05 için doğru).
- **Öneri:** "Bağlandı: R-02" gibi eksiz yazım.

### 37. Pano tablolarında sayı ile başlığı hizasız
- **Ciddiyet:** 1
- **Adımlar:** Pano > Tablo olarak gör; 5S tablosu.
- **Beklenen:** Sayı ve başlık aynı hizada.
- **Görülen:** Başlıklar solda, sayılar sağda; "4" "İSG bulgusu" başlığının altında gibi okunuyor. Aylar "2026-01" biçiminde.
- **Öneri:** Başlığı da sağa yasla, ay adını yaz.

### 38. Amir, bulgusuna adının yazıldığını gönderirken bilmiyor
- **Ciddiyet:** 1 (K)
- **Adımlar:** Amir > Bulgu / bildirim: önce Saha turu bulgusu, sonra Ramak kala gönder.
- **Beklenen:** Formda "adınla kaydedilir" / "anonimdir" notu.
- **Görülen:** Bulgu "Ayşe Koç", ramak kala "Anonim" oluyor; formda ikisi için de bilgi ya da seçenek yok. (Bulgu 2 ile birlikte düşünülmeli.)
- **Öneri:** Türün altına tek satır açıklama.

### 39. Fine-Kinney olasılık ölçeğinde 0,1 basamağı yok
- **Ciddiyet:** 1 (K)
- **Adımlar:** Risk kartı > Olasılık listesi.
- **Beklenen:** Yaygın tablodaki 0,1 basamağı ya da neden çıkarıldığı notu.
- **Görülen:** En düşük değer 0,2 "Neredeyse imkânsız". Mevcut kaydını içeri alacak kurum 0,1'li puanı giremez.
- **Öneri:** Ekle ya da ayar tablosunda açıkla.

## Denenip sorun çıkmayanlar
- Çalışan rolü risk, DÖF, kontrol, harita, pano ve denetim uçlarından 403 alıyor; amir ve müdür puan değiştiremiyor, amir DÖF onaylayamıyor.
- Gelecek tarihli önlem/kontrol, geçmiş termin, kanıtsız puan düşüşü, kısa gerekçe, boş not reddediliyor.
- Aynı bildirimi iki sekmede işleme: ikincisi "Bu bildirim zaten işlenmiş."; çift tıklama tek kayıt oluşturdu.
- CSV: UTF-8 BOM, noktalı virgül, ondalık virgül, formül öneki etkisizleştirilmiş.

## Denenemeyen
- Çalışan rolünden başarılı gönderim ve adlı bildirim (bulgu 7'deki sınır).
- Öğleden sonraki kontrol kaydı (bulgu 1), 30 gün geçmesi gereken akışlar.
