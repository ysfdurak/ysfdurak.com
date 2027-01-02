# Measure Sieve proje dosyası

Measure Sieve (Ölçü Eleği) iki soruya cevap verir: "Bu Power BI modelinde neyi silebilirim?" (Temizle) ve "Bu model ne yapıyor?" (Belgele). Modeli ve raporu okuyup her öğenin nerede kullanıldığını bir bağımlılık grafiğinde izler. Kaynaklar: measure-sieve `docs/PROJE.md`, `docs/DESKTOP_TEST_PLANI.md`, `mcp/server.mjs`.


## Bir bakışta

### Measure Sieve tek ekranda
**Nerede:** Measure Sieve → dosyayı bırak → Temizle
**Ne işe yarar:** Dosya bırakılınca tek cümlelik sonuç gelir ("16 measure içinden 5 tanesi kullanılmıyor gibi"); altında her öğenin nedeni ve temizlik listesi.
**Ekran:** measure-sieve/sonuc.webp | Sonuç ekranı: tek cümle, durum çubuğu ve temizlik listesi
**Sayılar:** Okunan biçim = 5 (PBIX, PBIT, PBIP-TMSL, PBIP-TMDL, PBIR); Kaynağı bulunan sorgu = 253 / 258 (25 gerçek PBIX); MCP aracı = 9; Bağlayıcı kalıbı = 25
**Anahtar:** tek cümle sonuç, neden, temizlik listesi

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Power BI modelleri zamanla denenmiş ama kullanılmamış measure'larla, hiç görsele girmemiş sütunlarla dolar: model ağırlaşır, yeni gelenin kafası karışır. Rapor devredilirken de "bu sayı nereden geliyor?" sorusunun cevabı kimsede yoktur.
**Anahtar:** kullanılmayan measure ve sütun, ağır model, devir, sayının kaynağı

### Rakiplerden farkı
**Ne işe yarar:** Measure Killer gibi araçlar güçlü ama kurulum ister. Measure Sieve kurulum istemiyor, dosya bilgisayardan çıkmıyor, Türkçe; her sonucun nedenini cümleyle söylüyor, temizlenmiş kopyayı kendisi üretip doğruluyor ve aynı analizi Claude'a MCP olarak açıyor.
**Senaryo:** Mülakatçı "Measure Killer varken neden bu?" diyor. → Kullanıcının kısıtından başla: kurum bilgisayarına program kurulamıyor ve dosya dışarı çıkamıyorsa tarayıcıda yerel çalışan araç tek seçenek. Sonra farkı söyle: neden açıklaması, doğrulanmış temiz kopya, devir belgesi ve MCP. Rakibin olgunluğunu da kabul et.
**Anahtar:** kurulum yok, dosya çıkmaz, Türkçe neden, doğrulanmış kopya, MCP

### Bir ürün, iki mod
**Ne işe yarar:** Temizle ve Belgele aynı dosyada art arda yapılan işler; kodun yaklaşık %70'i (okuyucular, bağımlılık grafiği, rapor kullanımı) ortak.
**Alternatifler:** Ayrı "Power BI Belgeleyici" projesi: kopya kod, iki bakım; portföyde tek derin araç iki ince araçtan güçlü durur.
**Anahtar:** Temizle, Belgele, %70 ortak kod, tek derin araç

## Çalışma mantığı

### Dosyayı açmak: PBIX, PBIT, PBIP
**Nerede:** `web/js/pbix.js`, `web/js/core.js`
**Ne işe yarar:** PBIX bir ZIP; içindeki model Xpress9 ile sıkıştırılmış ikili. Tarayıcıda dört adımda açılıyor (ZIP → Xpress9 → ABF → metadata.sqlitedb). PBIT'te model JSON (TMSL); PBIP'te klasör (TMSL ya da TMDL, rapor için PBIR). Beş biçim aynı rapor için bayt bayt aynı M kodunu verdi.
**Dikkat:** Veri satırları okunmaz, PBIX'e hiç yazılmaz.
**Anahtar:** ZIP, Xpress9, ABF, metadata.sqlitedb, beş biçim

