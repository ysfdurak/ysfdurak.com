# Kalkan: alan uzmanı raporu (16-17.12.2026, http://localhost:8403/)

Kaynaklar (kartlar.md'deki K1-K4 ve): K5 Ankara Üniversitesi ders notu https://acikders.ankara.edu.tr/mod/resource/view.php?id=143542 ; K6 ÇSGB uzmanlık tezi https://www.csgb.gov.tr/Media/gjgbgrqf/deniztayfur.pdf
K2 = https://www.alomaliye.com/2012/12/29/is-sagligi-ve-guvenligi-risk-degerlendirmesi-yonetmeligi/ ; K3 = https://rayp.adalet.gov.tr/resimler/275/dosya/is-ekipmanlarinin-kullaniminda-saglik-ve-guvenlik-sartlari-yonetmeligi04-12-202510-39-am.pdf ; K4 = https://csgb.gov.tr/Media/fldk2co0/6331_isgkanunu_tr.pdf
Ciddiyet: 3 ağır, 2 orta, 1 hafif, K ürün kararı. Görseller: kart/g/.

## 1. Gece girilen "bugün" tarihli kontrol duruma yansımıyor (3)
- Yer: Kontroller > Kontrol kaydı gir.
- Kanıt: 17/12 01:35'te, formun önerdiği 17.12.2026 ile RAF-C ve FL-07 "Uygun" kaydedildi; durum "Süresi geçti" / "Uygunsuz" kaldı. FL-05 "Uygunsuz, zincirde aşırı uzama" kaydedildi; mesaj "Kontrol kaydedildi: Zamanında", tablo yeşil, R-10 kuyruğa FL-05 için gelmedi. Aynı kayıt 16.12 tarihiyle girilince hemen yansıdı. Kayıtlar denetimde var (K-0045, 46, 51).
- Olası neden: durum UTC gününe göre hesaplanıyor (00:00-03:00 arası). Gündüz denenemedi; "bugün" hiç sayılmıyor da olabilir.
- Kaynak: K3 md.1.9 (kusurlu ekipman giderilene kadar kullanılmaz).
- Öneri: durum hesabını da Türkiye gününe bağla; 00:30 ve 12:00 saatli test yaz.
- Güven: belirti yüksek, neden orta.

## 2. 1.440 puanlık risk yalnız yelekle 3'e indi; uyarı kayıttan sonra geliyor (3)
- Yer: Risk kartı > Puanı güncelle (R-15, forklift-yaya kör köşe).
- Kanıt: O6 F6 Ş40 = 1.440 iken KKD türünde D-009 seçildi, O0,5 ve Ş1 yapıldı, kabul edildi: "1.440 -> 3 Önemsiz", "Önlem şart değil" (g/kkd2.png). Kaydet öncesi uyarı yok; sonra "nedenini gerekçeye yazın" deniyor ama kayıt tamam. Yelek forklift çarpmasının şiddetini 40'tan 1'e indirmez. Pano'dan da düştü.
- Kaynak: K2 md.10, K4 md.5 (kaynakta ve toplu koruma KKD'den önce).
- Öneri: uyarıyı kayıttan önce göster, ayrı "neden üst basamak uygulanamadı" alanı iste; KKD/idari önlemle şiddet düşüşünü ve birden çok sınıf atlamasını engelle ya da ikinci onaya bağla.
- Güven: yüksek.

## 3. "İş durdurulur, hemen önlem" diyen risk için bir şey olmuyor (3)
- Yer: Yeni tehlike, Masam, Faaliyet aç.
- Kanıt: 1.440 ve 540 puanlı dört risk eklendi. Masam'ın hiçbir bölümünde çıkmadı (kuyruk yalnız kanıt/kontrol tetikli); DÖF istenmedi. R-15'e 10.12.2027 termini uyarısız kabul edildi; önerilen termin de 14 gün. "Durdurulur" kararını kayda geçirecek alan yok. Yalnız müdür panosunda "açık DÖF yok" yazıyor.
- Kaynak: K1 ve K6 (>400 işin durdurulmasını değerlendir), K5 (hemen önlem), K4 md.25.
- Öneri: esaslı ve üstü, açık DÖF'ü olmayan riski Masam'ın başına koy; sınıfa göre termin üst sınırı uyar (>400 aynı gün, geçici önlem + durdurma kararı); kurum ayarı olsun.
- Güven: yüksek. Kaynaklar gün sayısı vermiyor.

## 4. Yeniden muayene yapılmadan onarım DÖF'ü kapanıyor (3)
- Yer: Masam > D-008 (FL-07).
- Kanıt: FL-07'nin son kontrolü "Uygunsuz, onarım sonrası yeniden muayene"; DÖF notu "randevu alındı". "Onayla, kapat" uyarısız kapattı; kontrol hâlâ Uygunsuz idi. Kapanan DÖF puan düşürmeye dayanak olur. "3 dakikalık deneme" de bu onayı öneriyor.
- Kaynak: K3 md.1.9 (ikinci kontrol ve yeni rapor).
- Öneri: riske bağlı ekipman uygunsuzsa onayda göster, yeni uygun kontrol kaydı olmadan kapatma.
- Güven: yüksek.

## 5. Yaralanmalı olay için yol yok; "Önlem gerekmiyor" ile kapanabiliyor (3)
- Yer: Bildir, Masam.
- Kanıt: "arkadaşımın eli kırıldı, ambulans geldi" (B-0111) "saha bulgusu" olarak girdi, uyarısız "Önlem gerekmiyor, kapat" ile kapandı. İğne batması (3. kez) da aynı. Kaza türü, SGK süresi, araştırma alanı yok; form kazayı nereye bildireceğini söylemiyor.
- Kaynak: K4 md.14 (3 iş günü, inceleme ve rapor), K2 md.12-ç (kaza ve ramak kala yenilemeyi gerektirir).
- Öneri: en azından "Yaralanan oldu mu?" sorusu; evetse iş kazası akışına yönlendir, 3 iş günü sayacı, kapatmayı engelle. Kaza yönetimi kapsam dışıysa formda açıkça yaz.
- Güven: yüksek.

## 6. Uygunsuz ekipmana "sonraki kontrol: 1 yıl sonra" yazılıyor; kullanım dışı durumu yok (2)
- Kanıt: FL-07 Uygunsuz, Sonraki 03.12.2027; FL-06 zincir uzaması, Sonraki 16.12.2027. Hafif/ağır kusur ayrımı yok. EP-02 "3 ay içinde yeniden ölçüm" (21.08 + 3 ay = 21.11 geçti) yeşil "Zamanında", sonraki 21.08.2027.
- Kaynak: K3 md.1.9, 1.9.1.
- Öneri: uygunsuzda "Kullanım dışı, yeniden kontrol bekliyor"; kısmen uygunda yeniden kontrol tarihi alanı ve takibi.
- Güven: yüksek.

## 7. Periyodik kontrol kaydı, kontrolü kimin yaptığı boşken geçiyor (2)
- Kanıt: "Yapan" boş bırakılıp RAF-C "Uygun" yapıldı; FL-07'yi amir kendi adıyla "Uygun" yaptı ve risk kuyruktan çıktı. Rapor fotoğrafı isteğe bağlı; rapor no, yetkilinin mesleği, EKİPNET no yok.
- Kaynak: K3 md.1.7 (yetkili adı, mesleği, EKİPNET no, imza; imzasız rapor geçersiz), md.14/A (bakımı yapan periyodik kontrolü yapamaz).
- Öneri: Yapan zorunlu; yetkili kişi/kuruluş, rapor no ve belge zorunlu; amirin günlük gözle kontrolünü ayrı tür yap.
- Güven: yüksek.

## 8. Risk değerlendirmesinin kendisi yok: tehlike sınıfı, geçerlilik, ekip, yenileme (2)
- Yer: Risk kaydı, CSV.
- Kanıt: 2/4/6 yıllık süre, geçerlilik tarihi, tehlike sınıfı hiçbir ekranda yok. CSV'de işyeri unvanı/adresi, ekip, belge bilgisi, yapılış tarihi, önlem ve sonraki risk seviyesi yok. Açılış sloganı "Risk değerlendirmesi dolapta durmasın". Taşınma, yeni ekipman, yöntem değişikliği, ortam ölçümü tetikleyicisi de yok.
- Kaynak: K2 md.6, 11, 12.
- Öneri: tek sayfalık "Değerlendirme künyesi" (sınıf, tarih, geçerlilik, ekip) + son tarih uyarısı + md.11 başlıklı yazdırılabilir çıktı; "değişiklik oldu" düğmesi.
- Güven: yüksek.

## 9. Bildirim sınırı bütün işyerini kilitleyebilir (2)
- Yer: Çalışan > Gönder.
- Kanıt: bu deneme alanındaki ilk çalışan bildirimi "Bu saat içinde çok sayıda bildirim gönderildi" diye reddedildi (g/v0b.png); adlı gönderim de. Amirden yedi bildirim geçti. Aynı makinede başka denemeler olduğundan sınırın ağ adresine bağlı olduğu anlaşılıyor; depoda herkes aynı adresten çıkar.
- Kaynak: K2 md.8 (ramak kala kayıtları girdi), md.12-ç.
- Öneri: kurum kurulumunda sınırı cihaz/oturuma bağla ya da yükselt; reddederken metni sakla, sonra yeniden dene.
- Güven: belirti yüksek, neden orta.

## 10. Örnek puanlar uygulamanın kendi ölçeğiyle çelişiyor (2)
- Kanıt: ölçekte öldürücü kaza 40. "Forklift yayaya çarpar" (R-01, R-14) ve "yük yüksekten düşer" (R-04) 15; forklift devrilmesi (R-10) 40. R-01 40 olsa 720, "Tolerans gösterilemez". R-09'un bildirimi bant çalışırken uzanma; O=1.
- Kaynak: K5 (40 öldürücü, 15 kalıcı hasar).
- Öneri: R-01, R-04, R-14 şiddetini 40 yap ya da 15'in gerekçesini yaz; eşik ve deneme metnini buna göre düzelt.
- Güven: orta-yüksek (uzman yargısı).

## 11. Amir ramak kala bildiremiyor; bildirimleri olasılık uyarısına sayılmayabilir (2)
- Kanıt: forkliftin yayaya 30 cm kala durması amir rolünde "Saha bulgusu" oldu; tür seçimi yok. R-01 uyarısı "3 ramak kala bildirimi (eşik 3)" diye yalnız ramak kalayı anıyor.
- Öneri: amire "ramak kala / bulgu" seçimi; uzman türü düzeltebilsin.
- Kaynak: K2 md.8. Güven: kayıt türü yüksek, sayım etkisi orta (denenmedi).

## 12. Kapanan önlem karta, kapatma nedeni denetime yansımıyor (1)
- Kanıt: R-15'te DÖF kapandıktan sonra "Mevcut önlemler: yok" kaldı. Bildirim kapatma nedeni Denetim kaydında görünmüyor ("islem: kapat"); kayıtlar "foto: 0", "eski: dogrulama", "varlik", "kkd" gibi iç sözcüklerle yazılıyor.
- Kaynak: K2 md.11-ğ. Öneri: kapanan önlemi mevcut önlemlere ekle; nedeni ve Türkçe etiketleri denetime yaz. Güven: yüksek.

## 13. Depoya kilitli: bölge, ekipman, sorumlu ve görseller (K)
- Kanıt: hastane, mutfak, inşaat, ofis vakaları "Ofis ve yaya yolu" ya da "Sevkiyat"a sığdırıldı. Tür listesinde kimyasal, biyolojik/kesici-delici, yüksekten düşme yok (iğne batması "Diğer"). Bölge, ekipman ekleme ekranı görülmedi; iskele (6 ay) tanımlanamıyor. Sorumlu yalnız üç vardiya amiri: bakım, satın alma, alt işveren seçilemiyor. Reach truck, streç, sorter sözcükleri sektöre özgü.
- Kaynak: K2 md.8 (kimyasal, biyolojik, psikososyal, ergonomik), md.15 (alt işveren), K3 Tablo 2 (iskele 6 ay).
- Öneri: demo depo olarak kalabilir; kurum kurulumu için bölge/ekipman/tür/sorumlu ayarı ve bunun nerede yapıldığını söyleyen satır. Depo için bile "yüksekten düşme" ve "kimyasal" türü ekle. Güven: yüksek.

## 14. Ölçeğin hangi uyarlama olduğu yazmıyor (K)
- Kanıt: uygulama 40 = öldürücü, 15 = uzuv kaybı. K1 ve K6'da 15 = ölüm, 40 = birkaç ölüm, 7 = ciddi yaralanma. K5 uygulamayla aynı; yani yanlış değil, ama iki yaygın uyarlama var. 0,1 olasılık değeri de yok (K5, K6'da da yok). 400 "Esaslı", K6'da 400 en üst sınıf.
- Öneri: ekranda "kullanılan uyarlama ve kaynağı" satırı; kurum ayarı. Güven: yüksek.

## Doğru çıkanlar
Frekans ve olasılık değerleri, 20/70/200/400 sınırları (K5 ile), önlem sırası, yıllık kaldırma/elektrik/söndürücü/raf periyodu, puan düşürmek için kanıt zorunluluğu, "sonra" fotoğrafı, 30. gün kalıcılık kontrolü, kapanan işin yineleyen bildirimle açılması, idari önlem tutmadı uyarısı, takip kodu.

## Vaka sonucu
1 depo: puan doğru, 2-3-11'e takıldı. 2 üretim: puan doğru, 3. 3 hastane: 5, 13. 4 inşaat: 3, 13. 5 ofis: sorunsuz (54 Olası). 6 mutfak: bildirildi, riske bağlanmadı. 7 forklift: 1, 4, 6, 7. 8 ıslak zemin: 5.
Gerekmeyen bölüm: bir bulgu için 5S skoru ve harita iş bitirmeye katılmıyor; bildirimde 11 hazır görselin yarısı ("Önü açık çıkış", "Onarım kaydı") "sonra" görseli, bildirirken gereksiz.
Sınır: 14 bulgu; mevzuat ikincil kopyadan ve özetleyici araçla okundu, madde numaraları asıl metinle doğrulanmalı. Telefon görünümü ayrıca incelenmedi.
