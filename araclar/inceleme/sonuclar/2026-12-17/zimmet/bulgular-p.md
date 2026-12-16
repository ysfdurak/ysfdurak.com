# Zimmet · Reviewer P bulguları

Ortam: localhost:8402, TR (P22'de EN), sunucu saati 17.12.2026 01:26–01:33 (3. vardiya), her koşuda temiz deneme alanı. Ciddiyet: 3 yanlış/kayıp veri ya da kuralın atlanması · 2 yanıltan/takılan akış · 1 görünüm · K ürün kararı.
Her bulgu yeniden üretildi. "(API)" yazanlar ekrandan değil istekle üretildi. Betikler: a1–a9.py (aynı klasör).

## P01 · Uygunsuz periyodik kontrolden geçen forklift tek cümleyle açılıp teslim ediliyor; ekranda "Zamanında" yazıyor — 3
- Adımlar: amir > #/ekipman/FL-02 > Periyodik kontrol gir: Sonuç "Uygunsuz", not "Zincir uzaması sınır üstü" > Kontrolü kaydet. Sonra "Geri aç" gerekçesi "Denendi sorun yok". Çalışan (Mehmet Kurt) FL-02'yi alır.
- Beklenen: son kontrol sonucu uygunsuz görünür; yeni "Uygun" kontrol girilmeden 1. kapı kapalı kalır.
- Görülen: uygunsuz kayıttan hemen sonra FL-02'de "Periyodik kontrol: Zamanında · son 08.08.2026 · sonraki 08.08.2027"; envanter ve CSV de "Zamanında;2026-08-08". Geri açınca kioskta "Boşta", teslim tamam:true (Z-01473). "Uygunsuz" seçilince rapor no alanı gizleniyor, olumsuz raporun numarası tutulmuyor. Örnek verideki FL-07'de de aynısı: olay "Periyodik kontrol uygunsuz: fren balatası sınırda", ekran "Zamanında"; geri açıp Ali Yılmaz'a verildi.
- Öneri: son kontrolü sonucuyla sakla ("Uygunsuz · 17.12.2026"); uygunsuzluk kapanmadan yalnız yeni uygun kontrol açsın; rapor noyu uygunsuzda da iste.

## P02 · Eski tarihli kontrol girişi daha yeni kontrolü eziyor — 3
- Adımlar: amir > #/ekipman/FL-08 (son 14.05.2026, sonraki 14.05.2027) > tarih 20.12.2025, Uygun, Islak imza, İSG-KATİP işaretli, rapor no boş > kaydet.
- Beklenen: daha yeni kontrol geçerli kalır ya da "daha yeni kayıt var" uyarısı çıkar.
- Görülen: "Yaklaşıyor · 3 gün · son 20.12.2025 · sonraki 20.12.2026", "Son rapor: numarasız". Üç gün sonra forklift boşuna bloke olur.
- Öneri: durumu en yeni tarihli kontrolden hesapla; eskiyi yalnız geçmişe ekle; rapor noyu zorunlu yap.

## P03 · Kalıcı zimmet iadesinde teslim notu siliniyor — 3
- Adımlar: yönetici > TB-03'ü Ayşe Koç'a "Kılıf ve şarj aletiyle" notuyla ver > "Eksik parça", "Şarj aleti yok" ile iade al (API) > #/tutanak/Z-01474.
- Beklenen: teslim notu ve iade notu ayrı satırlarda.
- Görülen: iadeden önce Not "Kılıf ve şarj aletiyle", sonra aynı ZT-2026-003'te Not "Şarj aleti yok". Neyle teslim edildiğinin tek kanıtı tutanaktan kayboluyor.
- Öneri: iki ayrı alan: "Teslim notu", "İade notu".

## P04 · Örnek veri kendi kapısını çiğniyor: eğitim şartı açık Okan Güler'in üzerinde forklift var — 2
- Adımlar: alan açılır açılmaz amir > #/belgeler ve #/vardiya; ekipman geçmişlerinde Okan.
- Beklenen: şart açıkken forklift verilmez; 6 aydan uzun ayrı kalan kişinin o dönemde teslimi olmaz.
- Görülen: Belgeler: "Okan Güler · 6 aydan uzun ayrılık · dönüş 15.12.2026 · bilgi yenileme eğitimi bekleniyor", "Şart açıkken … verilmez". Vardiya: FL-05 Okan Güler, alış 17/12 00:14. Ayrılıkta görünen dönemde (19.10–14.12) 49 teslimi var, 26'sı belge isteyen ekipman. Aynı kişiye RT-02 denenince 2. kapı kapanıyor.
- Öneri: şartı geçmişte teslimi olmayan bir kişiye ver.

## P05 · Belgesi/eğitim şartı düşen kişi ekipmanı taşımaya devam ediyor, kimse uyarılmıyor — 2 K
- Adımlar: FL-06 Rıza Bulut'un üzerindeyken yönetici "İş kazası sonrası işe dönüş" şartı koyar (API).
- Beklenen: kayıtta ve vardiya ekranında "üzerinde FL-06 var, geri al" uyarısı.
- Görülen: 201, uyarı yok; vardiyada FL-06 "Bu vardiyada sahada" arasında sıradan satır. Belge kapısı yalnız teslim anında bakılıyor; Okan/FL-05 (P04) da işaretsiz.
- Öneri: açık zimmeti olup belgesi/eğitimi uygun olmayanlar için vardiyada ayrı uyarı grubu.

## P06 · Arızalı olduğu bildirilen ekipman birinin üzerindeyken bloke edilemiyor — 2 K
- Adımlar: amir > FL-05 (Okan'da) için kullanım dışı, "Fren tutmuyor, acil"; FL-06 (Rıza'da) için uygunsuz periyodik kontrol (API).
- Beklenen: kayıt alınır, iade gelince ekipman kendiliğinden kullanım dışına düşer.
- Görülen: ikisi de 409 "şu an birinin üzerinde; önce iade alın". Çalışan sonra "Sağlam" ile iade edince FL-05 "uygun", boşta; arıza bilgisi hiçbir yerde kalmıyor.
- Öneri: "İadede kullanım dışına al" işareti.

## P07 · Kontrolde "Hayır" denen kusur hasar siciline girmiyor — 2 K
- Adımlar: Ali Yılmaz FL-03 için "Fren ve el freni tutuyor: Hayır" > #/hasar, #/ekipman/FL-03, #/pano.
- Beklenen: fren kusuru ekipmanın sicilinde sayılır ya da dışarıda kaldığı yazılır.
- Görülen: FL-03 kullanım dışı ama "0 hasar/eksik (tüm geçmiş)"; hasar sicilinde FL-03 yok; pano "3 hasarlı iade" aynı kaldı. Yalnız iadede söylenen hasar sayılıyor; hasarla iade eden görünür, teslim alırken bulan görünmez.
- Öneri: "kontrolde bulunan" sütunu ekle, orana ya da ayrı sayaca kat.

## P08 · "Bulundu, iade al" durum sormadan "Sağlam" yazıyor — 2
- Adımlar: amir > #/vardiya > TS-03 (17 saattir kayıp) > "Bulundu, iade al".
- Beklenen: hemen altındaki "Adına iade al" gibi sağlam/hasarlı/eksik sorulur.
- Görülen: tek tıkla {"karar":"bulundu"} => durum "saglam"; TS-03 hemen boşta. Soru, not, onay yok.
- Öneri: aynı iade ekranına (#/e/TS-03?adina=1) götür.

## P09 · Kayıp ekipman geçmişte "iade edilmiş" görünüyor; pano geç iade sayıyor — 2
- Adımlar: TS-03'ü "Kayıp olarak işaretle" > ekipman geçmişi, Zeynep'in #/benim'i, pano.
- Beklenen: iade sütunu boş, "Kayıp 17/12"; geç iade sayısı değişmez.
- Görülen: "İade 17/12 01:30 · 17 sa 24 dk · Kayıp · İadeyi alan: Ayşe Koç"; pano "12 saatten geç iade" 1 → 2. Hiç iade edilmedi.
- Öneri: kapanış türü "kayıp" ayrı olsun; geç iade sayısından çıkar.

## P10 · Panoda kayıp ekipman "Kullanım dışı" sayılıyor — 2
- Adımlar: TS-03'ü kayıp işaretle > #/pano.
- Beklenen: kullanım dışı 2, kayıp 1 ayrı.
- Görülen: "Şu an 3 ekipman kullanım dışı", kutu "3 Kullanım dışı", "0 Kayıp şüphesi"; güncel kayıp hiçbir kutuda yok. Vardiyada aynı sayı "Kullanım dışı / kayıp" adıyla.
- Öneri: panoya ayrı "Kayıp" kutusu ya da vardiyadaki ad.

## P11 · Envanter CSV'si ekrandaki durumu söylemiyor — 2
- Adımlar: amir > #/envanter ile CSV'yi karşılaştır.
- Beklenen: aynı durum adları; alışta saat.
- Görülen: ekranda TS-03 "Kayıp şüphesi", FL-05 "Zimmetli", YK-02 "Periyodik kontrol geçti"; CSV'de üçü de "Uygun". Alış yalnız tarih ("2026-12-16"), 12 saat kuralı dosyadan hesaplanamıyor.
- Öneri: ekrandaki durumu ayrı sütun olarak yaz, alışa saat ekle.

## P12 · Gün sayıları takvim gününe uymuyor — 2
- Adımlar: 17.12.2026'da #/vardiya, #/belgeler, kioskta Volkan + FL-03.
- Beklenen: 05.12 → 12 gün önce; 23.12 → 6 gün; 15.12 → 2 gün önce.
- Görülen: Volkan "Doldu · 13 gün önce · bitiş 05.12.2026" (dünkü engel kaydı "11 gün önce"); Kemal "Yaklaşıyor · 5 gün · bitiş 23.12.2026"; T-07'nin 15/12 15:42 hasarı "dün".
- Öneri: farkı saatten değil takvim gününden hesapla.

## P13 · Sayım: kayıp ekipman listede yok, dolapta bulunursa işaretlenemiyor — 2
- Adımlar: TS-03'ü kayıp işaretle > #/sayim > Ekipman dolabı.
- Beklenen: kayıplar "Kayıp · buradaysa işaretle" diye görünür; işaretlenince amire düşer.
- Görülen: liste 16'dan 15'e iner, TS-03 yok. API'ye bulunan olarak gönderilince 201 döner ama sonuçta adı geçmez (sessizce atılır).
- Öneri: kayıpları listeye koy, "kayıp ama yerinde" sonucu ekle.

## P14 · Sayımda eksik çıkan ekipman vardiya ekranına düşmüyor, "Boşta" kalıyor — 2 K
- Adımlar: Ekipman dolabında yalnız T-01'i işaretle, kaydet > #/vardiya, #/e/T-04.
- Beklenen: "ne eksik" diyen vardiya ekranında "aranacak" listesi.
- Görülen: S-0001 "9 eksik" (T-04 dahil); vardiyada T-04 yok, kioskta "Boşta". Bilgi yalnız sayım ekranında ve ekipman olayında.
- Öneri: vardiyaya "Sayımda bulunamayan" grubu.

## P15 · Sayım yaparken bölge değiştirince işaretler siliniyor — 2
- Adımlar: #/sayim > T-01'i işaretle > Şarj alanı > Ekipman dolabı.
- Beklenen: işaret durur ya da uyarı çıkar.
- Görülen: T-01 işaretsiz, uyarı yok.
- Öneri: bölge başına taslak tut.

## P16 · "Sayılmaz" yazan ekipman işaretlenebiliyor ve sayıya giriyor — 1
- Adımlar: Sayımda T-07 (Kullanım dışı · sayılmaz) kutusu açık; dolaba ["T-07","TS-02", iki kayıp] gönder (API).
- Beklenen: kutu kapalı ya da sayı dışında.
- Görülen: "9 beklendi, 2 işaretlendi" ama 8 eksik (9−2≠8).
- Öneri: kutuyu kapat ya da özette ayır.

## P17 · "İadeyi o ya da amir yapabilir; kim olduğunu değiştir" çıkmaza götürüyor — 2
- Adımlar: çalışan rolü > #/e/T-10 (Cem Öz'de) > Kim: Ayşe Koç (amir) > Sağlam > iade et.
- Beklenen: yazı doğruysa iade alınır; değilse nasıl yapılacağı söylenir.
- Görülen: 403 "T-10 senin üzerinde değil." Yalnız üstteki rol amire çevrilince oluyor; yazı bunu söylemiyor. (PIN'li kurum kurulumu denenmedi.)
- Öneri: metin "Amir bunu Vardiya ekranından alır"; amir seçilince aynı açıklama.

## P18 · İade tutanağı teslim tutanağının metniyle basılıyor — 2
- Adımlar: TB-01'i hasarlı iade al > #/tutanak/Z-01471.
- Beklenen: iadeyi anlatan metin; teslim eden Ayşe, teslim alan Nihat; tarihte yıl.
- Görülen: başlık "Zimmet İade Tutanağı", metin "Teslim alan, ekipmanı sağlam ve çalışır halde aldığını…", imzalar "Teslim eden Nihat / Teslim alan Ayşe", "İade durumu Hasarlı". Tarihler yılsız: "19/08 10:00".
- Öneri: iade için ayrı metin ve imza sırası; tarihler 19.08.2026 10:00.

## P19 · Kaybolan ya da çalınan tablet kaydedilemiyor — 2 K
- Adımlar: TB-02 için kayıp işaretle (API); #/kalici'de ara.
- Beklenen: yöneticinin kayıp kaydı açabilmesi.
- Görülen: 409 "Kalıcı zimmet kayıp şüphesine düşmez."; ekranda yalnız "Tutanak" ve "İade al". Tek yol sahte iade.
- Öneri: kalıcı zimmete "Kayıp/çalıntı tutanağı".

## P20 · QR okutan ilk ziyaretçi ekipmanı kaybediyor — 2 K
- Adımlar: temiz tarayıcı, 390 px > #/e/FL-03 > Deneme alanını aç.
- Beklenen: alan açılınca FL-03 sayfası.
- Görülen: adres #/ olur, giriş sonra rol seçimi gelir; FL-03'ten iz yok.
- Öneri: hedef adresi sakla, rolden sonra aç.

## P21 · Bir operatör aynı anda forklift ve reach truck alabiliyor — 2 K
- Adımlar: Ali Yılmaz'a T-01, FL-01, RT-01, TP-01, YK-01 sırayla (API).
- Beklenen: sürülen araçlardan bir kişide tek açık zimmet (ya da uyarı).
- Görülen: beşi de 201; 3. kapı yalnız aynı türe bakıyor. Üç araç birden bir kişide, filo boşuna dolu görünüyor.
- Öneri: "sürülen araç" grubu için ortak sınır.

## P22 · Küçük metin ve sayı sorunları — 1
- #/benim geçmişinde kayıp satırının durumu ham anahtar: "kayip" (Zeynep, TS-03).
- EN vardiyada kutu adı "Blocks (24 saat)"; "1 items left over".
- T-07 engel metninde çift nokta: "…tepki vermiyor..".
- Yönetici Ayşe adına TB-01'i alınca "120 gün senin üzerindeydi. Teşekkürler."
- Ali (1. vardiya, 08:00–16:00) 01:28'de alınca "Vardiya sonunda (08:00) iade et": kişinin değil saatin vardiyası.
- Belge bitişine bugün yazılınca kabul ediliyor, hata metni ise "bugünden sonra olmalı".

## P23 · Yıllık eğitime 10 yıllık bitiş giriliyor — 2 K
- Adımlar: yönetici > Mehmet Kurt, Yüksekte çalışma, bitiş 01.12.2036 (API).
- Beklenen: tanımlı süre 12 ay; uyarı ya da ret.
- Görülen: 201, "Geçerli", kalan 3637 gün; kemer kapısı 10 yıl açık.
- Öneri: türün süresini aşan bitişte onay iste.

## P24 · Aynı kişiye ikinci kalıcı tablet sessizce veriliyor — 1 K
- Adımlar: TB-01'i olan Ayşe Koç'a TB-03.
- Beklenen: "üzerinde TB-01 var" uyarısı.
- Görülen: ZT-2026-003 açıldı, uyarı yok; katalogda tablet için sınır 1.
- Öneri: uyar, gerekçeyle geçir.

## Denendi, sorun çıkmadı
- Yetki: çalışan 12 okuma ve 8 yazma ucunda 403; amir pano, denetim, belge, eğitim şartı ve kalıcı zimmet yazmada 403; sahte rol reddedildi.
- Dört kapı doğru sırayla; boş, eksik ve metin ("false") cevapla teslim yok. Üzerinde kayıp şüpheli telsiz varken ikinci telsiz verilmedi.
- Aynı anda 6 istek aynı terminale: 1 teslim. Aynı kişiye aynı anda 4 terminal: 1 teslim. Bayat sekme doğru reddedildi. Teslim ve sayımda çift tık tek kayıt.
- Bugün biten belgeyle teslim oluyor; dünkü tarih reddediliyor.
- Pano yeniden hesaplandı: 731 teslim, 3 hasar, 1 geç iade ve altı türün kullanım oranı geçmişten birebir çıktı. Aynı ekipmanda çakışan zimmet yok.
- CSV formül koruması çalışıyor.

## Bakılamadı
- Sunucu saati değiştirilemediği için gece yarısı ve 12 saat sınırının canlı geçişi; PIN'li kurum kurulumu; yazdırma çıktısı.
