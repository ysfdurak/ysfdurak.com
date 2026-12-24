# Zimmet proje dosyası

Zimmet, depoda vardiya boyunca elden ele geçen ekipmanı (el terminali, telsiz, forklift, transpalet, emniyet kemeri) teslim ve iadesiyle izler. Teslimden önce dört soru sorar; hasarı kişiye değil ekipmana yazar. Kaynaklar: zimmet `docs/PROJE.md`, `docs/KIYAS.md`. Canlı: zimmet.ysfdurak.com (24 saatlik deneme alanı, sentetik veri).

## Bir bakışta

### Zimmet tek ekranda
**Nerede:** zimmet.ysfdurak.com → Vardiya
**Ne işe yarar:** Vardiya ekranı "sahada ne var, ne eksik, kim neden alamadı" sorusunu cevaplar: kayıp şüphesi, önceki vardiyadan kalan, kullanım dışı ekipman.
**Ekran:** zimmet/vardiya.webp | Vardiya ekranı: en üstte 12 saattir dönmeyen telsiz
zimmet/kiosk-tel.webp | Ortak cihazda çalışanın ekranı: ekipman al, iade et
**Sayılar:** Teslim kapısı = 4 (sırayla); Kayıp şüphesi = 12 saat; Yanlış PIN = 5 deneme (15 dakika kilit); Deneme alanı = 24 saat
**Anahtar:** dört kapı, kayıp şüphesi, vardiya ekranı

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Defterle tutulan zimmette üç şey olur: telsiz kaybolur ve kimde olduğu bilinmez; çatlak terminal ya da freni zayıf forklift sessizce sıradaki kişiye geçer; belgesi dolmuş operatör forklifte biner, çünkü belgeler başka tabloda durur.
**Anahtar:** kimde belli değil, arıza elden ele, belge ayrı tabloda

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Çalışan ortak tablette ya da telefonda sicil ve PIN ile alır, verir. Vardiyanın sorumlusu kayıp şüphesine karar verir, sayım yapar. Depo yöneticisi belgeleri, kalıcı zimmeti ve denetim kaydını yönetir.
**Akış:** QR okut → sicil + PIN → kapı 1–3 → kontrol listesi (kapı 4) → teslim → vardiya sonunda durumuyla iade
**Ekran:** zimmet/ekipman-tel.webp | Ekipman kartı: durum, gereken belge ve teslim formu
**Dikkat:** "Sorumlu vardiya amiri mi, takım lideri mi?" kararı açık; bugün kodda vardiya amiri.
**Anahtar:** çalışan, vardiya sorumlusu, depo yöneticisi

### Rakiplerden farkı
**Ne işe yarar:** Snipe-IT gibi varlık takip yazılımları bilgisayar ve telefon içindir: teslimde kapı, belge ve kontrol listesi yoktur. Zimmet'in farkı teslimden önceki dört kapı ve vardiyalık ekipmana göre kurallar.
**Senaryo:** Mülakatçı "hazır program varken neden yazdın?" diyor. → Hazır program kime verildiğini bilir; verilip verilemeyeceğini bilmez. Forkliftte asıl soru ikincisidir.
**Anahtar:** Snipe-IT, teslim öncesi kapı, verilebilir mi

### Senin koyduğun kurallar
**Ne işe yarar:** Bir kişi aynı anda tek araç kullanır (forklift üstündeyken reach truck verilmez). Demo da sicil ve PIN ister, listeden kişi seçilmez. Dolap sayımı kördür: beklenen liste gösterilmez, her ekipman okutulur.
**Senin projelerinde:** İlk ikisi 17 Aralık 2026'daki kendi denemenden çıktı. Taramalar tek araç sorununu görmüş ama "ürün sorusu" diye bekletmişti; o günden beri sahada olamayacak bir şeye izin veren bulgu bekletilmiyor.
**Ekran:** zimmet/sayim-tel.webp | Kör sayım: liste yok, okut ya da kodunu yaz
**Anahtar:** tek araç, kimlik listeden seçilmez, kör sayım

