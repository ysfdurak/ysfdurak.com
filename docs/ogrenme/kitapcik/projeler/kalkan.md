# Kalkan proje dosyası

Kalkan, iş güvenliği risk değerlendirmesini yaşatır: sahadan gelen ramak kala, saha turu bulgusu ve süresi geçen kontrol risk kaydına kanıt olarak bağlanır. İddiası tek cümle: her puan değişikliğinin arkasında kanıt, tarih ve onaylayan olsun. Kaynaklar: kalkan `docs/PROJE.md`, `docs/KIYAS.md`. Canlı: kalkan.ysfdurak.com (24 saatlik deneme alanı, sentetik veri). Bir İSG uzmanının yerine geçmez.

## Bir bakışta

### Kalkan tek ekranda
**Nerede:** kalkan.ysfdurak.com → Pano
**Ne işe yarar:** Pano depo müdürüne tek cümle söyler: kaç esaslı risk, kaç geciken faaliyet, kaç sorunlu kontrol var.
**Ekran:** kalkan/pano.webp | Depo müdürünün panosu: en yüksek riskler ve açık faaliyetler
kalkan/harita.webp | Risk haritası: bölgenin rengi oradaki en yüksek risk
**Sayılar:** Bildirim = yaklaşık 30 saniye (adsız da olur); Kalıcılık fotoğrafı = 30. gün; Eğilim uyarısı = 90 günde 3 ramak kala; Deneme alanı = 24 saat
**Anahtar:** kanıt, tarih, onaylayan, tek cümlelik pano

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Risk değerlendirmesi yapılır, imzalanır ve dolapta bekler. Ramak kala defterde kaybolur, düzeltici faaliyet "yapıldı" diye kapanır ama sorun geri gelir. Denetçi "bu puan neden düştü?" dediğinde fotoğraf, tarih ve onay bir arada değildir.
**Anahtar:** dolaptaki dosya, kaybolan ramak kala, geri gelen sorun

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Çalışan QR ile bildirir. İSG uzmanı riske bağlar, puanlar, faaliyet (DÖF) açar ve onaylar. Bölümün operasyon yöneticisi kendine atanan faaliyeti yürütür. Depo müdürü panoya bakar.
**Akış:** Bildirim → uzman riske bağlar → öneri çıkar → uzman puanı günceller ya da DÖF açar → yönetici yapar, fotoğraf ekler → uzman onaylar → 30. gün fotoğrafı
**Ekran:** kalkan/bildir-tel.webp | Telefonda ramak kala: ne oldu, nerede
kalkan/masa.webp | Uzmanın masası: gelen kutusu ve onay bekleyenler
**Anahtar:** çalışan, İSG uzmanı, operasyon yöneticisi, depo müdürü

### Senin koyduğun kurallar
**Ne işe yarar:** Yönetici yalnız kendine atanan faaliyeti görür. Faaliyeti gönderen uzman kendi de kapatabilir (dört göz kuralını geri aldın), ama kim gönderdi kim kapattı kayıtta kalır. Vardiya amiri idari hattadır, faaliyet yürütmez.
**Ekran:** kalkan/dof.webp | Operasyon yöneticisinin günü: yalnız kendi işleri
**Anahtar:** yalnız kendi DÖF'ü, dört göz kararı, rol düzeltmesi

### Ramak kala neden adsız olabilir?
**Ne işe yarar:** İnsan cezalandırılacağını düşünürse bildirmez. Adsız bildiren bir takip koduyla sonucu görür; böylece uzman soru soramasa da çalışan bir işe yaradığını görür.
**Dikkat:** Adı silmek yetmez. Kayıt numarasının sırası, saniyeli saat ve fotoğraf numarası da kişiyi ele verebilir; adsız kayıt ayrı numara serisi alır ve uzman dışındakilere saat 15 dakikaya yuvarlanır.
**Anahtar:** cezasız bildirim, takip kodu, dolaylı sızıntı

## Çalışma mantığı

### Fine-Kinney puanı
**Nerede:** `src/cekirdek/kurallar.js` → `puan`, `sinif`
**Ne işe yarar:** Puan = olasılık × frekans × şiddet. 400'ün üstü tolerans gösterilemez, 200–400 esaslı, 70–200 önemli, 20–70 olası. Etiketler Türkiye'de yaygın tablodan gelir; kurum kendi tablosunu yükleyebilir.
**Alternatifler:** 5×5 (L tipi) matris: daha basit ama frekansı ayırmaz.
**Dikkat:** 216 birleşim yayımlanmış tabloyla tarandı; yalnız 400 sınırı farklıydı, düzeltildi.
**Anahtar:** O × F × Ş, sınırlar, tabloyla tarama

### Puan düşüşü neden kanıt ister?
**Nerede:** `kurallar.js` → `puanDegisikligi`
**Ne işe yarar:** Riskin olduğundan düşük görünmesi, yüksek görünmesinden tehlikelidir. Düşüş, doğrulanmış bir faaliyete ya da fotoğraflı ve tarihli bir önleme dayanmak zorundadır. Artış serbesttir.
**Senaryo:** Uzman "bariyer koyduk" yazıp puanı düşürmek istiyor. → Yalnız metin kabul edilmez; sorumlu, tarih ve "sonra" fotoğrafı gerekir.
**Ekran:** kalkan/risk.webp | Risk kartı: güncel puan, bağlı bildirimler ve "Kanıt ne diyor?"
**Anahtar:** asimetrik risk, kanıtlı düşüş, serbest artış

