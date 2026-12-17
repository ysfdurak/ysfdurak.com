# Termin Olasılığı 0.3.0 · yeniden denetim (Y, 17 Aralık 2026)
Dal claude/tarama-19 (7efdf95), kendi kopyam `Y/klon`, kapı 8442, Chromium 1280 ve 360 px, TR ve EN. Eski veri için bd8d0ba derlenip aynı adreste çalıştırıldı; localStorage, JSON yedeği, Excel ve CSV oradan alındı. Betikler `Y/w`. 57 birim testi geçiyor. Konsol ve sayfa hatası yok.

"Koddan" yazan maddeler ekranda denenmedi, yalnız kod okundu.

## Maddeler
| Madde | Durum | Kanıt |
|---|---|---|
| P1/F1 veri tarihi boş | Kısmen | Boşken sonuç yerine tarih isteniyor (TR, EN, eski kayıt, yenileme). Durum seçilince 17.12.2026 yazılıyor. MCP sonucu yine veriyor ama uyarıyor. **Eskimiş** veri tarihi yakalanmıyor (N2) |
| P2/F3 Bitti, süre boş | Düzelmiş | İşler ve MCP hata veriyor. Eski kayıttaki iş "İşler (1!)" ile görünüyor |
| P3/F11 kendi Excel'i | Düzelmiş | Eski sürüm TR/EN, yeni sürüm TR/EN ve openpyxl ile yeniden kaydedilen dosya okundu |
| P4 içe aktarmada tarihler | Kısmen | Başlangıç, plan ve veri tarihi soruluyor, kapsam yazıyor. Ön izlemede yanlış gün sayısı çıkıyor (N4) |
| P5/F6 iki sekme | Düzelmiş | Ayrı proje, aynı proje, silme ve art arda 8 değişiklikte kayıp yok. Geri al ayrı sorun (N1) |
| P6/F2 aşan "Devam" (K) | Düzelmiş (uyarı) | Uyarı tarihlerin altında; kural bilerek aynı |
| P7/F9 boş risk | Düzelmiş | Tarihler aynı kaldı, yenileyince de. Yarım dolu risk hata veriyor |
| F4/P18 iş silme | Kısmen | Zincir korunuyor, odak doğru. Geri al başka değişiklikleri siliyor (N1), kutu ekran dışında kalabiliyor (N5), yinelenen kodda döngü kuruyor (N3) |
| F5 kod yineleme | Düzelmiş | Boşalt, yinele, düzelt ve yenileyip düzelt denemelerinde bağlar ilk hâline döndü |
| P8, P9 | Düzelmiş | Öncülü bekleyen B ve 40 günlük C: uygulama 33,81/36,24/37,59, bağımsız 33,80/36,23/37,59; iki uyarı çıkıyor. Veri tarihi yoksa N6 |
| P10/F7 | Düzelmiş | Kısıtlı projede metin kısıt ve paralel kol diyor; farklı projede dağılım |
| P11/F22 | Düzelmiş | "Proje süresindeki 1 tatil günü" |
| P13 | Düzelmiş | Tohum ortak (330933697); web ile MCP aynı: 29,8 / 33,7 / 36,1 |
| P14, P23/F12 | Düzelmiş | Varsayımlar sayfası, gerçek tarih hücresi ve ham gün var. Bir kalıntı: N8 |
| P15 | Düzelmiş (uyarı) | "Ali, Veli" uyarısı çıkıyor |
| P16/F23 | Düzelmiş | "27 Kasım 2026 Cum tarihinde bitti, 1 iş günü geç" |
| P17/F17 | Düzelmiş | Girdi değişince tablo siliniyor; girdi sekme ve dil değişiminde duruyor |
| P24/F25 | Düzelmiş | EN Excel/CSV başlıkları İngilizce ve geri okunuyor; TR hücre 8,5 |
| P25/F19 | Düzelmiş | 360 px'te 4 sekme × 2 dil taşma 0; 1366 ve 1280'de tablo kaydırmasız |
| P26, P27/F20 | Düzelmiş | Adres ?lang=en oluyor, yenileyince EN. 01.01.2027 okunuyor. Kalıntı: N9 |
| F8 | Düzelmiş | Kritikliği %0 olan S6 (duyarlılık 0,56) son sırada; MCP de öyle |
| F14, F15 | Düzelmiş | Windows-1254 CSV harfleri doğru; "1.000" uyarılıyor |
| F16 | Düzelmiş | "%30" kabul. 0,3 uyarısı koddan |
| F24 | Düzelmiş | PDF'te 17 iş tam; kullanıcının projesinde demo ibaresi yok |
| P22, F13, F18, P19, P21 | Düzelmiş | P21 ve P22'nin veri tarihi notu ekranda görüldü; geri kalanı koddan |

