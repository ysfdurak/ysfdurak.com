# Sırdaş proje dosyası

Sırdaş yapay zekâya göndermeden önce tablo, belge ve metinde seçtiğin değerleri gizler, gelen yanıtı gerçek değerlere çevirir. Veri bilgisayardan çıkmaz. Kaynaklar: sirdas `docs/PROJE.md`, `docs/GELISTIRME.md`, `docs/MCP.md`, `docs/PII_OLCUM.md`.


## Bir bakışta

### Sırdaş tek ekranda
**Nerede:** sirdas.ysfdurak.com → açılıştaki örnek
**Ne işe yarar:** Sayfa üç adımdır: neyi gizleyeceğini seç, göndermeden kontrol et, yanıtı aç. Örnek dosya hazır gelir; kendi dosyanı yüklemeden karşı tarafın ne göreceğini görürsün.
**Ekran:** sirdas/acilis.webp | Açılış: örnekle üç adım
**Sayılar:** Açılan biçim = 8 (Excel, CSV, Word, PowerPoint, JSON, XML, PDF, metin); Geri açma farkı = 0 (742.679 hücre); MCP aracı = 6; Çekirdek testi = 160
**Anahtar:** seç, kontrol et, geri aç

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Haftalık tabloyu yapay zekâya sormak istersin ama içinde operasyon adı, müşteri ve maliyet vardır. Elle silersen bir yerde unutursun, yanıt gelince de hangi satırın hangi iş olduğunu bilemezsin.
**Senaryo:** "Bizde kişisel veri yok, neden gizleyeyim?" diyorlar. Ne dersin? → Gizli olan yalnız kişisel veri değildir. Maliyet, müşteri kodu ve yeni proje adı da şirket sırrıdır. Program bunu bilemez, o yüzden seçen sensin.
**Anahtar:** şirket sırrı, elle silme riski, seçen kullanıcı

### Kimin için ve akış
**Ne işe yarar:** Yapay zekâyı işinde kullanan ofis çalışanı için. Excel'den çıkmak istemeyen eklentiyi, Claude Desktop kullanan yerel MCP sunucusunu açar.
**Akış:** Dosyayı aç → sütunu seç → işlemi belirle → özeti kontrol et → kopyala ya da indir → yapay zekâya sor → yanıtı yapıştır → gerçek değerleri gör
**Anahtar:** web, Excel eklentisi, MCP

### Rakiplerden farkı
**Ne işe yarar:** Çoğu araç yalnız kişisel veriyi bulup karalar, geri açmaz. Sırdaş senin seçtiğini de gizler, sayılarla hesap yapılabilir bırakır ve yanıtı geri çevirir.
**Alternatifler:** Elle silmek (unutulur), karartmak (yapay zekâ hesap yapamaz), kurum içi yapay zekâ (en güvenlisi, ama herkeste yok).
**Anahtar:** geri açma, hesaplanabilir sayı

## Çalışma mantığı

### Etiket ne yapar?
**Nerede:** Adım 1 · Neyi gizleyeceğini seç
**Ne işe yarar:** Proje Atlas her yerde [OPERASYON_1] olur; not sütununda geçse bile. Aynı ad her dosyada aynı etiketi alır, yapay zekâ işleri karıştırmaz.
**Alternatifler:** Gerçekçi sahte ad: yapay zekâ onu gerçek sanabilir, geri açmak belirsizleşirdi.
**Ekran:** sirdas/tablo.webp | Tablo: operasyon ve sorumlu etiketli, tarih kaydırılmış, maliyet ölçeklenmiş
**Anahtar:** köşeli etiket, her yerde aynı

### Sayı neden katsayıyla çarpılıyor?
**Ne işe yarar:** Bütün tutarlar aynı gizli sayıyla çarpılır. Hangisi büyük, toplam kaç, marj yüzde kaç: hepsi doğru kalır. Yanıttaki toplam geri bölününce gerçek toplam çıkar.
**Senaryo:** 412.000 ve 100.000 TL'yi 0,81 ile gönderdin. Yapay zekâ "toplam 414.720" dedi. Gerçek toplam kaç? → 512.000. Toplamı sen göndermedin, yapay zekâ hesapladı; yine de doğru geri döndü.
**Dikkat:** Bir tutarın gerçeğini bilen kişi katsayıyı bulur. Rakamın kendisi çok gizliyse aralığa çevir ya da sütunu çıkar.
**Anahtar:** aynı katsayı, oran korunur, şifreleme değil

### Tarih neden tam hafta kayıyor?
**Ne işe yarar:** Depoda pazartesi yükü önemlidir. Tarih 7'nin katı kadar kayınca pazartesi pazartesi kalır, iki tarih arasındaki süre de değişmez.
**Dikkat:** Ay değişebilir. Mevsim soruyorsan bunu hesaba kat.
**Anahtar:** haftanın günü, süre korunur

