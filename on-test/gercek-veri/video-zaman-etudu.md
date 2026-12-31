# Video Zaman Etüdü: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** video-zaman-etudu #62

**Kaynak:** Heizer ve Render kitabındaki çözümlü etüt; demo zaten gerçek video.
**Bağımsız doğru:** kitaptaki sonuç.
**Bulunan:** 15,36 ve 18,07 dk aynı; kitabın elle dışladığı iki süreyi uygulama kendisi buluyor. Teste girdi.
**Açık kalan:** videoda elle kronometre karşılaştırması yapılmadı.
**İngilizce ve masaüstü (22 Aralık 2026):** Gerçek etiketleme videosu İngilizcede bütün sekmelerde ve Excel'de temiz. "PICKING"/"Picking" eşleşmesi ve "1,250" okuması düzeltildi, Windows sürümü CI'daki Windows'ta iki dilde denendi (#66).
**Gerçek Windows, TR ve EN (23 Aralık 2026):** SAFELIFT veri setinin iki gerçek kaldırma videosu (Zenodo 18243098, CC BY-NC-SA 4.0; depoya konmadı). 2.7.2 videoyu açmadı; oynatıcı değişti, aynı bilgisayarda açıldı ve üç adım ölçüldü (#69). İlk adım bitince "1 tam çevrim" yazması düzeltildi.
**2.9.0, gerçek Windows (25 Aralık 2026):** sürüm şeridi "En güncel sürüm (2.9.0)" yazdı. Demo iki gözlemcide 0,700 sn bitiş farkı ve "tanımı farklı". Yetersiz adım gözlemi videoda doğru ana gitti; 299. çevrim reddedildi; bitiş değişince standart süre 9,258 → 9,200 (elle hesapla aynı); ölçülmüş kaydın ortasında Başla üç seçenek sordu. Eşleşmesiz iki etütte boş sayılı cümle bulundu, düzeldi (#81). İnternetsiz denetim denenmedi.
**Çözümlü sorularla (28 Aralık 2026, hesap çekirdeği, tarayıcı sürümü):** Groover, Work Systems, 13. ve 16. bölümün çözümleri.
- **Tutanlar:** denenen 13 standart süre sorusunun 9'u (13.1–13.4, 13.6–13.8, 13.13, 13.14); iş örneklemesinde güven aralıkları ve 1.015 gözlem.
- **Sapma:** eş zamanlı iş makineden uzun sürünce (13.12, 13.16) çevrimi o iş belirler; program onu hiç katmıyordu, standart süre %4,7 ve %6,6 kısa çıkıyordu. #91 ile düzeldi: 2,408 ve 2,113 dk, kitapla aynı.
- **Eksik:** makineye operatörünkinden farklı pay verilemiyor (13.9, 13.10; %3,1 ve %1,9 kısa).
- General Electric çevrim tablosu kaynaklarla aynı.

**2.9.0, gerçek Windows, internetsiz (29 Aralık 2026):** yalnız programın ağ çıkışı kapatıldı (bilgisayarın bağlantısı değil). "Güncellemeler" düğmesi iki dilde de "denetlenemedi" iletisini verdi, program çalışmaya devam etti.