P12/F10 ve P20 bilerek bırakılmış, denetlenmedi.

**CSV gidiş-dönüş:** Panodan çıkan CSV Windows-1254'e çevrilip yüklendi; kod, ad, süre ve öncüller aynı. Tek fark boş durumun "bekliyor" yazılması, sonucu değiştirmiyor.

## Yeni bulgular
### N1 · "Geri al" aradaki bütün değişiklikleri siliyor · 3 · yeni (gerileme)
- Adım a: R1 riskini sil → S1 kötümserini 5'ten 25'e çıkar → "İş ekle" → riskin "Geri al" düğmesi.
- Görülen a: Risk döndü, ama S1 yine 5 ve eklenen iş yok.
- Adım b: S3'ü sil → proje adını, plan tarihini, tatilleri ve kaynak kısıtını değiştir → Geri al. Görülen b: dördü de eski hâline döndü.
- Adım c: 1. sekmede sil, 2. sekmede aynı projeyi düzenle, 1. sekmede geri al. Görülen c: 2. sekmenin değişikliği kayboldu.
- Beklenen: Yalnız silinen öğe ve bağları dönsün ya da her değişiklikte kutu kapansın.
- Neden: `geriAl`, silme anındaki `proje` nesnesini yazıyor (Isler.jsx `sil`, Ayarlar.jsx `riskSil`).

### N2 · Eskimiş veri tarihi yine geçmiş bitiş veriyor, uyarı yok · 3 · eskiden beri, P1'in devamı
- Adım: Başlangıç 02.11.2026, veri tarihi 20.11.2026, bitmemiş iki iş; bugün 17.12.2026 → Sonuç.
- Görülen: %85 = 26 Kasım 2026, plan %100. Web'de ve MCP'de uyarı yok; alanın adı "Veri tarihi (bugün)".
- Neden şimdi daha önemli: 0.3.0 tarihi kendiliğinden yazıyor ama sonra güncellemiyor. Bugün açılan proje birkaç hafta sonra bu duruma düşer.
- Beklenen: Veri tarihi bugünden eskiyse ve iş sürüyorsa "bugüne al" uyarısı.

### N3 · Yinelenen kodlu satır silinince öncüller yanlış işe bağlanıyor, döngü oluşuyor · 2 · yeni (gerileme)
- Adım: "İş ekle" → yeni satırın kodu S2 (zaten var) → o satırı sil.
- Görülen: "S2 silindi; S3, S6 artık S7 bitince başlıyor" ve "döngü: S3 → S6 → S7". Asıl S2 duruyor.
- Eskiden: Bağ yalnız kopuyordu (koddan).
- Beklenen: Kod başka satırda duruyorsa öncüllere dokunulmasın (`isSil`).

### N4 · Ön izlemede "7033. iş günü" · 2 · yeni (gerileme)
- Adım: "Devam" işi olan bir Excel ya da CSV yükle (TR ve EN).
- Görülen: "kötümser tahmini veri tarihinde (7033. iş günü) dolmuş". Başlangıç yazılınca doğru sayı (23) geliyor.
- Neden: Başlangıç boşken 2000-01-03 konuyor; süzgeç yalnız `gercek_uzun` iletisini eliyor, `devam_asti` kalıyor.

