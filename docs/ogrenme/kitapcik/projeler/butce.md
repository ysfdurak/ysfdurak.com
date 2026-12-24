# Bütçe Sapması proje dosyası

Bütçe Sapması, ay kapanışında bölüm bölüm gelen gider dosyalarını toplar, gerçekleşeni bütçeyle karşılaştırır ve yönetici raporlarını üretir. Python, Power Query ve makro olmak üzere üç sürümü vardır. Kaynaklar: butce-sapmasi-rapor-otomasyonu `docs/PROJE.md`, `docs/VERI_VE_HESAP.md`, `docs/ORTAK_KARARLAR.md`.


## Bir bakışta

### Bütçe Sapması tek ekranda
**Nerede:** butce.ysfdurak.com/demo → Genel durum
**Ne işe yarar:** En üstte en büyük üç aşım cümleyle yazar: "Yerleştirme, ücret giderleri: gerçekleşen gider güncel bütçeyi 17,61 milyon TL aştı (%20,54)". Altında bütçe, gerçekleşen, fark ve oran durur.
**Ekran:** butce/genel-durum.webp | Genel durum: en büyük üç aşım ve dört kart (örnek veri)
**Sayılar:** Örnekte bölüm = 12; Gerçekleşen = 3.449,38 milyon TL; Bütçe = 3.440,94 milyon TL; Net aşım = 8,44 milyon TL
**Anahtar:** cümleyle sonuç, ilk üç aşım

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Her bölümün gider dosyası ayrı gelir. Toplamların tutup tutmadığına bakmak, sapmanın nedenini sormak, müdürlük raporunu hazırlamak elle yapılır.
**Alternatifler:** Elle Excel: her ay baştan kurulur, bütçe değişikliğini izlemez. Power BI: kurumda lisans yok, açıklama toplamaz. SAP BPC, Anaplan: pahalı ve uzun proje.
**Anahtar:** ay kapanışı, ayrı dosyalar, elle mutabakat

### Kimin için ve akış
**Ne işe yarar:** Kontrol ve finans ekibi hazırlar, müdür ve direktör okur.
**Akış:** Gider, ciro ve endeks dosyalarını seç → program tabloların yerini bulur → uyarıları incele → sapmaları gör → raporları üret → müdürler açıklama yazar → açıklamaları geri yükle ve onayla
**Anahtar:** hazırlayan, okuyan, açıklama turu

### Net fark küçük, sorun büyük
**Ne işe yarar:** Toplamda aşım 8 milyondur, ama aşan kalemlerin toplamı 231 milyondur. Aşağıda kalan bölümler yukarıda kalanları gizler.
**Senaryo:** Direktör "sapma %0,25, iyiyiz" diyor. Ne gösterirsin? → Bölüm analizini. Depolama bütçeyi %20,6 aşmış, Sevkiyat %20,3 altında kalmış. İkisi birbirini kapatıyor; sorulacak soru Depolama'da ne olduğu.
**Ekran:** butce/bolum-analizi.webp | Bölüm analizi: Depolama aşmış, Sevkiyat altta kalmış
**Anahtar:** net ve brüt, birbirini kapatan bölümler

## Çalışma mantığı

### Fazla iş mi, pahalı iş mi?
**Ne işe yarar:** Aşım ikiye ayrılır. Hacim etkisi: bütçeden fazla yapılan iş. Birim maliyet etkisi: aynı işin pahalıya gelmesi. İkisinin toplamı farka eşittir.
**Senaryo:** Bütçe 1.000 koli için 1.000.000 TL, gerçekte 1.100 koli için 1.210.000 TL harcandı. 210.000 TL aşımı nasıl açıklarsın? → 100.000 TL'si fazla iş, 110.000 TL'si koli başına artan maliyet. İlki satışla, ikincisi yönetimle konuşulur.
**Anahtar:** hacim etkisi, birim maliyet etkisi

### Hangi sapma önemli?
**Ne işe yarar:** Kalem hem tutar hem oran eşiğini aşarsa listeye girer. Başlangıç değeri 1 milyon TL ve %10'dur, kurum değiştirir.
**Alternatifler:** Yalnız oran: 5 bin liralık kırtasiye %40 aşınca başa çıkar. Yalnız tutar: büyük kalemin olağan oynaması hep listede olur.
**Ekran:** butce/sapma-oncelikleri.webp | Sapma öncelikleri: brüt aşım ve en büyük on kalem
**Anahtar:** tutar ve oran birlikte

