# ShiftFlow proje dosyası

ShiftFlow, WMS raporunu her vardiya elle düzenleyen kişinin işini bir kez tanımlatır, sonra tek tıkla tekrarlar. Asıl ürün Windows programıdır; tarayıcıdaki demo aynı hesap motorunu çalıştırır. Kaynaklar: ShiftFlow `docs/PROJE.md`, `docs/MIMARI.md`, `docs/PERFORMANS.md`.


## Bir bakışta

### ShiftFlow tek ekranda
**Nerede:** shiftflow.ysfdurak.com → Örnek akışı kur
**Ne işe yarar:** Solda veri kümeleri, ortada adımlar, sağda sonuç durur. Bir adıma tıklayınca tablo o adımdan sonraki hâliyle görünür. Yeni günün dosyası gelince adımlar aynen yeniden çalışır.
**Ekran:** shiftflow/uyari.webp | Bölge özeti: "A Blok" üç ayrı yazılmış, program uyarıyor
**Sayılar:** 200 bin satırlık akışın hesabı = 3,1 sn; Otomatik test = 604; Tanıma eşiği = sütunların %80'i; Dışarı giden veri = 0
**Anahtar:** bir kez tanımla, adım, yeniden çalıştır

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** WMS raporu Excel'de açılır. Her gün aynı DÜŞEYARA, aynı filtre, aynı özet tablo yapılır. İş bir kişinin elindedir; o kişi izindeyse rapor çıkmaz, eli sürçerse kimse görmez. Tarayıcı demosunda kendi dosyanı seçince program ilk raporu önerir; iki işlemde Excel çıktısı alırsın.
**Alternatifler:** Power Query kaydedilmemiş kitabı tanımaz. Makro hücre adresine bağlıdır, sütun kayınca sessizce yanlış hesaplar. KNIME ve Alteryx ağırdır, öğrenmesi uzun sürer.
**Ekran:** shiftflow/acilis.webp | Demonun açılışı: örnek akış ya da kendi dosyan
**Anahtar:** elle tekrar, kişiye bağlı rapor

### Kimin için ve akış
**Ne işe yarar:** Excel'i iyi bilen, kod yazmayan vardiya şefi ve uzman için.
**Akış:** WMS'te raporu çalıştır → ShiftFlow açık kitabı tanır → adımlar çalışır → kontroller geçerse Excel çıkar → arşive yazılır → mail taslağı hazırlanır
**Anahtar:** vardiya şefi, tek tuş, taslak mail

### Excel'deki formülü adıma çevirmek
**Nerede:** Masaüstü → Formül
**Ne işe yarar:** Raporun yanına eklediğin formüllü sütunları bulur, ShiftFlow adımına çevirir ve Excel'deki değerlerle satır satır karşılaştırır. Bildiğin işi baştan kurmazsın.
**Ekran:** shiftflow/formul.webp | Üç formül çevrilmiş, üçü de Excel'le aynı sonucu vermiş
**Anahtar:** DÜŞEYARA, karşılaştırma, taşıma

### Gösterge paneli
**Ne işe yarar:** Seçtiğin toplam ve grafikler akışla birlikte kaydedilir, her açılışta güncel sonuçtan hesaplanır.
**Ekran:** shiftflow/pano.webp | Panel: toplam toplanan adet ve tarihe göre grafik
**Anahtar:** kutucuk, güncel sonuç

## Çalışma mantığı

### Kitap3'ü nasıl tanıyor?
**Ne işe yarar:** WMS kitabının adı her gün değişir, değişmeyen sütun başlıklarıdır. Program açık sayfaların ilk 30 satırına bakar; tanımladığın sütunların en az %80'i olan satırı başlık sayar.
**Senaryo:** İki kitap da uyuyor, biri dünkü rapor. Hangisini alır? → Hiçbirini kendi seçmez, sana sorar. Yanlış kitabı almak bir tık kazandırır, yanlış rapor göndertir.
**Anahtar:** başlık satırı, puan, tahmin yok

### Sütun adı değişirse
**Ne işe yarar:** WMS güncellenip "Toplanan Miktar" "Toplanan Adet" olursa rapor durur ve eşleme ekranı açılır. Onayladığını program öğrenir, o raporu kullanan bütün akışlar düzelir.
**Anahtar:** dur ve sor, eşleme, bir kez onay