### N5 · Silme iletisi ve "Geri al" ekran dışında kalıyor · 2 · yeni
- Adım: 360 px'te 2. işi sil; ayrıca 1280×900'de 17 işlik panelde 16. işi sil.
- Görülen: Kutu görünür alanın üstünde (−106…−5 px ve −266…−211 px). Kullanıcı ne olduğunu ve geri alabileceğini görmüyor.
- Beklenen: Kutu ekranda sabit dursun ya da silinen satırın yerinde çıksın.

### N6 · Biten proje gelecekte bitmiş görünüyor · 2 · eskiden beri; cümle yeni
- Adım a: Eski kayıt, başlangıç 16.11.2026, veri tarihi yok, iki iş Bitti (4 ve 40 gün). Görülen: "14 Ocak 2027 tarihinde bitti", uyarı yok.
- Adım b: Başlangıç 21.12.2026 (gelecek), iki iş Bitti. Görülen: "1 Ocak 2027 tarihinde bitti", "Hata yok".
- Beklenen: Bitiş bugünden sonraysa uyarı. Geçmiş proje için veri tarihi bütün işler bitse de istensin.

### N7 · Yönetici cümlesi termini hiç etkilemeyen işi gösterebiliyor · 2 · eskiden beri
- Adım: A sabit 10/10/10, R1 riski (%50, 2/5/10) yalnız A'ya; B paralel 1/2/3.
- Görülen: "Termini en çok B oynatıyor"; B'nin kritikliği %0, duyarlılığı 0,01. Oynaklığın tamamı riskten.
- Beklenen: Çarpım sıfıra yakınsa iş adı verilmesin ya da risk söylensin.

### N8 · Excel'de "NaN" yazıyor · 1 · eskiden beri (koddan)
- Adım: Bitti, gerçekleşen 4, üç tahmin boş → Excel. Görülen: Üç süre hücresinde "NaN" metni. CSV'de boş.

### N9 · Küçükler
- Okunamayan tatil satırı sekme değişince siliniyor, ardından "Hata yok" yazıyor · 1 · eskiden beri olabilir, eski sürümde denenmedi.
- Adında "Onay = 3 gün" geçen projenin kendi yedeği "çalıştırılabilir HTML var" diye reddediliyor (`on…=` deseni) · 2 · eskiden beri.
- Başka sekmede başka bir proje değişince buradaki senaryo tablosu siliniyor, girdi duruyor · 1 · yeni.
- Bitmemiş öncülü olan "Devam" işi için uyarı yok (çekirdekte denendi) · 1 · eskiden beri.

## Bağımsız hesap (numpy, 200.000 tur; kaynak kısıtında 20.000) · uygulama 50.000 tur
| Proje | Uygulama %50/85/95 | Bağımsız |
|---|---|---|
| 5 iş | 19,60 / 22,54 / 24,32 · plan %96,9 | 19,61 / 22,54 / 24,36 · %96,9 |
| Yürüyen, 7 iş, tatil ve veri tarihi | 45,17 / 55,85 / 62,60 · %80,6 | 45,19 / 56,08 / 62,63 · %80,0 |
| Sırası ters ve fazla uzun biten iş | 33,81 / 36,24 / 37,59 | 33,80 / 36,23 / 37,59 |
| Ortak risk %35 ve bir boş risk | 19,17 / 24,50 / 27,59 | 19,18 / 24,47 / 27,53 |
| Kaynak kısıtı | 10,54 / 12,26 / 13,31 | 10,56 / 12,29 / 13,33 |

En büyük fark 0,23 iş günü. Hesap doğru; sorunlar girdi ve geri alma tarafında.

## Denenemeyenler
Gerçek telefon, ekran okuyucu, masaüstü Excel (dosyalar openpyxl ile açıldı), gerçek Pusula dosyası, bozuk .xlsx.
