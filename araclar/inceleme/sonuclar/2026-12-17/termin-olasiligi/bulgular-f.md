# Termin Olasılığı · bulgular (F)

Ortam: Chromium, 1366 px ve 390 px, TR ve EN, gün 17 Ara 2026. Ana deneme projesi 9 işlik depo raf kurulumu (S1 keşif … S9 kabul testi), başlangıç 21 Ara 2026. Temel hesap bağımsız bir Monte Carlo ile karşılaştırıldı (200.000 tur): %50/%85/%95 için 49,9/57,0/61,3 gün, uygulama 49,9/57,0/61,5. Çekirdek hesap doğru; sorunlar ağırlıkla sürmekte olan proje, veri koruma ve açıklama metinlerinde.

### F1 · Başlamış projede veri tarihi boşken bitiş geçmişte çıkıyor, plan %100 tutuyor görünüyor · 3
Adım: CSV yükle: A 2-3-5 Bitti, B 5-8-12 Devam (öncül A), C 3-4-6 Bekliyor (öncül B). Başlangıç 02.11.2026, plan 08.01.2027. "Veri tarihi (bugün)" alanına dokunma.
Görülen: Bugün 17 Ara 2026 iken "%85 ihtimalle 25 Kasım 2026", "%95 26 Kasım 2026", plan olasılığı %100. B ve C bitmemiş. Uyarı yok, İşler sekmesinde "Hata yok" yazıyor. Veri tarihi 17.12.2026 girilince %85 tarihi 11 Ocak 2027, plan olasılığı %83 oluyor.
Beklenen: Başlangıç geçmişteyse ve bitmemiş iş varsa veri tarihi bugünle dolsun; boş bırakılırsa sonuç yerine belirgin uyarı çıksın.

### F2 · Süresini çoktan aşmış "Devam" işi dün bitmiş sayılıyor · 3
Adım: Tek iş 2-3-5, durum Devam, başlangıç 02.11.2026, veri tarihi 17.12.2026 (33 iş günü geçmiş).
Görülen: %50, %85 ve %95'in üçü de 16 Aralık 2026 (33,0 gün), yani veri tarihinden bir gün önce. Arkasına 3-4-6 günlük iş eklenince %85 23 Aralık oluyor; gecikmiş işe kalan süre hiç eklenmiyor. Uyarı yok.
Beklenen: Kötümser tahminini aşmış devam işi için kalan süre sorulsun ya da "tahmin aşıldı, yeni tahmin gir" uyarısı çıksın. Kalan süre alanı da yok.

### F3 · Gerçekleşeni boş "Bitti" işi yapılmamış sayılıp bugünden yeniden başlatılıyor · 3
Adım: F1'deki proje, veri tarihi 17.12.2026. A işi Bitti, gerçekleşen bir kez boş, bir kez 3.
Görülen: Boşken %85 = 11 Ocak 2027, 3 girilince 23 Aralık 2026. Yalnız Bitti işi (2-3-5) olan projede de bitiş 22 Aralık 2026 çıkıyor. İçe aktarma ve İşler sekmesi hiçbir uyarı vermiyor.
Beklenen: "A bitti ama gerçek süresi yok" hatası ya da uyarısı; iş yeniden başlatılmasın.

### F4 · İş silinince bağımlılık zinciri sessizce kopuyor, termin yarıya iniyor · 3
Adım: 9 işlik projede "S3 işini sil" (S2 → S3 → S7 zinciri).
Görülen: Onay ve geri al yok. S7'nin öncülü "S3, S4" iken "S4" oldu; S2'ye bağ kalmadı, raf montajı statik onayı beklemiyor. %85: 57,1 günden 28,6 güne düştü. "Hata yok. Sonuç sekmesi güncel." yazıyor. S7, S2'ye bağlansaydı bağımsız hesapla %85 30,8 gün olurdu.
Beklenen: Silinen işin öncülleri ardıllarına aktarılsın ya da sorulsun; geri al bulunsun.