### Eski veriyle rapor çıkmasın
**Ne işe yarar:** Her çalıştırmada verinin özeti saklanır. Bugünkü veri dünküyle birebir aynıysa "son çalıştırmayla aynı veri" der.
**Senaryo:** Sabah raporu gönderdin, sayılar dünküyle aynı. Ne olmuş olabilir? → WMS'te raporu yenilemeyi unutmuşsun. Uyarıyı görünce raporu yeniden çalıştırır, sonra F9'a basarsın.
**Anahtar:** bayat veri, içerik özeti

### Aynı şeyin iki yazılışı
**Ne işe yarar:** "A Blok", "A Blok " ve "a blok" Excel için üç ayrı bölgedir. Program özetten önce söyler, tek düğmeyle birleştirir.
**Dikkat:** Birleştirmeden özet alırsan A Blok 4.007 yerine 3.331 görünür.
**Anahtar:** boşluk, büyük küçük harf, bölünen toplam

### Her adımı görmek
**Ne işe yarar:** Adım kapatılır, taşınır, düzenlenir. Bir değişiklik bağlı bir özeti bozacaksa program değişikliği yapmaz, hangi özetin bozulduğunu yazar.
**Ekran:** shiftflow/adim.webp | Hesap adımı: formülü, satır sayısı ve sonucu
**Anahtar:** önce dene, bozuyorsa yapma

### Dosya okunmuyorsa neden?
**Ne işe yarar:** WMS'in indirdiği ".xls" çoğu zaman web sayfasıdır. Program dosyanın adına değil içine bakar, tabloyu okur. Parolalı ya da yarım inmiş dosyada ne yapacağını söyler.
**Anahtar:** uzantı etikettir, içine bak

## Mimari ve teknoloji

### Neden Python?
**Ne işe yarar:** Veri işleme kütüphanesi (pandas) hazır; aynı motor değişmeden tarayıcıda da çalıştı.
**Alternatifler:** C#: Excel'e yakın, veri kütüphanesi zayıf. VBA: test yazılamaz, sürüm takibi zor.
**Anahtar:** pandas, tek motor

### Parmak izi: geri al neden anında?
**Ne işe yarar:** Her ara sonuç, onu üreten tarifin parmak iziyle saklanır. Palet etiketi gibi: etiket aynıysa yeniden toplamaz, raftan alırsın. Geri alınca eski etiket hâlâ raftadır.
**Alternatifler:** Adım numarasıyla saklamak: adım taşınınca başka adımın sonucu gelirdi.
**Anahtar:** imza, ara sonuç, bellek bedeli

### Veri değil tarif saklanır
**Ne işe yarar:** Akış dosyasında satır yoktur; hangi sütun, hangi filtre, hangi eşleme yazar. Akışı arkadaşına verebilirsin, raporun gitmez.
**Anahtar:** JSON, tarif, paylaşım

## Ürün kararları

### Rapor ne zaman durur?
**Ne işe yarar:** Doğrulama kuralı "Durdur" seçiliyse ve bozulursa Excel hiç oluşmaz, "Uyar" seçiliyse uyarıyla oluşur. Seçim kullanıcınındır.
**Senaryo:** 32 satırda hatalı adet sınırın dışında, rapor çıkmadı. Kuralı kapatır mısın? → Önce satırlara bakarsın. Giriş hatasıysa kaynağı düzeltirsin; gerçekse ve herkes biliyorsa "Uyar"a alırsın, uyarı raporda kalır.
**Anahtar:** durdur, uyar, satır numarası

### Mail taslak olarak kalır
**Ne işe yarar:** Program maili hazırlar, sen onaylamadan göndermez. Yanlış ekli bir vardiya maili geri alınmaz.
**Alternatifler:** Kendiliğinden göndermek: bir tık kazandırır, son bakışı kaldırır.
**Anahtar:** son bakış, taslak

## Kalite

### İngilizcede ters çıkan sayı
**Ne işe yarar:** "Satır sayısı 100 yerine 160 olacak" uyarısı İngilizcede "160 yerine 100" anlamına geliyordu. Çeviri sayıları soldan sağa dolduruyordu. Şimdi hangi sayının nereye gideceği yazılı, testi de var.
**Anahtar:** sayı sırası, çeviri testi

### Sınırlar
**Ne işe yarar:** Gerçek Excel'de kaydedilmemiş kitapla denendi. Gerçek WMS raporu ve gerçek Outlook ile sahada denenmedi. Yavaş olan hesap değil Excel'e yazmaktır: 200 bin satır 23 saniye.
**Anahtar:** saha denemesi yok, Excel'e yazma süresi
