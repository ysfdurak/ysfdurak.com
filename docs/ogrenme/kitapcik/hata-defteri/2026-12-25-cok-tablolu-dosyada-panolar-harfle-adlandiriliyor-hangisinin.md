<!-- bolum: Arayüz -->
### Çok tablolu dosyada panolar harfle adlandırılıyor, hangisinin hangi tablo olduğu anlaşılmıyor
**Etiket:** proje=otopano · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** otopano 1.2.0 tarayıcı sürümü · kenar çubuğu "Tablolar" bölümü ve "Gösterilen pano" seçimi
**Ne oldu:** Kullanıcının "onlarca tablo olan yerde nasıl olacak" sorusu üzerine 12 ve 60 farklı yapıda sayfası olan iki dosya denendi. Program çökmedi (60 tablo 0,8 sn), her tabloyu ayrı pano yaptı. Ama panolar "Pano A, Pano B … Pano Z, Pano G27 … Pano G60" diye adlandırılıyor; sayfa adı (Randevu, Dolap, T45) seçim listesinde yok. Her tablonun yanında A'dan başlayıp bütün harfleri sıralayan bir açılır kutu duruyor: 60 tabloda 71 açılır kutu, telefonda sayfa 6.300 piksel. Ana sayı sorusu ise doğru davrandı: her tabloda yalnız o tabloya bakılınca soruluyor, seçim öteki tabloya taşınmıyor, geri dönünce hatırlanıyor (12 tabloda 11 soru).
**Kök neden:** Pano adı tablonun kaynağından değil gruplama harfinden üretiliyor; harf düzeni birkaç tabloyu elle birleştirmek için tasarlanmış, onlarca tablo düşünülmemiş.
**Nasıl yakalandı:** Elle, Playwright ile üretilmiş çok sayfalı dosyalarla.
**Düzeltme:** Kısmi, taslak (otopano #33, birleşmedi; yalnız tarayıcı). Pano adı sayfa adından geliyor ("Randevu · A", birleşik grupta "12 tablo: Ocak – Aralık") ve liste dosyadaki sayfa sırasıyla diziliyor. Ana sayı kararı sütun adına göre de saklanıyor; aynı adlı sütun başka tabloda yeniden sorulmuyor. Açık kalan: her tablonun yanındaki harf kutuları ve aranabilir liste.
**Kural:** Bir listeyi adlandıran şey kullanıcının tanıdığı ad olmalı (sayfa adı), programın iç sırası (harf) değil. Liste ekranı 3 öğeyle değil 60 öğeyle de denenir.
**Koruma:** otopano `html/test/soru.js` (derleme.yml, her PR'da: üç sayfalı dosyada pano adı; farklı yapıdaki iki tabloda aynı adlı sütunun yeniden sorulmaması). 60 öğeli liste denetimi yok: harf kutuları düzeltilirken eklenecek.
**Türdeş:** yok: henüz aranmadı. Çok dosya ya da çok sayfa alan Kıyas, ShiftFlow ve Bütçe Sapma düzeltme işinde 60 öğeyle denenecek.
**Anahtar:** çok tablo, çok sayfa, pano adı, kenar çubuğu, ölçek, liste, Otopano
