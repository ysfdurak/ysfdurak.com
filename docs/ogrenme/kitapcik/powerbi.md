# Power BI dosyaları el kitabı

Measure Sieve, Sorgu Haritası ve Kesit Power BI'ın arkasında aynı bilgi var: bir Power BI dosyasının içinde ne durur, Power BI Desktop açıkken arkada ne çalışır, dışarıdan nasıl okunur. Kaynaklar: measure-sieve `docs/PROJE_REHBERI.md`, `docs/DESKTOP_TEST_PLANI.md`, `mcp/desktop.ps1`, `mcp/desktop-tom.ps1`.

## Sıfırdan: Power BI'ın mantığı

### Dört katman: veri al, modelle, hesapla, göster
**Ne işe yarar:** Power BI'da her iş dört katmandan birinde yapılır; bir sorunun hangi katmanda olduğunu bilmek çözümün yarısıdır.
**Akış:** Power Query (M): kaynaktan veri al, temizle, dönüştür → Model: tablolar ve aralarındaki ilişkiler → DAX: ölçüler ve hesaplamalar → Rapor: görseller, süzgeçler, sayfalar → Power BI Service: yayın, paylaşım, zamanlanmış yenileme
**Karşılaştırma:** Power Query: satır ve sütun hazırlığı; yenilemede bir kez çalışır
DAX: toplama ve oran; görsel her değiştiğinde çalışır
Görsel: sunum; hesap içermemeli
**Anahtar:** Power Query hazırlık, model ilişki, DAX hesap, rapor gösterim

### Yıldız şema: olgu ve boyut tabloları
**Ne işe yarar:** Olgu (fact) tablosu olayları tutar: her satış, her sevkiyat, her çağrı; çok satırlı, sayısal. Boyut (dimension) tabloları olayı tarif eder: tarih, ürün, depo, kişi. Boyutlar olguya birden çoka ilişkiyle bağlanır; şekil yıldızı andırır. Power BI'ın motoru bu yapı için iyileştirilmiştir.
**Ağaç:** Satış (olgu)
- Tarih (boyut): yıl, ay, hafta, iş günü
- Ürün (boyut): kategori, marka
- Depo (boyut): bölge, şehir
- Müşteri (boyut): segment
**Dikkat:** Her şeyi tek büyük tabloda toplamak (düz tablo) başta kolay görünür; ölçüler karmaşıklaşır, model büyür. Ayrı bir tarih tablosu her zaman olmalı ve "tarih tablosu olarak işaretle" yapılmalı.
**Anahtar:** olgu olay, boyut tarif, bire çok, tarih tablosu

### Ölçü mü, hesaplanmış sütun mu?
**Ne işe yarar:** Hesaplanmış sütun her satır için bir kez hesaplanır ve modelde saklanır (yer kaplar). Ölçü saklanmaz; görselin o anki süzgecine göre her seferinde hesaplanır. Toplam, oran, yüzde, yıl karşılaştırması gibi her şey ölçü olarak yazılır.
**Nasıl:**
```dax
-- Ölçü
Toplam Satış = SUM ( Satis[Tutar] )
Geçen Yıl = CALCULATE ( [Toplam Satış], SAMEPERIODLASTYEAR ( 'Tarih'[Tarih] ) )
Büyüme % = DIVIDE ( [Toplam Satış] - [Geçen Yıl], [Geçen Yıl] )
-- Hesaplanmış sütun (satır başına)
Satis[Marj] = Satis[Tutar] - Satis[Maliyet]
```
**Karşılaştırma:** Ölçü: süzgece göre anlık; yer kaplamaz; toplam ve oran
Hesaplanmış sütun: satır başına bir kez; yer kaplar; süzgeç ya da dilim olarak kullanılacaksa
Power Query sütunu: kaynağa yakın; tercih edilen yer, mümkünse sütunu burada yap
**Anahtar:** ölçü anlık, sütun saklanır, DIVIDE, önce Power Query

### Süzgeç bağlamı (filter context)
**Ne işe yarar:** DAX'ı anlamanın anahtarı: aynı ölçü bir tabloda her hücrede farklı sonuç verir, çünkü her hücrenin kendi süzgeçleri vardır (satırdaki ay, sütundaki depo, sayfadaki dilimleyici). CALCULATE bu süzgeçleri değiştirmenin yoludur.
**Senaryo:** "Toplam Satış" her satırda doğru ama "Tüm depolar içindeki pay %" ölçüsü hep %100 çıkıyor. Neden? → Payda da aynı depo süzgeciyle hesaplanıyor. Payda `CALCULATE([Toplam Satış], ALL(Depo))` olmalı: depo süzgecini kaldırır.
**Anahtar:** her hücrenin süzgeci, CALCULATE değiştirir, ALL kaldırır

