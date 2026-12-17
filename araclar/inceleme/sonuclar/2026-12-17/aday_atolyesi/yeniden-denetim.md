# Yeniden denetim · Aday Atölyesi 0.25.0 (acc90ff, claude/tarama-19)

Ortam: `Y/klon` 8443 (yeni), `Y/eski` 8444 (dbf7022, yalnız karşılaştırma). Chromium, 1280×900, 17.12.2026. Her "cihaz" ayrı tarayıcı bağlamı. Betikler `Y/betik/s1…s14.py`, deneme dosyaları `Y/dosya/`. `npm test`: 46 betik geçti. Asıl depo değişmedi, iki sunucu da kapatıldı.

## Sonuç
Ciddiyet 3'lerden P1–P6 düzelmiş. P7 ve P8 kısmen. P22 ekranda değişmemiş. Yayından önce N1, N2, N3 ve P22'ye bakılmalı.

## Madde tablosu

| Madde | Cid. | Durum | Kanıt |
|---|---|---|---|
| P1 sıralama | 3 | Düzelmiş | Geniş paketteki 4 sıralama sorusunun hepsinde (10, 25, 32, 48) kaydedilen = ekrandaki; dokunmadan ve klavyeyle 3 kez yukarı. Yan etki: N8 |
| P2 eski cihaz | 3 | Düzelmiş | Elle ve otomatik kayıtta ikinci soru tarih ve sürümle geliyor. Vazgeçince PUT yok, hesap aynı. İki cihazda da denendi |
| P3 boş cihaz | 3 | Düzelmiş | Otomatik ve elle kayıt reddedildi, kutu kapalı kaldı, hesapta A1 ve A2 durdu. Arayüz atlanıp boş kayıt doğrudan gönderilince sunucu 409 verdi |
| P4 Mizaç | 3 | Düzelmiş | 96 ifade, 6 senaryo ve katılımcı kodu dolduruldu. 146 isteğin hiçbirinde kod, yanıt ya da `mizac-v2` yok; CV de yok. Eski sekme gibi Mizaçla PUT: 200, sunucu saklamadı. Yüklemek cihazdaki Mizaç ve CV'yi korudu |
| P5 kural makinesi | 3 | Düzelmiş | Kendi çözücüm, çizimdeki dolgu renginden okudu: 300 soruda 0 iki doğru şık (eski sürümde 5) |
| P6 desen matrisi | 3 | Düzelmiş | 900 soruda 0 (eski sürümde 84). Anahtardan daha karmaşık kurallar da sayılırsa 18 soruda (%2) ikinci şık çıkıyor; P6'nın ölçütü bunu kapsamıyor |
| P7 kör dosya | 3 | Kısmen | Dosya adı, yazar, son kaydeden, Word yorumu ve izli değişiklik temiz; dosyalar açılıyor, adayın kendi dosyası değişmiyor. İK'nın API yanıtlarında ve sayfada ad, e-posta, kimlik yok. Kalanlar: N7 |
| P8 çıkış | 3 | Kısmen | Vazgeç, kalsın ve sil çalışıyor; başka rolle giriş uyarılıyor ve göndermiyor. Üç yoldan aşılıyor: N1, N2, N3 |
| P9 Enter | 2 | Düzelmiş | Enter şıkkı seçti, odak şıkta kaldı, `aria-pressed` true; "Bitir" üzerinde Enter bitirme sorusunu açtı |
| P10 hesap kartı | 2 | Düzelmiş | Boş cihazda kart ve yükleme iletisi var. Yan etki: N5 |
| P11 plan | 2 | Düzelmiş | Bir kez yapılan işler ertesi gün yok, vaka her gün var. 15 dk'lık planda 7 günün 2'si vaka. Yan etki: N12 |
| P12 son günler | 2 | Düzelmiş | Hedef yarın ve bugün: deneyim örneği, mülakat dosyası |
| P13 başlangıç | 2 | Düzelmiş | 20.12 seçilince tablo 20.12'den başlıyor |
| P14 geçmiş tarih | 2 | Düzelmiş | Plan sayfası yeni tarih istiyor |
| P15 boş deneme | 2 | Düzelmiş | 6 soruluk boş denemeden sonra başlangıç denemesi planda kaldı |
| P16 zayıf ölçüt | 2 | Düzelmiş | 3, 2, 1, 0 verildi; 0 ve 1 alan ölçütler ilk iki sırada |
| P18 en uzun şık | 2 | Düzelmiş | En uzun şık doğru: zayıflatan 66/150, kapsam 59/150 (eski 150/150) |
| P19 Belirlenemez | 2 | Düzelmiş | 150 soruda 55 Belirlenemez, 54 Yanlış, 41 Doğru |
| P20 veri yeterliliği | 2 | Düzelmiş | 300 soruda beş şıkkın beşi de doğru cevap olabiliyor; 12 kalıp okundu, yanlış anahtar görülmedi |
| P21 eksi şık | 2 | Düzelmiş | Dikkat, sayısal, mantık ve veri türlerinde 1.440 soruda 0 (eski 61) |
| P22 tek ölçek | 2 | **Bozuk** | Vakayı bitirince öz inceleme hâlâ "2 · Dayanaklı; açıklık var, 3 · Dayanak ve sınırlar açık". Düzeltme `case-ui.js`'e yazılmış; ekrana gelen liste `learning-ui.js` satır 14–19 |
| P23 sınırlar | 2 | Düzelmiş | 0, 61, 6,5, boş soru; 0 ve 91 dk: ileti var, sınav başlamıyor |
| P24 saat | 2 | Düzelmiş | Aday ve İK listesinde 08:12, "UTC" yok |
| P25 Temel | 2 | Düzelmiş | Listede var, 4 vaka geliyor |
| P29 taşma | 1 | Düzelmiş | 7 ekran × 360, 390, 1280 px: taşma yok |
| P30 küçükler | 1 | Düzelmiş | Süzgeç bir kez, "7 KB"; 40:00 sınırı yalnız kodda okundu |
| P17K, P26, P27 (vaka metni), P28K | 2/1 | Bırakılmış | D'nin kararı; yeniden denenmedi |

