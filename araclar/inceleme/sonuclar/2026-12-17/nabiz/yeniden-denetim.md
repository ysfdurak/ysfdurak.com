# Nabız yeniden denetim (http://localhost:8182/, 390×844, 16.12.2026 22:22-22:32)

Her betik temiz tarayıcıda, kendi deneme alanında çalıştı. Kaynak kod okunmadı. Sonuç: 23 iddianın 23'ü düzelmiş; düzeltmelerin çevresinde 3 yeni ciddi bulgu var.

| M | Durum | Kanıt |
|---|---|---|
| M1 | düzelmiş | FL-02'ye 600 dk: duruş 23,4 → 33,4 sa; FL-02 K %100 → %98,2, OEE %79,2 → %78,2; FL-AKU Pareto'da 1. sıra. Performans yan etkisi: N2 |
| M4 | düzelmiş | 30 gün seçilince "%87 · 312/357 kontrol · kayıt 7 günlük" |
| M5 | düzelmiş | RT-01'e iki "çalışamıyor" etiketi: duran ekipman 2 → 3 (4 değil) |
| M6 | düzelmiş | FL-03'te süren duruş: listede "Duruyor", Özet 1 → 2; bitirilince 1 |
| M7 | düzelmiş | Elle Kırmızı, sonra bant maddesi: renk Kırmızı ve "çalışamıyor" işareti kalıyor |
| M8 | düzelmiş | Beyaz maddede kutu görünür; işaretlenince renk Kırmızı oluyor |
| M10 | düzelmiş | ST-02: "Duruyor / Emniyet: etiket açılmadı"; kartta, listede ve Özet'te (duran sayısı 1 → 2) |
| M11 | düzelmiş | İkinci operatörün hepsi Tamam kontrolü: "vardiyaya hazır değil", emniyet sorunu duruyor |
| M13 | düzelmiş | RT-04 kontrolünde ve sonucunda "AÇIK ETİKETLER (2)"; RT-02 sonucu "hazır değil, ekipmanı kullanma" |
| M15 | düzelmiş | Hız düşüklüğü 2.010,2 sa, duruştan ayrı başlıkta |
| M16 | düzelmiş | 7 gün 7,7 = 7,7; 30 gün 23,4 = 23,4 sa. 90 gün 71,7 / 72,5 sa (fark 49 dk). Fark varsa "Bunun … dk kadarı OEE'ye girmedi" satırı çıkıyor (ST-01'de 60 dk ile görüldü) |
| M23 | düzelmiş | Aynı maddede ikinci etiket durduruluyor: "Açık etikete git" / "Yine de yeni etiket aç" |
| M24 | düzelmiş | "FL-03 için süren bir duruş kaydı zaten var"; tek kayıt, tek "Bitir" |
| M25 | düzelmiş | "Ne zaman başladı?" alanı var (son 7 gün). 14.12 23:00 + 120 dk: 14.12'ye 60, 15.12'ye 60 dk |
| M30 | düzelmiş | 2/6 yenilemede, geri tuşunda ve dil değişiminde korunuyor. Yan etki: N3 |
| M34 | düzelmiş | RT-MAS β 5,49 noktası ve 3,84-7,39 aralığı ölçek içinde (x=177,5; aralık 157,7-194; SR-TRY x=126,5) |
| M48 | düzelmiş | nabiz-tags-….csv ve nabiz-oee-….csv: başlık, renk, durum, açıklama İngilizce |
| M49 | düzelmiş | SR-TRY ve RT-HID A3'lerinde Türkçe metin yok (kişi ve ürün adları hariç) |
| M58 | düzelmiş | "İlk hedef 14.12, 1 kez ertelendi · Ayşe Koç: 14.12 → 20.12"; CSV'de İlk hedef ve Erteleme sütunları |
| M61 | düzelmiş | Çevrimdışı etiket kuyrukta; 1 kontrol + 2 etiket sırayla ve birer kez gitti |
| M65 | düzelmiş | FL-01, FL-04, FL-08: 19/21 %90 |
| M71 | düzelmiş | RT-HID: gün 9+2+2+diğer 2 = 15; çözen 7+4+3+diğer 1 = 15 |
| M73 | düzelmiş | role="group" + aria-labelledby="madde-bant" |

## Yeni bulgular

### N1 · Major · Çakışan duruşlar toplamda iki kez sayılıyor
- **İddia:** Aynı ekipmanda aynı ya da çakışan zaman aralığına ikinci bitmiş duruş uyarısız kaydediliyor ve süreler toplanıyor. M24'ün engeli yalnız iki süren duruşu kapsıyor.
- **Adımlar:** Operatör Cem Öz; #/durus/FL-06: (1) 14.12 23:00, 120 dk; (2) aynısı; (3) 14.12 23:30, 120 dk, başka tür. Sonra #/kayip.
- **Görülen:** Gerçek duruş 150 dk (23:00-01:30), eklenen 360 dk (FL-06 137 → 497 dk). Üçü de kartta, uyarı yok. Süren duruşun içine düşen bitmiş kayıt da kabul edildi (FL-02, 15.12 10:00, 60 dk). Aynı vardiyada toplam planlı süreyle sınırlanıyor: FL-02, 15.12 09:00, 300 dk iki kez → 300 değil 433 dk.
- **Etki:** İki kişi aynı arızayı girince duruş süresi, kullanılabilirlik ve Pareto yanlış.

### N2 · Major · Uzun duruş performansı %100'ün üstüne çıkarıyor ve şefi yanlış nedene yönlendiriyor
- **İddia:** Duruş girilince o sürenin üretimi değişmiyor; kaybın karşılığı "hız kaybı"ndan düşülüyor. Üretim verisi olan günlerde OEE hiç değişmiyor, duran makine daha hızlı görünüyor; hız kaybı eksiye inebiliyor.
- **Adımlar:** #/durus/SR-01: 13, 14 ve 15.12 09:00, 600'er dk. #/kayip?gun=7.
- **Görülen:** SR-01 K %68,9, P %78,7 → %114,2, OEE %78,4 → %78,4; API hız kaybı -507 dk. Ekran: "Performans %100'ü geçiyor (SR-01): ideal hız düşük tanımlanmış ya da iş adedi yanlış sayılmış". Tek süren duruşla da oluyor: FL-02, 14.12 23:00'ten bugüne 47,5 sa → P %110,8, hız -526 dk.
- **Etki:** K×P×Ka ve süre toplamı aritmetik olarak tutuyor, ama P değeri ve uyarının gösterdiği neden yanlış. Küçük duruşta da performans şişiyor (FL-06, 7 gün: 450 dk ile %79,3 → %84,9).

### N3 · Major (emniyet, kayıt doğruluğu) · Yarım kalan kontrol ve etiket taslağı başka kişiye geçiyor
- **İddia:** Taslaklar ekipmana bağlı, kişiye değil. Aynı telefonda kişi değişince öncekinin işaretleri yeni kişinin adıyla kaydediliyor.
- **Adımlar:** Cem Öz, #/kontrol/KV-03: 4 maddeyi Tamam işaretle (biri emniyet maddesi "Acil stop butonları"). Kişiyi Derya Tekin yap; son maddeyi işaretle, Kaydet.
- **Görülen:** Derya'ya 4/5 dolu geliyor: "Yarım kalan kontrolün geri geldi" (önceki kişinin adı yok). Kayıt: "Derya Tekin · sorun yok", 5 maddenin 5'i. Etikette de aynı: Cem'in #/etiket-ac/KV-02'ye yazdığı açıklama Derya'da hiçbir uyarı olmadan dolu geliyor; etiket "Açan: Derya Tekin" olarak açılıyor.
- **Etki:** Ortak telefonda kişi, bakmadığı emniyet maddesini onaylamış görünüyor. Başka ekipmana taşma yok (FL-06 → FL-05 ve KV-01 → KV-02 boş).

## Zorlanıp sağlam çıkanlar
- **Duran ekipman sayısı:** etiket kapanınca ve duruş bitince düşüyor. Etiket ve süren duruş birlikteyse biri bitince "Duruyor" kalıyor. Kapalı etiketi yeniden açma düğmesi yok, o geçiş denenemedi.
- **Emniyet:** emniyet maddesinde Beyaz seçilemiyor, "çalışamıyor" kilitli. Başka maddeye açılan etiket emniyet sorununu kaldırmıyor; iki emniyet sorunundan birine etiket açılınca öteki kalıyor. Etiket kapanınca kalkıyor. Operatörün Tamam'ı kaldırmıyor, teknisyenin tam kontrolü kaldırıyor. Teknisyenin geç ulaşan eski çevrimdışı kontrolü, sonradan girilen emniyet sorununu silmiyor.
- **Duruş:** süren duruş Kayıp'a yalnız bitince giriyor. Bitişi gelecekte olan duruş reddediliyor. Depo, tip ve ekipman duruş toplamları eşit.
- **Kuyruk:** kişi değişse de etiket ilk açanın adıyla gidiyor. Aynı kontrol yeniden gönderilince ikinci kayıt oluşmuyor.

## Denenmeyen / kesin olmayan
- Vardiya değişiminde (00:00 sonrası) etiketsiz emniyet sorununun sürmesi denenmedi (sunucu saati değiştirilemedi).
- Kuyruktaki etiket "yineDeAc: true" ile gidiyor; çevrimdışı açılan etikette M23 uyarısı büyük olasılıkla çıkmaz. Aynı maddeyle ayrıca denenmedi.
- İngilizce OEE CSV'sinde ondalık virgül var (98,8); İngilizce bölge ayarlı Excel'de nasıl okunduğu denenmedi.

Betikler: <calisma>/is/nabiz/Y/t/
