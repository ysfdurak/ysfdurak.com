# Termin Olasılığı · P incelemecisi bulguları (17 Aralık 2026)
Ortam: http://localhost:8412, Chromium 1280×900 ve 360×740, TR ve EN. "B örneği" = A (2/3/5), B (4/5/8, öncül A); başlangıç 16.11.2026.

### P1 · "Veri tarihi (bugün)" boş kalınca bitmemiş projeye geçmiş bitiş tarihi veriyor · Ciddiyet 3
- Adım: Boş proje aç → başlangıç 16.11.2026, plan 30.12.2026, B örneği → A'yı "Devam" yap → Sonuç (bugün 17.12.2026).
- Görülen: "%85 İHTİMALLE 27 Kasım 2026 Cum · Yönetime söylenecek tarih", plan için yeşil %100. B hiç başlamamışken bitiş 3 hafta önce. Durum seçilince "Veri tarihi (bugün)" alanı çıkıyor ama boş; uyarı yok, İşler "Hata yok. Sonuç sekmesi güncel." diyor. Alan 17.12.2026 yapılınca aynı proje 25 Aralık oluyor. Hiç durum seçilmezse alan görünmüyor, sonuç yine geçmişte.
- Beklenen: Başlangıç geçmişteyse ve bitmemiş iş varsa veri tarihi bugünle dolsun ya da sonuç yerine istensin. Etiketteki "(bugün)" kullanıcıya zaten bugünün alındığını düşündürüyor.

### P2 · "Bitti" seçilen ama gerçekleşeni boş iş, hiç başlamamış gibi yeniden hesaplanıyor · Ciddiyet 3
- Adım: B örneği, veri tarihi 17.12.2026; A "Bitti", Gerçekleşen boş → Sonuç ve "Nasıl hesaplandı?".
- Görülen: %50 tarihi 29 Aralık (31,5 iş günü = 23 geçen + A ≈3,2 + B ≈5,3). Üç işli denemede ilk turda biten A 23,0–25,9 arasına, veri tarihinden sonraya konuyor. Uyarı yok, "Hata yok" yazıyor.
- Beklenen: Biten iş geleceğe yazılamaz. Gerçekleşen zorunlu olsun ya da iş bitmiş sayılıp eksiklik uyarıda yazılsın. Sahada "Bitti" işaretlenip sürenin unutulması en sık durumdur.

### P3 · Uygulamanın kendi Excel çıktısı geri yüklenemiyor · Ciddiyet 3
- Adım: Depo paneli kopyası → Excel (.xlsx) → Projeler → Excel / CSV yükle → aynı dosya.
- Görülen: "9 iş · Eksik zorunlu sütun: İş adı, İyimser, Olası, Kötümser"; "Projeyi oluştur" kapalı. 17 işin durduğu "İşler" sayfası yerine ilk sayfa "Sonuç" okunuyor (başlık altındaki 9 satır).
- Beklenen: Zorunlu başlıkları taşıyan sayfa bulunup okunsun ya da sayfa seçtirilsin. Excel'de düzeltip geri yüklemek bu aracın doğal akışı.

### P4 · CSV geri yüklenince başlangıç, plan ve veri tarihi sessizce değişiyor · Ciddiyet 3
- Adım: Aynı panel → İşler (.csv) → geri yükle → Projeyi oluştur.
- Görülen: İş satırları aynı, ama başlangıç 16.11.2026 → 17.12.2026 (yükleme günü), plan ve veri tarihi boş. %85 tarihi 4 Şubat 2027 → 9 Mart 2027. Ön izleme bunu söylemiyor. CSV'de tatil, risk ve kaynak kısıtı için de alan yok.
- Beklenen: Ön izlemede başlangıç ve plan tarihi sorulsun; dosyanın yalnız iş listesini taşıdığı yazsın.

### P5 · İki sekme açıkken bir projedeki değişiklik siliniyor · Ciddiyet 3
- Adım: Sekme 1'de X projesini, sekme 2'de Y projesini aç. 1'de X'in D kötümserini 16 → 40 yap. 2'de Y'nin bir süresini değiştir. 1'i yenile.
- Görülen: Yenilemeden önce sekme 1 ekranında 40, sonra 16. Farklı projeler olmasına rağmen sekme 2 eski listenin tamamını yazıyor; uyarı yok. İki ayrı denemede aynı.
- Beklenen: Kayıttan önce depodaki son hâl okunsun, yalnız değişen proje yazılsın ya da öbür sekmeye haber verilsin.

