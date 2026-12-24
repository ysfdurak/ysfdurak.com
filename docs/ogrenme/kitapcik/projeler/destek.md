# Destek Merkezi proje dosyası

Destek Merkezi, bölümler arasında verilen işgücü desteğini kaydeder, karşı bölüme onaylatır ve puantajla karşılaştırır. Kaynaklar: destek-merkezi `docs/PROJE.md`, `docs/Kurallar_ve_Kararlar.md`. Canlı: destek.ysfdurak.com (hesap istemez; sana ait alan son kullanımdan 3 gün sonra silinir).

## Bir bakışta

### Destek Merkezi tek ekranda
**Nerede:** destek.ysfdurak.com → Genel bakış
**Ne işe yarar:** Genel bakış "kim kime destek verdi, benden ne bekleniyor, puantajla çelişen var mı" sorularını cevaplar.
**Ekran:** destek/genel-bakis.webp | Genel bakış: kesinleşen kayıt, senden onay bekleyen, bölümler arası dağılım
**Sayılar:** Normal süre = 7,5 saat (aşan kısım mesai); Geriye dönük giriş = 7 gün; Otomatik onay = 7 gün; Test = 184
**Anahtar:** kim kime, onay bekleyen, puantaj çelişkisi

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Destek WhatsApp'tan istenir, günler sonra yazılır. İki bölümün kaydı ve puantaj birbirini tutmaz; maliyetin hangi bölüme yazılacağı tartışılır. Program desteği verildiği gün, iki tarafın onayıyla kayda geçirir.
**Anahtar:** WhatsApp, geç kayıt, iki bölüm farklı söyler

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Bölüm yetkilisi kendi personelinin desteğini girer, kendisine gelen kaydı onaylar. İK ya da idari işler puantajı yükler. Yönetim rapora bakar.
**Akış:** Talep aç ya da doğrudan kayıt gir → kişi ve saat seç → karşı bölüm onaylar → puantajla karşılaştır → rapor
**Ekran:** destek/onay-kutusu.webp | Onay kartı: ne zamandır bekliyor, kimden bekleniyor, toplam saate etkisi
**Anahtar:** bölüm yetkilisi, puantaj, yönetim

### Rakiplerden farkı
**Ne işe yarar:** Excel'de onay ve puantaj karşılaştırması yoktur. Vardiya planlama programları kimin çalışacağını planlar; bölümler arasında verilen desteği iki tarafa onaylatmaz.
**Senaryo:** Mülakatçı "bunu Excel'de tutamaz mıydın?" diyor. → Tutulabilir, ama veren bölüm 5 kişi yazar, alan bölüm 3 der. Sorun yazmak değil, iki tarafın aynı kayda bakmasıydı.
**Anahtar:** karşı bölüm onayı, puantaj, tek kayıt

### Senin koyduğun kurallar
**Ne işe yarar:** "Kaçtan kaça" sorulmaz; gün, vardiya ve kişi başı saat yazılır. 3 yazılan 3 saattir. Tarih alanı boş gelir. Adam-saat ve verimlilik hesaplanmaz.
**Senin projelerinde:** Başlangıç ve bitiş saati ilk sürümlerde vardı. Sahada o bilgi olmadığı için 16 Aralık 2026'da kaldırıldı.
**Ekran:** destek/destek-formu.webp | Destek formu: vardiya, kişi ve kişi başı saat; 7,5'i aşan kısım mesai yazar
**Anahtar:** kişi başı saat, boş tarih, verimlilik yok

## Çalışma mantığı

### Kim onaylayabilir?
**Nerede:** `lib/domain.mjs` → `canDecide`
**Ne işe yarar:** Karşı bölümün yetkilisi ya da yönetici. Kaydı açan ve son düzenleyen kişi, yönetici de olsa, kendi kaydını onaylayamaz. Ret gerekçesi en az 10 karakterdir.
**Senaryo:** İki bölümün de yetkilisi olan kişi desteği girdi ve onaylamak istiyor. → Program izin vermez, ikinci bir göz gerekir. Kendi kaydının puantaj çelişkisini "incelendi" de yapamaz; yoksa sistem onayının yolunu açmış olurdu.
**Anahtar:** ikinci göz, ret gerekçesi, son düzenleyen

### Uyumsuz destek ne demek?
**Ne işe yarar:** O gün işe gelmemiş kişiye, çalıştığından uzun ya da başka vardiyada yazılan destek puantajla çelişir ve ayrı ekrana düşer. İki bölümden biri inceler ya da gerekçeyle iptal eder.
**Ekran:** destek/uyumsuz.webp | Uyumsuz destekler: yıllık izindeki kişiye yazılmış destek
**Dikkat:** Puantaj henüz girilmemişse kayıt uyumsuz sayılmaz, yalnız "girilmedi" yazar.
**Anahtar:** işe gelmedi, fazla saat, başka vardiya

### Mesai nasıl bulunuyor?
**Ne işe yarar:** Kişinin aynı günkü destekleri toplanır; 7,5 saati aşan kısım günün son girilen kaydına mesai yazılır. 5 + 4 saatte ikinci kaydın 1,5 saati mesaidir. Mesai engellenmez, işaretlenir.
**Dikkat:** Program destek dışındaki mesaiyi bilmez. Bir güne toplam 24 saatten fazla yazılamaz.
**Anahtar:** günlük toplam, son kayıt, engel değil işaret