### Desktop, Service ve yenileme
**Ne işe yarar:** Power BI Desktop raporun yapıldığı ücretsiz Windows programıdır. Power BI Service (app.powerbi.com) yayın ve paylaşım yeridir; paylaşmak için genelde Pro ya da Premium lisans gerekir. Şirket içindeki bir kaynağa (SQL Server, ağ klasörü) Service'in ulaşması için veri ağ geçidi (gateway) kurulur; zamanlanmış yenileme onun üzerinden çalışır.
**Akış:** Desktop'ta rapor → Yayımla → Service'te çalışma alanı → anlam modeli (semantic model) ve rapor → ağ geçidi ile zamanlanmış yenileme → uygulama (app) ya da paylaşımla kullanıcılara
**Anahtar:** Desktop yapım, Service paylaşım, Pro lisans, gateway, semantic model

## Dosya biçimleri

### PBIX
**Nerede:** Power BI Desktop'ın varsayılan kayıt biçimi
**Ne işe yarar:** ZIP dosyası. İçinde `DataModel` (veriyle birlikte Xpress9 ile sıkıştırılmış ikili model) ve `Report/Layout` (rapor) var.
**Senin projelerinde:** Measure Sieve PBIX'in modelini tarayıcıda açıyor (Xpress9 → ABF → metadata.sqlitedb) ama veri satırlarını okumuyor ve PBIX'e hiç yazmıyor.
**Karşılaştırma:** PBIX: ZIP; model ikili ve veriyle; tek dosya
PBIT: şablon; verisiz; model JSON (TMSL)
PBIP-TMSL: klasör; model tek model.bim; Git'e uygun
PBIP-TMDL: klasör; her tablo ayrı metin dosyası; Git farkı okunur
**Anahtar:** ZIP, DataModel, Xpress9, veri dahil

### PBIT (şablon)
**Nerede:** Dosya → Dışarı aktar → Power BI şablonu
**Ne işe yarar:** Verisiz PBIX. Model `DataModelSchema` adlı JSON'da (TMSL biçimi); parametre değerleri bilerek boşaltılır.
**Senin projelerinde:** Measure Sieve temizlenmiş kopyayı PBIT için üretiyor; dosyayı aynı kodlamayla (UTF-16) geri yazıyor ve `SecurityBindings` dosyasını çıkarıyor.
**Anahtar:** verisiz, DataModelSchema, UTF-16, parametre

### PBIP (proje klasörü)
**Nerede:** Dosya → Farklı kaydet → Power BI projesi (.pbip); gerekirse Seçenekler → Önizleme özellikleri
**Ne işe yarar:** Raporu tek dosya yerine klasör olarak kaydeder: `X.SemanticModel/` (model) ve `X.Report/` (rapor). `definition.pbir` raporun hangi modele bağlı olduğunu yazar. Git ile sürümlemeye uygun.
**Senin projelerinde:** Kesit Power BI'ın Desktop çalışma paketi (Anadolu Market) PBIP; Measure Sieve temizlenmiş kopyayı PBIP için de üretiyor. Tarayıcıda klasör seçilmeden tek tek dosya seçilirse rapor-model eşleşmesi kurulamıyor; araç bunu uyarıyla söylüyor.
**Anahtar:** klasör, SemanticModel, definition.pbir, Git

### TMSL, TMDL ve PBIR
**Nerede:** PBIP klasörünün içi
**Ne işe yarar:** TMSL modeli tek büyük JSON'da (`model.bim`) yazar. TMDL modeli girintili metin dosyalarına böler, her tablo bir dosya; açıklamalar nesnenin üstündeki `///` satırlarıdır. PBIR raporun yeni biçimi: her sayfa ve görsel ayrı `visual.json`.
**Senin projelerinde:** Measure Sieve beşini de okuyor; aynı rapor PBIX, PBIT, PBIP-TMSL, PBIP-TMDL ve PBIR'da bayt bayt aynı M kodunu verdi.
**Anahtar:** model.bim, her tablo, ///, visual.json

## Desktop açıkken arkada ne var

