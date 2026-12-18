# On iş kartıyla kör deneme: sonuç

Kartlar uygulamaya bakılmadan yazıldı (kartlar.md). On kart da 360x780 ve 1366x900 görünümde rehberden kayda kadar yürütüldü; iki görünümde hesap sonuçları aynı çıktı.

## Kart tablosu
Dokunuş: düğme/kutu 1, açılır liste 2, sayı alanı 1 (klavye tuşları hariç), ikisi yeni istasyon için. Soru: yanıtlanan alan. Yalnız kartın gerektirdiği seçenekler işaretlendi; hiç hata yapılmadı, yani alt sınırdır. Tekrarlı işlerde tek kol girildi.

| # | İş | Beklenen esas | Rehberin verdiği | Aynı mı | Sonuçlar | Haritada duruşa esas alınan | Dokunuş / soru |
|---|---|---|---|---|---|---|---|
| 1 | Ofis | ROSA | RULA + ROSA (RULA listede önce) | Kısmen | ROSA 4, RULA 5 | RULA 5 (ROSA 4 ayrı sütunda) | 52 / 30 |
| 2 | Montaj, oturarak | OCRA | OCRA + RULA | Evet | OCRA 13,3; RULA 4 | **REBA 4 (yanlış)** | 57 / 33 |
| 3 | Ayakta paketleme | OCRA | OCRA + RULA | Evet | OCRA 9,3; RULA 4 | RULA 4 | 55 / 32 |
| 4 | Hasta kaldırma | REBA + 16 kg sınırı | KIM + REBA (ölçüm varsa NIOSH) | **Hayır** | KIM 197,4; REBA 9 | **RULA 7 (yanlış)** | 52 / 32 |
| 5 | Market kasası | OCRA | KIM + OCRA + RULA | Kısmen (KIM fazla) | KIM 30; OCRA 11,1; RULA 6 | RULA 6 | 89 / 51 |
| 6 | Blok duvar | KIM-LHC ya da NIOSH çok görevli + REBA | NIOSH çok görevli + REBA | Evet, taşıma dışarıda kaldı | CLI 1,82; REBA 10 | **RULA 7 (yanlış)** | 46 / 34 |
| 7 | Dikiş | OCRA | OCRA + RULA | Evet | OCRA 12,0; RULA 4 | RULA 4 | 56 / 32 |
| 8 | Mutfak | OCRA + ayrı iş olarak tencere | KIM + OCRA + RULA | Evet, ama tek görevde | KIM 44,3; OCRA 11,1; RULA 4 | RULA 4 | 84 / 47 |
| 9 | Depo koli | NIOSH | NIOSH + OCRA + REBA | Evet, OCRA fazla | NIOSH 3,41 (elle hesapla aynı); REBA 10 | **RULA 7 (yanlış)** | 41 / 29 (OCRA atlandı) |
| 10 | Araç itme | KIM itme-çekme | KIM itme-çekme | Evet | 55 | - | 30 / 18 |

**İşin türünü sordu mu?** Sektör ya da iş türü hiçbir kartta baştan sorulmadı. Yalnız risk alanı soruluyor; "evet"ten sonra "İşin türü ne?" (kaldırma/taşıma/itme/tutma) ve "İşin karakteri" geliyor.

## Bulgular (önem sırasıyla)

1. **Sağ kolun OCRA kaydı, sol kol kaydedilince siliniyor** · Formlar > OCRA · Sağ kol 13,3 kaydedildi; kol "Sol" yapılıp kaydedilince kayıt sayısı 1 kaldı, yalnız 10,5 göründü. Düğme "Değişiklikleri kaydet"e dönüyor; form "her kol için ayrı değerlendir" diyor. · Etki: yüksek sonuç haber vermeden kaybolur, harita "Yüksek"ten "Orta"ya iner. Diğer yol "Yeni / temizle" 16 alanın tümünü boşaltıyor. · Öneri: kol değişince yeni kayıt aç, ortak alanları (süre, mola, tempo) taşı; en iyisi iki kolu yan yana sor. · Güven: yüksek.

