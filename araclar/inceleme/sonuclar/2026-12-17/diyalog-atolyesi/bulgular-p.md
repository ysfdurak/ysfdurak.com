# Diyalog Atölyesi · P bulguları

Ortam: 1280×900 ve 360×740, TR ve EN, sahte model. İlk oturumlar 8411'de, gerisi aynı uygulamanın kendi açtığım kopyalarında (8431, 8432, 8433; ayrı veri klasörü) yapıldı. 166 senaryonun 3'er kök nedeninin raporu iki dilde (996 rapor) API üzerinden toplanıp karşılaştırıldı.

**Ortam uyarısı:** Taramam 8411'in site geneli günlük hakkını (30 oturum) doldurdu. 8411'de bugün yeni oturum açılamıyor ("Bugün için site genelindeki oturum hakkı doldu"). 8411'de bundan sonra görülen 429 ve pasif "Başla" düğmeleri bulgu sayılmamalı; devam etmek için sunucu yeni bir DATA_DIR ile açılmalı.

Seed'li = tarayıcı kaydı elle dolduruldu. Aksi yazılmadıkça bulgular gerçek oturumla görüldü.

### P1 · Gelişim grafiği hiç çizilmiyor, yerinde boşluk var · Ciddiyet 2
Adım: İki oturum bitir → ana sayfa → Gelişimin.
Görülen: Açıklama ile boyut çubukları arasında yaklaşık 200 px boşluk. `svg.grafik` içinde 0 alt öğe var; metni "[object SVGLineElement],[object SVGTextElement]…". TR ve EN aynı (2, 3 ve seed'li 6 oturumla). Skorlar yalnız aria-label'da duruyor.
Beklenen: Skor çubukları görünmeli. Uygulamanın geri gelme nedeni olan gelişim görülemiyor. Koruma: svg'nin alt öğe sayısını denetleyen ekran testi.

### P2 · "Tekrar skoru şişirmez" deniyor ama tekrarlar ortalamaya giriyor · Ciddiyet 2
Adım: "Raflar neden öğleden sonra boş kalıyor?" senaryosunu üç kez, her seferinde farklı kök nedenle bitir → Gelişimin.
Görülen: Metin "Grafikte her senaryonun yalnızca ilk denemesi yer alır". Alttaki satır "3 oturumun ortalaması 1.0"; Bilgi keşfi 3.7 = (5+5+1)/3. Üçü de aynı senaryo. Kayıtta üçü de `ilk: true`; kural senaryo başına değil kök neden başına işliyor.
Beklenen: Ya metin "her kök nedenin ilk denemesi" desin ya da yalnız ilk senaryo denemesi sayılsın.

### P3 · Rapordaki dört soru, aynı senaryonun öteki kök nedenlerini de açıyor · Ciddiyet 2 · K
Adım: Raporu al → "İşe yarayan soru kalıpları"ndaki 4 soruyu kopyala → "Başka bir kök nedenle tekrar oyna" → aynı soruları sor, yanlış tahmin yaz ("adres sistemi yok").
Görülen: 3/3 kritik bilgi, Bilgi keşfi 5/5, skor 76. 166 senaryonun 165'inde soru listesi üç kök nedende birebir aynı.
Beklenen: Ana sayfa "önceki raporu hatırlamak değil, doğru soruyu sormak işe yarar" diyor; rapor ise cevap anahtarını veriyor. Kalıplar genel biçimde verilebilir ("… ne zaman değişti?") ya da tekrar skoru ayrı gösterilebilir. P2 nedeniyle bu skor ortalamayı da yükseltiyor.

### P4 · Az soru soran daha yüksek puan alıyor · Ciddiyet 2 · K
Adım: Aynı senaryo ve kök neden (v1), tahmin hep "Bilmiyorum". (a) "Raf dolumu ne zaman ve kim tarafından yapılıyor?" sorup bitir. (b) Aynı soru + 4 kapalı soru.
Görülen: (a) 57 puan, Açık uçlu 5/5. (b) 49 puan, Açık uçlu 2/5. İkisinde de keşif 2/5, sonuç 1/5. Yalnız "Nasıl?" yazıp bitirmek 52 puan. İki açık sorudan sonra 1 kapalı soruyla bitiren 67, aynı sorulara iki soru daha ekleyen 63 aldı; keşif ikisinde de 4/5.
Beklenen: Soru hakkını kullanmak puanı düşürmemeli. Oran 5 hak üzerinden hesaplanabilir ya da en az 3 soru şartı konabilir.

### P5 · Kök nedeni bilmeden "İyi yoldasın" · Ciddiyet 2 · K
Adım: P3'teki oturum; gerçek neden sevkiyat saati, tahmin "adres sistemi yok".
Görülen: Sonuç 1/5, toplam 76, başlık "İyi yoldasın". Başka oturumda Sonuç 1/5 ile 72, yine "İyi yoldasın".
Beklenen: Yönetici yanlış nedenle aksiyon alacaktı. Sonuç 1-2/5 iken üst başlık bunu söylemeli ("Sorular iyi, sonuç tutmadı"). Sahte modelin sonuç puanı yaklaşık olabilir; bulgu, başlığın sonuç puanını hiç yansıtmamasıdır.

### P6 · "Bu soruyu yeniden dene" suçlayan soruya "Tarafsız, iyi bir soru" diyor · Ciddiyet 2
Adım: Rapor → kapalı sorunun altında "Bu soruyu yeniden dene" → "Neden işinizi düzgün yapmıyorsunuz?" → Kontrol et.
Görülen: "Açık uçlu · Tarafsız · İyi bir soru." Aynı sonuç: "Neden hep geç kalıyorsunuz?", "Bu kadar beceriksiz olmayı nasıl başarıyorsunuz?". EN: "Why don't you do your job properly?", "How do you manage to be so incompetent?" → "Neutral · A good question". Bu kontrol ağ isteği yapmıyor; yapay zekâ açıkken de aynı kurallar çalışır.
Beklenen: Uygulamanın ana dersi "suçlayan soru savunma alır". Suçlama kalıpları (neden + olumsuz fiil, hep/hiç, always/never) yakalanmalı ya da sonuç "yalnız biçime baktım" deyip "iyi soru" hükmü vermemeli.

### P7 · Deneme modu raporu da suçlayan soruyu övüyor · Ciddiyet 2
Adım: Oturumda "Sence neden hep geç kalıyorsunuz?" sor, raporu aç.
Görülen: "Karşı tarafı konuşturan açık bir soru."; Varsayımsız soru 5/5, "Hiçbir soru cevabı içinde taşımıyordu." EN'de "Why do you never do your job?" aynı.
Beklenen: Ölçüt "cevabı ya da suçlamayı içinde taşımıyor mu?" diyor. Anahtarsız kurumsal kurulumda kullanıcı bu kuralla puanlanır. Etiket sahte modelden geliyor; gerçek modelde denenmedi.

### P8 · Hızlı kontrol TR ve EN'de farklı karar veriyor, bir açıklaması yanlış · Ciddiyet 2
Adım: Aynı kutuda karşılıklı soruları dene.
Görülen: "Kaç kişi çalışıyor?" → Kapalı, "Hâlâ evet/hayırla cevaplanabilir" (yanlış); "How many people work?" → Open, "A good question". "Sorun vardiya planı değil mi?" → Yönlendirici; "Isn't the shift plan the problem?" → Neutral. İkisinde de "zaman aralığını belirttin / you set a time frame" yazıyor, oysa soruda zaman yok.
Beklenen: İki dil aynı soruya aynı hükmü vermeli; "vardiya/shift" zaman ifadesi sayılmamalı.

### P9 · Tarayıcının Geri tuşu oturumu uyarısız bitiriyor, hak yanıyor · Ciddiyet 2
Adım: Senaryoyu başlat, bir soru sor, Geri; sonra İleri.
Görülen: Uyarı çıkmadan ana sayfa açılıyor, hak 3'ten 2'ye iniyor; İleri ana sayfada kalıyor. Aynı ekrandaki "← Senaryolar" ve dil düğmesi ise "bu oturum hakkın geri gelmez. Çıkılsın mı?" diye soruyor.
Beklenen: Geri de aynı soruyu sormalı. Telefonda en sık çıkış yolu budur ve günde 3 hak var.

### P10 · Rapor bir kez görülüyor; yenileme ya da dil değişimi siliyor · Ciddiyet 2 · K
Adım: Raporda F5; ayrı oturumda raporda "English".
Görülen: İkisinde de uyarısız ana sayfa açılıyor. Rapora dönüş yok; tarayıcıda yalnız puanlar saklanıyor. Raporu indirme, yazdırma ya da kopyalama düğmesi de yok.
Beklenen: Son rapor tarayıcıda saklanıp yeniden açılabilmeli; en azından çıkışta uyarı verilmeli. Geri bildirim, oturumun asıl çıktısıdır.

### P11 · "Mağaza firesi" 3. kök neden stok mantığına ters · Ciddiyet 2
Adım: "Mağaza firesi neden arttı?" → 3. kök nedenin raporu (TR ve EN).
Görülen: "Kasada para iadesi yapılan ürünler sisteme stok olarak geri girilmiyor ve … ürünler kayıp görünüyor." Satış stoktan 1 düşer; iade gelen ürün kaydedilmezse sistem 1 eksik kalır. Dolap sayılırsa fazla, sayılmazsa fark 0 çıkar; fire oluşmaz. Aynı uygulamada "Sayım farkları neden büyüyor?" 1. kök neden aynı mekanizmayı doğru anlatıyor: "Farkların çoğu fazla stok yönünde".
Beklenen: Neden çevrilmeli: iade sisteme stok olarak giriliyor ama ürün dolapta kalıyor, hasarlısı atılıyor ya da sayıma girmiyor. O zaman fire çıkar.

### P12 · "Fikir destek bulmuyor": 40 saat kazanç, iki kişilik kayıp · Ciddiyet 2
Adım: "İyileştirme önerin yönetimde neden destek bulmuyor?" → 2. kök nedenin raporu (TR ve EN).
Görülen: Açılış "günde 40 iş saati kazandıracak". Rapor: birleşme "kendi ekibinden iki kişinin kaybı". 40 ÷ 8 = 5 kişi; iki kişi 16 saat eder.
Beklenen: Sayılar tutmalı (ör. günde 16 saat). Yönetici kullanıcı bu hesabı ilk bakışta yapar.

### P13 · "Fazla mesai gönüllüleri": 12 kişi mi, iki üç isim mi · Ciddiyet 1
Adım: Senaryoyu aç.
Görülen: Durum "bu sayı 12'ye düştü"; Ercan'ın ilk sözü "Listeyi asıyorum, iki üç isim yazılıyor."
Beklenen: İki sayı uyuşmalı ya da farkın nedeni (günlük/aylık) yazılmalı; kullanıcı bunu ipucu sanıp soru hakkı harcar.

### P14 · "A/B testi" 2. kök nedende bilgi, kök nedenle çelişiyor · Ciddiyet 1 · K
Adım: "Yeni ürün sayfası testte neden kaybetti?" → 2. kök nedenin raporu.
Görülen: Kök neden: kampanyadan gelen yüksek niyetli müşteriler eski sayfaya yığıldı. Bilgi: "Kayıp en çok kampanyadan gelen yeni ziyaretçilerde değil, doğrudan gelen müşterilerde".
Beklenen: Fark kampanya trafiğinden doğuyorsa doğrudan gelenlerde kayıp az olmalı. Cümle alan gözüyle yeniden yazılmalı.

### P15 · EN kart metni bozuk: "3 different root causesyou've played , 1" · Ciddiyet 2
Adım: ?lang=en, bir senaryoyu bitir, ana sayfa.
Görülen: "Gülsüm · Store stock lead · 3 different root causesyou've played , 2 · Your best score 52". TR'si düzgün: "3 farklı kök neden, 3 tanesini oynadın".
Beklenen: "3 different root causes, 2 played". Geri dönen her EN kullanıcının gördüğü ilk kart bu.

### P16 · EN raporda Türkçe sözcük: "Tahmininden:" · Ciddiyet 1
Adım: EN rapor → Conclusion → "Why this score?".
Görülen: "Tahmininden: No refill plan for the afternoon".
Beklenen: "From your guess:".

### P17 · Telefonda her sorudan sonra yazı kutusu ekranın altında kalıyor · Ciddiyet 2
Adım: 360×740, senaryoyu başlat, 4 soru sor.
Görülen: Her cevaptan sonra kutunun üst kenarı 788-789 px, ekran 740 px. Son cevap tam alt kenarda; kutu ve "Sor" görünmüyor (TR ve EN).
Beklenen: Sayfa kutuyu da gösterecek kadar kaymalı ya da kutu altta sabit durmalı. Şimdi her soruda elle kaydırmak gerekiyor. Ekran klavyesi açıkken denenmedi.

### P18 · Sektör seçilince alan sayıları değişmiyor · Ciddiyet 2
Adım: "Bankacılık (10)" → Diğer filtreler → "İK ve işe alım (19)".
Görülen: 1 senaryo çıkıyor, düğme hâlâ (19). Bankacılıkta sekiz alan 1-2 kart verirken düğmeler 19-22 yazıyor; Pazarlama, Perakende ve E-ticarette de aynı.
Beklenen: Sayı, seçili sektördeki sonucu göstermeli; aksi hâlde filtre bozuk sanılır.

### P19 · 166 senaryoda arama yok · Ciddiyet 1 · K
Adım: Ana sayfada belirli bir konuyu (ör. "palet") bulmaya çalış.
Görülen: Sayfada arama kutusu yok (input sayısı 0); kartlar 12'şer açılıyor, "kalan 154". Depo ve lojistik tek başına 125 senaryo.
Beklenen: Başlık ve durum metninde arama.

### P20 · "Yapay zekâ kapalı" derken "yapay zekâ puanladı" yazıyor · Ciddiyet 1
Adım: Deneme modunda EN rapor → Follow-through ve Conclusion → "Why this score?".
Görülen: Üstte "produced with simple rules in the no-AI trial mode"; altta "This dimension is scored by the AI assessor." Ana sayfa altında da "derinleşme ve sonucu yapay zekâ … puanlar".
Beklenen: Deneme modunda "basit kuralla puanlandı".

### P21 · Bilgi keşfinin hesap açıklaması iki yerde farklı · Ciddiyet 1
Adım: EN rapor → Discovery → "Why this score?"; sonra ana sayfa "How it's scored".
Görülen: Raporda "calculated by code from your questions' labels"; ana sayfada "Discovery is calculated from the session log". Puan 1/3 kritik bilgiyle 2/5; etiketle ilgisi yok.
Beklenen: Raporda "ortaya çıkan kritik bilgi sayısından hesaplanır".

### P22 · Tek soruluk oturumda "bazılarının peşine düştün, bazıları havada kaldı" · Ciddiyet 1
Adım: 1 soru sorup bitir.
Görülen: Derinleşme 2/5, bu yorumla. Oysa takip edilecek ikinci soru yoktu. 3/5 alan 5 soruluk oturumda da aynı cümle var.
Beklenen: "Tek soru sorduğun için derinleşme ölçülemedi." Deneme modunda görüldü.

### P23 · EN ana sayfada ağırlıklar "%20" biçiminde · Ciddiyet 1
Adım: ?lang=en → How it's scored.
Görülen: "%20, %20, %15, %25, %20"; raporda aynı değer "weight 20%".
Beklenen: "20%".

### P24 · Türkçede ondalık ayırıcı nokta · Ciddiyet 1
Adım: TR ana sayfa → Gelişimin.
Görülen: "4.7 / 5", "ortalaması 1.0"; senaryo metinlerinde "1,2 milyon", "%2,9".
Beklenen: "4,7 / 5".

### P25 · EN tekil/çoğul: "1 of 5 questions were leading" · Ciddiyet 1
Adım: EN örnek oturum ve EN rapor.
Görülen: "1 of 5 questions were leading", "1 of 2 questions were open".
Beklenen: "was". Örnek oturum, uygulamayı tanımak isteyen EN ziyaretçinin ilk raporu.

### P26 · EN'den gizlilik sayfası Türkçe açılıyor · Ciddiyet 1
Adım: ?lang=en → "Privacy and data".
Görülen: `/gizlilik.html` "Gizlilik ve veri" başlığıyla Türkçe geliyor; İngilizce özet en altta. Yurt dışına veri aktarımı uyarısı ilk ekranda Türkçe.
Beklenen: EN'den gelen doğrudan İngilizce bölümü görmeli.

### P27 · Gizlilik sayfası olmayan yeri tarif ediyor · Ciddiyet 1
Adım: Gizlilik sayfasını oku, ana sayfada düğmeyi ara.
Görülen: "Sağ alttaki 'Geri bildirim' düğmesi"; düğme üst menüde, sağ üstte ve adı "Geri bildirim ver" (1280 ve 360 px).
Beklenen: "Üst menüdeki 'Geri bildirim ver' düğmesi".

### P28 · İlerlemeyi silme düğmesi yok · Ciddiyet 1 · K
Adım: Gelişimin bölümünde sıfırlama ara; gizlilik sayfasını oku.
Görülen: Düğme yok; metin "tarayıcının site verilerini temizlemen yeterli" diyor.
Beklenen: "Gelişimimi sil" düğmesi. Ortak bilgisayarda sonraki kişi öncekinin puanlarını görür ve oynanmış kök nedenleri atlar.

### P29 · Yazım hatası: "ekip liderine konuşuyorsun" · Ciddiyet 1
Adım: "KOBİ kredi başvuruları neden üç hafta sürüyor?" kartı.
Görülen: "Kredi tahsis biriminin ekip liderine konuşuyorsun."
Beklenen: "ekip lideriyle konuşuyorsun".

## Denendi, sorun yok
- Toplam puan: 996 raporda ve örnek raporda (76) ağırlıklı hesap tutuyor.
- Her kök nedende 3 kritik bilgi var. TR/EN sayı farkı bulunmadı; görünen farklar yalnız yazım ("200 bin" / "200,000").
- Filtre toplamları 166. Tekrarda oynanmamış kök neden geliyor; üçü bitince "Hepsini oynadın" yazıyor.
- Hak bitince ve site hakkı dolunca düğmeler pasif, metin açık.
- Klavye: odak halkası görünür, Enter ile gönderim ve odak geçişi çalışıyor; cevaplar canlı bölgede.
- 360 px'te yatay taşma yok. Boş soru uyarı veriyor. Sorusuz değerlendirme API'de reddediliyor.

## Denenemeyenler
- Gerçek modelle karakter cevabı, derinleşme ve sonuç puanı; suçlayan soruya savunma cevabı.
- Günlük hakkın hangi saatte (Türkiye/UTC) yenilendiği; 45 dakikalık oturum süresi.
- Geri bildirim gönderimi ve kullanım ölçümü (dış adres kapalı). Ekran klavyesi ve gerçek telefon.
- 166 senaryonun açılış metinlerinin büyük bölümü okundu; kök neden içerikleri alan gözüyle yalnız yaklaşık 30 senaryoda okundu.
- İndirilen dosya yok, bu yüzden dosya içi denetimi yapılmadı.