### Öneri verir, karar vermez
**Ne işe yarar:** İki öneri türü vardır. Mevzuat: riske bağlanan her ramak kala gözden geçirme ister, kapatılamaz. Eğilim: 90 günde 3 ramak kala gelirse olasılığı yükseltmeyi önerir; bu Kalkan'ın kendi eşiğidir ve ayarlanır. Puanı her zaman insan girer.
**Alternatifler:** Otomatik puan: ekipte kimsenin savunamayacağı bir sayı üretirdi.
**Anahtar:** mevzuat ile eşik ayrı, insan karar verir

### DÖF ne zaman biter?
**Nerede:** `kurallar.js` → `GECISLER`
**Ne işe yarar:** "Yapıldı" bitirmez. "Sonra" fotoğrafı, uzman onayı ve 30. gün kalıcılık fotoğrafı ister. Aynı konu 30 gün içinde yeniden bildirilirse sistem faaliyeti kendisi açar.
**Akış:** Açık → Yapılıyor → Doğrulama bekliyor → Kapandı → (konu geri gelirse) Yapılıyor
**Dikkat:** Önlem türü de tutulur: yüksek risk yalnız talimat ya da KKD ile düşürülürse uyarı çıkar, çünkü toplu koruma kişisel korumadan önce gelir.
**Anahtar:** üç kanıt, 30 gün, kontrol hiyerarşisi

### Yanlış tıklama nasıl düzelir?
**Nerede:** Masam → Son işlenen bildirimler; Kontroller → Yanlış kontrol kaydını düzelt
**Ne işe yarar:** Yanlış riske bağlanan bildirim gelen kutusuna döner ve o riskin sayısından çıkar. Yanlış tarihli kontrol hesaptan çıkar, doğrusu aynı anda yazılır. Eski kayıt silinmez; kim, neden düzelttiği durur. Yetki İSG uzmanı ve depo müdüründedir.
**Alternatifler:** Silmek: denetçi neyin silindiğini soramaz. Muhasebedeki ters kayıt mantığı seçildi.
**Dikkat:** Yanlış bağlama kapanmış bir faaliyeti yeniden açtıysa geri alma onu da eski kapanışına döndürür; o arada üzerinde çalışıldıysa açık bırakır ve söyler.
**Senaryo:** Yangın tüpünün kontrolü bugünün tarihiyle girildi, rapor 340 gün önceki. → Kayıt düzeltilir; tüp "Zamanında"dan "Yaklaşıyor"a döner. Eskiden bir yıl zamanında görünüyordu.
**Anahtar:** silme yok, gerekçe, hesaptan çıkar

## Mimari ve teknoloji

### Yapı
**Ne işe yarar:** Node ve SQLite, tek konteyner, düz JavaScript. Fotoğraf yeniden kodlanmaz: JPEG'in konum ve cihaz bilgisi taşıyan parçaları atılır, böylece ek görüntü kütüphanesi gerekmez. Bağlantı yoksa bildirim telefonda bekler; sayfa o telefonda bir kez açıldıysa bağlantısız da açılır. Yanlış girilen risk puanını yalnız İSG uzmanı, gerekçe yazarak düzeltir ya da "artık geçerli değil" der; eski kayıt silinmez.
**Alternatifler:** `sharp` ile yeniden kodlama (imaj büyür, saldırı yüzeyi artar), React, harita kütüphanesi (plan tek SVG'dir).
**Anahtar:** EXIF temizliği, bağlantısız kuyruk, SVG plan

### Kurum listesi: içe aktarma
**Nerede:** Ayarlar; `server/ice-aktar.js`, `src/cekirdek/ice-aktarma.js`
**Ne işe yarar:** Kurum boş listeyle başlar, bölge ve ekipmanını Excel ya da CSV ile yükler. Tek satır hatalıysa hiçbir şey yazılmaz; şablonun örnek satırı kayıt olmaz.
**Senin projelerinde:** CSV okuma ortak çatının ilk paketine bağlandı; başlığında virgül geçen noktalı virgüllü dosya artık yanlış bölünmüyor.
**Anahtar:** boş başlangıç, hep ya da hiç, ortak paket

## Ürün kararları

### Yetki ve gizlilik
**Ne işe yarar:** Roller sunucuda denetlenir. Çalışan risk kaydını göremez, yönetici puan değiştiremez, web kancasında bildirenin adı gönderilmez. Demoda gerçek fotoğraf yüklenmez; hazır sahneler kullanılır.
**Anahtar:** sunucuda rol, kancada ad yok, demoda sahne

### Uzman onayı olmadan yayın
**Ne işe yarar:** Eşikler ve periyotlar "örnek" diye işaretlidir; kurum kurulumunda kendi İSG uzmanıyla doğrular. Kaza kaydı ve SGK bildirim sayacı sonraki sürümdedir.
**Dikkat:** Mevzuat sayılarının bir kısmı ikincil kaynaktan; belgede [doğrulanacak] diye durur.
**Anahtar:** örnek kural, kurum doğrular, kaza kaydı yok

## Kalite

### Testler ve sınırlar
**Ne işe yarar:** Kurallar saf işlevlerdir, veritabanı olmadan sınanır. Örnek veri hikâyelidir ve desenleri test korur. Anonimlik bütün yüzeylerde (liste, harita, CSV, MCP) ad aranarak denenir.
**Senin projelerinde:** Bildirim sonrası boş ekran hatasını 19 test bulmadı; gerçekten bir bildirim gönderince bulundu.
**Dikkat:** İSG uzmanı izindeyken gelen bildirim kimseye çıkmıyor; geciken faaliyet müdüre haber olarak gitmiyor; tek depo varsayılıyor.
**Senaryo:** Mülakatçı "Kalkan'ın bulduğu şey gerçek mi?" diyor. → Veriyi ben tasarladım, bulacağı şeyi biliyorum. Gösterdiği, kanıtın puana nasıl yol açtığı.
**Anahtar:** saf kural, görevle test, izinli uzman boşluğu
