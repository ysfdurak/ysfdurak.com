# Nabız Analiz proje dosyası

Nabız Analiz, arıza kayıtlarından iki soruya cevap veren bir iç servistir: bu arıza bakımla önlenir mi, bakım kaç günde bir yapılmalı? Kendi ekranı yoktur; sonuçları Nabız'ın Bakım ekranında ve A3 taslaklarında görünür. Kaynaklar: nabiz-analiz `docs/PROJE.md`, `docs/KIYAS.md`, `analiz/guvenilirlik.py`.

## Bir bakışta

### Nabız Analiz tek ekranda
**Nerede:** nabiz.ysfdurak.com → Bakım
**Ne işe yarar:** Ekipman tipi başına şimdiki bakım aralığını, önerileni ve gerekçesini gösterir. Altında her arıza türünün aşınma mı, rastgele mi olduğu yazar.
**Ekran:** nabiz-analiz/aralik.webp | Bakım aralığı önerisi: forklift uzatılabilir, sorter sıklaştırılmalı
**Sayılar:** Veri dönemi = 3 yıl (1.095 gün); Sınıf için en az arıza = 8; Güven aralığı = %90; Arama sınırı = 7–180 gün
**Anahtar:** bakım aralığı, aşınma ya da rastgele, ekranı Nabız'da

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Depoda planlı bakım "her forklift 30 günde bir" diye yapılır. Ama her arıza bakımla önlenmez. Sensör arızası için bakımı sıklaştırmak yalnız duruş ekler; aşınan zincirde seyreltmek arızayı artırır.
**Senaryo:** Bakım yöneticisi "reach truck çok bozuluyor, bakımı 15 güne indirelim" diyor. → Önce arıza türüne bakılır. Çoğu rastgele türdense sık bakım işe yaramaz; kontrol listesi ve kök neden gerekir.
**Anahtar:** her arıza bakımla önlenmez, gereksiz duruş

### Kimin için?
**Ne işe yarar:** Mühendislik yöneticisi ve bakım planlayan kişi içindir. Operatör bu servisi hiç görmez.
**Akış:** Arıza Defteri kayıtları → Nabız Analiz hesabı → Nabız Bakım ekranı → A3 taslağı → ekibin kararı
**Ekran:** nabiz-analiz/a3.webp | A3 taslağı: 4. ve 6. kutuda analizin sonucu hazır gelir
**Anahtar:** karar destek, A3 taslağı

## Çalışma mantığı

### β nedir?
**Nerede:** `analiz/guvenilirlik.py`
**Ne işe yarar:** β (beta), bakımdan uzaklaştıkça arızanın sıklaşıp sıklaşmadığını söyleyen sayıdır. 1'den büyükse aşınma: planlı bakım önler. 1 civarıysa rastgele: bakım sıklığı etkilemez. 1'den küçükse arıza bakımdan hemen sonra çıkıyordur; bakım işinin kalitesine bakılır.
**Ekran:** nabiz-analiz/turler.webp | Arıza türleri: nokta β tahmini, çizgi güven aralığı, kesik çizgi β = 1
**Senaryo:** Streçte gerginlik ayarı β 0,61 çıktı. → Bakımdan hemen sonra bozuluyor demektir: bakım sonrası ayar kontrolü eklenir, bakım sıklaştırılmaz.
**Anahtar:** aşınma, rastgele, erken dönem

### Neden Weibull değil?
**Ne işe yarar:** Weibull bir parçanın ömrünü anlatır: bozulur, yenisi takılır, saat sıfırlanır. Forkliftin hortumu değişince forklift gençleşmez. Saati sıfırlayan şey planlı bakımdır. Bu yüzden onarılan ekipmana uygun olan güç yasası süreci (Crow-AMSAA) kullanılır.
**Alternatifler:** Arızalar arası süreye Weibull uydurmak: sık yapılır, onarılan ekipmanda yanlış modeldir.
**Anahtar:** onarılır yenilenmez, saat bakımda sıfırlanır

### Karar sayıya değil aralığa bakar
**Ne işe yarar:** β = 1,14 bulmak "aşınma var" demek değildir. %90 güven aralığı 1'i kesiyorsa tür rastgele sayılır. 8'den az arızada sınıf hiç verilmez, "yetersiz" yazar.
**Dikkat:** 3 yılda 3 kez bozulan konveyör motorunda doğru cevap "veri yetersiz"dir. Onun bakımını üretici talimatı belirler.
**Anahtar:** güven aralığı, en az 8 arıza, yetersiz de cevaptır

### Bakım aralığı nasıl bulunuyor?
**Ne işe yarar:** Sık bakımın duruşu ile seyrek bakımın arıza duruşu toplanır, günlük toplamı en küçük yapan gün sayısı seçilir. Plansız duruş, planlıdan 2 kat pahalı sayılır (`PLANSIZ_CARPAN`).
**Alternatifler:** Parayla hesap: gerçek işçilik ve parça maliyeti yoktu; dakikayı herkes anlar.
**Anahtar:** toplam duruş, dakika, 2 kat