## Çalışma mantığı

### Dört kapı
**Nerede:** `src/cekirdek/kurallar.js` → `teslimKapilari`
**Ne işe yarar:** Sırayla: ekipman uygun mu, belgen geçerli mi, üzerinde aynı türden ya da başka araç var mı, kontrol listesinde her şey evet mi. İlk geçilmeyende durur ve nedenini tek cümleyle söyler. Takılan deneme "engel" olarak kaydedilir.
**Dikkat:** Kapı hata değil iş sonucudur; sunucu bu yüzden hata kodu değil "tamam: hayır" döner.
**Anahtar:** ekipman, belge, tek araç, kontrol listesi, engel kaydı

### Kapılar neden iki kez denetlenir?
**Nerede:** `server/servis.js` → `teslimAl`
**Ne işe yarar:** Çalışan listeyi doldururken yarım dakika geçer; o arada başkası aynı forklifti almış olabilir. Kayıt anında kapılar yazma kilidi içinde yeniden denetlenir, ilk gelen alır.
**Senaryo:** İki kişi aynı anda FL-03'ü istiyor. → İkisi de ön denetimi geçer, yalnız ilk kaydeden alır; ikincisi "şu an başkasında" görür. Buna denetleme ile yazma arasındaki yarış denir.
**Anahtar:** denetle ve yaz arası yarış, yazma kilidi

### Hasar neden kişiye yazılmıyor?
**Ne işe yarar:** Kişiye göre sıralama olsaydı insanlar hasarı saklardı, sicil boşalırdı ve çatlak terminal yine sıradakine geçerdi. Sicil ekipmana bağlıdır: tekrar eden hasar çoğu zaman yenileme zamanını gösterir. Olay incelemesinde ekipmanın geçmişine bakılır.
**Ekran:** zimmet/hasar.webp | Hasar sicili: T-07 öne çıkıyor, kişi adı sıralaması yok
**Anahtar:** ekipmana bağlı, saklama davranışı, yenileme zamanı

### Belge ve periyodik kontrol
**Nerede:** Belgeler ekranı; `katalog.js` → `BELGE_TURLERI`
**Ne işe yarar:** Yanlış girilen belge silinmez; yönetici gerekçeyle iptal eder ve geçerli belge son kayıttır. Forklift ve reach truck için operatör belgesi ve periyodik sağlık raporu istenir. Süresi dolan 2. kapıda durur; 30 gün önceden sarı görünür ki eğitim vardiyaya göre planlansın. Periyodik kontrolü uygunsuz çıkan ekipman, yeni uygun kontrol girilmeden açılmaz.
**Dikkat:** Süreler örnektir; kurum İSG uzmanı ve işyeri hekimiyle belirler.
**Ekran:** zimmet/belgeler.webp | Yetki belgeleri: geçerli, yaklaşan ve dolmuş
**Anahtar:** 2. kapı, 30 gün önceden, uygunsuz kontrol açılmaz

### Kayıp şüphesi ve kanıt
**Nerede:** `AYARLAR.kayipSaat`
**Ne işe yarar:** 12 saattir dönmeyen vardiyalık ekipman listeye düşer. Karar iki yönlüdür: bulundu, iade al; bulunamadı, nerede arandığını yaz ve fotoğraf ekle. Kişi adına hasarlı iade de not ve fotoğraf ister ve o kişinin ekranında görünür.
**Dikkat:** 4 saat fazla mesaiye kalan kişinin ekipmanı da 12 saati bulur; eşik kuruma göre ayarlanmalı.
**Anahtar:** 12 saat, kanıtlı karar, kişi görür

## Mimari ve teknoloji