### Yerel Analysis Services motoru ve portu
**Nerede:** `%LOCALAPPDATA%\Microsoft\Power BI Desktop\AnalysisServicesWorkspaces\<klasör>\Data\msmdsrv.port.txt`
**Ne işe yarar:** Desktop her açılışta bilgisayarda küçük bir Analysis Services sunucusu (msmdsrv) başlatır ve rastgele bir port seçer. Dış araçlar (DAX Studio, Tabular Editor, Measure Sieve) bu porta `localhost:<port>` ile bağlanır.
**Senin projelerinde:** Measure Sieve portu bu dosyadan buluyor; Store sürümünde kök klasör farklı.
**Senaryo:** Measure Sieve "Desktop bulunamadı" diyor ama Desktop açık. Neye bakarsın? → Dosyanın Desktop'ta gerçekten açık olduğuna (model yüklenmeden port dosyası oluşmaz) ve Store sürümü kullanıyorsan onun klasörünün aranıp aranmadığına; msmdsrv.port.txt'yi elle bulup portu görebilirsin.
**Akış:** Power BI Desktop dosyayı açar → arkada msmdsrv (Analysis Services) başlar → rastgele port seçer ve msmdsrv.port.txt'ye yazar → dış araç (DAX Studio, Tabular Editor, Measure Sieve) localhost:port'a bağlanır → ADOMD ile sorgu, TOM ile model
**Anahtar:** msmdsrv.port.txt, rastgele port, localhost, dış araç

### ADOMD ve TOM
**Nerede:** Desktop klasöründeki `Microsoft.PowerBI.AdomdClient.dll` ve `Microsoft.PowerBI.Tabular.dll`
**Ne işe yarar:** ADOMD sorgu çalıştırıp sonuç okur. TOM (Tabular Object Model) modelin nesnelerini (tablo, measure, ilişki) okur ve değiştirir.
**Senin projelerinde:** `desktop.ps1` ADOMD ile yalnız `EVALUATE` gönderir, modele dokunmaz. `desktop-tom.ps1` yalnız otomatik testte bellekteki modelden measure siler ve kaydetmez.
**Anahtar:** ADOMD, TOM, okur|sorgu, değiştirir

### DAX sorgusu: EVALUATE, SUMMARIZECOLUMNS, TOPN
**Nerede:** DAX sorgu görünümü (Desktop), DAX Studio ya da ADOMD
**Ne işe yarar:** Measure formülü değil, tablo döndüren sorgu. `EVALUATE` ile başlar. `SUMMARIZECOLUMNS` sütunlara göre gruplayıp measure hesaplar; `TOPN(500, ...)` en fazla 500 satır alır; `ROW("v", [Measure])` tek değer.
**Senin projelerinde:** Measure Sieve sayısal doğrulamada her görsel için `EVALUATE TOPN(500, SUMMARIZECOLUMNS(...)) ORDER BY ...` kurup temizlikten önce ve sonra karşılaştırıyor. Kesit Power BI'da INFO.VIEW.MEASURES gibi INFO işlevleri de denendi.
**Anahtar:** EVALUATE, SUMMARIZECOLUMNS, TOPN, 500

### Tabular Editor ve dış araçlar
**Nerede:** Desktop → Dış Araçlar (External Tools) şeridi
**Ne işe yarar:** Desktop'a bağlanıp modeli toplu düzenleyen araç. C# betiğiyle çok sayıda measure'ı tek seferde silebilir ya da değiştirebilir. Haziran 2025'ten beri Desktop dış araçların tablo ve sütun silmesine de izin veriyor.
**Senin projelerinde:** Measure Sieve PBIX'e yazmadığı için silme betiğini Tabular Editor C# betiği olarak veriyor; veri sütunları için Power Query'de `Table.RemoveColumns` adımı.
**Anahtar:** Tabular Editor, C# betiği, Dış Araçlar, Table.RemoveColumns

### Power Query (M) ve kaynaklar
**Nerede:** Desktop → Veri dönüştür (Power Query düzenleyicisi); dosyada her tablonun bölümü (partition)
**Ne işe yarar:** Verinin nereden geldiğini ve nasıl dönüştürüldüğünü yazan M dili. Her adım bir öncekini okur; parametreler (`Sunucu` gibi) sorgulardan ayrı tutulur.
**Senin projelerinde:** Measure Sieve Belgele modu M kodunu çalıştırmadan metin olarak okuyup 25 bağlayıcı kalıbıyla kaynağı buluyor (Excel, CSV, SQL, SharePoint, web, klasör). 25 gerçek PBIX'te 258 sorgunun 253'ünün kaynağı bulundu.
**Anahtar:** M, adım, parametre, bağlayıcı

