# Arıza Defteri · ilk kez gören gözüyle

Yalnız 6 ekran görüntüsüne bakıldı (pano; bilgisayar ve telefon). Tıklama ve kaydırma denenmedi. Maddeler aday bulgudur, karar değildir.

**İlk 5 saniye:** "Depodaki makinelerin arıza özeti" olduğu anlaşılıyor. Benden ne istendiği anlaşılmıyor: yapılacak iş (geciken bakım, tekrarlayan arıza) sıfırlı kartların ve akışın altında.

1. **"Arıza" iki yerde iki ayrı şey sayılıyor** · pc-pano-1, pc-pano-2
   - Ne gördüm: Üst kart "son 7 günde 6" arıza diyor. Akışta o 7 günde bakım dışı 6 kayıt var, ama 4'ü "Küçük duruşlar". Tablo notu ise "yalnız arıza sayılır, küçük duruş ayrı" diyor; bu tanımla 7 günde 2 arıza var (ikisi de RT-03).
   - Etkisi: Yönetici toplantıda 6 mı 2 mi diyeceğini bilemez.
   - Öneri: Kartta "2 arıza + 4 küçük duruş" yaz ya da kartın adını "duruş kaydı" yap.
   - Güven: yüksek

2. **75 dakikalık kayıt "küçük duruş", ekipmanın arızası 0** · pc-pano-1, pc-pano-2
   - Ne gördüm: FL-05 "Uyarı ışığı / sensör hatası" 75 dk sürmüş, teknisyen müdahale etmiş, yine de "Küçük duruşlar". Tabloda FL-05 arıza 0, MTTR "–". FL-01 (45 dk) ve FL-03 (41 dk) aynı. FL-08'in 45 dk'lık akü soketi ise arıza.
   - Etkisi: Küçük duruş sahada birkaç dakikalık, operatörün giderdiği duruştur. Sınıf süreye bakmayınca Pareto'nun ikinci sırasındaki sorun arıza sayısında ve MTTR'de görünmüyor.
   - Öneri: Süre eşiği koy ya da teknisyen gerektiren kaydı arıza say; eşiği ekranda yaz.
   - Güven: yüksek (görülen), orta (doğru sınıf için bakımcıya sorulmalı)

3. **Telefonda ekipman tablosu kesik, geciken bakım görünmüyor** · tel-pano-3, tel-pano-4
   - Ne gördüm: Duruş sütunu yarım ("45 d"); MTTR, MTBF, kullanılabilirlik, en sık arıza ve bakım ekran dışında. Yana kaydırma ipucu yok. Satırlar görünmeyen metin yüzünden farklı yükseklikte ve boş.
   - Etkisi: Sahadaki kişi makinesinin bakım tarihini göremez, sayfayı bozuk sanabilir.
   - Öneri: Telefonda ekipman başına kart: ad, duruş, en sık arıza, bakım.
   - Güven: yüksek

4. **Yapılacak iş sıfırların altında** · pc-pano-1, tel-pano-1
   - Ne gördüm: En büyük yazılar "0 / 0 / 0 dk / %99,8". Asıl değerli bölüm "Dikkat çekenler" telefonda yaklaşık 1.100 piksel aşağıda.
   - Etkisi: "Sorun yok" izlenimi doğuyor; oysa iki kırmızı uyarı ve bir geciken bakım var.
   - Öneri: "Dikkat çekenler"i kartların hemen altına al; telefonda akıştan önce gelsin.
   - Güven: yüksek

5. **Adı "defter" ama kayıt yolu görünmüyor** · hepsi
   - Ne gördüm: Arıza bildirme düğmesi, kaydın nereden geldiği ya da nereye yazılacağı yok. Tek eylemler dil, CSV ve geri bildirim.
   - Etkisi: "Ortak kayıt" bekleyen kişi arızayı nereye yazacağını arar; "Geri bildirim ver"i arıza bildirimi sanabilir.
   - Öneri: Kayıt başka bir yerden geliyorsa bir cümle ve bağlantıyla söyle.
   - Güven: orta (pano bilerek salt okunur olabilir)

6. **"Canlı" sözcüğü gördüğümle uyuşmuyor** · pc-pano-1, tel-pano-1
   - Ne gördüm: "Sentetik veri · canlı" aynı etikette. "Canlı akış"ın altında "Gelecek saatlerin kaydı önceden yazılı" yazıyor; son kayıt dünden.
   - Etkisi: İlk gelen veriye güvenini yitirir; cümle geliştiriciye ait bir ayrıntı.
   - Öneri: Bölüme "Son kayıtlar", etikete "Örnek veri" de; açıklamayı sayfa altındaki nota taşı.
   - Güven: yüksek

