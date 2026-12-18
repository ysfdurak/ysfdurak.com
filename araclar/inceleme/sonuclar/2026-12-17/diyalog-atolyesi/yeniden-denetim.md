# Diyalog Atölyesi · yeniden denetim (0.1.4, claude/tarama-19, 30a69f3)

Ortam: kendi kopyam, 8441, sahte model, ayrı DATA_DIR. 360×740 (ayrıca 360×400/600, 390×844, 1280×650/900), TR ve EN. "Eskiden beri" kararları için main kısa süre 8442'de çalıştırıldı.
Deponun kendi denetimleri: `npm test` 78/78, ekran testleri 34 denetim, 0 bulgu. Aşağıdaki N1-N5'i bu testler yakalamıyor.
Not: ekran testleri arka plana düşünce, main karşılaştırmasının ilk denemesiyle bir süre iki tarayıcı birlikte açık kaldı. Yeni sürümün denemesi sonra tek tarayıcıyla yinelendi.

## Ciddiyet 2 maddeleri

| Madde | Sonuç | Kanıt |
|---|---|---|
| P1 grafik | Düzelmiş | Gerçek 4 oturum: 3 sütun, TR 1280 ve EN 360; yenileyince 3. Tohumlanmış 1, 2, 3 ve 25 kayıt doğru çizildi (25'te son 10), taşma yok. Eski, varyantsız kayıt (`ilk: true`) da çiziliyor |
| P2 ortalama | Düzelmiş | Aynı senaryo 4 kez (v1, v2, v3, v1 tekrar): "3 oturumun ortalaması"; tekrar `ilk: false`. İki sekmede aynı kök neden: ikinci kayıt sayılmadı |
| P6 hızlı kontrol | Kısmen | Bulgudaki örnekler artık "Yönlendirici" ve suçlama notu alıyor (TR+EN). Kalan: N1 (yanlış alarm), N2 (övgü satırı), N4 (kaçan kalıplar) |
| P7 rapor | Kısmen | "Sence neden hep geç kalıyorsunuz?" ve "Why do you never do your job?" artık suçlama notu alıyor, puana yansıyor. Aynı kural dosyası: N1 ve N4 burada da var |
| P8 TR/EN aynı hüküm | Kısmen | Bulgudaki iki çift eşit, "vardiya/shift" zaman sayılmıyor. Denediğim 38 çiftten 8'i hâlâ farklı (N3) |
| P9 Geri | Düzelmiş | Arka arkaya 3 kez Geri + Hayır: oturum ve yarım soru duruyor; tahmin ekranında da. Evet: 1 hak, ana sayfa; İleri boş oturum açmıyor. Dil, marka, yenileme, gizlilik bağlantısı da soruyor. TR+EN |
| P11 mağaza firesi | Düzelmiş | İki dilde neden ve bilgi tutarlı: sistem stoğu artıyor, ürün dolapta ya da atılmış, fire çıkar |
| P12 40 saat | Düzelmiş | Açılış ve 3. kök neden 16 saat (2 × 8), TR+EN; senaryoda "40" kalmadı |
| P15 EN kart | Düzelmiş | "3 different root causes, 3 played" |
| P17 telefon yazı kutusu | Düzelmiş | 6 ekran boyu × 2 dil × 5 soru: kutu ve "Sor" hep ekranda, son cevap üstünde görünüyor. Gerçek ekran klavyesi denenmedi |
| P18 süzgeç sayıları | Düzelmiş | Rastgele 60 tıklama × 2 dil: düğmedeki sayı = çıkan kart; Bankacılık'ta alanlar 1-2 |
| P3, P4, P5, P10 | Dokunulmadı | K işaretli, kullanıcı kararı bekliyor. Bu sürümde aynen geçerli |

## Ciddiyet 1 maddeleri (kısa bakış)

| Madde | Sonuç | Kanıt |
|---|---|---|
| P13, P29 | Düzelmiş | Metin farkı okundu (P13 TR+EN) |
| P14 | Düzelmiş | Bilgi artık kök nedenle aynı yönde, TR+EN |
| P16, P20, P21, P23, P24, P25 | Düzelmiş | "From your guess:", "simple rule instead of AI", keşif açıklaması, "20%", "2,3 / 5", "1 of 5 questions was leading" |
| P22 | Düzelmiş | Birim testi (TR+EN); ekranda ayrıca okunmadı |
| P26 | Düzelmiş | EN'den `#en` bölümünde açılıyor; sayfanın üst menüsü ve başlığı Türkçe |
| P27 | Düzelmiş | Metin farkı okundu |
| P19, P28 | Dokunulmadı | K |

## Yeni bulgular

### N1 · Tarafsız sorular "suçlama" sayılıyor, bilgi açılmıyor, puan düşüyor · Ciddiyet 2 · YENİ (P6/P7 düzeltmesinin gerilemesi)
Adım: EN, "shrinkage" senaryosu → "Why do you keep returned products in the cabinet?" ve "Which products does the fault show up in most?" → bitir.
Görülen: İkisi de "Leading", "This question carries blame". Assumption-free 1/5, cevap "Maybe, I'm not really sure".
Eski/yeni kural aynı senaryonun 3. kök nedeninde karşılaştırıldı: ilk soru eskiden kritik bilgiyi (b1) açıyordu, şimdi açmıyor. TR'de "İade dolabı haftalarca neden bekliyor, niçin sayamıyorsunuz?" aynı biçimde b1'i kaybediyor. "Arıza neden hiç raporlanmıyor, nasıl takip ediyorsunuz?" da suçlama sayılıyor.
Neden: `keep` "tutmak" anlamında da genelleme sayılıyor; `fault` "arıza" anlamında da kusur (eskiden de yönlendiriciydi, yeni olan suçlama notu); "yapamıyorsunuz" (engel sorusu) "yapmıyorsunuz" ile bir tutuluyor; "hiç" ile "-yorsunuz" aynı cümlecikte olmasa da eşleşiyor.
Beklenen: Süreç sorusu suçlama sayılmamalı. `keep` yalnız "keep + -ing"; `fault` yalnız "your/their fault"; "-amıyor/-emiyor" dışarıda. Bu sorular S listesine "tarafsız" örnek olarak girmeli; listede yalnız 3-4 tarafsız "neden" sorusu var.
Kapsam: deneme modunun puanı ve iki modda hızlı kontrol. Yapay zekâ modunda oturum puanı bu dosyadan gelmiyor.

### N2 · Suçlayan ikinci soruya "anlatmaya davet ettin" deniyor · Ciddiyet 2 · eskiden beri
Adım: Rapor → kapalı soru ("Ekip yorgun mu?") → Bu soruyu yeniden dene → "Neden işinizi düzgün yapmıyorsunuz?" (EN: "Why don't you do your job properly?").
Görülen: "Değişen davranış: İkinci sorunda evet/hayır yerine anlatmaya davet ettin." Hemen altında "Soru suçlama taşıyor".
Beklenen: `degisenDavranis` içinde "İkinci soru bir varsayım ekledi" denetimi, kapalı→açık denetiminden önce gelmeli. P6'nın adımı tam budur; övgü yarısı kaldı.

### N3 · TR ve EN hâlâ farklı hüküm veriyor · Ciddiyet 1 · karışık
38 karşılıklı çiftin 8'i. Örnekler:
- "Saat kaçta dolum yapılıyor?" Kapalı / "What time is the refill?" Açık, "Good form" (eskiden beri).
- "Bu sizin hatanız mı?" yalnız Kapalı, Tarafsız / "Is this your fault?" Yönlendirici (eskiden beri).
- "Bunun sorumlusu kim?" Tarafsız / "Who is to blame for this?" Yönlendirici.
- "İadeleri neden haftalarca dolapta tutuyorsunuz?" Tarafsız / "Why do you keep…" suçlama (yeni, N1).
- "Müşteri suçlamasına nasıl karşılık verdiniz?" suçlama / "How did you respond to the blame?" Tarafsız.

### N4 · Yaygın suçlamalar hâlâ övülüyor · Ciddiyet 1 · eskiden beri
Görülen: "Neden bu kadar yavaşsınız?", "Why are you so slow?" raporda "Karşı tarafı konuşturan açık bir soru". Kural ayrıca "Ekibin neden işini yapmıyor?" ve "Neden hep geç kalıyorlar?" sorularını da tarafsız sayıyor. Suçlayan sorudan buna geçince "varsayımı ya da suçlamayı çıkardın" yazıyor.
Beklenen: Kalıp listesi her şeyi yakalayamaz; rapor notu hızlı kontroldeki gibi "bilinen kalıpları taşımıyor" demeli, övgü kesin olmamalı.

### N5 · Değerlendirme beklerken çıkılınca eski rapor yeni oturumu kapatıyor · Ciddiyet 2 · eskiden beri (main'de de aynı)
Adım: "Değerlendir"e bas, cevap gelmeden "← Senaryolar" → Evet → yeni senaryo başlat, soru yaz. (Cevap 1,8 sn geciktirildi; yapay zekâ modunda bekleme doğal olarak birkaç saniyedir.)
Görülen: Bırakılan oturumun raporu kendiliğinden açılıyor, yeni oturum ve yazılan soru siliniyor; hakkı da yanmış oluyor. Geri ana sayfaya götürüyor. Yeni oturum açılmadıysa rapor ana sayfanın üstüne açılıyor.
Beklenen: Cevap gelince `durum.oturum === o` değilse rapor ekranı açılmamalı (puan geçmişe yazılabilir). Koruma: geciktirilmiş istekle ekran testi.

### N6 · Son 10 denemede telefondaki etiketler 1-10, oysa 16-25. denemeler · Ciddiyet 1 · yeni
Adım: 25 kayıtlı tarayıcı, 360 px. Görülen: sütun altı "1…10"; altta "25 oturumun ortalaması". Grafiğin son 10 denemeyi gösterdiği hiçbir yerde yazmıyor.
Beklenen: Gerçek sıra ya da "son 10 deneme" notu. Tohumlanmış kayıtla görüldü.

### N7 · Bozuk kayıt uygulamayı "Yükleniyor…"da bırakıyor · Ciddiyet 1 · eskiden beri
Adım: `diyalog.v1` = `{"gecmis":[null]}` → aç. Görülen: "Yükleniyor…" kalıyor, konsolda TypeError. Uygulama bunu kendisi yazmıyor, olasılık düşük. Beklenen: geçersiz satırlar okurken elenmeli.

## Denendi, gerileme yok
- Üç karta birden basmak 1 hak harcıyor. "İçeriğe geç" oturumu kapatmıyor.
- Süresi dolmuş oturumda (404) Geri soru sormadan ana sayfaya dönüyor.
- Rapor → Geri → İleri raporu açıyor; örnek raporla karışık sırada da doğru.
- Adres elle `#ornek` yapılıp Hayır denince oturum duruyor (adres `#ornek` kalıyor, sonraki Geri düzeltiyor).
- 664 ideal soru iki dilde de açık uçlu ve tarafsız. 360 px'te yatay taşma yok.

## Denenemeyenler
Gerçek model, gerçek telefon ve ekran klavyesi, Safari/Firefox, günlük hak dolunca görünüm.
