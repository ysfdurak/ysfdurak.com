# Duruş proje dosyası

Duruş bir işin ergonomik riskini fotoğraftan, videodan ya da ölçümden hesaplar. Önce işi sorar, ona uyan yöntemi açar ve sahada kullanılan basılı formun aynısını PDF ya da Excel olarak verir. Kaynaklar: durus-ergonomi `docs/PROJE.md`, `docs/GELISTIRME.md`, `docs/MULAKAT.md`, `tools/i18n/source.html`.


## Bir bakışta

### Duruş tek ekranda
**Nerede:** durus.ysfdurak.com → Analiz
**Ne işe yarar:** Ekran tek soruyla açılır: ne analiz edeceksin? Duruş, yük kaldırma, itme-çekme, tekrarlı iş ya da ortam. Seçim, o işe uyan yöntemi açar.
**Ekran:** durus/baslangic.webp | Başlangıç: yöntem adı bilmeden iş seçilir
**Sayılar:** Yöntem = 21 (4'ü uzman yöntemi); Dil = 2 (Türkçe ve İngilizce); Tarayıcı sınaması = 41 (her değişiklikte); Sunucuya giden görüntü = 0
**Anahtar:** iş seçilir, yöntem açılır, form çıkar, görüntü cihazda

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Ergonomi değerlendirmesi çoğunlukla kâğıtta, açılar göz kararı tahmin edilerek yapılıyor. Duruş açıyı görüntüden ölçer, tabloyu kendisi okur ve sonucu imzalanabilir forma yazar. Önlemi uygulamadan önce denemeyi de sağlar.
**Dikkat:** Sonuç karar desteğidir; İSG uzmanının değerlendirmesinin yerine geçmez.
**Anahtar:** göz kararı açı, tablo okuma, imzalanabilir form, karar desteği

### Yanlış yöntem yanlış önceliğe götürür
**Nerede:** `WORK`, `results(rec)`
**Ne işe yarar:** İş türü sorulur ve tek yöntem puanlar: oturarak ya da sabit istasyonda RULA, hareketli iş ve kaldırmada REBA, çok sayıda duruşta OWAS.
**Alternatifler:** Yalnız "oturuyor mu?" diye sormak: RULA ayakta, sabit montaj ve paketlemede de kullanıldığı için yetmezdi. Yöntemi kullanıcıya seçtirmek: yöntemi bilmeyen yanlış seçerdi.
**Senin projelerinde:** İlk sürüm her kareyi üç yöntemle puanlayıp en yükseğini risk tablosuna taşıyordu. Koli kaldırmada tabloya RULA giriyor, Fine-Kinney 126 yerine 540 görünüyordu. Bunu sen fark ettin.
**Senaryo:** İSG uzmanı "ayakta paketleme yapan birine neden RULA açtın?" diyor. → RULA yalnız oturanlar için değildir. İş sabit istasyonda, yük az ve risk kol, bilek, boyunda; RULA bu bölgeleri daha ayrıntılı puanlar. Çalışan yürüyor ya da yük kaldırıyorsa REBA açılır.
**Akış:** İş türü → yöntem (RULA, REBA, OWAS) → puan → risk tablosu
**Anahtar:** iş türü, RULA sabit iş, REBA hareketli iş, OWAS çok duruş, 126 yerine 540

### Sadeleştirme: alan kaldırmak da karardır
**Ne işe yarar:** Yöntem eklendikçe menüler çoğaldı. 2.0'da analiz dışında kalan ekranlar kaldırıldı: ofis kontrol listesi, rotasyon planı, maliyet hesabı, tekrarlayan menüler. Geriye Analiz ve Kayıtlar kaldı.
**Alternatifler:** Alanları gizleyip ayara bağlamak: kod ve sınama yükü kalır, kimse bulamaz.
**Dikkat:** Alan taşınırken onu okuyan her iş aranır. Yer adı alanı son adıma taşınınca yeni kullanıcı video taramayı başlatamamıştı.
**Anahtar:** Analiz ve Kayıtlar, rotasyon ve maliyet kalktı, gizlemek yetmez, alanı okuyan işler

## Çalışma mantığı

### Kareden puana: bir analizin yolu
**Nerede:** `tools/i18n/source.html`
**Ne işe yarar:** MediaPipe Pose eklemleri bulur; iki eklem arasındaki doğrunun dikeyle ya da komşu parçayla yaptığı açı hesaplanır. Açı puan bölgesine, bölgeler tabloya, tablo sonuca gider.
**Senin projelerinde:** Koli kaldırma örneği: gövde 73°, 12 kg yük ve dakikada 4'ten fazla tekrar. Skor A 7, skor B 5, Tablo C 9, aktivite 1 → REBA 10. Her ara puan ekranda yazar; istersen kâğıtta izleyebilirsin.
**Akış:** Kare → eklem noktaları → açılar → gözlemler (yük, kavrama, tekrar) → Tablo A ve B → Tablo C → REBA
**Ekran:** durus/acilar.webp | Açılar: noktalar sürüklenir, çizim hangi puan bölgesinde olduğunu gösterir
durus/sonuc.webp | Sonuç: puan ve hesap dökümü
**Dikkat:** Kişi yandan görünmüyorsa açı kısa ölçülür. Nokta kayarsa puan da kayar; açının kaynağı bu yüzden formda yazar.
**Anahtar:** eklem noktası, açı, puan bölgesi, Tablo A B C, hesap dökümü

### Adım adım form: KIM
**Nerede:** `KART`, `kartHTML`
**Ne işe yarar:** Uzun form yerine her adımda bir soru ve resimli kartlar vardır; altta canlı puan durur. Arkada aynı seçim alanları saklı kaldığı için hesap, kayıt ve Excel kodu değişmedi.
**Alternatifler:** Excel formunu olduğu gibi ekrana koymak: telefonda okunmazdı. Çözüm ikiye ayrıldı: ekran hızlı doldurmak, çıktı imza içindir.
**Senin projelerinde:** KIM'in 2019 sürümü kullanılıyor. Sınırlar 10/25/50 yerine 20/50/100 olduğu için eski puanla karşılaştırılmaz.
**Ekran:** durus/kim.webp | KIM kaldırma sonucu: erkek ve kadın için ayrı puan, altında hesap dökümü
**Anahtar:** adım, kart, canlı puan, aynı alanlar, 2019 sınırları

### Önlemi uygulamadan denemek
**Nerede:** Sonuç → Önlemi dene
**Ne işe yarar:** Mevcut durum sabitlenir, değerler değiştirilir, iki puan yan yana durur. Beğenilen senaryo önleme dönüşür; sahada yeniden ölçülünce beklenen ile gerçekleşen karşılaştırılır.
**Senin projelerinde:** Koliyi yerden almak yerine yükseltilmiş palet: gövde 73° → 20°, REBA 10 → 6.
**Dikkat:** Senaryo tahmindir. Raporda "tahmini senaryo" ile "sahada yeniden ölçülen" ayrı yazılır.
**Ekran:** durus/senaryo.webp | Senaryo karşılaştırma: REBA 10'dan 6'ya
**Anahtar:** mevcut durum sabit, 10'dan 6'ya, tahmin ve ölçüm ayrı, önleme dönüşür

## Mimari ve teknoloji

### Neden tek HTML dosyası, neden sunucu yok?
**Ne işe yarar:** Çalışan görüntüsü hassas veridir. Her şey tarayıcıda olunca görüntü cihazdan çıkmaz, sunucu maliyeti ve saldırı yüzeyi de olmaz.
**Alternatifler:** VPS ve veritabanı: ekip aynı kaydı görürdü ama görüntü sunucuya giderdi; KVKK yükü büyürdü. React gibi bir çatı: tek kişinin bakımını yaptığı araçta derleme zinciri eklerdi.
**Dikkat:** Bedeli: kayıtlar cihazdadır. Tarayıcı verisi silinirse gider; yedek dosyası alınmalıdır. Yedekte saha fotoğraflarının yalnız küçük resmi vardır; tam boyları telefondaki “Bilgisayara aktar” taşır. Dosya büyüdükçe kodu bölmek zorlaşıyor.
**Anahtar:** görüntü cihazda, sunucu yok, yedek dosyası, KVKK, bedeli ortak kayıt yok

### Aynı kod tarayıcıda, telefonda ve Windows'ta
**Nerede:** `desktop/hazirla.mjs`, `tools/masaustu-esit.mjs`
**Ne işe yarar:** Windows sürümü Electron'dur ve web dosyalarını içine alır. CI iki tarafın aynı dosyalardan oluştuğunu denetler; web değişip masaüstü sürümü artmazsa kırmızı olur, ana dala gelince kurulum dosyası kendiliğinden yayımlanır.
**Alternatifler:** Mağaza uygulaması: ayrı kod, onay süreci ve bakım. Telefonda aynı sayfa dar ekran düzeniyle açıldığı için istemedin.
**Akış:** source.html → extract ve build → index.html (TR) ve en/index.html → Cloudflare ve Electron
**Anahtar:** tek kaynak, Electron, eşitlik denetimi, kendiliğinden yayın, mağaza yok

### Form bir kez tanımlı: Excel, PDF ve rehber
**Nerede:** `formModels`, `addModelSheet`, `modelPdfDoc` · site `scripts/rehber_formlari_durus.py`
**Ne işe yarar:** Formun satırları tek modelde durur. Excel ve PDF bu modeli basar; sitedeki boş PDF ile hesaplayan Excel de aynı modelden üretilir.
**Senin projelerinde:** Rehberdeki form önce ayrı çizilmişti. "Şu andaki formlar bizim formlar mı?" diye sorunca farklı oldukları ortaya çıktı.
**Senaryo:** Forma yeni bir satır ekledin. Rehberdeki form ne olur? → Uygulamanın Excel'i ve PDF'i kendiliğinden güncellenir. Site üreticisi yeniden çalıştırılır; satır sayısı beklenenden farklıysa durur, sınamadaki sayı bilerek güncellenir.
**Akış:** Form modeli → uygulamada dolu PDF ve Excel → sitede boş PDF ve hesaplayan Excel (TR, EN)
**Ekran:** durus/form.webp | REBA formu: uygulamadaki çıktıyla aynı düzen, rehberden boş iner
**Anahtar:** tek model, Excel PDF aynı, rehber üretilir, satır sayısı denetimi

## Ürün kararları

### Çalışanın adı neden yok?
**Ne işe yarar:** Puan işe aittir, kişiye değil. Ad uygulamada tutulmaz, çıktıda elle yazılır. Çekimden önce bilgilendirme ve onay istenir.
**Dikkat:** Fotoğrafın kendisi de kişisel veridir. Telefondan bilgisayara aktarılan dosyada görüntü vardır; gönderim yolu kullanıcının sorumluluğundadır.
**Anahtar:** puan işe ait, ad elle yazılır, çekim onayı, fotoğraf kişisel veri

### Başkasının formu ve çizimi
**Ne işe yarar:** Yöntem yayımlanmıştır, kullanılabilir; çizim ve sayfa tasarımı ise yayınlayana aittir. Duruş, BAuA puanlarını kullanır ama çizimlerin hepsi kendisine aittir ve formda resmî belge olmadığı yazar. EAWS tabloları lisanslı olduğu için hiç eklenmedi.
**Anahtar:** yöntem serbest, çizim özgün, resmî belge değildir, EAWS lisanslı

### Önemli uyarı ekranda kalmaz
**Nerede:** `recUyari`
**Ne işe yarar:** Form birinin elinden diğerine geçer; ekrandaki uyarıyı ikinci kişi görmez. Örnek değerle ya da eksik açıyla kaydedilen form bunu başlığında, Excel'de ve listelerde yazar.
**Anahtar:** form el değiştirir, örnek değer başlıkta, eksik açı listede

## Kalite

### Hesabın doğruluğu nasıl sınanıyor?
**Nerede:** `tools/e2e/arayuz-test.py` · site `scripts/test_rehber_formlari.py`
**Ne işe yarar:** Uygulama gerçek tarayıcıda 41 sınamadan geçer: yöntem seçimi, açı bölgeleri, taşma, video tarama, yeniden ölçüm, çıktı, dolu depo. REBA ve RULA tablolarının her hücresi yayımlanmış tabloyla (Ergonautas/UPV, INSST NTP 601), kurallar 20.000 rastgele duruşta ikinci bir yazımla karşılaştırılır. Sitedeki dokuz hesaplayan form 60'ar rastgele girdiyle, ayrı yazılmış bir hesapla karşılaştırılır.
**Dikkat:** Bu, hesabın doğru olduğunu gösterir; ölçümün doğruluğunu göstermez. Aynı videoyu iki kişinin ölçmesi arasındaki fark henüz ölçülmedi.
**Anahtar:** gerçek tarayıcı, 60 rastgele girdi, bağımsız hesap, ölçüm farkı bilinmiyor

### "Kaydedildi" demek yetmez
**Nerede:** `kaydetDurus`, `kaydetForm`
**Ne işe yarar:** Kayıt yolunda iki sessiz hata bulundu. Diğer kolun değerlendirmesi eskisini siliyordu; açıkken listeden silinen kayıt yeniden kaydedilince "Kaydedildi" yazıyor ama eklenmiyordu.
**Senaryo:** Mülakatçı "kayıt ekranını nasıl sınarsın?" diyor. → İletiye bakmam, listeye bakarım: kaydet, sayfayı yenile, kayıt orada mı? Sonra sırayı bozarım: aç, listeden sil, yeniden kaydet. Bir de tarayıcının deposunu doldururum; 23 Aralık 2026'ya kadar depo doluyken de "Kaydedildi" yazıyordu. Üç hata da ileti doğru göründüğü için gözden kaçmıştı.
**Anahtar:** iletiye değil listeye bak, sırayı boz, silinen kayıt, dolu depo

### Sınırlar ve sonraki adımlar
**Ne işe yarar:** Kayıt tek cihazdadır, ekip aynı anda göremez. Kamera açısı yandan değilse sonuç zayıflar. Pilot kullanıcıyla sahada ölçüm karşılaştırması yapılmadı. Uygulama içi tarayıcılarda (ör. sohbet uygulamasının içinde) kamera yerine galeri açılabilir.
**Dikkat:** İlk iş olarak ölçüm farkına bak: iki kişi, aynı on kare, puan farkı. En zor mülakat sorusunun cevabı budur.
**Anahtar:** tek cihaz, yandan çekim, iki kişi aynı kare, galeri açılabilir

### Gerçek veriyle sınama
**Ne işe yarar:** Yayımlanmış 12 çözümlü örnek (REBA, RULA ve NIOSH kılavuzunun ilk 6 örneği) uygulamanın hesabından geçirildi: REBA 9 ve RULA 7 aynı çıktı, NIOSH sınırları %2–4 daha düşük.
**Dikkat:** NIOSH farkı hata değil: kılavuz inç ve libreyle, Duruş santimetre ve kiloyla hesaplar; metrik olan biraz daha temkinlidir. Videodan okunan açılar henüz uzman ölçümüyle karşılaştırılmadı.
**Sayılar:** 12 örnek; REBA 9; RULA 7; NIOSH farkı en çok %4
**Anahtar:** çözümlü örnek, NIOSH, REBA, RULA, metrik yuvarlama

### Otomatik açı nasıl daha doğru okunur hâle geldi?
**Nerede:** `ekAcilar`, `aciBirlestir`, `DZ_AG` · ayrıntı `docs/PROJE.md` ("Beş kamerayla ölçülmüş kaldırma işi")
**Ne işe yarar:** Nokta bulan model düzenli hatalar yapar: dönmeyi az gösterir, dirseği fazla ya da eksik büker. Düzenli hata öğrenilebilir. Kaldırma işi yapan 19 kişi beş yönden ölçülmüştü; bir karenin doğru cevabı öteki kameralardan hesaplandı ve küçük bir ağ aradaki farkı öğrendi. Ağın bulduğunun yarısı uygulanır.
**Dikkat:** Üst kol için aynı ağ, eğitildiği veride hatayı azalttı ama başka iki kişinin videosunda artırdı (yandan 7°'den 10°'ye). Bu yüzden üst kol düzeltilmiyor. Bir veride iyi çıkan kural, hiç görmediği başka bir veride de denenmeden yayınlanmaz.
**Senaryo:** Mülakatçı "neden hatayı sıfıra indirmediniz?" diyor. → Tek fotoğrafta derinlik yok; aynı görüntüye uyan birden çok duruş var. Hatayı azaltırım, kalanı ekranda söylerim. Daha doğrusu için ikinci bir çekim yönü gerekir.
**Sayılar:** 805 kare, eğitimde olmayan iki kişi: dirsek 8,3° → 5,8°, gövde 5,0° → 4,7°, diz 10,9° → 10,2°
**Anahtar:** düzenli hata öğrenilir, öteki kameralardan doğru cevap, yarısı uygulanır, üst kol alınmadı

### Kullanıcı düzeltince sonuç neden kötüleşti?
**Nerede:** `w3Aci`, `postureCompute` · ayrıntı `docs/PROJE.md` ("Kullanıcı düzeltince açı neden bozuluyordu?")
**Ne işe yarar:** Önden çekilmiş karede çizim derinliği göstermez: kameraya uzanan kol aşağı sarkıyor görünür. Kullanıcı noktayı taşıyınca program derinliği atıp çizime dönüyordu, yani düzelten kişi dokunmayandan kötü sonuç alıyordu. Şimdi noktanın yeri kullanıcıdan, derinliği modelden alınır.
**Dikkat:** İki parçanın ayrı ayrı doğru olması yetmez. Otomatik okuma da çizim de sınanmıştı; ikisi arasındaki geçiş sınanmamıştı.
**Senaryo:** Kullanıcının otomatik sonucu düzeltebildiği bir ekran yapıyorsun. Neyi ölçersin? → Üç durumu: hiç dokunulmamış, biraz düzeltilmiş, tamamı düzeltilmiş. Düzeltilmiş hâl daha kötüyse ekran kullanıcıyı cezalandırıyordur.
**Sayılar:** önden 474 kare, bütün noktalar düzeltilince üst kol hatası: eskiden 50°, şimdi 21°; hiç dokunulmazsa 24°
**Anahtar:** derinlik korunur, düzeltme sonrası ölçülür, geçiş sınanır

### Çekim bilgisi neden fotoğraftan önce veriliyor?
**Nerede:** "Kareyi seç" ekranı, `.cekim`, `dizYok` · ayrıntı `docs/PROJE.md` ("Çekim bilgisi neden fotoğraftan önce?")
**Ne işe yarar:** Uyarı fotoğraftan sonra gelirse kullanıcı sahadan ayrılmış olur, yeniden çekemez. Aynı duruşun yandan, önden ve önü kapalı üç resmi düğmelerin üstünde durur; doğru çekim yazı okumadan anlaşılır.
**Dikkat:** Örnek resim programda da denenmelidir. "Önü kapalı" resmi okutulunca, görünmeyen dizin uyarısız düz sayıldığı ortaya çıktı.
**Senaryo:** Kullanıcılar hep aynı hatalı girişi yapıyor, uyarı da var. Ne yaparsın? → Uyarının ne zaman çıktığına bakarım. Düzeltmenin artık mümkün olmadığı anda çıkıyorsa, bilgiyi girişten önceye taşırım.
**Sayılar:** aynı duruşta üst kol yandan 39°, önden 11° okundu
**Anahtar:** bilgi girişten önce, örnek resim, sessiz varsayılan

### En doğru yöntem neden yayımlanmadı?
**Ne işe yarar:** Aynı duruşu iki yönden çekip noktaları elle koymak üst kol hatasını 4–7°'ye indiriyordu. Kod bitti, testleri geçti, yayımlanmadı: sahada kimse iki fotoğraf çekip iki karede nokta düzeltmez.
**Dikkat:** Doğruluk tek başına değer değildir; kullanıcının yapacağı iş onun bedelidir. Bu soru kod yazılmadan sorulmalıydı.
**Senaryo:** Daha doğru ama üç kat uğraştıran bir özellik istendi. → Önce "bunu her gün kim yapar?" diye sorarım. Cevap yoksa aynı kazancı ek iş istemeden nereden bulacağıma bakarım.
**Anahtar:** kullanıcının bedeli, sahada yapılabilirlik, önce sor sonra yaz
