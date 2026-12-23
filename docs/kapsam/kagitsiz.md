# Kâğıtsız — Kapsam belgesi

23 Aralık 2026 · Yusuf Durak · [Docs kopyası](https://claude.ai/artifact/7UZRYPx3nJUXA66ehoeiBY)

> **Rafta (23 Aralık 2026).** Nabız, Arıza Defteri, Zimmet ve Kalkan ile çakıştığı için ayrı proje olmayacak. Gerekçe: [kararlar](../kararlar.md).

Kâğıtsız, sahadaki kâğıt formu telefonda doldurulabilir hâle getirir ve elle doldurulmuş formların fotoğrafını kayda çevirir. Emin olmadığı alanı tahminle doldurmaz, insana sorar.

## Neden yapılıyor

- **Sorun:** Kontrol formları kâğıtta dolar, klasöre girer. Eksik imza ve sınır dışı değer ancak denetimde fark edilir.
- **Kime yarar:** Formun sahibine (kalite, İSG, süreç), dolduran çalışana ve takım liderine.
- **Ne değildir:** Arıza, zimmet ve risk kaydı tutmaz. Bunlar Nabız, Zimmet ve Kalkan’da kalır; Kâğıtsız onların karşılamadığı formlar içindir.

### Piyasadaki karşılıkları

| Ürün | Ne yapıyor | Kâğıtsız’ın farkı |
| --- | --- | --- |
| [GoCanvas](https://www.gocanvas.com/blog/ai-forms-convert-pdf-to-mobile-form) | PDF ya da fotoğraftan mobil form üretir | Elle doldurulmuş eski kâğıtları da kayda çevirir |
| [FastField](https://www.quickbase.com/fastfield/features) | Kâğıt, PDF ya da form resmini düzenlenebilir forma çevirir | Okuma hatasını ölçer ve ekranda söyler |
| [SafetyCulture](https://safetyculture.com/digital-forms) | PDF’i dijital forma çevirir, izler, paylaşır | Türkçe, kurumun kendi sunucusunda, ücretsiz |

Boş formu dijitale çevirmek artık standart özelliktir ve tek başına fark yaratmaz. Asıl değer, dolu kâğıdı **ne kadar doğru okuduğunu bilerek** okumaktır.

### Teknik gerçek

- 17 modelin denendiği bir [el yazısı form çalışmasında](https://arxiv.org/abs/2604.16504) en iyi modeller yaklaşık %85 doğruluğa ulaştı. Form tıbbiydi ve zordu; bizim formlarda sonuç farklı olabilir.
- Claude’un belgesi koordinatların [yaklaşık olduğunu](https://platform.claude.com/docs/en/build-with-claude/vision), döndürülmüş ve düşük kaliteli görüntüde yanılabildiğini yazıyor.

Bu iki gerçek tasarımı belirler: insan onayı eklenti değil, ürünün kendisidir.

## İlk sürümün sınırı

| Konu | İlk sürümde | Bilerek dışarıda |
| --- | --- | --- |
| Form tanımı | Boş formun fotoğrafı ya da PDF’inden taslak, insan onayı | Onaysız yayın |
| Alan türleri | Evet/hayır, seçmeli, sayı, tarih, saat, kısa metin, imza var/yok | İmzanın kime ait olduğu |
| Tablo form | Satır × gün çizelgesi, yalnız sıfırıncı kapıyı geçerse | İç içe tablolar |
| Sayfa | En fazla 3 sayfa | Kitapçık ve defter |
| Doldurma | Telefon ve sabit tablet, bağlantı yokken de | Bağlantısız kâğıt okuma |
| Kâğıttan okuma | Bir seferde en fazla 20 fotoğraf | Klasör izleme, tarayıcı bağlantısı |
| Uyarı | Eksik imza, boş zorunlu alan, sınır dışı değer | Kendiliğinden iş açma |
| Çıktı | Kayıt listesi, eğilim, Excel, web kancası, MCP | Kişi başarı sıralaması |

Serbest el yazısı not metne çevrilir ama “okunan metin” diye işaretlenir ve görüntüsü yanında durur.

## Nasıl çalışır

1. **Tanımla:** Form sahibi boş formu yükler. Alanlar taslak gelir; tür, zorunluluk ve sınırlar elle onaylanır, form sürüm numarası alır.
2. **Kodlu baskı:** Kâğıtla devam eden ekip formu Kâğıtsız’dan basar. Kâğıtta sürümü söyleyen bir QR ve dört köşe işareti bulunur.
3. **Doldur:** Çalışan telefonda ya da tablette doldurur.
4. **Kâğıttan oku:** Dolu formun fotoğrafı çekilir. Kodsuz eski kâğıtta form türünü kişi seçer.
5. **Onayla:** Kişi alanı ve görüntü parçasını yan yana görür, onaylar ya da düzeltir.
6. **Kayıt:** Onaylanan form kayda girer, uyarılar form sahibine düşer.

### Sessiz hatayı engelleyen kurallar

- Her form birbirinden bağımsız iki kez okunur. İki okuma ayrışırsa alan “emin değilim” olur. Modelin kendi “eminim” sözüne güvenilmez.
- “Boş”, “okunamadı” ve “hayır” üç ayrı durumdur; biri ötekinin yerine yazılmaz.
- “Emin değilim” alanında tahmin gösterilmez. Kişi görüntüye bakıp değeri kendisi yazar.
- “Hepsini onayla” düğmesi yoktur.
- Emin olunan alanların %5’i de tahmin gösterilmeden sorulur. Gerçek hata oranı böyle ölçülür ve her form için ekranda yazar.
- Görüntü parçası güvenle bulunamazsa yanlış yer gösterilmez, sayfanın tamamı açılır.
- Formdaki tarih, okuma zamanı ve onay zamanı ayrı tutulur.

## Kullanıcı ve tasarım ilkeleri

### Yetki tablosu (öneri, onayını bekliyor)

| Kayıt | Dolduran | Takım lideri | Operasyon yöneticisi | Form sahibi (kalite, İSG, süreç) | Sistem yöneticisi |
| --- | --- | --- | --- | --- | --- |
| Form tanımı | Kendine açık formu görür | Görür | Görür | Kendi formunu yazar | Görür |
| Doldurulan kayıt | Kendininkini yazar, görür | Ekibininkini görür | Bölümününkini görür | Kendi formunun kayıtlarını görür | Hepsini görür |
| Kâğıttan okunan kayıt | Kendi çektiğini onaylar | Ekibininkini onaylar | Görür | Kendi formununkini onaylar | Görür |
| Onaylı kaydı düzeltme | — | — | — | Gerekçeyle yazar | — |
| Uyarı | Kendi kaydınınkini görür | Ekibininkini görür | Bölümününkini görür | Kapatır | Görür |
| Kişi ve rol tanımı | — | — | — | — | Yazar |

Fotoğraf, dışa aktarma, web kancası ve MCP kayıtla aynı fonksiyondan geçer. Ekibi belli olmayan kayıt yalnız form sahibine ve sistem yöneticisine görünür.

### Ekranlar

| Menü | Amaç | Ana eylem | Hedef |
| --- | --- | --- | --- |
| Bugün | Hangi form bekliyor, ne uyarı verdi | Doldur | 1 dokunuşla forma |
| Doldur | Formu tamamla | Gönder | Kâğıttan fazla adım yok |
| Kâğıttan oku | Fotoğraf çek, alanları onayla | Fotoğraf çek | Yalnız şüpheli alanlarda yazma |
| Kayıtlar | Bul, eğilimi gör, Excel’e aktar | Excel’e aktar | 2 dokunuş |
| Formlar | Form tanımla, sürümle, bas | Yeni form | Yalnız form sahibi |

Doldurma telefona ve 360×640 el terminaline, onay ekranı görüntü ile alanı yan yana göstermek için masaüstüne de göre çizilir. Dokunma alanı en az 48 pikseldir. “… olarak işlem yapıyorsunuz” her ekranda durur.

### Sahada olamaz listesi

Her madde hem kural hem testtir.

1. Kişi başkası adına form dolduramaz. Kâğıttaki ad, kaydı yükleyenden ayrı tutulur.
2. Gelecek tarihli form ve takvimde olmayan gün kaydedilemez.
3. İmza alanı boşken form “tam” görünemez.
4. Aynı kâğıt iki kez kayda giremez; benzer görüntü ve aynı form, gün, vardiya sorulur.
5. Onaylanmamış okuma rapora ve eğilime giremez.
6. Kullanımdaki form tanımı değişemez; yeni sürüm açılır, eski kayıt eski sürümle okunur.
7. Uyarıyı doğuran kaydı giren kişi uyarıyı kapatamaz.
8. Bağlantı yokken doldurulan form, bağlantı gelince ikinci kez yazılamaz.
9. Ayrılan kişi kayıt giremez, geçmiş kayıtları silinmez.

### Bozulmaması gereken üç kural (öneri)

1. Emin olunmayan değer, onaysız kayda girmez.
2. Her kaydın kaynağı bellidir: elle mi dolduruldu, kâğıttan mı okundu, kim onayladı.
3. Doldurulan form kaybolmaz.

## Mimari

| Karar | Seçim | Neden | Elenen seçenek |
| --- | --- | --- | --- |
| Barındırma | VPS, tek konteyner | Kayıt, fotoğraf, giriş ve gizli API anahtarı var | Statik site: anahtar açığa çıkar |
| İskelet | Zimmet ve Kalkan’ın Node yapısı | Oturum, fotoğraf, yedek ve kurum kiti sınanmış | Sıfırdan yeni yapı |
| Veritabanı | SQLite; fotoğraf diskte | Tek kurum için yeterli, yedeği kolay | Fotoğrafı veritabanında tutmak: yedek şişer |
| Okuma | Kuyrukta, aynı anda en çok 4 | Toplu yükleme sunucuyu kilitlemez | İstek içinde okuma |
| Hizalama | QR ve köşe işareti; yoksa kişi köşeleri düzeltir | Modelin koordinatı yaklaşık | Koordinatı modelden almak |
| Web + MCP | Aynı çekirdek; kurumda MCP ve okuma kapalı gelir | Fotoğraf dışarı gittiği için kurum bilerek açar | Varsayılan açık |
| Dil | Türkçe ve İngilizce, baştan anahtar tabanlı | Konu evrensel | Sonradan çeviri |
| Lisans | PolyForm Shield 1.0.0 | İş uygulaması | Apache-2.0 |

Okuma kapalıyken form tanımlama, doldurma, uyarı ve Excel tam çalışır.

**Mimarinin kırılacağı yer:** fotoğraf diski. Form başına 1 MB ve günde 200 formla yılda yaklaşık 73 GB eder. Bu yüzden boyut baştan küçültülür, disk doluluğu izlenir ve saklama süresi kurumun ayarı olur.

### Maliyet

Varsayım: sayfa başına iki okuma, her biri en çok 6.800 girdi ve 1.500 çıktı birimi (token). Fiyatlar [Claude fiyat sayfasından](https://platform.claude.com/docs/en/about-claude/pricing).

| Model | Sayfa başına | Ayda 1.000 sayfa |
| --- | --- | --- |
| Haiku 5.5 | yaklaşık 0,003 $ | yaklaşık 3 $ |
| Sonnet 5.6 | yaklaşık 0,06 $ | yaklaşık 57 $ |

Modeli fiyat değil sıfırıncı kapıdaki sessiz hata oranı seçer. Demo hazır örnek kâğıtlarla ve kayıtlı sonuçlarla açılır. Ziyaretçi kendi fotoğrafını günde 3, site toplamı günde 30 kez deneyebilir; fotoğraf 24 saatte silinir.

## Geçmiş hatalardan baştan gömülenler

| Daha önce ne oldu | Burada baştan ne yapılıyor |
| --- | --- |
| Ortak fotoğraf temizliği EXIF’i silerken yön bilgisini de siliyor | Görüntü yüklenmeden önce tarayıcıda düzeltilir; yan ve ters çekim testi var |
| Fotoğrafın sonundaki konum verisi kaldı | “Yalnız gerekeni bırak” temizliği aynen alınır |
| Fazla seçilen fotoğraflar söylenmeden atıldı | Alınmayan her dosya adıyla söylenir |
| Bağlantısız kayıt gönderilemeyince silindi ya da başkasının adıyla gitti | Bekleyen kayıt yazanını taşır, sunucu onaylamadan silinmez |
| Başkasının fotoğrafı sıradaki numarayla açıldı | Tahmin edilemez kimlik ve kayıtla aynı yetki denetimi |
| Sayım “hepsi yerinde” kutusuyla bakmadan yapıldı | Toplu onay yok, şüphelide tahmin gizli |
| “1.500” ve “3,5” yanlış okundu | Sayı ortak içe aktarma paketiyle okunur, belirsizse sorulur |
| Eksik veri raporda “0” ya da “temiz” göründü | Boş, okunamadı ve onaysız ayrı sayılır |
| Vardiya sınırında kayıt yanlış güne yazıldı | Vardiya günü ortak zaman paketinden |
| Ekran, hoyrat ve yük testi sonradan eklendi | Üçü de ilk arayüz PR’ında |

## Sıfırıncı kapı: kod yazılmadan önce

Amaç, projenin tamamının dayandığı okuma doğruluğunu gerçek el yazısıyla ölçmek.

1. Üç form basılır: evet/hayır kontrol listesi, sayı ve tarih formu, satır × gün çizelgesi. Şirket formu kullanılmaz.
2. En az 5 kişi, toplam 60 form doldurur. Bazı alanlar bilerek boş, karalanmış ya da imzasız kalır.
3. Formlar telefonla çekilir: düz, eğik, gölgeli.
4. Haiku 5.5 ve Sonnet 5.6 ayrı ayrı denenir. Doğru cevaplar okumadan önce elle yazılır.

| Ölçü | Geçme sınırı |
| --- | --- |
| Sessiz hata: yanlış okunmuş ama “emin” denmiş alan | %1 ya da altı |
| Kişinin yazması gereken alan | %20 ya da altı |
| Eksik imzayı yakalama | %95 ya da üstü |

**Geçmezse:** çizelge formu tek başına kalırsa ilk sürümden çıkar. Genel sınır tutmazsa kâğıttan okuma yapılmaz; ürün dijital doldurma, uyarı ve kâğıt arşivi olarak küçülür ya da durur.

## Yapım sırası

| Adım | Çıktı | Bitti sayılması için |
| --- | --- | --- |
| 0 | Sıfırıncı kapı | Üç sınır tutar |
| 1 | Üç ekranın taslağı | Senin onayın |
| 2 | Çekirdek: form tanımı, sürüm, kural, yetki | Testler arayüzsüz geçer |
| 3 | Doldurma ve uyarı, TR/EN | Ekran, hoyrat ve saha cihazı testi temiz |
| 4 | Kâğıttan okuma ve onay | Kapıdaki 60 form, üründe aynı sonucu verir |
| 5 | MCP ve kurum kiti | MCP turu, ağsız duman testi |
| 6 | Yük testi, güvenlik taraması, işleyiş turu | 1000 kişi, p95 800 ms altı |
| 7 | Kör testin, sonra yayın | Kritik ve yüksek bulgu yok |

**Pilot:** tek form, tek ekip, iki hafta. Ölçülecek: form başına düzeltilen alan ve yakalanan eksik imza.

**Tekrar ziyaret:** o gün bekleyen formlar ve açık uyarılar ilk ekranda durur.

## Onayını bekleyen kararlar

- [ ] Yetki tablosu, özellikle takım liderinin ekibinin kâğıdını onaylaması
- [ ] Üç kural
- [ ] Geçme sınırları
- [ ] Kâğıttan okumanın kurumda kapalı gelmesi