7. **Telefonda Pareto'da arıza adları okunmuyor** · tel-pano-2
   - Ne gördüm: "Hidrolik k…", "Uyarı ışığ…", "Tray / kla…". Yer RT-HID gibi kodlara gitmiş; bazı satırlarda "1 kez" alta kayıyor.
   - Etkisi: Grafik neyin en çok durdurduğunu söyleyemiyor.
   - Öneri: Telefonda kodu gizle, adı tek başına üst satıra al.
   - Güven: yüksek

8. **Aynı "duruş" iki bölümde iki kapsamla** · pc-pano-1, pc-pano-2
   - Ne gördüm: Pareto "toplam duruş süresi" içinde "Çatal hasarı / yükte hasar" 67 dk var. Ekipman tablosunda bu türü taşıyan satır yok; FL-06'da sensör dışında ikinci bir küçük kayıp var ama duruş yalnız 47 dk. Tablonun toplamı Pareto'dan yaklaşık bu kadar eksik.
   - Etkisi: İki toplamı karşılaştıran kişi hata sanır. Tablo notu kalite kaybının duruşa girmediğini dolaylı söylüyor, Pareto söylemiyor.
   - Öneri: Pareto'ya "hasar kayıtlarının süresi dahil" notu ekle ya da aynı kapsamı kullan.
   - Güven: orta (elle toplandı)

9. **Sorter'ın MTBF'i başka bir çalışma saatine dayanıyor gibi** · pc-pano-2
   - Ne gördüm: RT-03: 2 arıza, 355 sa (30 günün tamamı). SR-01: yine 2 arıza, ama 238 sa. Fark vardiya düzeninden olabilir, açıklama yok.
   - Etkisi: Satırlar yan yana karşılaştırılamaz; sorter olduğundan kötü görünür.
   - Öneri: Çalışma saati tabanını yaz ("günde 16 saat" gibi).
   - Güven: orta (neden tahmin)

10. **Kullanılabilirlik hiçbir şeyi ayırt etmiyor** · pc-pano-1, pc-pano-2
    - Ne gördüm: 18 ekipmanın hepsi %99,1 ile %100,0 arasında. 6,3 saat duran RT-03 bile %99,1.
    - Etkisi: Sayı hep iyi görünür, karar verdirmez.
    - Öneri: Üst kartı "son 30 gün toplam duruş saati" ya da "en çok duran ekipman" ile değiştir.
    - Güven: orta

11. **MTTR, MTBF, Pareto, "6 büyük kayıp" uzman dili** · pc-pano-1, pc-pano-2, tel-pano-2
    - Ne gördüm: MTTR/MTBF üstte açıklanmış, Pareto ve 6 büyük kayıp açıklanmamış. "6 büyük kayıp" yalnız 3 kalem gösteriyor ve toplamı %101.
    - Etkisi: Amir ya da operatör atlar; sayan kişi eksik sanır.
    - Öneri: "En çok durduran arızalar" de; kayıp satırına "diğer üçü 0" ekle ya da satırı kaldır.
    - Güven: orta

12. **Listeden hiçbir yere gidilemiyor gibi** · pc-pano-1, pc-pano-2
    - Ne gördüm: Ekipman kodları, uyarılar ve Pareto satırları bağlantı gibi görünmüyor; filtre de yok.
    - Etkisi: "RT-03 cuma günleri neden bozuluyor" diyen kişi kayıtlara inemez.
    - Öneri: Ekipman kodunu o ekipmanın kayıtlarına bağla.
    - Güven: orta (tıklama denenmedi)

13. **Tarihler üç biçimde** · pc-pano-1, pc-pano-2
    - Ne gördüm: Uyarıda "2026-12-15", tabloda "19.12.2026", akışta "15.12" ve "Dün". Süreler de karışık: "103 dk" ile "2,3 sa" yan yana.
    - Etkisi: Küçük ama özensiz duruyor; süre karşılaştırması zorlaşıyor.
    - Öneri: Tek tarih biçimi; 60 dakikayı aşan her süre "1 sa 43 dk".
    - Güven: yüksek

14. **Alt bilgi geliştiriciye konuşuyor ve cevabı veriyor** · pc-pano-2, tel-pano-4
    - Ne gördüm: Yedi API yolu, sonda asılı bir "·" ve verideki gizli desenlerin listesi.
    - Etkisi: Depo çalışanı için gürültü; kaldırılsa asıl iş aksamaz.
    - Öneri: API yollarını tek "Geliştirici bilgisi" bağlantısına topla.
    - Güven: orta

**Sektör sorusu:** Örnekler yalnız depo; uygulamanın konusu bu olduğundan sorun değil. "Reach truck", "sorter", "tray" yabancı gelebilir.
**Kaldırılabilecekler:** kullanılabilirlik kartı, 6 büyük kayıp satırı, Pareto kodları (telefonda), API satırı.
**İyi olanlar:** "Dikkat çekenler"in düz cümleleri ve "Kim çözüyor" çubukları yazısıyla uyuşuyor, tek bakışta anlaşılıyor. Cuma uyarısı akıştaki 11.12 kayıtlarıyla tutarlı.