## Yeni bulgular

### N1 · Güncellemeden sonra eski cihaz başka hesabın kaydını sormadan eziyor · Ciddiyet 3 · eskiden beri, yeni sürümde ilk girişte sürüyor
Adım: Eski sürümde Aday otomatik kaydı açsın (Sürüm 1), sonra bir örnek eklesin. Bu localStorage ile yeni sürümü aç, İK olarak gir. İK'nın hesabında da Sürüm 1 var.
Görülen: Hiç soru yok. Girişte PUT gitti; İK hesabındaki "IK1" silindi, yerine Aday'ın "A1, A-YENI" kaydı geldi. Cihazın sahibi İK yazıldı.
Beklenen: Sahibi yazılmamış cihazda otomatik kayıt girişte kapanmalı ve sorulmalı. Sürüm numarası hesaba özgü değil; küçük sayılar kolay çakışır. D "ilk giriş yapanın sayılır" diyor, ezdiğini yazmıyor.

### N2 · "Sil ve çık"tan sonra açık Zihin sekmesi veriyi geri yazıyor · Ciddiyet 2 · yeni (P8'in eksiği)
Adım: Aday Zihin'de bir soru yanıtlasın, sekme açık kalsın. Diğer sekmede "Sil ve çık". Zihin sekmesini kapat. İK olarak gir, "hesabıma kaydet".
Görülen: Silme anında kayıt yok; sekme kapanınca `zp-data-v1` ve `zp-session-v1` geri geldi. İK'ya uyarı çıkmadı, Aday'ın oturumu İK hesabına yazıldı.
Beklenen: Zihin, kayıt başka sekmede silinince oturumunu bırakmalı (`storage` olayı); kapanışta geri yazmamalı.

### N3 · Durum isteği başarısızsa başka hesap koruması çalışmıyor · Ciddiyet 2 · yeni korumanın boşluğu
Adım: Cihazda Aday'ın çalışması var. Yönetici olarak gir, `op=progress` isteğini kes, sayfayı yenile, "hesabıma kaydet".
Görülen: Uyarı görünmedi; Aday'ın hedefi ve örneği yönetici hesabına Sürüm 1 olarak yazıldı.
Beklenen: Kimlik bilinmiyorsa gönderilmemeli. Hesap ekranı kimliği `op=me`'den zaten biliyor.

### N4 · Otomatik kayıt ayarı sonraki hesaba geçiyor · Ciddiyet 2 · eskiden beri
Adım: Aday otomatik kaydı açsın, "Kalsın ve çık". İK girsin, "Hesabımdaki çalışmayı yükle".
Görülen: İK hiç onay vermeden kutu işaretli; sonraki değişikliği kendiliğinden gitti (Sürüm 2). Yüklemeden önce de "Otomatik kayıt açık · son gönderim 08:05" yazıyor; o saat Aday'ın.
Beklenen: Sahip değişince ayar kapanmalı (`remember` içinde).

### N5 · Kaydettikten hemen sonra ana sayfa "farklı bir çalışma duruyor" diyor · Ciddiyet 2 · yeni
Adım: Hesapta kayıt varken bir örnek ekle, "hesabıma kaydet", ana sayfaya dön. Otomatik kayıtta da aynı.
Görülen: "Hesabında 08:04 tarihli kayıt var. Bu cihazda o kayıttan farklı bir çalışma duruyor." Oysa ikisi aynı. Otomatik kayıtta 50 saniyeden uzun kaldı, 65. saniyede yoktu.
Beklenen: Kayıttan sonra kart çıkmamalı. Kart eski durum yanıtındaki sürümle karşılaştırıyor; kayıt bitince o bilgi de güncellenmeli.

