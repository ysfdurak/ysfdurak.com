# Kalkan · tarama 18 yeniden denetim (Y)
Sürüm: claude/tarama-18 @ 00f0827 (klon). Karşılaştırma: 90d8147 (düzeltmesiz, `eski/`). Depodaki 75 test yeşil.
Yöntem: sürüm içi HTTP sunucusu, saat elle kaydırılarak (a1-a5.mjs); 8423 kapısında kurum ve demo, Chromium 360 px (e1.py, e2.py).

## Ciddi maddeler
| Madde | Sonuç | Kanıt |
|---|---|---|
| M1 bugün tarihli kontrol | Düzelmiş | 00:10, 08:00, 11:59, 12:00, 19:00, 23:55: FL-05 uygunsuz, R-10 kuyrukta, RAF-C zamanında; yarın reddediliyor. New York saatli telefonda form günü doğru |
| M2 anonim bildiren | Düzelmiş (N4 ve N8 notuyla) | Amir ve çalışanın yeni bildirimi: 4 rolle 11 okuma ucu (iki CSV ve denetim dahil), kanca, günlük, MCP, dosya adı: ad yok. Eski sürümün 2 denetim satırı açılışta "anonim" oldu |
| M3 kontrol uygunsuzken düşüş | Düzelmiş | Depo testi T18-P1 + 360 px onay ekranı uyarısı. Hiç kontrol kaydı olmayan ekipmanda düşüş serbest (bkz. N10) |
| M4 erken 30. gün fotoğrafı | Kısmen | Aynı gün 400; 30. günde kabul; iki eşzamanlı istekten biri 409. Kurumda çizim kodu geçiyor: N2 |
| M5 eski fotoğrafla doğrulama | Kısmen | Boş gönderim reddediliyor (depo testi). Ama N2; ayrıca yükseltmeden önceki fotoğraf yeniden yüklenince kabul: N3 |
| M6 geç girilen kanıt | Kısmen | Uygunsuz kontrol ve ramak kala düzelmiş (depo testi); süresi geçen kontrolde aynı kalıp: N9 |
| M7 bildirim sınırı | Kısmen | 60 ayrı telefon 60/60 geçti, tek telefon 20'de durdu, çerezsiz 150'de. Ağ payı tek kişiyle dolabiliyor: N7. Fotoğraf sınırı bozuldu: N1 |
| M8 aynı DÖF ile düşüş | Kısmen | DÖF'te düzelmiş (depo testi). Önlem kaydıyla aynı kanıt art arda geçiyor: N5 |
| M9 uyarı kayıttan önce | Düzelmiş | R-01, KKD: ilk basış 409 ve uyarı, puan 270 kaldı; ikinci basışta 90. Gerekçe hiç değişmese de geçer; uyarı denetime yazılır |
| M10 yeniden açılışta eski 30. gün | Kısmen | Yeni kayıtta düzelmiş (depo testi); eski veritabanında sürüyor: N3 |
| M11, M12 | Düzelmiş | Depo testleri T18-D3, D5 (ayrıca denemedim) |
| M13 CSV = ekran | Düzelmiş | Risk kaydı: süzgeçsiz 14/14, SJ 2/2, OF 1/1, ST 1/1 (no, puan, durum aynı). DÖF: N11 |
| M14 telefon 360 | Düzelmiş | 4 rol, 25 ekran açılışı: yatay taşma, null/NaN, sayfa hatası yok. Harita klavyesi ve odak ayrıca denenmedi |

Rol yetkileri: müdür, çalışan ve amirle 8 yasak yazma isteği 403. Eski veritabanı: 0.2.0 ve 0.3.1 dosyası açıldı; 0.2.0 ile 29 okuma ucunun hepsi 200.

## Yeni bulgular
"Yeni" = bu dalın getirdiği; "eskiden beri" = düzeltmesiz sürümde de var.
N4 ve N6 için "eskiden beri" koddan: ilgili dosya ya da işlev bu dalda değişmemiş; N2 eski sürümde çalıştırılarak görüldü.

### N1 · Fotoğraf sınırı eşzamanlı yüklemeyle aşılıyor · Ciddiyet 2 · YENİ (gerileme)
- Adım: ağ sınırı düşük kurumda çerezsiz 120 istek aç, gövdeyi 1,2 sn geç gönder.
- Görülen: yeni sürüm 120/120 kabul; eski sürüm 30 kabul, 90 ret.
- Beklenen: sınırda durmalı. Neden: `dolu` gövde okunmadan bakılıyor, `say()` sonra çalışıyor (app.js /api/fotograf). 3 MB'lık dosyalarla diski doldurabilir; kalan tek fren dakikalık istek sınırı.
- Öneri: gövde okunduktan sonra yeniden bak ya da yeri önceden ayır, hata olursa geri ver.

### N2 · Kurumda fotoğraf yerine hazır çizim kodu kanıt sayılıyor · 3 · eskiden beri
- Adım (API, kurum): amir `dof/D-xxx/durum` {dogrulama, fotolar:["zemin-atik"]}; uzman `riskler/R-xx/puan`, önlem fotolar ["zemin-atik"].
- Görülen: ikisi de 200; puan 270 → 90. Koda göre `kalicilik` de aynı yolu kullanır (denenmedi). "Aynı fotoğraf" denetimi de atlanır. Arayüzden olmaz.
- Beklenen: demo dışında ret. Neden: `fotoEkle` sahne kodunu `demo` bakmadan kabul ediyor.