### F5 · Kod yanlışlıkla yinelenip düzeltilince başka işlerin öncülü bozuluyor · 3
Adım: S3 satırının koduna S2 yaz, Tab; hatayı görüp yeniden S3 yaz, Tab.
Görülen: S6'nın öncülü S2 iken S3 oldu (WMS adres tanımları artık raf tedarikini bekliyor). Ekranda "Hata yok". Temiz projede S3'ün kodunu boşaltınca S7'nin öncülü ", S4" oluyor, kod geri yazılsa bile düzelmiyor; mesaj: `S7: öncül "undefined" projede yok`.
Beklenen: Kod geçersizken (boş ya da yinelenen) öncüllere yansıtılmasın; düzeltilince ağ ilk hâline dönsün.

### F6 · Aynı proje iki sekmede açıkken önceki değişiklik uyarısız siliniyor · 3
Adım: Projeyi iki sekmede aç. 1. sekmede S1 olasısını 3'ten 4'e, sonra 2. sekmede S2 olasısını 8'den 9'a çevir. 1. sekmeyi yenile.
Görülen: S1 yeniden 3, S2 9. İlk sekmedeki düzenleme kayboldu, uyarı yok.
Beklenen: Sekmeler eşitlensin ya da "başka sekmede değişti" uyarısı çıksın.

### F7 · "Aradaki fark birleşme yanlılığından gelir" cümlesi çoğu durumda yanlış · 2
Adım: (a) Yalnız tek ortak risk ekle. (b) Ali'ye iki adet 5-5-5 paralel iş ver, kaynak kısıtını aç.
Görülen: (a) Riskten önce Klasik PERT 56,6, Monte Carlo 56,9; riskten sonra 56,6 ve 58,6. Farkın neredeyse tamamı riskten, metin yine birleşme yanlılığı diyor. (b) PERT 5,0, Monte Carlo 10,0; fark tümüyle kaynak kısıtından, metin aynı.
Beklenen: Metin açık olan etkenleri (risk, kaynak, veri tarihi) saysın; birleşme payı ayrı verilsin.

### F8 · Termini oynatmayan iş "Termini en çok oynatan işler"de üst sırada · 2
Adım: 9 işlik projede S8 ve S9'u etkileyen ortak risk ekle (%30, 2-4-8 gün).
Görülen: S8 El terminali kurulum duyarlılık 0,31 ile 4. sırada, kritikliği %0; kritikliği %100 olan S7 Raf montajı 0,29 ile altında. S8'in korelasyonu S9'u da geciktiren ortak riskten geliyor. Risk yokken S8'in duyarlılığı 0,00.
Beklenen: Sıralama kritikliği de hesaba katsın ya da risk ayrı satır olsun; yönetici kritik olmayan işi hızlandırmaya yönelmesin.

### F9 · "+ Risk ekle" adsız varsayılan riski hemen hesaba katıyor · 2
Adım: Risk ekle'ye bas, hiçbir şey yazmadan Sonuç'a geç.
Görülen: Risk kendiliğinden %30, 2-4-8 gün ve son iki iş (S8, S9) ile dolu geliyor. Plan olasılığı %79'dan %71'e, %85 tarihi 9 Mart'tan 11 Mart 2027'ye kaydı. Raporda adı "R1 R1".
Beklenen: Ad ve olasılık girilene kadar taslak kalsın, hesaba katılmasın.

### F10 · Tatil girilmemişse "Yönetime söylenecek tarih" 1 Ocak olabiliyor · 2
Adım: 12 biten ve 2 bekleyen işli proje: başlangıç 01.07.2026, veri tarihi 17.12.2026, tatil alanı boş.
Görülen: %85 kartı "1 Ocak 2027 Cum · Yönetime söylenecek tarih". Hazır "İade" örneği de 1 Ocak'ı iş günü sayıyor: 21 Ara–12 Şub arası 40 iş günü gösteriyor. Tek ipucu sayfa sonundaki genel not.
Beklenen: Proje aralığına sabit resmî tatil düşüyorsa uyarı ve tek tıkla ekleme; örneklerde tatiller girilmiş olsun.

### F11 · Uygulama kendi Excel çıktısını geri okuyamıyor · 2
Adım: Sonuç → Excel (.xlsx), inen dosyayı "Excel / CSV yükle" ile aç.
Görülen: "Eksik zorunlu sütun: İş adı, İyimser, Olası, Kötümser", "Projeyi oluştur" kapalı. İlk sayfa "Sonuç" okunuyor, doğru başlıkları taşıyan "İşler" sayfasına bakılmıyor.
Beklenen: Uygun başlıklı sayfa bulunsun ya da sayfa seçtirilsin.