### P6 · Süresi çoktan aşılan "Devam" işi bugün bitmiş sayılıyor · Ciddiyet 3 · K
- Adım: B örneği, A "Devam", veri tarihi 17.12.2026.
- Görülen: A'nın kötümseri 5 gün, geçen süre 23 iş günü. Hesap A'yı her turda tam bugün bitiriyor: %85 = 25 Aralık, %95 = 25 Aralık "Neredeyse kesin". Uyarı yok. Bağımsız hesabım da aynı kuralla aynı sayıyı verdi (29,1 / 29,6); sorun kuralın kendisinde.
- Beklenen: En çok geciken iş belirsizliği en yüksek iştir, burada ise kalan süresi sıfır. "Kalan süre" sorulsun ya da "A kötümser tahminini aştı, kalan süreyi gir" uyarısı çıksın.

### P7 · "+ Risk ekle" hazır değerlerle sonucu hemen kaydırıyor · Ciddiyet 3
- Adım: 5 işlik örneğin verisiyle kendi projen → İşler → "+ Risk ekle", hiçbir şey yazma → Sonuç.
- Görülen: Adı boş R1, %30, 2/4/8 gün, son iki iş (D, E) ile dolu geliyor ve hesaba giriyor. %85 tarihi 26 Ocak → 3 Şubat 2027, plan olasılığı %17 → %12.
- Beklenen: Alanlar boş açılsın, dolmadan hesaba girmesin. İş sürelerinde uygulanan "varsayılan değer yok" kuralı burada uygulanmamış.

### P8 · Öncülü bitmemiş iş "Bitti" olabiliyor; biten iş geleceğe taşınıyor · Ciddiyet 2
- Adım: A Bekliyor, B (öncül A) Bitti / 6 gün, C (öncül B) Bekliyor; veri tarihi 17.12.2026.
- Görülen: "Hata yok". İlk turda biten B 25,4–31,4 iş gününde, yani bugünden (23) sonra. %85 = 7 Ocak 2027.
- Beklenen: "B bitti ama öncülü A bitmedi" uyarısı; biten işin süresi geleceğe eklenmesin.

### P9 · Biten işin gerçek süresi geçen süreden uzun olabiliyor · Ciddiyet 2
- Adım: A Bitti, Gerçekleşen 40; başlangıç 16.11.2026, veri tarihi 17.12.2026 (23 iş günü geçmiş).
- Görülen: Kabul ediliyor; "bitti" denen iş 40. iş gününde, %85 = 19 Ocak 2027. Uyarı yok.
- Beklenen: "Gerçekleşen süre, başlangıçtan bugüne geçen 23 iş gününden uzun" iletisi. Parmak hatası (4 yerine 40) termini haftalarca oynatıyor.

### P10 · "Neden daha iyimser?" kartı farkı yanlış nedene bağlıyor, bazen tersi doğru · Ciddiyet 2
- Adım ve görülen (kart metni hepsinde aynı, "Aradaki fark birleşme yanlılığından gelir"):
  - Yalnız C'ye %100 olasılıklı 10 günlük risk: PERT 25,4, Monte Carlo 35,6. Farkın neredeyse tamamı risk.
  - Bütün işler Ali'de, kaynak kısıtı açık: en olası plan 27,0, "Klasik PERT, %85" 25,4. %85 değeri en olası plandan küçük çünkü PERT kısıtı görmüyor; fark (31,5) kısıttan.
  - Paralel kol yok, A (1/1/30) → B (1/30/30): PERT 38,1, Monte Carlo 36,7. Klasik hesap daha kötümser.
  - Tek zincir A (200/300/500) → B (100/200/400): 606,6 ve 617,8. Birleşme yok, fark yine ona bağlanıyor.
- Beklenen: Metin duruma göre değişsin (risk, kısıt, paralel kol, çarpıklık). PERT satırı kısıtlı plana göre hesaplansın ya da "kısıtı ve riski görmez" desin.