2. **Rehber bir yöntem öneriyor, rapor başka yöntemin sonucunu esas alıyor** · İstasyonlar > Risk haritası ve Fine-Kinney tablosu · Kart 4, 6, 9: önerilen REBA 9/10, haritada "Çok yüksek, RULA 7". Kart 2 (oturarak montaj): önerilen RULA, haritada "REBA 4". Üç puandan en kötüsü alınıyor. · Etki: uygulamanın kendi açıklaması "rapora işin türüne uyan yöntemi koy" diyor, rapor tersini yapıyor. Kart 6'da RULA 7 yüzünden satır 540 "Tolerans gösterilemez"; REBA esas alınsaydı "Yüksek" düzeyin öteki satırlardaki karşılığı 126 olurdu (çıkarım, denenmedi). · Öneri: seçilen/önerilen yöntemi kayda "esas" diye yaz; diğer ikisini destek bilgi göster. · Güven: yüksek.

3. **Hasta kaldırma, koli kaldırma gibi işleniyor** · Rehber soru 1, KIM, NIOSH · Hasta için seçenek ya da uyarı yok. 40 kg/kişi NIOSH'a girilince LI 3,78 uyarısız hesaplandı. NIOSH kartının "Ne zaman kullanma" bölümünde hasta geçmiyor. · Etki: kullanıcı geçersiz yöntemle rapor üretir; bakıcı başına yaklaşık 16 kg sınırı (Waters) ve lift önerisi hiç görünmez. · Öneri: "İşin türü ne?"ye "Hasta/kişi kaldırma" ekle → REBA + 16 kg kontrolü; NIOSH'ta canlı yük uyarısı. · Güven: yüksek.

4. **Aynı sonuç iki ekranda farklı risk adı alıyor** · OCRA sonucu ↔ harita · OCRA 13,3, 12,0 ve 11,1: formda "düşük risk", haritada "Yüksek", tabloda 210 "Yüksek". OCRA 9,3: "çok düşük risk" ↔ "Orta". NIOSH 3,41 ve RULA 7: "Yüksek risk" ↔ "Çok yüksek". · Etki: yöneticiye sunulan iki çıktı çelişir. · Öneri: tek düzey sözlüğü; yöntemin özgün bant adını parantezde ver. · Güven: yüksek.

5. **Telefonda "Yeni istasyon" penceresindeki Kaydet, sonuç şeridinin altında kalıyor** · g/ist-ocra-780.png · 360x780 ve 360x640'ta, pencere sonuna kadar kaydırılsa da iki satırlık şerit düğmenin alt yarısını kapatıyor; ortasına basınca şerit tıklanıyor. 844 yükseklikte sorun yok; tek satırlık şeritte daha hafif. Üst menü de pencerenin başlığını ve ✕ düğmesini örtüyor. · Etki: ilk kayıt, ilk kullanımda takılır. · Öneri: pencere açıkken şeridi gizle, pencereyi üst menünün üstüne al. · Güven: yüksek.

6. **KIM kaldırma formu uygulama içinde doldurulamıyor** · "Duruş ağırlığı" zorunlu alanı · Seçenekler "Sol blok 3. satır · 5" gibi; anlamı için Almanca resmî forma gitmek gerekiyor. Kart 4, 5, 8'de rehberin ilk önerdiği yöntem bu. · Etki: "ölçemiyorum" diyen kullanıcı en çok burada takılır ya da rastgele seçer. · Öneri: telif kısıtı duracaksa ölçüm yapamayana önce başka bir tarama (QEC) öner; KIM'i "resmî form yanındaysa" diye sun. · Güven: yüksek.

7. **Önlem önerileri sektöre uymuyor** · Ne yapılabilir? · Hasta: "Yükü azalt veya böl", "palet yükseltici, eğimli kutu", "tutma yeri olan kasa ve kutulara geç". Kasiyer: "kaldırma masası, palet yükseltici". Ofis: "bükük saplı el aleti kullan, iş parçasını aparata al". Tencere: "vakumlu tutucu". · Etki: uygulama ciddiye alınmaz. · Öneri: baştan sorulan iş türüne göre öneri kümesi (hasta lifti, kaydırma tahtası, barkod tabancası, ayrı klavye). · Güven: yüksek.