### Gizli sayfa, araç ipucu, yer imi
**Nerede:** Rapor sayfası sağ tık → Sayfayı gizle; sayfa ayarlarında araç ipucu; Görünüm → Yer imleri
**Ne işe yarar:** Gizli sayfa ya detay/araç ipucu sayfasıdır ya da unutulmuş taslaktır. Yer imi bir görünüm durumunu kaydeder.
**Senin projelerinde:** Measure Sieve araç ipucu ve detay sayfalarını tanıyıp "kullanılıyor" sayıyor; yalnız gizli sayfada ya da yer iminde geçen öğeyi "Kontrol et" diye işaretliyor, kararı kullanıcıya bırakıyor.
**Anahtar:** araç ipucu, gizli sayfa, yer imi, Kontrol et

### Güvenlik rolleri (RLS, OLS)
**Nerede:** Modelleme → Rolleri yönet
**Ne işe yarar:** RLS satırları kullanıcıya göre süzer, OLS tablo ya da sütunu gizler. Rol üyeleri dosyada değil Power BI Service'te atanır.
**Senin projelerinde:** Measure Sieve 1.3.0 rol denetimi dört durumu bildiriyor: boş rol, her zaman doğru filtre, ilişkisiz tabloya filtre, Read dışı izin. Etkisiz rol paylaşımda sessiz veri sızıntısı demek.
**Anahtar:** RLS, OLS, Service, boş rol

## Bizde gerçekte ne var: Store Sales denemesi (Aralık 2026)

Microsoft'un örnek dosyası Store Sales'in .pbix ve PBIP biçimleri, 7 Aralık 2026'da Sorgu Haritası ve Measure Sieve ile tarandı. Gerçek bir dosyanın neler öğrettiğini gösterir.

### Modelin boyu
**Nerede:** Store Sales.pbix · Store Sales.SemanticModel/definition/tables/*.tmdl
**Ne işe yarar:** Aracın raporundaki ilk satırlar modelin ne kadar büyük olduğunu ve neyin kullanılmadığını söyler.
**Sayılar:** Tablo = 7; Ölçü = 32; Görsel = 14; İlişki = 5; Kullanılmayan ölçü = 18; Kullanılmayan sütun = 31
**Dikkat:** 32 ölçünün 18'i raporda hiçbir görselde kullanılmıyor. Örnek dosyada bu doğal; kendi raporunda böyle bir oran, modeli sadeleştirme fırsatıdır. Silmeden önce ölçünün başka ölçülerin içinde kullanılıp kullanılmadığına bak (Measure Sieve bunu soy ağacında gösterir).
**Anahtar:** kullanılmayan ölçü, soy ağacı, sadeleştirme

### Tablo adı yazılmamış sütun: [Sütun] mu, 'Tablo'[Sütun] mu?
**Nerede:** Store tablosundaki ölçü: `AVERAGE([SellingAreaSize])`
**Ne işe yarar:** DAX'ta köşeli parantezli bir ad hem ölçü hem sütun olabilir. Tablo adı yazılmamış sütunu Power BI ölçünün kendi tablosunda arar; ölçü çalışır. Ama ölçü başka tabloya taşınırsa ya da aynı adda bir ölçü eklenirse anlamı değişir ve okuyan kişi ikisini ayırt edemez.
**Nasıl:**
```
Doğru alışkanlık:  ölçü  → [Toplam Satış]          (tablo adı yok)
                   sütun → 'Store'[SellingAreaSize] (tablo adıyla)
```
**Senin projelerinde:** Sorgu Haritası 0.7.1 bu yazımı "modelde olmayan alan" sanıp 13 yanlış yüksek bulgu verdi; 0.7.2'de düzeltildi ve yerine bilgi düzeyinde "tablo adını yazın" önerisi geldi.
**Anahtar:** tablo adsız sütun, ölçünün tablosu, 'Tablo'[Sütun], yaygın kural

### İki araç birbirini doğrular
**Nerede:** Sorgu Haritası (VS Code ve komut satırı) · Measure Sieve
**Ne işe yarar:** Sorgu Haritası'nın Power BI okuyucusu Measure Sieve ile ortak koddur. Aynı dosyayı iki farklı yoldan tarayıp sayıları karşılaştırmak hatayı ortaya çıkarır: VS Code'daki tarama ile komut satırı aynı sayıları verdi (0 yüksek, 16 orta, 26 bilgi).
**Senaryo:** Aracın verdiği bir "yüksek" bulguya güvenmeli misin? → Önce birini elle doğrula: modelin TMDL dosyasında o alan var mı, raporun soy ağacı onu gösteriyor mu? Rapor kendi içinde çelişiyorsa sorun araçtadır.
**Anahtar:** ortak okuyucu, iki yoldan tarama, TMDL ile doğrulama

