# Termin Olasılığı proje dosyası

Termin Olasılığı, "proje ne zaman biter?" sorusuna tek tarih yerine olasılıkla cevap verir. Her iş için iyimser, olası ve kötümser süre girilir; araç projeyi 10.000 kez dener. Kaynak: termin-olasiligi `docs/PROJE.md`. Canlı: termin.ysfdurak.com (hesap istemez, proje kendi tarayıcında kalır).

## Bir bakışta

### Termin Olasılığı tek ekranda
**Nerede:** termin.ysfdurak.com → İade sürecinin yeniden tasarımı → Sonuç
**Ne işe yarar:** Plan tarihinin tutma olasılığını ve üç tarih verir: %50, %85 ve %95 ihtimalle bitiş. Yönetime söylenecek olan %85'tir.
**Ekran:** termin/sonuc.webp | İade projesi: planın tutma olasılığı %15, %85 tarihi 3 Mart
termin/sonuc-tel.webp | Aynı sonuç telefonda
**Sayılar:** Deneme = 10.000 tur; Yönetime söylenen = %85 tarihi; Örnek plan = 22 gün, %18 tutar; Test = 88
**Anahtar:** olasılık, %85 tarihi, tek tarih değil

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Planlar en olası süreler toplanarak yapılır ve sürekli gecikir. İki kol bir işte birleşiyorsa o iş uzun süren kolu bekler; toplama bunu görmez. Araç gecikmenin şans değil hesap hatası olduğunu gösterir.
**Senaryo:** Rampaya iki kamyon bekleniyor, ikisi de çoğu gün saatinde gelir. Boşaltma ikisi gelince başlayacaksa neden sık gecikir? → Birinin geç kalması yeter. İki kolun da zamanında bitme ihtimali, tek kolunkinden düşüktür. Buna birleşme yanlılığı denir.
**Anahtar:** en olası süre, birleşen kollar, iyimser plan

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Proje yöneticisi ve ekip lideri tahmin girer. Yönetici tek cümleyi okur: "%85 ihtimalle şu tarihte biter".
**Akış:** İşleri gir ya da Excel yükle → üç süre yaz → öncülleri bağla → sonucu oku → senaryo dene
**Ekran:** termin/isler.webp | İşler tablosu: üç süre, öncüller, sorumlu
**Anahtar:** üç süre, öncül, tek cümle

### Rakiplerden farkı
**Ne işe yarar:** Alışılmış proje planında her işe tek süre yazılır ve tek tarih çıkar. Excel'de rastgele sayı her açılışta değişir. Burada kurulum yoktur, sonuç aynı kalır ve hesabın nasıl yapıldığı ekranda anlatılır.
**Anahtar:** kurulumsuz, sabit sonuç, hesap açık

### Senin koyduğun kurallar
**Ne işe yarar:** Araç yalnız süre ve bağımlılık ister; şirkette olmayan efor ya da kazanç verisi sormaz. Pusula'ya bağlı değildir, Excel ve CSV yeter. Birim iş günüdür.
**Anahtar:** az veri, Excel yeter, iş günü

## Çalışma mantığı

### Bir işin süresi nasıl çekiliyor?
**Nerede:** `src/cekirdek/rastgele.ts`
**Ne işe yarar:** Üç sayıdan bir dağılım kurulur (PERT). Olası süreye yakın değerler sık, uçlar seyrek çıkar. Ortalama = (iyimser + 4 × olası + kötümser) / 6.
**Alternatifler:** Üçgen dağılım: uçlara fazla ağırlık verir. Yalnız ortalama: belirsizliği siler.
**Anahtar:** üç nokta, PERT, uçlar seyrek

### 10.000 tur ne demek?
**Nerede:** `src/cekirdek/simulasyon.ts`
**Ne işe yarar:** Her turda her işe bir süre çekilir ve proje baştan sona hesaplanır. 10.000 bitiş süresi sıraya dizilir; %85'inci sıradaki değer %85 tarihidir.
**Senaryo:** Yönetici "%85 ne demek, yüzde 15 başarısız mı olacağız?" diyor. → Hayır. Bu projeyi 100 kez yapsak 85'inde bu tarihe kadar biterdi. %50 tarihini söylemek ise yazı tura atmaktır.
**Anahtar:** tur, sıralama, yüzde kaçında biter

### Hangi işe odaklanmalı?
**Ne işe yarar:** İki ölçü vardır. Kritiklik: iş turların yüzde kaçında projeyi bekletti. Duyarlılık: iş uzadıkça proje ne kadar uzuyor. Odaklanılacak iş duyarlılığı yüksek olandır.
**Ekran:** termin/riskli-isler.webp | Termini en çok oynatan işler ve klasik hesapla karşılaştırma
**Dikkat:** Her turda kritik olan ama süresi hiç oynamayan işe kaynak eklemek belirsizliği azaltmaz.
**Anahtar:** kritiklik, duyarlılık, nereye kaynak

