# Kalkan · tarama 18 düzeltmeleri (dal claude/tarama-18)
Test: `tests/tarama18.test.js` (T18-*), 18 testin hepsi düzeltilmemiş sürümde kırmızı. Ekran: `tests/ekran/ekran.json`, 40 denetim.
Ekran ayarı 8403'teki eski sürümde 21 bulgu verdi (o an 38 denetim vardı). Anonim ve Takip satırları orada 429'a takıldı; eski kodun geniş sınırlı kopyasında kırmızı olduğu ayrıca görüldü. Sonradan eklenen iki denetim (geri çevirme nedeni, müdür masası) düzeltmeden önceki ara sürümde kırmızıydı. Düzeltilmiş sürüm: 0 bulgu; 3 ayrı tohumla 60, 2 tohumla 80 adım rastgele kullanım temiz.

## Yeniden denetim (Y) · N1-N11
Testler: `tests/tarama18-yeniden.test.js` (T18Y-*, 12 test) ve `tests/tarayici/kuyruk_test.py` (kurum kipi, 11 denetim). 12 testin hepsi ve kuyruğun 10 denetimi 00f0827'de kırmızıydı; "anonim bekleyende kimlik yok" orada da yeşildi, koruma olarak duruyor.
- N1 düzeltildi: yer gövde okunmadan ayrılır, tutmayan yükleme geri verir. T18Y-N1
- N2 düzeltildi: hazır çizim kodu yalnız demoda fotoğraf yerine geçer. T18Y-N2
- N3 düzeltildi: açık DÖF'te kalan kapanış/30. gün izleri açılışta silinir, kapanış kalıcılığı sıfırlar, eski fotoğrafların özeti dosyadan doldurulur. T18Y-N3 (2 test)
- N4 düzeltildi: ilk görüntünün bitişinden sonrası atılır; diskteki eski dosyalar bakımda saatte en çok 200 tane temizlenir. T18Y-N4; ayrıca PIL ile üretilen düz ve aşamalı JPEG'de pikseller aynı kaldı. Gerçek telefon dosyasıyla denenmedi. Bitiş işareti (EOI) olmayan dosyada sondaki veri ayırt edilemez
- N5 düzeltildi: aynı dosya aynı riskte (DÖF ve önlem, çapraz) bir kez kanıt. T18Y-N5. Yeniden kaydedilmiş kopya yakalanmaz; demoda çizimler az olduğu için serbest
- N6 düzeltildi: metin ancak sunucu kaydedince silinir. 401/403 giriş bekler, fotoğraf reddinde metin fotoğrafsız gider, içerik reddi formda açılıp düzeltilir, adlı bildirim yalnız yazanın oturumuyla gider (sunucu da denetler). Sınır dolunca ya da oturum kapanınca doğrudan gönderim de telefonda bekler. Güncellemeden önce kuyruğa girmiş kayıtta yazan bilgisi yok, onlar eskisi gibi gider
- N7 düzeltildi: son bir saatte alınmış çerezler ağ payının yarısında durur. T18Y-N7. Sabırlı kötü niyetli biri (çerezi alıp bir saat bekleyen) payı yine doldurabilir; o durumda bildirimler kaybolmaz, bekler
- N8 düzeltildi: temizlik kurumda her açılışta, ardından VACUUM; eski yedek uyarısı kurulum belgesinde. T18Y-N8
- N9 düzeltildi: T18Y-N9. N11 düzeltildi: T18Y-N11 ve ekran denetimi
- N10: kaydedilmiş bildirimin tekrarı ve bozuk çerez düzeltildi (T18Y-N10); ötekiler "Kullanıcıya"
- Yol üstünde: kurumda amirin "Sana atanmış faaliyetler" listesi hep boştu (oturum yanıtında kişi yoktu), düzeltildi; girişsiz formda işe yaramayan "Adım yazılsın" kutusu kaldırıldı
- **Zimmet'e taşınacak:** `server/foto.js` › `jpegTemizle` (yalnız bu işlev; `KuralHatasi` dışında bağımlılığı yok). İki dosya düzeltmeden önce birebir aynıydı. Testi: T18Y-N4. Zimmet'in diskteki eski fotoğrafları için `fotoTazele` benzeri bir adım ayrıca gerekir.
- Son koşu: 87 birim testi, duman, kuyruk ve 41 ekran denetimi temiz; güvenlik taraması temiz.