### Bağımlılık grafiği
**Nerede:** `core.js`
**Ne işe yarar:** Her measure ve sütun bir düğüm; "A, B'yi kullanır" bir kenar (formül, KPI, dinamik biçim, sıralama sütunu). Kökler kesin kullanılan yerler: görseller, filtreler, koşullu biçimlendirme, ilişkiler, güvenlik rolleri, hesaplama grupları. Kökten yayılınca ulaşılamayanlar "kullanılmıyor gibi", yalnız kullanılmayanlarca kullanılanlar "zincirleme", yalnız gizli sayfa ya da yer iminde geçenler "kontrol et".
**Senaryo:** "Neden yalnız görsellere bakmıyorsun?" → Görselde olmayan bir measure başka bir measure'ın içinde, koşullu biçimlendirmede ya da güvenlik rolünde kullanılıyor olabilir; silersen o görsel ya da kural bozulur. Grafik bu zinciri yakalar.
**Akış:** Dosyayı aç → modeli ve raporu oku → düğümler ve kenarlar (formül, KPI, sıralama sütunu) → köklerden yay (görsel, filtre, ilişki, güvenlik rolü) → ulaşılamayan: kullanılmıyor gibi, zincirleme, kontrol et
**Ekran:** measure-sieve/liste.webp | Her öğenin durumu ve nedeni: kullanılmıyor gibi, zincirleme, kontrol et
**Anahtar:** düğüm kenar, kökten yayılma, kullanılmıyor gibi, zincirleme, kontrol et

### Neden "kullanılmıyor" değil "kullanılmıyor gibi"?
**Ne işe yarar:** Yüklenmeyen raporlar, Excel pivotları, sayfalandırılmış raporlar ve dışarıdan yazılan DAX sorguları dosyada görünmez. En sık yanlış alarm aynı modeli kullanan başka bir raporun yüklenmemesi; o rapor da eklenince sonuç güncellenir.
**Anahtar:** görünmeyen kullanımlar, diğer raporlar, dürüst etiket

### Silme planı ve temiz kopya
**Nerede:** `removalPlan()`, `teScript()`, `web/js/clean.js`
**Ne işe yarar:** Seçilenler topolojik sırayla dizilir (kullanan önce silinir); bozacak seçim uyarılır. Çıktı: Tabular Editor C# betiği ve veri sütunları için Power Query `Table.RemoveColumns` adımı. PBIT ve PBIP için temizlenmiş kopya üretilir ve aynı okuyucuyla altı denetimden geçer (seçilenler yok, başka öğe kaybolmadı, rapor alanları duruyor, yeni kırık başvuru yok, güvenlik ve çeviri kayıtlarında artık yok, kullanılan hâlâ kullanılıyor).
**Dikkat:** Uygulama dosyayı kendisi değiştirmez: silme geri dönüşü zor bir işlem, son karar ve son tuş kullanıcıda.
**Ekran:** measure-sieve/dogrulama.webp | Temizlenmiş kopya ve doğrulama: altı denetim geçti
**Anahtar:** topolojik sıra, C# betiği, Table.RemoveColumns, altı denetim, son tuş kullanıcıda

### Başka rapor var mı?
**Nerede:** Temizle → Temizlik listesi
**Ne işe yarar:** Kurumda bir modele birkaç rapor bağlanır. Yalnız biri yüklüyse araç hiçbir ölçüyü kendiliğinden seçmez, önce sorar. "Yok, bu kadar" dersen adaylar seçilir; "Rapor ekle" dersen öbür rapor da okunur.
**Dikkat:** 1.4.4'e kadar adaylar baştan işaretliydi ve yeşil kutuda "bozulan bir şey yok" yazıyordu. Cümle yüklenen dosya için doğruydu, kurum için değil.
**Senaryo:** Satış raporunu yükledin, "Eski Hedef" kullanılmıyor görünüyor. Silebilir misin? → Önce aynı modele bağlı öbür raporları ekle. Bütçe raporu o ölçüyü kullanıyorsa sildiğin gün o rapor bozulur.
**Ekran:** measure-sieve/baska-rapor.webp | Tek rapor yüklü: adaylar seçilmemiş, önce soru soruluyor
**Anahtar:** tek rapor yetmez, önce soru, sonra seçim