### Bütçe sonradan değiştiyse
**Ne işe yarar:** Revize bütçe ayrı sütunda gelmez, aynı hücreye yeni değer yazılır. Program önceki ayın dosyasıyla karşılaştırıp kimin neyi değiştirdiğini bulur. Raporu ilk bütçeye göre de alabilirsin.
**Senaryo:** Bölüm geçen ay aşımdaydı, bu ay değil; harcama azalmamış. Neye bakarsın? → Bütçe değişimi sayfasına. Bütçe yükseltilmiş olabilir; ilk bütçeyle bakınca aşım yeniden görünür.
**Anahtar:** aynı hücre, önceki kapanış, ilk bütçe

### Tablo bir satır kayarsa
**Ne işe yarar:** Program hücre adresine bağlı değildir. "Bütçe" yazısını ve altındaki ayları bulur, ötekileri ona göre yerleştirir. Yeni yeri önerir, sen onaylamadan ayarı değiştirmez.
**Dikkat:** "Bütçe" yazısı iki yerdeyse tahmin etmez, durur ve satırı sorar.
**Anahtar:** dayanak hücre, öner ve onaylat

### Eksik veri sıfır değildir
**Ne işe yarar:** Bir bölümün dosyası gelmediyse genel toplam boş kalır, yanında "11/12 bölümün toplamı" yazar. Sıfır saysaydı bütçenin altında görünürdük.
**Anahtar:** boş, sıfır değil, bölüm adı

### Yıl sonunu tahmin etmek
**Ne işe yarar:** İki yol yan yana durur: bugüne kadarki gider artı kalan ayların bütçesi; aylık ortalamanın yıla yayılması. Yönetici özeti ilkini kullanır.
**Anahtar:** kalan bütçe, aylık ortalama

## Mimari ve teknoloji

### Neden üç sürüm?
**Ne işe yarar:** Bilgisayarına Python kurulan da var, makrosu kapalı olan da. Power Query makrosuz çalışır ve Excel'in içindedir. Aynı örnekte aynı sonucu verdikleri testle karşılaştırılır.
**Alternatifler:** Tek sürüm: bakımı kolay, ama bir kesim hiç kullanamazdı.
**Dikkat:** Office, internetten gelen dosyada makroyu engeller. Bu yüzden makro sürümüne yeni özellik gelmez, yalnız hata düzeltilir.
**Anahtar:** kurum bilgisayarı, Power Query, bakım modu

### Hesap tek yerde
**Ne işe yarar:** Python sürümünde ekran hesap yapmaz, hazır sayıyı yazar. Bir ara ekran güncel bütçeyi, Excel raporu ilk bütçeyi kullanıyordu; artık ikisinin toplamını bir test karşılaştırıyor.
**Alternatifler:** Ekranda yeniden toplamak: hızlı görünür, bir gün ayrışır.
**Anahtar:** tek kaynak, ekran eşittir rapor

### Kuruş neden kaymıyor?
**Ne işe yarar:** Bilgisayarın olağan ondalık sayısında 0,1 + 0,2 tam 0,3 etmez. Para için ondalığı aynen tutan sayı türü (Decimal) kullanılır; yoksa dip toplam tutmaz.
**Anahtar:** Decimal, dip toplam

## Ürün kararları

### Müdürün yazdığı silinmez
**Ne işe yarar:** Otomatik açıklama senin yazdığının üstüne yazmaz. Geçen ayın açıklaması taslak gelir, onaylamadan rapora girmez. Komut satırı da yazılmış raporun üstüne sormadan yazmaz.
**Anahtar:** taslak, onay, üzerine yazma

### Emin değilse söylemek
**Ne işe yarar:** Metin olarak yazılmış "1,234" bin iki yüz otuz dört mü, bir virgül iki yüz otuz dört mü? Program ondalık okur ama hücresini uyarıda yazar, düzeltmeyi sana bırakır.
**Dikkat:** Power Query şablonu bu uyarıyı henüz vermez.
**Anahtar:** belirsiz tutar, hücre adresi

## Kalite

### Üç sürüm aynı mı?
**Ne işe yarar:** Aynı uydurma veri üçüne de verilir, sonuçlar beklenen değerle karşılaştırılır. Türkçe ve İngilizce rapordaki 102.696 formül de aynı sonucu verdi.
**Anahtar:** beklenen değer, iki dil

### Sınırlar
**Ne işe yarar:** Gerçek kurum verisiyle denenmedi; örnek veri uydurmadır. Bölüm açma, birleştirme gibi değişikliklerin tarihi tutulmaz: ayarı değiştirince o yılın bütün raporları yeni hâliyle çıkar.
**Anahtar:** pilot yok, geçerlilik tarihi yok