### Sayıyla destek talebi
**Nerede:** `lib/talep.mjs`
**Ne işe yarar:** İhtiyacı olan bölüm isim vermeden "3 kişi lazım" der. Bir ya da birkaç bölüm kendi personelinden gönderir; toplam talebi aşamaz. Reddedilen kişinin yeri yeniden açılır.
**Ekran:** destek/talepler.webp | Destek talepleri: kaç kişi istendi, kaçı gönderildi
**Alternatifler:** Talep eden kişiyi seçsin: başka bölümde kimin müsait olduğunu bilmez, seçimi o bölüm yapar.
**Anahtar:** isimsiz talep, gönderen seçer, sayı aşılmaz

### 100 kişilik bölümde kişi bulmak
**Nerede:** `lib/domain.mjs` → `secimListesi`
**Ne işe yarar:** 8 kişiden kalabalık bölümde ad ya da sicille arama çıkar. Seçilenler aramadan etkilenmez, hep üsttedir.
**Senaryo:** Yetkili "Okan'ı ararken Hüseyin'i seçmiştim, kayboldu mu?" diyor. → Kaybolmaz; seçilen kişi arama ne olursa olsun listenin başındadır.
**Anahtar:** arama, sicil, seçilenler üstte

### Geçmiş tarihe kayıt
**Ne işe yarar:** 7 günden eski güne kayıt girilmez. Gerekiyorsa yönetici "Dönem yönetimi"nden gerekçeyle ve süreyle pencere açar. İstenirse haftalık kapanış önceki haftaları kilitler.
**Alternatifler:** Sınırsız giriş: rapor alındıktan sonra sayılar değişirdi.
**Anahtar:** 7 gün, dönem penceresi, haftalık kapanış

## Mimari ve teknoloji

### Yapı
**Ne işe yarar:** Node.js 26 sunucusu, SQLite veritabanı, React arayüz. Bütün kurallar `applyAction` fonksiyonundan geçer; tarayıcı aynı dosyayı yalnız önizleme için kullanır, karar sunucudadır.
**Alternatifler:** Access ekranı denendi ve 24 Aralık 2026'da kaldırıldı: onay uyarılarını göstermiyordu, izinli kişiye yazılan destek tek tıkla onaylanabiliyordu.
**Anahtar:** tek kural dosyası, sunucu karar verir, Access kaldırıldı

### Aynı anda kaydedenler
**Ne işe yarar:** Her kaydın kendi sürümü vardır; ayrı kayıtlar birbirini engellemez. Aynı kaydı eski hâliyle kaydeden uyarılır.
**Senin projelerinde:** Eskiden bütün veri için tek sürüm vardı. Vardiya sonunda aynı anda kaydeden 10 kişiden 8'i hata alıyordu.
**Anahtar:** kayıt başına sürüm, vardiya sonu

### Kurulum: çift tık ya da Docker
**Ne işe yarar:** Küçük işletme Windows paketini açıp `Baslat.cmd`'ye çift tıklar; internet gerekmez. Kurum Docker ile kurar.
**Dikkat:** Başka cihazdan giriş HTTPS ister. Yoksa telefon "bağlantı şifreli değil" uyarısı görür; şifre ağda açık gitmez.
**Alternatifler:** Tek dosyalı .exe: imzasız dosya virüs tarayıcısına takılır, kod da değişmek zorunda kalırdı.
**Anahtar:** Baslat.cmd, Docker, HTTPS şart

## Ürün kararları

### Kim neyi görür?
**Ne işe yarar:** Bölüm yetkilisi yalnız kendi bölümlerini, yönetici hepsini görür. Kişi bazlı sıralama rapor izleyicisine gösterilmez. İzin ve rapor kodunu yalnız yönetici görür. Müdüre müdürlüğün tamamı verilebilir; sonradan eklenen bölüm kendiliğinden girer.
**Anahtar:** kendi bölümü, izin kodu gizli, müdürlük yetkisi

### Neden verimlilik yok?
**Ne işe yarar:** Verimlilik hesabı kişi karşılaştırmasına kayar, çalışan bunu gözetim olarak görür ve kayıt azalır. Program destek saatini ve mesaiyi tutar, puan vermez.
**Ekran:** destek/gosterge-paneli.webp | Gösterge paneli: kayıt ve kişi sayısı, ret oranı; verimlilik puanı yok
**Alternatifler:** Adam-saat raporu ilk sürümde vardı, 11 Kasım 2026'da kaldırıldı.
**Anahtar:** gözetim algısı, kayıt azalır, saat var puan yok

## Kalite

### Testler ve sınırlar
**Ne işe yarar:** 184 test kuralları tek tek denetler. Kararı veren kişi ilk 10 dakikada geri alabilir. 50 yetkili aynı kurumda 10 dakika çalıştığında hata çıkmadı. Bir yıllık büyük veriyle liste 6–15 saniyeden 0,2 saniyeye indi; bunu küçük örnek veri göstermiyordu.
**Dikkat:** Sayfalama yok, destek kayıtlarının tamamı tarayıcıya gider. E-postalar Türkçe. Kurum içi HTTPS ve gerçek Microsoft 365 posta kutusu pilotta denenmeli.
**Senaryo:** Mülakatçı "bugün baştan yapsan?" diyor. → Kayıt başına sürümü ve büyük veri denemesini ilk güne koyardım. İkisi de ancak yüzlerce kayıt birikince görünen sorunlardı.
**Anahtar:** büyük veri, sayfalama yok, pilot