### Tatiller ve bayramlar
**Nerede:** `src/cekirdek/takvim.ts` → `sayilanResmiTatiller`
**Ne işe yarar:** Hafta sonu kendiliğinden atlanır. Girilmemiş resmî tatil varsa sonuç "1 resmî tatil iş günü sayıldı" der ve "Tatilleri çıkar" düğmesi verir. Bayram tarihleri 2026–2030 için Diyanet takvimindendir.
**Ekran:** termin/tatil-uyari.webp | 28 Aralık'ta başlayan 40 iş günlük proje: 1 Ocak iş günü sayılmış
**Alternatifler:** Tatili sessizce çıkarmak: 1 Ocak'ta çalışan depo da var, karar kullanıcının.
**Dikkat:** Yarım gün arifeler ve vardiya hesaba girmez.
**Anahtar:** sayılan tatil, bayram, kullanıcı karar verir

### Aynı kişi iki işte, aynı risk iki işte
**Ne işe yarar:** Kaynak kısıtı açılırsa aynı sorumlunun işleri sıraya girer. Ortak risk ise "tedarikçi gecikirse" gibi birkaç işi birden geciktiren olaydır; bir kez çekilir, hepsine eklenir.
**Dikkat:** Ayrı ayrı kötümser süre girmek ortak riskin yerini tutmaz: biri kötü çıkarken öbürü iyi çıkar, birbirini dengeler.
**Anahtar:** kaynak kısıtı, ortak risk, dengelenmez

### Neden her seferinde aynı sayı?
**Ne işe yarar:** Rastgele sayılar sabit bir başlangıçtan (tohum) üretilir. Sayfayı yenileyen yönetici farklı tarih görmez. Senaryo denerken iki hesap aynı sayıları kullanır, fark yalnız yaptığın değişiklikten gelir.
**Alternatifler:** Her seferinde yeni rastgelelik: 0,1 günlük iyileşme gürültüde kaybolurdu.
**Anahtar:** tohum, sabit sonuç, senaryo farkı

## Mimari ve teknoloji

### Yapı
**Ne işe yarar:** Hesap TypeScript ile bir kez yazıldı. Tarayıcıda ve Claude kapısında aynı dosyalar çalışır, aynı proje iki yerde aynı tarihi verir. Tarayıcıda hesap arka planda (Web Worker) koşar, sayfa donmaz.
**Alternatifler:** Python: tarayıcıda çalışmazdı, hesap sunucuya taşınırdı ve proje bilgisi dışarı çıkardı.
**Anahtar:** tek hesap, tarayıcıda, arka planda

### Sunucu neden veri saklamıyor?
**Ne işe yarar:** Proje ve Excel dosyası kullanıcının tarayıcısında kalır. Sunucuda veritabanı, yedek ve hesap yoktur.
**Alternatifler:** Hesaplı sürüm: ekip aynı projeyi görürdü, ama parola, yedek ve kişisel veri sorumluluğu gelirdi.
**Dikkat:** Tarayıcı verisi silinirse proje de gider; yedek dosyası indirilmeli.
**Anahtar:** tarayıcıda kalır, hesap yok, yedek indir

## Ürün kararları

### Claude ile kullanım
**Ne işe yarar:** Claude'a "İade projesi 1 Şubat'a yetişir mi?" denir; araç hesaplar, olasılık eğrisi sohbette açılır. "Termini en çok ne oynatıyor?" cevabında işlerin yanında ortak riskler de gelir.
**Dikkat:** Tarihi yapay zekâ tahmin etmez; aynı hesap motoru üretir.
**Anahtar:** aynı motor, eğri sohbette, ortak risk

### Lisans
**Ne işe yarar:** Apache 2.0: herkes ürününde de kullanabilir. Genel bir araç olduğu için amaç yaygınlıktır.
**Alternatifler:** PolyForm Shield: satışı kapatır; sektöre özgü iş uygulamalarında o kullanılıyor.
**Anahtar:** Apache 2.0, yaygınlık

## Kalite

### Söylediği %85 gerçekten %85 mi?
**Ne işe yarar:** Başka bir şirketin 3.867 bitmiş işiyle denendi. Süre aralığı dar girilince (±%20) "%85" denen tarih ancak %57 tuttu. Hesap doğruydu, girilen aralık dardı.
**Senin projelerinde:** Bu yüzden araç dar aralığı uyarır ve biten işlerden kötümser süre için pay önerir. Öneriyle oran %77'ye çıktı.
**Senaryo:** Mülakatçı "tahminler yanlışsa araç neye yarar?" diyor. → Yanlışlığı görünür kılar. Gerçek veride ölçtüm: dar aralık giren kendini kandırıyor, araç bunu ekranda söylüyor.
**Anahtar:** gerçek veri, dar aralık, 57'den 77'ye

### Testler ve sınırlar
**Ne işe yarar:** Hesap, ayrı yazılmış bir Python simülasyonuyla ±0,2 gün içinde tutuyor. 88 test ve bir tarayıcı denemesi var. MS Project listesi de alınır; tek süreden iyimser ve kötümser aralık önerilir, kullanıcı değiştirir.
**Dikkat:** "Devam eden" iş için kalan gün girilemez. Bir kişinin yarım kapasitesi yazılamaz. Bayram listesi 2030'da biter. Gerçek bir şirket projesiyle geri test yapılmadı.
**Anahtar:** iki ayrı hesap, kalan gün yok, 2030