### N3 · Eski sürümde elle yeniden açılmış DÖF, yeni sürümde 30. gün fotoğrafı istemeden kapanıyor · 3 · göç eksiği
- Adım: eski sürümde DÖF kapat, 30. gün fotoğrafı ekle, uzman yeniden açsın; yeni sürüme geç; gönder, kapat.
- Görülen: geçişten sonra durum "yapiliyor" ama kapanış ve kalıcılık dolu (CSV'de Kapanış tarihli), yeniden açılma 0. Kapanınca kalıcılık tarihi kapanıştan 1 saat önce, kalicilikBekliyor=false. Yükseltmeden önceki fotoğrafın aynısı da kabul edildi (özeti boş).
- Beklenen: göç, kapalı olmayan DÖF'te bu alanları temizlesin; kapatma `kalicilik_tarih = NULL` yazsın; eski fotoğrafların özeti diskteki dosyadan doldurulsun.

### N4 · JPEG sonuna eklenen konum/cihaz verisi silinmiyor · 3 (gizlilik) · eskiden beri
- Adım: görüntü bitişinden sonra ikinci bir JPEG + EXIF bloğu taşıyan dosya yükle; diskteki dosyaya bak.
- Görülen: "GPS41.0123N Samsung S24" kayıtlı dosyada duruyor. Bazı telefonlar (hareketli fotoğraf, HDR) sona böyle veri ekler; gerçek telefon dosyasıyla denenmedi.
- Beklenen: formdaki "Konum ve cihaz bilgisi sunucuda silinir" sözü tutulsun; ilk görüntünün bitişinden sonrası atılsın.

### N5 · Aynı önlem ve aynı fotoğraf dosyası puanı art arda düşürüyor · 2 · M8'in eksik kalan yolu
- Adım (kurum, uzman): aynı açıklama, tarih ve fotoğraf içeriğiyle üç kez puan düşür.
- Görülen: 270 → 90 → 45 → 18, ON-0001..0003, uyarı yok. DÖF'te ikinci kullanım reddediliyor.
- Beklenen: fotoğraf özeti önlem kayıtlarında da (ve DÖF fotoğraflarıyla çapraz) aranmalı.

### N6 · Çevrimdışı bekleyen bildirim, oturum ya da fotoğraf sorununda siliniyor; başka amirin adıyla gidebiliyor · 3 (kayıp veri) · eskiden beri
- a) Amir çevrimdışı bulgu yazar, oturumu dolar (12 saat), bağlantı gelir: "gönderilemedi: Bildirim bağlantısı geçersiz", kuyruk boş, kayıt yok.
- b) Bozuk ya da desteklenmeyen fotoğraf: metin de silinir, kayıt yok.
- c) Ayşe Koç'un bekleyen bulgusu, aynı telefonda Murat Özkan girince onun adıyla kaydedildi (B-0001, amir2).
- Beklenen: 401/403'te kuyrukta beklesin ve giriş istesin; fotoğraf reddinde metin fotoğrafsız gitsin; kuyruk yazan kişiyi bilsin, başkası girince göndermesin.

### N7 · Tek kişi ağ sınırını yine doldurabiliyor · 2 · M7'nin kalan yolu
- Adım: her bildirimden önce çerezsiz `GET /api/oturum` (gizli sekme ya da betik) ile yeni telefon çerezi al.
- Görülen: 300 kabul, ardından gerçek çalışan 429. "Çerezsiz yarı pay" koruması böyle aşılıyor. QR kodunu bilen birinin kasıtlı davranışını gerektirir.
- Öneri: ağ başına yeni çerez sayısını da sınırla; ağ sınırı dolunca bildirimi "bekleyen" olarak telefonda sakla.

### N8 · Göç bir kez çalışıyor; eski sürüme dönüp yeniden yükseltince ad kalıyor · 2
- Adım: yeni sürüm → eski sürüme dön, amir anonim bildirsin → yeniden yeni sürüm.
- Görülen: B-0005 denetimde "amir@firma.test". user_version 1 olduğu için göç atlanıyor.
- Ayrıca silinen ad, dosyanın ham baytlarında 1 yerde duruyor (VACUUM yok) ve eski yedeklerde kalır. Öneri: temizlik her açılışta koşsun, göçten sonra VACUUM; yükseltme notuna eski yedek uyarısı.

### N9 · Son gününde gözden geçirilen risk, kontrol süresi geçince kuyruğa düşmüyor · 2 · M6 ile aynı kalıp
- Adım: YT-05'in sonraki kontrol anından 2 saat sonra (aynı gün, "yaklaşıyor") R-12 "gözden geçirdim"; 3 gün ilerle.
- Görülen: YT-05 "süresi geçti", R-12'de kontrol önerisi yok. Neden: kanıt zamanı = `sonraki`; oysa durum ertesi gün değişiyor. Dar bir pencere.
- Beklenen: kanıt zamanı son günün ertesi 00:00'ı.

### N10 · Küçükler · 1
- Hiç kontrol kaydı olmayan ekipmana dayanan risk düşüyor (270 → 90); uygunsuz ve geçmişte durduruluyor. Karar gerek, "hiç kontrol kaydı yok" sorusuyla birlikte.
- Sınır doluyken, yanıtı kaybolmuş ve aslında kaydedilmiş bildirimin tekrarı 429 alıyor (saat geçince düzeliyor, kayıp yok).
- Bozuk çerez (`kalkan_cihaz=%E0%A4%A`) /api/oturum'da 500 veriyor.
- Kanıtsız şiddet düşüşü: O 1→3 ile Ş 40→15 (120 → 135) ya da puan eşit kalacak biçimde O/F değişimi dayanak istemiyor.

### N11 · DÖF ekranı süzgeçliyken CSV hepsini veriyor · 1
- `#/dof?durum=dogrulama` ekranda 1 faaliyet, CSV 8 satır. Risk kaydındaki düzeltme buraya taşınmamış.

## Önce düzeltilmeli
N1 (bu dalın gerilemesi), N2, N3, N6, N4.