### P11 · Projeye denk gelmeyen tatiller de "sayılmadı" diye sayılıyor · Ciddiyet 2
- Adım: Başlangıç 21.12.2026, 5 işlik örnek → "sabit resmî tatillerini ekle" → Sonuç.
- Görülen: "7 tatil günü sayılmadı". Proje 28 Ocak'ta bitiyor, araya yalnız 1 Ocak giriyor. 2 ve 3 Ocak (Cmt, Paz) yazılınca da "2 tatil günü sayılmadı" diyor; tarih hiç oynamıyor.
- Beklenen: Proje aralığında iş gününe denk gelen sayı (ilk durumda 1, ikincide 0).

### P12 · Resmî tatil araya girse de hesap onu çalışma günü sayıyor, uyarmıyor · Ciddiyet 2 · K
- Adım: Hazır örnekleri aç. Ayrıca B'si 29/30/33 gün olan iki işlik proje, başlangıç 16.11.2026.
- Görülen: Üç örnek de 1 Ocak 2027'yi iş günü sayıyor (0 tatil girili); 1 Ocak girilince panelin %85 tarihi bağımsız hesapta 4 → 5 Şubat. İkinci projede "Yönetime söylenecek tarih" doğrudan "1 Ocak 2027 Cum".
- Beklenen: "Bu aralıkta 1 resmî tatil var, eklensin mi?" uyarısı; örneklerde tatiller girili gelsin. Araç bu tarihleri zaten biliyor.

### P13 · Aynı proje kopyalanınca ya da yedekten dönünce %85 tarihi değişebiliyor · Ciddiyet 2
- Adım: Yöntem örneğinin aynı verisiyle 8 proje. Ayrıca riskli bir projenin yedeğini 5 kez geri yükle.
- Görülen: Örnekte %85 = 25 Ocak; 8 kopyanın 6'sı 26 Ocak, 2'si 25 Ocak. Yedekten dönen 5 kopyanın 3'ü 29 Ocak Cum, 2'si 1 Şubat Pzt (asıl proje 1 Şubat). Her projede "tohum" farklı. Yardım ise "aynı proje her zaman aynı sonucu verir" diyor.
- Beklenen: Tohum proje kimliğinden değil içerikten üretilsin ya da yedekte taşınsın.

### P14 · Excel raporu hesabın varsayımlarını yazmıyor · Ciddiyet 2
- Adım: Kaynak kısıtı açık, 1 tatil, 1 ortak risk → Excel (.xlsx).
- Görülen: Sonuç, İşler, Eğri sayfalarında üçü de yok. Ekrandaki "Kaynak kısıtı açık · 1 tatil günü sayılmadı · 1 ortak risk hesaba katıldı" satırı dosyaya geçmiyor. İşlerden 38,6 günü yeniden kurmak olanaksız. Panel örneğinde veri tarihi de yok.
- Beklenen: "Varsayımlar" bölümü: veri tarihi, kısıt, tatil listesi, risk satırları.

### P15 · "Ali, Veli" ayrı bir kişi sayılıyor; Ali aynı anda iki işte · Ciddiyet 2
- Adım: A (5 gün, Ali), B (5 gün, "Ali, Veli"), C (1 gün, öncül A,B); kaynak kısıtı açık.
- Görülen: 6,0 iş günü; A ile B paralel. Sorumlular ikisinde de "Ali" olunca 11,0. Uyarı yok.
- Beklenen: Virgülle ayrılan her kişi ayrı kaynak sayılsın ya da "tek ad yaz" uyarısı çıksın.

### P16 · Biten projede "yazı tura" ve "yönetime söylenecek tarih" yazıyor · Ciddiyet 2
- Adım: A ve B "Bitti" (4 ve 6 gün), veri tarihi 17.12.2026, plan 26.11.2026.
- Görülen: Üç kart da 27 Kasım 2026; altlarında "Yazı tura: yarı yarıya", "Neredeyse kesin". Cümle: "%85 ihtimalle 27 Kasım 2026 Cum tarihine kadar biter… Termini en çok A · İş A oynatıyor" (duyarlılık 0,00).
- Beklenen: "Proje 27 Kasım 2026'da bitti, plandan 1 iş günü geç."