### F12 · Excel çıktısı sonucu yeniden üretmeye yetmiyor, tarihler metin · 2
Adım: 7 tatil ve 1 ortak riskle hesaplanmış projeyi Excel'e aktar, üç sayfayı aç.
Görülen: Tatiller, riskler ve uyarılar dosyada yok; %85 = 58,8 günün neden klasik 56,6'dan büyük olduğu anlaşılmıyor. Bütün tarihler metin hücresi ("2027-03-12"), süzme ve çıkarma yapılamaz. Duyarlılık tek ondalıkla biçimli: 0,79 → 0,8, 0,09 → 0,1.
Beklenen: "Varsayımlar" sayfası (tatil, risk, kaynak, veri tarihi), gerçek tarih hücresi, iki ondalıklı duyarlılık.

### F13 · Sapma uyarısı uygulamada olmayan bir senaryoyu öneriyor · 2
Adım: 12 biten işi olan projede Sonuç → "Biten işlerde tahmin sapması" metnini oku, Senaryo sekmesine geç.
Görülen: Metin `"%30 iyimser ekip" senaryosunu dene` diyor. Senaryo ve İşler sekmelerinde bu ad geçmiyor, karşılık gelen düğme yok.
Beklenen: Senaryo hazır seçenek olarak bulunsun ya da öneri kaldırılsın.

### F14 · Türkçe Windows kodlamalı CSV'de harfler bozuluyor, uyarı yok · 2
Adım: Windows-1254 kodlamalı CSV yükle, iş adı "Şişli ölçüm".
Görülen: Proje oluşuyor, yönetici cümlesinde ad "�i�li �l��m". Önizleme uyarmıyor ve iş adlarını göstermiyor.
Beklenen: Geçersiz UTF-8 görülünce Windows-1254 denensin; önizlemede ilk birkaç satır gösterilsin.

### F15 · Binlik noktalı süre bin kat küçük okunuyor · 2
Adım: CSV'de 1.000 / 1.200 / 1.500 günlük iş yükle.
Görülen: Uyarı yok; %50 bitiş 1,2 iş günü, 18 Aralık 2026. Aynı dosyada ondalık virgül de (4,5) kabul ediliyor.
Beklenen: Üç haneli noktalı sayı belirsiz sayılıp önizlemede sorulsun.

### F16 · Risk olasılığına 0,3 yazınca %0,3 sayılıyor · 2
Adım: "Olasılık %" alanına 0,3 yaz (%30 niyetiyle); sonra "%30" dene.
Görülen: 0,3 uyarısız kabul, gerçekleşme "%<1", risk fiilen yok. "%30" ise "%0 ile %100 arasında olmalı" hatası veriyor.
Beklenen: 1'den küçük değerde "%30 mu demek istedin?" uyarısı; "%30" yazımı kabul edilsin.

### F17 · Senaryoda girdi değişince eski sonuç yeni girdinin altında kalıyor · 2
Adım: İade örneği, E olası 9 → "Senaryoyu dene"; sonra olasıyı 10 yap. Ayrıca olasıya 3 yazıp (iyimser 6) dene. Sonra Sonuç sekmesine gidip dön.
Görülen: Girdi 10 iken tablo 9'un sonucunu (19 Şub 2027, 44,5) gösteriyor. Geçersiz girişte hata çıkıyor, eski tablo duruyor. Sekme değişince senaryo tümüyle siliniyor.
Beklenen: Girdi değişince sonuç "güncel değil" olsun ya da silinsin; senaryo sekme geçişinde korunsun.

### F18 · Ekran okuyucuda hangi işin hücresinde olunduğu anlaşılmıyor · 2
Adım: İşler tablosunda Tab ile gez; S1 iyimserine 9 yaz (olası 3).
Görülen: Her satırda etiketler aynı: "Kod", "İyimser", "Olası"; 13 işte 13 ayrı "İyimser". Hatalı alanda `aria-invalid` yok, hata listesi canlı bölge değil, odak sıradaki hücreye geçiyor ve hata duyurulmuyor.
Beklenen: "S1 iyimser" gibi etiket, `aria-invalid` ve hataya bağlanan açıklama, duyurulan hata listesi.