### Göndermeden kontrol
**Ne işe yarar:** Üç liste gösterir: değişenler, aynı kalanlar, senin bakman gerekenler. Aynı adın büyük harfli ya da ek almış hâlini de arar. Emin olamadığını gizlemez, yerini yazar.
**Senaryo:** Telefon sütununu seçmeyi unuttun. Ne olur? → Web ve eklenti göndermeden önce sorar. MCP dosyayı hiç yazmaz, çünkü orada önizleme doğrudan yapay zekâya gider.
**Ekran:** sirdas/kontrol.webp | Kontrol: kaç değer gizlendi, ne açık gidiyor, nereye bakmalısın
**Anahtar:** üç liste, seçilmeyen sütun sorusu

### Yanıtı açmak
**Ne işe yarar:** Yanıtı yapıştırınca etiketler, tutarlar ve tarihler gerçeğe döner. Program ne gönderdiğini kaydettiği için hiç gizlenmemiş sayıya, telefona dokunmaz. Emin olamadığını listeler.
**Ekran:** sirdas/yanit.webp | Solda yapay zekânın yanıtı, sağda gerçek değerlerle aynı metin
**Anahtar:** gönderim kaydı, emin olunamayan liste

### Anahtar defteri
**Ne işe yarar:** Hangi etiketin hangi değer olduğunu, katsayıyı ve tarih kaymasını tutar. Sayfa kapanınca silinir. Yarın da aynı etiketleri istersen parolayla dosyaya alırsın.
**Dikkat:** Anahtarla parolayı aynı yerde tutma. Anahtar kaybolursa etiketli yanıt açılamaz.
**Ekran:** sirdas/anahtar.webp | Anahtar defteri: etiketler, karşılıkları ve sayı katsayısı
**Anahtar:** etiket listesi, parola, sayfayla silinir

## Mimari ve teknoloji

### Neden sunucu yok?
**Ne işe yarar:** Gizlemek istediğin veriyi önce bir sunucuya yollamak baştan yanlış olurdu. Hesap tarayıcıda yapılır; güvenlik kuralı sayfanın başka adrese bağlanmasını engeller.
**Alternatifler:** Sunucuda maskeleme: ekip ortak anahtar kullanabilirdi, ama "verin bu sayfadan çıkmaz" denemezdi.
**Anahtar:** tarayıcıda hesap, bağlantı yasağı

### Tek çekirdek, dört kapı
**Ne işe yarar:** Web, Excel eklentisi, MCP ve claude.ai sayfası aynı kural dosyasını kullanır. Bir sızıntı kapanınca dördünde birden kapanır.
**Alternatifler:** Her biri için ayrı kod: biri düzelirken öteki açık kalırdı.
**Anahtar:** aynı kural, bir düzeltme

### Word'de görünmeyen yerler
**Ne işe yarar:** Ad yalnız gövdede durmaz: dipnotta, yorum yazarında, resmin açıklamasında, belge özelliğinde de kalır. Hepsi temizlenir. Yarısı kalın yazılmış ad da tek etikete döner.
**Dikkat:** Resmin içindeki yazı gizlenmez. Program resimlerin yerini listeler, bakmak sana kalır.
**Anahtar:** dipnot, yorum, belge özelliği, resim gizlenmez

## Ürün kararları

### Yapay zekâ kullanmadan tespit
**Ne işe yarar:** Telefon, IBAN, kimlik no ve ad kural ve listeyle bulunur. Aynı metin her seferinde aynı sonucu verir. Ölçüm setinde kolay yazılışların tamamı, zorların %89'u, insanların formda yazdığı gibi yazılanların %86'sı bulundu. Kendi verinde beklemen gereken sonuncusudur.
**Alternatifler:** Yapay zekâyla bulmak: nadir adları daha iyi yakalayabilirdi, ama veriyi yine dışarı göndermek gerekirdi.
**Anahtar:** kural ve liste, tekrarlanabilir, nadir ad kaçabilir

### Bu anonimleştirme mi?
**Ne işe yarar:** Hayır, takma adlandırma. Anahtar durdukça geri açılır. Kişisel veri kuralları geçerliliğini korur; araç riski azaltır, kurum kararının yerine geçmez.
**Anahtar:** takma ad, anahtar, kurum kararı

## Kalite

### Sızıntı nasıl sınanıyor?
**Ne işe yarar:** Testte tek bir sır, belgenin görünmeyen köşelerine saklanır. Çıktının her parçasında aranır. İlk çalıştırmada beş sızıntı çıktı, hepsi kapandı.
**Anahtar:** saklanmış sır, her bayt, beş bulgu

### Sınırlar
**Ne işe yarar:** PDF maskeli PDF olarak dönmez, metin olur. Tablo 30 MB'ı geçemez. Listede olmayan ya da küçük harfle yazılmış ad kaçabilir. Göndermeden önce bir kez gözle bakmak hâlâ senin işin.
**Anahtar:** PDF metin olur, dosya sınırı, son bakış sende