### P17 · Senaryoda süre değişince eski sonuç güncelmiş gibi kalıyor · Ciddiyet 2
- Adım: A'nın kötümserini 30 yap → Senaryoyu dene → 12 yap, düğmeye basma. Sonra işi değiştir.
- Görülen: Tablo 30'un sonucunda ("%85 … 4,2 iş günü geç") kalıyor. İş değişince "Önce en az bir tahmini değiştir" yazısıyla eski tablo aynı anda duruyor; hangi girdiye ait olduğu yazmıyor.
- Beklenen: Girdi değişince sonuç silinsin ya da "eski girdiyle" diye işaretlensin; tablo başlığında denenen değerler dursun.

### P18 · İş silme onaysız ve geri alınamıyor; bağımlılıklar da gidiyor · Ciddiyet 2
- Adım: 5 işlik projede A satırında "×".
- Görülen: A anında siliniyor, B ve C'nin öncülü boşalıyor, ikisi de ilk günden başlıyor; "Hata yok". Onay ya da geri al yok. Proje silmede onay var. Klavyeyle silince odak sayfanın başına düşüyor.
- Beklenen: "A silindi, B ve C'nin öncülü kalktı · Geri al" iletisi; odak sonraki satıra geçsin.

### P19 · MS Project öncül biçimi ("1FS+2 gün", "1BB") tanınmıyor, ileti nedeni söylemiyor · Ciddiyet 2 · K
- Adım: Öncül sütununda 1FS+2 gün, 1BB, 3+5 olan CSV yükle.
- Görülen: `2: öncül "1FS+2" projede yok. 2: öncül "gün" projede yok. 3: öncül "1BB" projede yok.` Yalnız bitiş–başlangıç var; bu sınır "Nasıl hesaplandı? · Sınırlar" listesinde yazmıyor.
- Beklenen: En azından "yalnız bitiş–başlangıç desteklenir, beklemeyi sabit süreli iş olarak ekle" iletisi. Kurulum projelerinde bekleme (kürlenme, teslim) olağandır.

### P20 · Biten işler %47 uzun sürmüşken yönetici cümlesi bunu söylemiyor · Ciddiyet 2 · K
- Adım: Depo paneli örneği → Sonuç.
- Görülen: Üstte "%85 ihtimalle 4 Şubat 2027", çok aşağıda "Biten 6 iş … ortalama %47 daha uzun sürdü", hemen altında "tampon gerekmiyor". Kalan işler de %47 uzarsa bağımsız hesabım %85 için 3 Mart 2027 veriyor. Kopyalanan cümlede bu bilgi yok.
- Beklenen: Sapma büyükse uyarı kartların yanında ve kopyalanan cümlede dursun.

### P21 · "Ortalama %47" elle kurulamıyor · Ciddiyet 1
- Adım: Panel örneğinde biten 6 iş: 5/4, 4/3, 9/6, 3/3, 4/3, 6/2.
- Görülen: Aritmetik ortalama %57, toplam oranı 31/21 = %48. %47 yalnız geometrik ortalamayla çıkıyor; ekranda yazmıyor.
- Beklenen: Yöntem yanında yazsın. Sayfa "aynı hesabı Excel'de yapabilirsin" diyor.

### P22 · "Nasıl hesaplandı?" turunda süre aralığın dışında, nedeni yazmıyor · Ciddiyet 2
- Adım: C (4/6/8) işine %100 olasılıklı 10 günlük risk → Nasıl hesaplandı?
- Görülen: "C İş C 17,5 (4–8)". Adım 2 riskten hiç söz etmiyor; kaynak kısıtı açıkken B ile C'nin neden sıraya girdiği de yazmıyor.
- Beklenen: "7,5 + 10 (R1)". "Kara kutu yok" sözü bu durumda tutmuyor.

### P23 · Aynı "53 iş günü" Excel'in iki sayfasında iki ayrı tarih · Ciddiyet 1
- Adım: Panel örneği → Excel.
- Görülen: Sonuç sayfası "En olası sürelerle plan, 53, 2027-01-27"; Eğri sayfası "53, 2027-01-28, 0,1". Biri tam 53, öbürü 53'ün az üstü, ama hücreye yuvarlanmış yazılmış. Ekranda da "26,0 iş günü" bazen 25, bazen 26 Ocak. Tarihler hücrede metin, tarih değil.
- Beklenen: Ham değer ve sayı biçimi; tarih hücresi.