## Düzeltildi
- M1 bugün tarihli kontrol (F1, P1, kart1): gün bazında, aynı gün sonra girilen geçerli. T18-G1 (24 saat). Aynı kalıp önlem tarihinde de vardı (yarın kabul, 90. gün ret): T18-G2
- M2 anonim bildirenin adı (F2): denetim, fotoğraf; eski satırlar ilk açılışta temizlenir. T18-A1, A2. MCP risk/DÖF ayrıntısı adlı bildirimin adını veriyordu: A4. Girişli amirin anonim bildiriminde fotoğraf kayboluyordu: A3
- M3 kontrol uygunsuz ya da süresi geçmişken puan düşüşü (F3, P2): durduruldu; onay ekranı uygunsuz kontrolü yazar. T18-P1
- M4 erken 30. gün fotoğrafı (F4, P3): en erken 7 gün önce. T18-D2. Aynı dosya kurumda reddedilir: T18-D4. Demoda hazır görsel az olduğundan aynı sahne serbest
- M5 eski fotoğrafla doğrulama (F5, P7): her tur yeni fotoğraf. T18-D1
- M6 sonradan girilen uygunsuz kontrol / sonradan bağlanan ramak kala kuyruğa düşmüyordu (F6): T18-G3
- M7 bildirim sınırı (F7, P21, kart9): telefon 20, ağ 300, çerezsiz istek ağın yarısı; eksik form sayılmaz; fotoğraf sınırı da öyle. T18-S1, S2. Kurum şablonu sınırı 10'a çekiyordu, düzeltildi
- M8 aynı ya da 90 günden eski DÖF ile düşüş (F9, P11): T18-P2
- M9 hiyerarşi uyarısı kayıttan önce (F10, kart2): T18-P3
- M10 yeniden açılışta eski 30. gün fotoğrafı ve kapanış tarihi kalıyordu (P4, P5): T18-D2, D5
- M11 kapanıştan önceki bildirim DÖF açıyordu (P8): T18-D3
- M12 geri çevirme nedeni amire görünmüyor (P6), "puan düşüşü geri alınmalı mı" cümlesi (P10): T18-D5
- M13 takip ekranı (F20, F31, P17, goz2), bölge süzgeci (F22), DÖF CSV geç kapanma (F23), gecikmeli işareti (F25): T18-E1 ve ekran denetimleri
- M14 denetim dili ve gerekçe (F26, kart12), harita klavye/renk/yazı (F27, F29, F34), başlık ve odak (F28), çevrimdışı kart (F30, duman testi), telefonda kart görünümü (F32, F33, goz6), boşluk, ek, hiza (F35-37), kontrol formu boş açılır (goz10), müdür masası (P18)
- Bulgu dışı: kurum girişinde (OIDC) hata iletisi görünmüyordu (tarayıcıda denenmedi); fotoğraf alanı yalnız kamerayı açıyordu

## Metinle
- F15 (5S + İSG kartında kimin kapatacağı yazar), F16/goz1/kart6/P13 (uygunsuzda "yeniden kontrol bekliyor", "kısmen uygun" sarı), F38 (adınla/anonim notu), goz11/P16 (araçlar planda yok), goz3 (sütun adı), goz12, goz9 (iki uyumsuz çizim kaldırıldı)
- F14: yalnız seçenek sırası sabitlendi; taşıma yok

## Üretilemedi
- F24 pano kutuları zaten bağlantı; kart11 amirde "Ramak kala" seçimi var; goz5 hazır notla kapatma zaten reddediliyor
- P22 sunucu gelecek ve 24 saatten eski tarihi gönderim anına çeviriyor (eski test var)