### Sayısal doğrulama: Desktop köprüsü
**Nerede:** `mcp/desktop.mjs`, `mcp/desktop.ps1`
**Ne işe yarar:** Yapısal doğrulama "bir şey kırılmadı" der ama rakamı görmez; tarayıcıda veri motoru yok. MCP sunucusu açık Power BI Desktop'ın motoruna bağlanır, her görsel için `SUMMARIZECOLUMNS` sorgusu (en fazla 500 satır) kurar, temizlikten önce ve sonra çalıştırıp satır satır karşılaştırır. Yalnız `EVALUATE` gönderilir; model değişmez.
**Anahtar:** yapısal ve sayısal, Desktop motoru, EVALUATE, önce sonra karşılaştırma

### Belgele: soyağacı ve devir belgesi
**Nerede:** `lineage.js`, `explain.js`, `diagram.js`, `docgen.js`
**Ne işe yarar:** Aynı grafik ters yönde: bir sayının hangi kaynaktan geldiğini gösterir. M kodu çalıştırılmadan metin olarak okunup 25 bağlayıcı kalıbıyla kaynak bulunur; DAX küçük bir ayrıştırıcıyla cümleye çevrilir (tanınmayan formül hiç açıklanmaz); devir belgesi Markdown ya da betiksiz HTML olarak üretilir.
**Senin projelerinde:** 25 gerçek PBIX'te 258 sorgunun 253'ünün kaynağı bulundu.
**Ekran:** measure-sieve/belgele-soyagaci.webp | Soyağacı: bir sayının kaynaktan görsele yolu
measure-sieve/belgele-iliskiler.webp | İlişki diyagramı ve devir belgesi
**Anahtar:** ters yön, 25 bağlayıcı, emin değilse açıklama yok, betiksiz HTML

## Mimari kararları

### Neden tarayıcıda, sunucusuz?
**Ne işe yarar:** Power BI dosyası kurumun verisini ve iş mantığını taşır; sunucuya gitmemesi en güçlü güvence. Kurulum gerekmediği için kurum bilgisayarında da açılır; bakım ve barındırma maliyeti yok.
**Alternatifler:** Sunucuda analiz (dosya dışarı çıkar), masaüstü uygulaması (kurulum izni gerekir), Power BI Service API (lisans ve yetki gerekir).
**Anahtar:** dosya cihazda, kurulum yok, maliyet yok

### Neden yapay zekâsız, kural tabanlı açıklama?
**Ne işe yarar:** Birinci ilke: sunucu ve API yok, veri cihazdan çıkmaz. Kural tabanlı açıklama her seferinde aynı ve emin olunmayan formül açıklanmıyor; yanlış açıklama hiç açıklamadan kötü.
**Alternatifler:** API ile dil modeli açıklaması: maliyet ve gizlilik; MCP sayesinde isteyen kullanıcı modeli kendi Claude'unda zaten kullanabiliyor.
**Anahtar:** veri çıkmaz, tutarlı, yanlıştansa yok, MCP ile isteğe bağlı

### Neden dış kütüphane yok?
**Ne işe yarar:** Sitenin "dış bağımlılık yok" ilkesi ve sıkı CSP; 40 tabloya kadar basit diyagram yerleşimi yeterli. Devir belgesi e-postayla dolaşacağı için açıldığında hiçbir şey çalışmamalı, hiçbir yere bağlanmamalı.
**Alternatifler:** Graphviz/D3 (ağır, CSP istisnası), PDF kütüphanesi (ağır), Word çıktısı (sonraki sürüm).
**Anahtar:** bağımlılık yok, CSP, betiksiz belge

### MCP: neden stdio ve izinli klasör?
**Ne işe yarar:** Araçlar kullanıcının bilgisayarındaki dosyaları ve açık Desktop'ı okuyor; sunucu yerelde stdio ile çalışıyor ve yalnız başlatırken verilen klasörleri görüyor. Araçlardan biri devir belgesini diske yazıyor ama var olan dosyanın üzerine yazmıyor.
**Anahtar:** yerel stdio, izinli klasör, üzerine yazmaz