### "Biraz uzat" ile "2,6 katı"
**Ne işe yarar:** Forklift önerisi 30 günden 79 güneydi ama gerekçe "aralık biraz uzatılınca" diyordu. Şimdi kaç katı olduğu yazar. Her uzatma önerisinde iki not durur: kademeli geç, emniyet muayenesinin süresi değişmez.
**Senaryo:** Yönetici "79 güne çıkaralım" diyor. → Bir seferde değil. Model 30 günlük döngüleri gördü, 79. gün tahmindir. Önce 40–45 güne çıkılır ve arıza izlenir.
**Anahtar:** oranı yaz, kademeli geçiş, emniyet muayenesi ayrı

### Hangi kayıt sayılmaz?
**Nerede:** `analiz/veri.py`
**Ne işe yarar:** İptal edilen kayıt sayılmaz, aynı arızanın ikinci kaydı tek sayılır. Hurdaya ayrılan ekipmanın süresi pasife alındığı gün biter. İlk bakımdan önceki arıza hesaba girmez ama sayısı ekranda söylenir.
**Senin projelerinde:** İki hurda forklift "bir yıl arızasız çalıştı" sayılıyordu; bu, öneriyi 52 günden 180 güne çıkarıyordu.
**Anahtar:** hurda sağlam değildir, çift kayıt, döngü dışı arıza

## Mimari ve teknoloji

### Neden ayrı bir Python servisi?
**Ne işe yarar:** Kök bulma ve en iyi değer arama hesapları Python'un scipy kitaplığında hazırdır. Öteki servisler Node ile yazıldı; aralarında HTTP ile konuştukları için dil farkı sorun olmaz.
**Alternatifler:** Hesabı Node'da elle yazmak: uzun ve hataya açık. Nabız'ın içine koymak: telefon uygulaması ağır hesabın yükünü taşırdı.
**Anahtar:** scipy, iki dil, HTTP

### Verisi yok, kapısı kapalı
**Ne işe yarar:** Kalıcı veri tutmaz; rapor bellekte durur, saatte bir Arıza Defteri'nden yeniden hesaplanır. Arıza Defteri kapalıysa son rapor uyarıyla gösterilir. İnternete açılmaz, onu yalnız Nabız çağırır.
**Dikkat:** Yedek gerekmez; yedeklenecek kayıtlar Arıza Defteri'ndedir. Kurulum kılavuzunda başka uygulamadan kalan yedek ve ters vekil bölümleri vardı, 24 Aralık 2026'da silindi.
**Anahtar:** saatlik rapor, iç servis, yedek gerekmez

### İş kapısı
**Nerede:** `analiz/kapi.py`
**Ne işe yarar:** Aynı anda en çok 32 istek işlenir, fazlası sırada bekler, 20 saniyeyi geçen "çok yoğun" cevabı alır.
**Senin projelerinde:** Eskiden açık bağlantı sayılıyordu. Boşta bekleyen 64 bağlantı sınırı doldurunca sağlık denetimi bile reddediliyordu.
**Anahtar:** bağlantı değil iş sayılır, 32 istek

## Ürün kararları

### Az veride susmak
**Ne işe yarar:** Yeni kurumda bir bakım ve bir arıza varken "180 güne uzatılabilir" deniyordu. Şimdi öneri verilmez; kaç bakım ve kaç arıza olduğu, ne girilmesi gerektiği yazılır. Güvenilir sonuç için yaklaşık bir yıllık kayıt (en az 200) istenir.
**Anahtar:** veri azlığı aşınma yok demek değildir

### Yapay zekâ neden yok?
**Ne işe yarar:** Her öneri formülden çıkar ve nedeni gösterilebilir. Claude sonuçlara Nabız'ın bağlantısından (MCP) ulaşıp anlatabilir; hesabı o yapmaz.
**Alternatifler:** Öneriyi yapay zekâya yazdırmak: aynı veriye iki kez farklı cevap verebilir, denetlenemez.
**Anahtar:** formül, denetlenebilir, Claude yalnız okur

## Kalite

### Doğru olduğunu nereden biliyoruz?
**Ne işe yarar:** Üç ayrı sınama var. Gizli β'ları bilinen örnek veride 22 türün 15'i doğru, 2'si "yetersiz" çıktı. Ayrı yazılmış bir kütüphaneyle sonuç 6 basamak aynı. 41 dizel motorun yayımlanmış kaydında SAS'ın bulduğu 1,3996 aynen çıktı.
**Dikkat:** İlk örnek veri sahadakinin 10–20 katı arıza içeriyordu ve model kusursuz görünüyordu. Kolay veride başarı, modelin değil verinin özelliğidir.
**Anahtar:** kör deneme, bağımsız kütüphane, gerçek veri

### Sınırlar
**Ne işe yarar:** Öneri tip başına tek sayıdır, yaşlı forklifte ayrı aralık vermez. Parça ve işçilik parası hesapta yoktur. Yasal muayene ve üretici talimatını bilmez. Gerçek bir depoda denenmedi.
**Senaryo:** Mülakatçı "bu öneriyi uygular mıydın?" diyor. → Demodaki sayıyı hayır, veri sentetik. Yöntemi evet: en az bir yıllık gerçek kayıtla yeniden hesaplar, aralığı kademeli değiştirirdim.
**Anahtar:** tip başına tek sayı, para yok, pilot yok