### P24 · İngilizce Excel ve CSV'de Türkçe başlık ve durumlar · Ciddiyet 2
- Adım: ?lang=en → Warehouse performance dashboard rollout → Excel (.xlsx) ve Tasks (.csv).
- Görülen: "Tasks" sayfasında is_kodu, iyimser_gun, gerceklesen_gun… yanında criticality, sensitivity; durum hücreleri "Bitti", "Devam".
- Beklenen: İngilizce çıktı İngilizce başlık ve durum taşısın; içe aktarma code/name/optimistic başlıklarını ve "Done" durumunu zaten okuyor.

### P25 · 360 px'te İşler tablosunda süreler görünmüyor · Ciddiyet 2
- Adım: 360×740 → Depo paneli → İşler.
- Görülen: Tablo 1156 px; ilk görünümde yalnız Kod ve İş adı var. İyimser, olası, kötümser için sağa kaydırmak gerekiyor, bunu söyleyen ipucu yok. Proje adı "Depo performans paneli devreye a" diye kesiliyor, "Nasıl hesaplandı?" sekmesi yarım.
- Beklenen: Telefonda iş başına kart ya da üç süre ilk görünümde; proje adı iki satıra insin.

### P26 · EN seçip sayfayı yenileyince Türkçeye dönüyor · Ciddiyet 1
- Adım: ?lang=tr bağlantısıyla gir → EN → yenile.
- Görülen: Sayfa Türkçe açılıyor; adres EN seçiliyken de ?lang=tr kalıyor. Kopyalanan bağlantı da yanlış dilde açılır.
- Beklenen: Dil düğmesi adresteki lang değerini güncellesin.

### P27 · Tatil kutusu 01.01.2027 biçimini okumuyor · Ciddiyet 1
- Adım: Tatil kutusuna 01.01.2027 yaz.
- Görülen: "Okunamayan tarih: 01.01.2027"; yalnız YYYY-AA-GG geçerli. Üstte İşler "Hata yok" demeyi sürdürüyor, tatil hesaba girmiyor.
- Beklenen: gg.aa.yyyy de okunsun; okunamayan satır üstteki durum kutusunda da görünsün.

## Kaynak formla karşılaştırma (bağımsız Python: beta-PERT, 200.000 tur; kaynak kısıtında 20.000)
Yukarıdaki kural sorunları dışında motor doğru. Fark en çok 0,34 iş günü (kaynak kısıtı, %95); kısıtsız denemelerde en çok yaklaşık 0,3 (çok çarpık iş), çoğunda 0,1'in altında.

| Deneme | Uygulama %50/85/95 | Bağımsız |
|---|---|---|
| 5 iş, tatilsiz | 23,8 / 26,0 / 27,3 · plan %18 | 23,79 / 26,01 / 27,35 · %17,6 |
| 10 paralel iş (5/10/20) | 15,3 / 16,9 / 17,8 · %42 | 15,30 / 16,93 / 17,81 · %42,8 |
| Panel, veri tarihiyle | 56,1 / 58,7 / 60,3 | 56,09 / 58,71 / 60,32 |
| Ortak risk %40 | 25,3 / 29,0 / 31,0 · %11 | 25,34 / 28,99 / 30,92 · %10,6 |
| Kaynak kısıtı, 6 iş | 18,8 / 21,1 / 22,4 | 18,92 / 21,30 / 22,74 |
| Kısıt + tatil + risk | 31,2 / 38,6 / 41,5 | 31,09 / 38,67 / 41,56 |
| Aynı proje, senaryo D 4/5/6 | 25,1 / 32,9 / 35,5 · %6 | 25,13 / 32,80 / 35,38 · %6,4 |

Doğru bulunanlar: hafta sonu ve tatilde başlangıç, hafta sonuna denk plan tarihi, tatil atlama, sabit süreli işler, kesirli süre, klasik PERT (elle 25,4), duyarlılık ve kritiklik. Ondalık virgül ve nokta, döngü, ters tahmin, yinelenen kod ve kod değişince öncülün güncellenmesi de doğru. JSON yedek işleri, tarihleri ve açıklamayı aynen geri getiriyor.

## Denenemeyenler
- MCP sonuçları ile ekran karşılaştırması: bu kurulumda kapı kapalı.
- Başlangıç–başlangıç gibi bağımlılık türleri: uygulamada yok (P19).
- Gerçek telefon, ekran okuyucu ve Excel programı; dosyalar Python ile açıldı.
- Pusula dışa aktarımından gerçek dosya yükleme.