### Açık modelden silme: neden önce deniyor?
**Ne işe yarar:** Kullanıcı gereksizi bulmakta değil, silmekte çekinir. Program silmeyi motorda geçici bir işlem (transaction) içinde yapar, raporun sorgularını silmeden önce ve sonra kayıtlı süzgeçleriyle çalıştırır. Bir sayı bile değişirse işlem geri alınır. Aynıysa kesinleşir ve tek sayfalık özet verir. Silmeden önce rapor dosyasının kopyası alınır; kopya alınamazsa silme başlamaz.
**Alternatifler:** Yalnız bağımlılık listesine güvenmek (okuyucunun kaçırdığı kullanım görülmez), silip kullanıcıya baktırmak (bütün sayfaları elle gezmek gerekir).
**Dikkat:** Ölçü pencereden geri alınır, sütun alınmaz. Sütun, Power Query'ye eklenen adım silinip sorgu uygulanınca geri gelir. Modeli kullanan ama elde olmayan rapor bu karşılaştırmada yoktur.
**Anahtar:** transaction, önce-sonra karşılaştırma, rapor süzgeçleri, yedek

### Önce gizle, sonra karar ver
**Ne işe yarar:** Modeli başkaları da kullanıyorsa "kullanılmıyor" sonucu kesin olmayabilir. Öğe gizlenir, tarihi modelin içine not edilir. Yalın çalışmadaki kırmızı etiket gibi: bir süre kimse aramazsa silinir. Kararı kullanıcı verir, program kendiliğinden silmez.
**Anahtar:** kırmızı etiket, gizleme, modeldeki not (annotation)

### Adım adım sınama: neden sorgu üretiyor, modele bağlanmıyor?
**Ne işe yarar:** Bir ölçünün ara değeri dışarıdan okunamaz. Program her değişkeni, payı ve paydayı, yalnız o sorguda yaşayan ayrı bir ölçü (`DEFINE MEASURE`) olarak yazar; CALCULATE süzgeçlerini sırayla çıkarır. Hangisi çıkınca değer geliyorsa boşluğu o süzgeç yapıyordur. Sorgu Power BI Desktop'ın sorgu görünümünde çalışır, model değişmez.
**Alternatifler:** Modele canlı bağlanan hata ayıklayıcı (kurulum ve yetki ister, tarayıcıda çalışmaz), modele geçici ölçü eklemek (silinmesi unutulursa modelde kalır).
**Anahtar:** DEFINE MEASURE, yalnız o sorguda, süzgeci tek tek çıkar, model değişmez

## Kalite

### Testler ve Windows testi
**Ne işe yarar:** Birim testleri (örnek rapor, çok modelli PBIP, TMDL, PBIX, DAX okuyucu, silme sırası, MCP protokolü, soyağacı, 20 measure'lık açıklama doğruluk seti) CI'da; Desktop testi Windows'ta zamanlanmış görevle oturum açılışında bir kez çalışıp raporu açıyor.
**Senin projelerinde:** Windows testinden (1.2.1) üç ders: iki ekran "görsel"i farklı sayıyordu (çözüm sayıyı değil farkı adlandırmak); başlıksız iki kart aynı anahtarla birleşiyordu (doğrusu rapordaki benzersiz ad); tarayıcının dosya seçicisi klasör yolu vermediği için PBIP eşlenemiyordu (yarım okumak yerine kullanıcıya söylemek). Köprü veriyi Türkçe adlar bozulmasın diye konsol yerine UTF-8 geçici dosyalarla taşıyor.
**Anahtar:** birim testleri CI, Desktop testi Windows, benzersiz anahtar, farkı adlandır

### Sınırlar
**Ne işe yarar:** PBIX'e yazılmaz (temiz kopya PBIT ve PBIP için); sayısal doğrulama yalnız Windows'ta Desktop açıkken; veri sütunu yalnız Desktop penceresinden silinir (sitede Power Query adımı üretilir); Q&A önerileri izlenmez; rol üyeleri dosyada değil Service'te, "üyesi olmayan rol" denetimi ancak Service API ile.
**Anahtar:** PBIX'e yazılmaz, Windows Desktop, Service API

### Gerçek veriyle sınama
**Ne işe yarar:** Microsoft'un 59 örnek Power BI dosyasında 922 ölçü tarandı. "Kullanılmıyor" denen 1.923 ölçü ve sütun raporun ham içeriğinde ayrıca arandı, hiçbiri yanlış çıkmadı.
**Dikkat:** Yanlış alarm olmaması, kaçırılan olmadığını göstermez; araç silme kararını sana bırakır.
**Sayılar:** 59 dosya; 922 ölçü; 1.923 aday; 0 yanlış
**Anahtar:** Microsoft örnekleri, yanlış alarm, kullanılmayan ölçü