### Yapı
**Ne işe yarar:** Node ve SQLite, tek konteyner, düz JavaScript arayüz. Bütün işler tek kapıdan (`servis.js`) geçer: önce yetki, sonra kural, sonra tek işlemde yazma ve denetim kaydı. MCP aynı kapıyı kullanır ama yalnız okur.
**Alternatifler:** React ve ayrı API (bu ekran sayısı için fazla), PostgreSQL (tek depoda gereksiz). MCP'ye yazma yetkisi vermek: bir asistanın birinin adına ekipman alması zimmetin anlamını bozar.
**Anahtar:** tek iş kapısı, denetim kaydı, MCP salt okuma

### Sicil, PIN ve kiosk kodu
**Ne işe yarar:** Ortak tablette oturum açık kalmaz, her işlemde kimlik sorulur; yoksa ekipman önceki kişinin üstüne yazılır. 6 haneli PIN tek başına zayıftır; kiosk kodu, kişi başı kilit ve ağ sınırı birlikte korur.
**Alternatifler:** Kart okutma (sonraki sürüm), parmak izi (kişisel veri açısından ağır, tercih edilmedi), her kişiye hesap (sahada e-posta yok).
**Anahtar:** oturum açık kalmaz, katmanlı koruma, kiosk kodu

### Sınır kimi saymalı?
**Nerede:** `server/app.js` → `fotoSiniri`
**Ne işe yarar:** Depodaki bütün tabletler internete tek adresten çıkar. "Bu adresten saatte 30 fotoğraf" sınırı dolunca bütün depoda hasarlı iade duruyordu, çünkü iade fotoğraf ister. Şimdi sınır cihaz ya da girişli kişi başına 60, kioskların toplamı 600.
**Alternatifler:** Sınırı büyütmek (kasten dolduranı durdurmaz), fotoğrafı zorunlu olmaktan çıkarmak (kanıt kaybolur).
**Senaryo:** Etiketteki kodu bilen biri yüzlerce fotoğraf yüklüyor. → Kendi cihazının payı dolar; öteki kiosk ve girişli amir çalışmaya devam eder.
**Anahtar:** tek adresli depo, cihaz başına pay, girişli kişi ayrı

### Demo: herkese ayrı veritabanı
**Ne işe yarar:** Her ziyaretçi kendi SQLite dosyasında çalışır, 24 saat sonra silinir. Birinin yaptığını başkası görmez.
**Senin projelerinde:** Yük testinde nadir "veritabanı açık değil" hatası çıktı: kullanımdaki alan kapatılıyordu. Ertelemek belleği şişirdi; doğru çözüm kullanım sayacı oldu. Aynı kod Kalkan'da da vardı, ikisi birden düzeldi.
**Anahtar:** ziyaretçi başına dosya, kullanım sayacı, kopyalanan hata

## Ürün kararları

### Rol ve görünürlük
**Ne işe yarar:** Vardiya sorumlusu kişi satırlarını yalnız kendi vardiyası için görür, depo yöneticisi hepsini. Girişsiz kiosk ekipmanın kimde olduğunu adıyla göstermez.
**Ekran:** zimmet/pano.webp | Yönetici panosu: kullanım oranı ve kapıya göre engeller, kişi sıralaması yok
**Anahtar:** kendi vardiyası, kioskta ad yok, pano kişisiz

## Kalite

### Testler ve sınırlar
**Ne işe yarar:** Örnek veri günün farklı saatlerinde üretilip denetlenir, çünkü vardiya değişimi hata doğurur. Rastgele kullanım testi kuralların hiç bozulmadığını arar.
**Dikkat:** Açık konular: hasarlı forklifti teknik bakım onayı olmadan sorumlu tek başına açabiliyor; kişilerin vardiyası sabit yazılıyor, dönen vardiyada elle güncellenmeli; tek depo varsayılıyor; Nabız ile iki ayrı kontrol listesi var.
**Senaryo:** Mülakatçı "bugün baştan yapsan neyi değiştirirdin?" diyor. → Rolleri koda yazmadan önce sahaya sorardım; vardiya amirini işin sahibi sandığımız üç uygulamada testler bunu yakalamadı, çünkü kod kendi içinde tutarlıydı.
**Anahtar:** saat bağımlı veri, rol varsayımı, dönen vardiya
