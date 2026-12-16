# WDL yeniden denetim (8190, 16.12.2026, 1440×900, temiz Chromium, kaynak kod okunmadı)

Özet: 22 iddianın 20'si düzelmiş, 2'si kısmen (M1, M5). 3 yeni ciddi bulgu: N1, N2 Blocker; N3 Major.

| M | Durum | Kanıt |
|---|---|---|
| M1 | Kısmen | Örnek depoda tek adresler doğru. Sevkiyat merkezi (63; 46,5), gidiş-dönüş, elle dik yol / uygulama: A08-060 58,1/58; A01-060 136,5/137; A01-001 188,7/189; A04-030 129,9/130; A01-001→A08-060 turu 193,6/194. Tur 7: 96 m, batı ucuna gitmiyor, raf kesmiyor. Ancak A↔B bloklu turlar 8 m'ye varan fazla (N3), başka planda rota raf içinden geçiyor (N2). |
| M2 | Düzelmiş | Artımlı öneride ilk 10 hareketin hepsi A08'e, 11.'si A07'ye; A01/A02'ye taşıma yok. 1. satır A01-030-04 → A08-060-01 58,7 m; elle (81,75−29,05)+3 kat×2 = 58,7. |
| M3 | Düzelmiş | TR ve EN aynı: 63.564 m, 4,9 dk, 151.935 TL; başlangıç ikisinde de Sevkiyat/Shipping. |
| M4 | Düzelmiş | Takas listesinde (1894 hareket) en büyük kazanç 60,5 m (önce 874,3). |
| M5 | Kısmen | Adresi bulunamayan satır için uyarı Toplama'da ve Genel Bakış kartlarında var ("1 / 1524 …", "1 satır eksik"), eğilim yüzdesi hesaplanmıyor. 1 raf silinerek denendi; tek koridor kalan planda 799 bulunamayan satır da sayıldı. Ama raf yerine koridor silinince aynı yanıltma sürüyor (N1). |
| M9 | Düzelmiş | 5 taşıyıcı silindikten sonra raporda "Senaryo güncelliği: Artımlı 50 hareket: stok güncellendi"; satırda da "güncel değil". |
| M10 | Düzelmiş | Toplama ve Genel Bakış: "Bu sonuç güncel değil: stok güncellendi. Yeniden çalıştırın." |
| M12 | Düzelmiş | 1 raf (150 adres) silindi, 105 taşıyıcısı açıkta: %68 dolu, 968 boş. Elle: (2197−105)/3060 = %68,4; 3060−2092 = 968. |
| M14 | Düzelmiş | Hız 2, maliyet 500: tablo 3,7 dk / 1,6 / 232.610 TL; Hassasiyet tabanı 1,6 / 0,2. |
| M16 | Düzelmiş | Kart 3,7 dk ve 1,6; Eğilim "Son" 223,3 sn ve 1,6. |
| M17 | Düzelmiş | F5 sonrası kartlar ve Toplama sonucu duruyor. |
| M28 | Düzelmiş | −5 sonuca yansımadı (151.935 TL, 2 kişi-saat kaldı). Reddin nedenini söyleyen mesaj görülmedi (küçük). |
| M34 | Düzelmiş | Kat 6: adres adımı ⬜ "Eksik adresleri oluştur", 1 uyarı; üretme penceresi "30 yeni". |
| M36 | Düzelmiş | Yalnız ad değişti, 13×28×18 · 7.42 · koli 6 korundu ve mesajda söylendi. |
| M39 | Düzelmiş | 1.000 → 1000; 1,5 → 1,5; 1.234,5 → 1234,5. EN'de 1,000 → 1000; 1.5 → 1.5. |
| M40 | Düzelmiş | 2026-13-45 ve 2026-02-31 reddedildi; aralık 2026-03-01 → 2026-03-15. |
| M42 | Düzelmiş | Önizlemede ve sonuçta satır satır neden: "satır 4: miktar geçersiz: -2 …"; "4 aktarılacak, 4 reddedilecek". |
| M45 | Düzelmiş | Yanlış biçim, plan dosyası ve bozuk JSON'un üçünde de ekranda mesaj. |
| M49 | Düzelmiş | wdl-karsilastirma.csv 1,55; wdl-ikmal.csv 8,8 / 3,47 / 0,39. |
| M58 | Düzelmiş | "Hareket iş emri" (wdl-is-emri.html) sanal uygulandı: 1984 adım (1894 taşıyıcı, 90'ı geçici alandan), dolu adrese koyma 0, yanlış kaynak 0, geçicide en çok 1, sonda 0; sonuç 2202 taşıyıcıda kayıtlı hedefle fark 0. Adresleme'deki wdl-hareket-listesi.csv sırayla uygulanırsa 859 adım dolu adrese gider; ekranda "öncelik sırasıdır, uygulama sırası değil" notu var, CSV'nin içinde yok. |
| M70 | Düzelmiş | "Hata: Sipariş satırlarının hiçbiri stokta bulunamadı … hesaplanmadı"; örnek kodlar veriliyor, kartlar boş. |
| M88 | Düzelmiş | XX-9 varken katsayı önerilmiyor, nedeni yazıyor. |

## Yeni bulgular

### N1 · Blocker · Yolu olmayan satırlar toplanmış sayılıyor; maliyet düşüyor
- İddia: Kopuk koridordaki adresler tur duraklarından sessizce çıkıyor, ama "lokasyonu bulunamayan satır" 0 kalıyor. Süre, maliyet, eğilim ve karşılaştırma bunu iyileşme gösteriyor (M5'in koridor hâli).
- Adımlar: Örnek veri → Simülasyonu çalıştır → Depo Yerleşimi'nde koridor seç → Sil → yeniden çalıştır → Genel Bakış, Sonuçlar → Karşılaştır.
- Görülen:
  - ANA silinince: 63.564 → 27.876 m, 151.935 → 96.126 TL, eğilim −%37, "500 / 1524 tur / satır", bulunamayan 0. Turlarda "0 m · 60 sn · durak yok".
  - A01-SON + B01-SON silinince: 0 m, 1,5 dk, 47.125 TL, eğilim −%69, yürüme −%100, bulunamayan 0.
  - Ara koridorsuz 4 koridorlu şablon (yeni plan): A01 ve A02'deki satırlar düşüyor, 4.715 TL; aynı veri ara koridorlu planda 7.407 TL.
- Tek işaret Toplama ön koşullarındaki genel "Kopuk koridor var…" notu; sonuç kartı, Genel Bakış ve karşılaştırma tablosunda uyarı görülmedi.

### N2 · Blocker · Başlangıç noktası rafın yanındaysa rota rafın içinden geçiyor
- İddia: Nokta en yakın koridor orta hattına dik bağlanıyor, arada raf olup olmadığına bakılmıyor. Mesafe kısa çıkıyor.
- Adımlar: Yeni plan 60×40 → Şablon (varsayılan 4 koridor, ara koridorlu) → Sevkiyat alanını rafların sağına koy (merkez ≈ 52; 19) → adres üret → stok ve sipariş yükle → çalıştır → "Planda göster".
- Görülen: Çizgi y=19'da A04'ün sağ rafını kesip koridora giriyor (t/sabTrue.png, t/sabFalse.png). 001-A04-060-04: uygulama 88 m; rafın güney ucundan dolaşan yol ≈ 98 m (30,5+16+2,45 = 48,95 tek yön). Doğrulama "0 hata, 0 uyarı".
- Örnek depoda görülmüyor; alanı raf bloğunun yanında olan planları etkiler.

### N3 · Major · Örnek depoda A ve B blokları arasındaki geçiş 8 m'ye varan fazla sayılıyor
- İddia: A01-SON x=48,6'da bitiyor, B01-SON x=48,8'de başlıyor. 0,2 m boşluk yüzünden rota ANA'ya inip geri çıkıyor.
- Adımlar: Örnek veri → Model doğrulama → "001-B03-054-11, 001-A07-058-01".
- Görülen: Uygulama 121 m, elle 113,2 m. A01-SON ve A01-BAŞ'ı 0,2 m uzatınca (uzunluk 44,8, merkez X 26,4) 113 m oluyor. Aynı siparişlerle toplam 63.564 → 60.349 m (−%5,1), 151.935 → 148.652 TL. Çizimde ANA'ya in-çık görünüyor (t/pl_A05_yok.png).
- Plan "0 hata, 0 uyarı" diyor; yan yana iki blok kuran kullanıcı nedeni göremez.

## Zorlanıp sorun çıkmayanlar
- BAŞ ara koridorları silme: tek adres mesafeleri doğru kaldı. A05'i silme: adresleri erişilemez uyarısı aldı, başka lokasyondan toplandı.
- Adresleri 101'den yeniden numaralama: 2202 stok satırının hiçbiri kopmadı, toplam aynı.
- Sipariş ve stok CSV gidiş-dönüşü birebir. Tam yedek temiz tarayıcıda: adres, stok, sipariş, senaryo ve toplama sonucu aynı.
- TR/EN geçişi ve yenileme; hiçbir oturumda sayfa hatası yok.

## Denenmeyen
- Adres CSV'sinin geri içe aktarımı, yalnız plan JSON'unun geri yüklenmesi, çok katlı depo, engel/duvarla kapanan koridor, EN'de tam akış (yalnız simülasyon ve sipariş içe aktarımı denendi).