## Bırakıldı (ürün kararı ya da yeni özellik)
F8, F11-F13, F14 taşıma, F15 ayrı kapatma, F16 takip tarihi, F17-F19, F21, F39; kart3-5, 7, 8, 10, 13, 14; goz4, 7, 8, 13-15; P9, P12, P14, P15, P19, P20

## Kullanıcıya
1. Yaralanma olunca ne olsun: "Yaralanan oldu mu?" sorusu ve ayrı iş kazası yolu eklensin mi?
2. Onarım DÖF'ü, yeniden kontrol girilmeden kapanabilsin mi; işi gönderen uzman kendisi onaylayabilsin mi? (Bugün ikisi de olur, yalnız puan düşmez.)
3. Kısmen uygun/uygunsuz kontrolde takip tarihi, "Yapan" ve rapor no zorunlu olsun mu? Gecikmiş kontrol uyarısı "gözden geçirdim" deyince kalkmasın mı?
4. DÖF'te gerekçeli termin/sorumlu değiştirme, iptal, yanlış bağlanan bildirimi taşıma ve yanlış girilen puanı geri alma eklensin mi?
5. "Tolerans gösterilemez" ya da DÖF'süz esaslı risk Masam'ın başına çıksın mı; R-01, R-04, R-14'ün şiddeti 15 mi 40 mı olmalı?
Yeniden denetimden iki karar daha:
6. Hiç kontrol kaydı olmayan ekipmana dayanan risk düşürülebilsin mi ve kuyruğa girsin mi? (Bugün düşer ve "hiç kontrol kaydı yok" önerisi hiç görünmez; açılırsa yeni kurumda bütün riskler kuyruğa girer.)
7. Puan düşmeden şiddetin kanıtsız inmesi ya da puanı eşit bırakan O/F/Ş değişimi dayanak istesin mi? (Örnek: O 1→3, Ş 40→15 ile 120 → 135.)

## Hata defteri adayları
(Y'den, öncelikli) **Bekleyen bildirimin metni silindi.** Kök neden: kuyruk, ağ dışındaki her hatada kaydı siliyordu. Düzeltme: yalnız sunucu kaydedince silinir. Kural: kullanıcının yazdığı, kayıt onaylanmadan silinmez. Koruma: kuyruk_test.py. (Beş sınırı için 5. aday bunun yerine düşürülebilir.)
1. **Bugün tarihli kayıt öğlene kadar yok sayıldı.** Kök neden: gün, 12:00 anı olarak saklanıp o anki saatle karşılaştırıldı. Düzeltme: iki taraf da Türkiye gününe çevrildi. Kural: tarih alanı takvim günüyle karşılaştırılır. Koruma: T18-G1, 24 saatin hepsi.
2. **Anonim bildirenin adı denetimde yazdı.** Kök neden: denetim satırı oturumdan, kayıt seçimden kişi alıyordu. Düzeltme: ikisi de kayda yazılan kişiyi kullanır, eski satırlar temizlenir. Kural: anonimlik bütün tablolarda aranarak sınanır. Koruma: T18-A1-A4 ve rastgele kural.
3. **Bir kişi bütün vardiyanın bildirimini kapattı.** Kök neden: sınır IP başınaydı, kurum şablonu 10 yazıyordu. Düzeltme: telefon, çerezsiz ve ağ payı ayrı. Kural: sahadan gelen isteğin sınırı önce cihaza konur; şablon değeri de sınanır. Koruma: T18-S1, S2 (şablon değeri için otomatik test yok).
4. **Eski kanıt yeni turda geçerli sayıldı.** Kök neden: "fotoğraf var mı" soruldu, "bu turun mu" sorulmadı; yeniden açılışta alanlar sıfırlanmadı. Düzeltme: kanıt tura bağlandı. Kural: durumu geri alan işlem kanıtı da sıfırlar. Koruma: T18-D1, D2, D5.
5. **Uyarı kayıttan sonra geldi.** Kök neden: uyarı kaydın yanıtındaydı, gerekçe artık değişmiyordu. Düzeltme: okundu onayı olmadan kayıt yok. Kural: değiştirilemeyen kayıtta uyarı önce gösterilir. Koruma: T18-P3.