### N6 · Girişsiz yapılan çalışma "başka hesabın" sayılıyor · Ciddiyet 2 · yeni
Adım: Boş tarayıcıda İK olarak gir, çık (çıkış sorusu gelmez). Girişsiz hedef ve örnek ekle. Aday olarak gir, kaydet.
Görülen: "Bu cihazda başka bir hesapla yapılmış çalışma var", kayıt reddedildi; yanındaki düğme kullanıcının kendi çalışmasını siliyor. Eski sürüm kaydediyordu. Önerilen yol (yedek indir, geri yükle) çalışıyor.
Beklenen: Cihaz boşken çıkışta sahip bilgisi silinmeli.

### N7 · Kör dosyada ad başka alanlardan görünüyor · Ciddiyet 2 · eskiden beri, yönetici ekranında yazmıyor
Adım: Adı başlıkta, açıklamada ve anahtar sözcükte geçen Word, Excel, PDF teslim et; İK olarak indir.
Görülen: Hepsi duruyor: Word/Excel başlık, açıklama ve anahtar sözcük; PDF `/Title`; openpyxl ile yazılmış yorumun yazarı (`xl/comments/comment1.xml`); Excel `fileSharing userName`. PDF başlığı yazdırırken çoğu kez dosya adından gelir, dosya adında da ad olur.
Beklenen: Başlık, konu, açıklama ve anahtar sözcük de temizlenmeli, yorum yolu genişletilmeli; kalan sınır yönetici notuna yazılmalı.

### N8 · Kaydedilmemiş sıralama uyarısız kayboluyor · Ciddiyet 2 · yeni
Adım: Sıralamayı kaydet, okla değiştir, "Önceki"ye bas, soruya dön. "Ara raporu gör" de uyarmıyor.
Görülen: Değişiklik yok, uyarı yok; soru eski sırayla duruyor. Eski sürüm her oku anında kaydediyordu.
Beklenen: Ayrılırken taslak korunmalı ya da "sıralaman kaydedilmedi" diye sorulmalı.

### N9 · Yanıtı kaybolan kayıt "başka cihaz" sanılıyor · Ciddiyet 1 · elle kayıtta yeni, otomatikte eskiden beri
Adım: PUT sunucuya ulaşsın, yanıtı kesilsin; yeniden kaydet.
Görülen: Elle: "Hesabında bu cihazda olmayan bir kayıt var"; otomatik kayıt "Başka bir cihazda daha yeni kayıt var" deyip kapanıyor. Kayıt aslında aynı cihazın. Veri kaybı yok. İstek hiç gitmezse, okuma kesilirse ya da 502 gelirse hesap bozulmuyor, düğme açık kalıyor.
Beklenen: Sunucudaki içerik bu cihazın gönderdiğiyle aynıysa sessizce eşitlenmeli. Kesintide çıkan "Failed to fetch" de Türkçe olmalı (eskiden beri).

### N10 · Yalnız Mizaç dolu cihaz boş kayıt yazıyor · Ciddiyet 1 · yeni
Adım: Yalnız Mizaç yapılmış cihazda, boş hesapla "hesabıma kaydet". Başka cihazda gir.
Görülen: "Hazırlık kaydın kaydedildi. Sürüm 1", kayıtta hiçbir şey yok. Öteki cihaz "kaldığın yerden devam et" diye bu boş kaydı öneriyor.
Beklenen: "Hesaba gönderilecek çalışma yok; Mizaç bu cihazda kalır" denmeli.

### N11 · Küçükler · Ciddiyet 1
- "Sil ve çık" değerlendirici kalibrasyon kaydını (`aa-kalibrasyon-v1`) bırakıyor · yeni.
- Sıralamada madde en üste çıkınca odak "aşağı taşı" düğmesine geçiyor; fazladan bir Enter maddeyi geri indiriyor · yeni.

### N12 · 90 dakikalık plan ikinci günden sonra 50 dakika · Ciddiyet 1 · P11'in yan etkisi
Adım: Günde 90 dk, yeni kayıt, plan tablosu.
Görülen: İlk gün 85 dk, sonraki altı gün 50 dk ve aynı üç iş. Yetkinlik/liderlik çalışması bir kez işaretlenince plana geri gelmiyor.
Beklenen: Boş kalan süreye tekrar ya da ikinci vaka bloğu gelmeli; ürün kararı.

## Denenmeyenler
- Gerçek Word/Excel ile üretilmiş dosya (openpyxl, python-docx, LibreOffice, reportlab kullanıldı; `fileSharing` elle eklendi), gerçek telefon, ekran okuyucu, canlı vitrin, Docker.
- N1 gerçek eski sürümden alınan localStorage ile denendi; sunucu yeni sürümde temiz başladı.