### F19 · İşler tablosunda Gerçekleşen ve sil sütunu 1366 px'te görünmüyor · 2
Adım: 1366 px genişlikte İşler sekmesini aç.
Görülen: "GERÇEKL…" başlığı kesik, gerçekleşen alanının yarısı ve sil düğmesi kartın dışında; yatay kaydırma gerekiyor. Sayfa içeriği 1088 px'e sınırlı, yanlarda 139'ar px boş. Sürmekte olan projede en çok kullanılan alan bu.
Beklenen: Tablo boş genişliği kullansın ya da sütunlar daraltılsın.

### F20 · Tatil kutusu yalnız YYYY-AA-GG kabul ediyor, üstte "Hata yok" yazıyor · 2
Adım: Tatil alanına 01.01.2027 yaz; sonra 2027-01-04..2027-01-08 dene.
Görülen: İkisinde de "0 gün girildi"; "Okunamayan" notu yalnız kutunun yanında. Sayfa başındaki yeşil kutu "Hata yok. Sonuç sekmesi güncel." demeyi sürdürüyor, tatil hesaba girmiyor.
Beklenen: GG.AA.YYYY ve tarih aralığı kabul edilsin (bayramlar 3–4 gün); okunamayan satır üstteki durum kutusuna yansısın.

### F21 · Tahmin sapması özeti ile kategori tablosu farklı yöntemle hesaplanıyor · 1
Adım: "Depo performans paneli" örneği; biten 6 işin olası ve gerçekleşeni: 4/5, 3/4, 6/9, 3/3, 3/4, 2/6.
Görülen: "Ortalama %47 daha uzun" toplamların oranı (31/21 = 1,48). Kategori satırı "Analiz ×1,19" ise oranların ortalaması (toplam oranı 12/10 = 1,20). Aynı yöntemle özet %57 olurdu.
Beklenen: Tek yöntem ve kısa tanımı.

### F22 · "7 tatil günü sayılmadı" projeyi etkilemeyen günleri sayıyor · 1
Adım: Başlangıç 21.12.2026, "sabit resmî tatilleri ekle", Sonuç'a bak.
Görülen: Yedi tarihin yalnız biri (1 Ocak) %95 tarihi 19 Mart 2027'den önce. "Sayılmadı" sözü "tatiller hesaba katılmadı" diye de okunuyor.
Beklenen: "Proje aralığında 1 tatil günü atlandı".

### F23 · Bitmiş ya da belirsizliği olmayan projede tahmin dili sürüyor · 1
Adım: İki işi de Bitti (gerçek 4 ve 9) olan proje; ayrıca bütün işleri sabit süreli (3-3-3, 2-2-2) proje.
Görülen: Bitmiş projede üç kart da 18 Kasım 2026, altlarında "Yazı tura: yarı yarıya"; cümle "%85 ihtimalle … biter. Termini en çok A · x oynatıyor". Sabit süreli projede de "en çok A oynatıyor" yazıyor, oynaklık sıfır.
Beklenen: "Proje 18 Kasım'da bitti, plandan 3 iş günü geç" ve "belirsizlik girilmedi" metni.

### F24 · Yazdır / PDF çıktısında ekran artıkları var, liste eksik · 1
Adım: İade örneği, yazdırma görünümünden A4 PDF al, iki sayfayı aç.
Görülen: "Kopyala", "+ 5" ve boş "Dışa aktar" kartı basılıyor; 13 işin 5'i kâğıtta yok. "Demo · veriler kurgusal" ibaresi kullanıcının kendi projesinin PDF'inde de çıkıyor; yöneticiye giden rapor kurgusal görünür.
Beklenen: Düğmeler gizlensin, liste tam basılsın, demo ibaresi yalnız örneklerde olsun.

### F25 · Dışa aktarılan ve girilen değerlerde dil karışıyor · 1
Adım: CSV'de 4,5 günlük işi yükle, TR İşler sekmesine bak. EN'de Excel, CSV ve şablonu indir.
Görülen: TR'de hücre ve iş ağı "4.5" (noktalı) gösteriyor, sonuçlar virgüllü (49,9). EN Excel'de sayfa adı "Tasks", başlıklar `is_kodu, iyimser_gun, kotumser_gun`, son iki sütun `criticality, sensitivity`. EN şablon ve CSV başlıkları da Türkçe.
Beklenen: TR'de ondalık virgül; EN dosyalarda İngilizce başlık (içe aktarma ikisini de tanısın).