8. **İşin türü baştan sorulmadığı için yöntem sayısı kabarıyor** · Rehber · Her "evet" ayrı bir yöntem ekliyor, esas/destek ayrımı yok. Kasada ara sıra su kolisi KIM'i ilk sıraya koyuyor: 3 yöntem, 89 dokunuş, 51 soru. · Etki: bir iş için üç eşit ağırlıkta görev; nereden başlanacağı belirsiz. · Öneri: tek soru "Bu iş neye benziyor?" (ofis, hat/dikiş, kasa, paketleme, kaldırma, hasta, araç itme, inşaat) → "Önce bunu yap", "istersen ekle". · Güven: yüksek.

9. **İki ayrı iş tek göreve yazdırılıyor** · Rehber "Hepsini aynı görev adıyla kaydet" · Mutfakta doğrama (3 saat) ile tencere taşıma (10 kez) tek "Ana görev"e girdi. · Etki: görev süresi, rotasyon ve frekans karışır. · Öneri: birden çok alanda "evet" varsa "Aynı iş mi, ayrı işler mi?" diye sor. · Güven: orta-yüksek.

10. **Koli kaldırma "tekrarlı el-kol işi" sorusuna da takılıyor** · Rehber soru 2 · "Kısa bir hareket döngüsünü tekrarlıyor, 1 saatten uzun" tanımına dakikada 4 koli de uyuyor; plan 16 alanlı OCRA'yı ekliyor. · Etki: gereksiz 15-30 dk. · Öneri: soruya "kaldırma dışında, hafif parçayla" açıklaması ekle. · Güven: orta (soruyu "hayır" diye yanıtlayan da olur).

11. **Hem kaldırma hem taşıma olan iş seçilemiyor** · Rehber "İşin türü ne?" tek seçim · İnşaatta blok hem kaldırılıyor hem 2-3 m taşınıyor; "kaldırma" seçilince NIOSH çok görevli çıktı, taşıma hiç sorulmadı. · Etki: risk eksik hesaplanır (NIOSH taşımayı kapsamaz). · Öneri: "Kaldırıp taşıma" seçeneği → KIM. · Güven: yüksek.

12. **Duruş formu yönteme göre kısalmıyor** · Duruş analizi, elle açı girişi · RULA seçiliyken de kavrama, diz ve bacak soruluyor; "üç yöntemde birden kullanılır" yazıyor. Denemede kavrama RULA ve OWAS'ı değiştirmedi; oturan kişide diz 20-120° arasında üç sonucu da değiştirmedi. · Etki: ofis, dikiş, kasa kartlarında boşa soru. · Öneri: seçili yöntemin kullandığı alanları göster, oturuyorsa dizi gizle. · Güven: yüksek.

13. **Girilen bilgi sonraki yönteme taşınmıyor** · KIM → REBA, OCRA → RULA · OCRA'dan sonra duruş formunda yük 0 geliyor; hastada 40 kg iki kez yazıldı. İstasyon seçimi taşınıyor. · Etki: boş bırakılan yük puanı düşürür. · Öneri: aynı görevde yük, süre ve duruş (oturarak/ayakta) önceden dolsun, "önceki kayıttan" etiketiyle. · Güven: yüksek.

14. **Aynı görev için tabloda iki farklı frekans** · Fine-Kinney · OCRA satırında F 10, aynı görevin duruş satırında F 6 ("süre girilmemişse 6"). Süre OCRA'da 400 dk girilmişti. · Etki: duruş riski kendiliğinden düşük çıkar. · Öneri: görev süresini ilk yöntemden al ya da kayıtta bir kez sor. · Güven: yüksek.

