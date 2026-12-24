# Kıyas proje dosyası

Kıyas, aynı raporun iki sürümünü satır satır eşleştirir ve "toplam neden tutmuyor?" sorusunu tek cümleyle cevaplar. İkinci ekranı, dört ve daha çok ayda kendi seyrinden kopan kalemleri bulur. Kaynaklar: kiyas `docs/PROJE.md`, `docs/GERCEK_DOSYA_TESTLERI.md`. Canlı: kiyas.ysfdurak.com.

## Bir bakışta

### Kıyas tek ekranda
**Nerede:** kiyas.ysfdurak.com → iki dosyayı bırak
**Ne işe yarar:** Üstte tek cümle: toplam neydi, ne oldu, fark nereden geldi. Altında kaç satırın değiştiği ve eski toplamdan yeni toplama giden köprü.
**Ekran:** kiyas/ozet.webp | Özet cümlesi, 12 değişen, 3 yeni, 2 kalkan satır ve toplam köprüsü
**Sayılar:** Dosya biçimi = 3 (xlsx, xls, csv); Birim testi = 155; MCP aracı = 5; Dosya sınırı = 200 MB
**Anahtar:** tek cümle, köprü, değişen eklenen kalkan

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Ay sonunda rapor yeniden gelir, toplam geçen aydan farklıdır ve kimse nedenini bir bakışta söyleyemez. Excel'de formülle bulunur ama her rapor için yeniden kurulur.
**Akış:** Eski dosya → yeni dosya → araç anahtarı önerir → özet cümlesi → değişen satırlar → farklar Excel'i
**Anahtar:** toplam farkı, her ay yeniden, elle formül

### Rakiplerden farkı
**Ne işe yarar:** Microsoft'un Spreadsheet Compare aracı hücreyi yerine göre karşılaştırır ve yalnız kurumsal Microsoft 365 ile gelir. Kıyas satırı kimliğinden tanır, farkı kaynaklarına böler, kurulum istemez.
**Senaryo:** Mülakatçı "Excel'de XLOOKUP ile yapılmaz mı?" diyor. → Yapılır, bir kez. Kıyas'ın kazandırdığı üç şey var: anahtarı kendisi önerir, fark kuruşu kuruşuna kapanır, ayar kaydedilip gelecek ay tekrar kullanılır.
**Anahtar:** satır kimliği, kapanan köprü, kayıtlı ayar

### Değişen satırlar listesi
**Nerede:** Özetin altındaki sekmeler
**Ne işe yarar:** Her değişen satırda eski değer, yeni değer ve fark yan yana durur. Satırın iki dosyadaki numarası yazar; Excel'de o satıra doğrudan gidersin. Filtre yalnız bu listeyi daraltır, özet hep bütün dosyayı anlatır.
**Ekran:** kiyas/degisenler.webp | Değişenler: eski değer üstü çizili, yeni değer boyalı, altında satır numarası
**Anahtar:** eski yeni fark, satır numarası, filtre özeti değiştirmez

### Senin koyduğun kurallar
**Ne işe yarar:** Üç karar kayıtlı. Birbirini götüren artış ve azalış ayrı yazılır. "001" ile "1" ayrı kayıt sayılır, tek tıkla eşlenir. "1,250" iki anlamlıysa öbür dosyaya bakılır, yine belirsizse sorulur.
**Senaryo:** Bir depoda gider 50.000 arttı, ötekinde 50.000 azaldı. Ne görürsün? → Net fark 0'dır ama Kıyas iki rakamı da yazar. Yalnız neti gösteren rapor "bir şey olmamış" derdi.
**Anahtar:** artış azalış ayrı, baştaki sıfır, belirsizse sor

## Çalışma mantığı

### Anahtar: satırın sicil numarası
**Nerede:** Karşılaştırma ayarları; `core.js` → `guessKey`
**Ne işe yarar:** Araç iki dosyada da satırı tek başına tanıtan sütunu arar. Bulamazsa ikili ve üçlü dener ("Depo + Gün"). Sıra numarası seçilmez, çünkü araya satır girince kayar. Tutar da seçilmez, çünkü değişince satır tanınmaz olur.
**Ekran:** kiyas/ayarlar.webp | Ayarlar: anahtar işaretli, "Tutar" ile "Tutar (TL)" benzerlikten eşlenmiş
**Anahtar:** tek olan sütun, sıra numarası olmaz, tutar olmaz

### Köprü neden hep kapanır?
**Ne işe yarar:** Eski toplam + yeni satırlar ± değişenler − kalkanlar = yeni toplam. Araç yalnız "değişti" dediği satırları değil, eşleşen bütün satırların farkını toplar. Toleransın altında kalan küçük farklar da ayrı adım olarak yazılır.
**Senin projelerinde:** 1.000 rastgele dosya çiftinde sınanıyor.
**Anahtar:** eşleşen bütün satırlar, tolerans ayrı adım

### Bu sütun toplanır mı?
**Nerede:** `core.js` → `measureKinds`
**Ne işe yarar:** Birim fiyatların toplamı anlamsızdır. Araç önce hesaba bakar (miktar × fiyat = tutar), sonra dosyanın kendi toplam satırına, en son sütun adına. Kanıt bulamazsa toplam yazmaz, sana sorar.
**Alternatifler:** İlk sayı sütununu toplamak: ilk denemede "birim maliyet toplamı" gibi anlamsız bir cümle çıkmıştı.
**Anahtar:** hesap, toplam satırı, ad, kanıt yoksa sor