15. **Ofiste RULA, ROSA'nın önüne geçiyor** · Rehber planı · 3. soruya ofis çalışanı da "evet" der; seçenek metninde "masa başı" var, RULA 1. sıraya yazılıyor. Haritada ofisin en kötü hücresi RULA 5. · Etki: asıl yöntem ikincil görünür. · Öneri: soru 4 "evet" ise ROSA'yı başa al, RULA'yı isteğe bağlı yap. · Güven: orta-yüksek.

16. **Yöntem seçildikten sonra seçim ekranı hâlâ duruyor** · Formlar, telefon · Rehberden "Başlat" denince ilk alandan önce 9 yöntem düğmesi, açıklama, "Senaryo dene", "Benzerleri" ve "Örnek değerleri doldur" geliyor. Form sayfaları telefonda yaklaşık 3500-5100 piksel. · Etki: kullanıcı formun nerede başladığını arar. · Öneri: rehberden gelince listeyi "Yöntemi değiştir" satırına indir; Senaryo'yu kayıttan sonra göster. · Güven: yüksek.

17. **"Görüntüsüz" seçilince görüntü araçları kalıyor** · Duruş analizi · "Noktaları otomatik bul", "Son noktayı sil", bakış yönü ve boş siyah kutu ekranda. Bilgisayarda geniş sol sütun boş. Telefonda metin "sağdaki tabloya yaz" diyor, tablo aşağıda. · Öneri: bu kipte hepsini gizle, açıyı derece yerine resimli aralıklarla da sor. · Güven: yüksek.

18. **"Üç sonuç farklı çıktı" başlığı ölçüm yokken de görünüyor** · Duruş analizi · Üç kutuda "Henüz ölçüm yok" yazarken de bu başlık var. · Etki: ilk kullanan hata sanır; asıl gereken "hangisi esas" yanıtı kapalı duruyor. · Öneri: sonuç gelince ve farklıysa göster, önerilen yöntemi başlıkta söyle. · Güven: yüksek.

19. **İstasyon sayfası tek iş için fazla** · Kayıt sonrası · Tek görevde rotasyon planı, vücut haritası, 8 saatlik maruziyet, CSV/JSON ve "Tümünü sil" aynı sayfada. Rotasyon "en az iki görev seç" diye boş duruyor. · Öneri: bölümleri yeterli veri olunca aç; kayıt sonrası tek düğme "Raporu indir". · Güven: orta.

20. **OCRA sıklık seçeneklerinde boşluk** · OCRA > Sıklık · Seçenekler "yaklaşık 30"dan "40'tan fazla"ya atlıyor; kartlardaki 25, 35 ve tam 40 hareket için açık karşılık yok. · Etki: puan 1 ile 3 arasında kişiye göre değişir. · Öneri: "arada kalırsan üstünü seç" notu ya da sayı girişi. · Güven: orta.

## İyi çalışanlar
- NIOSH 3,41 ve RWL 4,40 elle hesapla birebir aynı; çarpanlar ekranda görünüyor.
- Araç itme kartı doğru yönteme 4 dokunuşta gitti (rehber açıldıktan sonra), kuvvet ölçer yoksa uygun yolu seçti; 300 kg kaldırma sayılmadı.
- Rehber ayakta/oturarak tekrarlı işlerde OCRA'yı doğru verdi; istasyon ikinci yöntemde hatırlandı; sayfa hatası oluşmadı.

## Sınırlar
- Video/fotoğraf yüklenmedi; duruş kartları açılar elle girilerek yapıldı. PDF ve Excel raporları açılıp okunmadı.
- KIM duruş satırları resmî forma bakılmadan tahmin edildi; KIM puanları örnektir. Kart 9'daki fazladan OCRA doldurulmadı.
- Başlamadan, çalıştırma ayarı için üst klasördeki iki ekran görüntüsü betiği okundu; kartlar bundan sonra yazıldı. Betiklerde NIOSH, KIM ve OCRA sekme adları geçiyordu, dolayısıyla 1. aşama tam kör değil. Uygulama o sırada açılmamıştı.
- Uzman beklentileri bir kişinin gerekçeli yorumudur; MAPO bilgisi bu oturumda kaynaktan doğrulanmadı.