### Aylar: ne sıçradı?
**Nerede:** Üstteki "Aylar: ne sıçradı?" düğmesi; `sicrama.js`
**Ne işe yarar:** Her kalem kendi geçmişiyle ölçülür. Her ay %20 oynayan kalemin %25 artması olağandır; her ay %3 artanınki değildir. Zam ayındaki ortak artış önce çıkarılır. 10 kat fark varsa virgül hatası olabilir diye uyarır.
**Dikkat:** En az dört ay ister. Üç ayda iki değişim olur; birine bakıp öbürüne "olağan dışı" denemez.
**Senaryo:** Ocakta bütün fiyatlar %13 arttı. Hepsi listeye girer mi? → Girmez. Ortak artış tek cümleyle söylenir, listede ondan fazla sıçrayanlar kalır.
**Ekran:** kiyas/aylar.webp | Altı ay, üç kalem seyrinden kopmuş; ocaktaki ortak artış ayrıca yazılmış
**Anahtar:** kendi geçmişi, ortak artış, en az dört ay, virgül hatası

### Büyük dosyada bekleme
**Ne işe yarar:** 300.000 satırlık iki dosyanın hesabı yarım dakikayı bulabilir. Bu sürede eski sonuç gizlenir, kaç satırın karşılaştırıldığı yazar ve Vazgeç düğmesi çıkar.
**Dikkat:** 0.6.2'ye kadar yeni dosyanın adı altında eski dosyanın sonucu duruyordu. Küçük örnekte hesap bir anda bittiği için kimse fark etmemişti.
**Ekran:** kiyas/bekleme.webp | 599.942 satır karşılaştırılırken eski sonuç yok, Vazgeç var
**Anahtar:** eski sonuç görünmez, satır sayısı, Vazgeç

## Mimari ve teknoloji

### Neden sunucu yok?
**Ne işe yarar:** Maliyet raporu kurumun dışarı çıkmaması gereken verisidir. Dosya tarayıcıda okunur, hesap orada yapılır. Bin kişi aynı anda kullansa da yük onların bilgisayarında kalır.
**Alternatifler:** VPS'te hesap (dosya dışarı çıkar), Excel eklentisi (kurulum izni ister).
**Anahtar:** dosya çıkmaz, bakım yok, yük kullanıcıda

### Hesabı arka planda yapmak
**Nerede:** `web/js/worker.js`
**Ne işe yarar:** Sayfanın tek çalışanı hem düğmelere bakıp hem hesap yaparsa ekran donar. Worker, arka planda hesap yapan ikinci çalışandır.
**Alternatifler:** Hesabı sayfanın kendisine yaptırmak: küçük dosyada fark edilmez, büyükte sayfa kilitlenir.
**Anahtar:** ikinci çalışan, ekran donmaz

### Excel'i kendimiz okuyup yazmak
**Nerede:** `read.js`, `export.js`
**Ne işe yarar:** .xlsx aslında bir zip dosyasıdır; içinden yalnız değerler okunur. Çıktıda yazılar yazı hücresi olarak durur, `=` ile başlayan bir değer formül gibi çalışmaz.
**Alternatifler:** Hazır SheetJS paketi: npm'deki sürümünde bilinen açık vardı. Eski .xls için düzeltilmiş sürümü, yalnız gerektiğinde yüklenir.
**Anahtar:** zip, yalnız değer, formül çalışmaz, .xls gerektiğinde

## Ürün kararları

### Renkler neden mavi ve turuncu?
**Ne işe yarar:** Gider artışı kötüdür, satış artışı iyidir; dosya hangisi olduğunu söylemez. Yeşil ve kırmızı kullanılsaydı araç bilmediği bir yargıyı vermiş olurdu.
**Anahtar:** iyi kötü demez, tarafsız renk

### Telefon ve Claude
**Ne işe yarar:** Telefonda özet cümlesi önce gelir, köprü yana kayar. Claude'a "Şubat ve Mart raporunu karşılaştır" demek için aynı hesap bilgisayarında bir MCP sunucusu olarak çalışır; yalnız izin verdiğin klasörü okur.
**Ekran:** kiyas/telefon.webp | Telefonda özet cümlesi ve yana kayan köprü
**Anahtar:** özet önce, MCP yerelde, izinli klasör

## Kalite

### Gerçek dosyayla sınama
**Ne işe yarar:** 76 test yeşilken 11 gerçek dosya çiftinin sekizi yanlış ya da anlamsız çıktı: başlık bulunamıyor, sıra numarası anahtar seçiliyordu. Düzeltmelerden sonra 287 gerçek iş kitabında bilinen değişiklik hepsinde bulundu.
**Senaryo:** Mülakatçı "testlerin yeşilmiş, neden güvenmedin?" diyor. → Test verisini de biz üretmiştik; aynı yanlış varsayım iki yerde birden vardı. Kendi dışından gelen veri olmadan yeşil test az şey söyler.
**Sayılar:** Gerçek dosya çifti = 11; İş kitabı = 287; Bulunan sıçrama = 825 / 826
**Anahtar:** kendi ürettiğin veri, gerçek dosya, ayrı hesap

### Sınırlar
**Ne işe yarar:** Hücre rengi ve biçimi karşılaştırılmaz, şifreli dosya açılmaz. Kod yazımı iki sürümde değişmişse satırlar kendiliğinden eşleşmez. Çok büyük dosyada sınır tarayıcının belleğidir. Beklerken yüzde yazmaz, yalnız satır sayısı yazar.
**Anahtar:** biçim yok, şifreli yok, bellek
