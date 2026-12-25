<!-- bolum: Arayüz -->
### Çok tablolu dosyada panolar harfle adlandırılıyor, hangisinin hangi tablo olduğu anlaşılmıyor
**Etiket:** proje=otopano · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** otopano 1.2.0 tarayıcı sürümü · kenar çubuğu "Tablolar" bölümü ve "Gösterilen pano" seçimi
**Ne oldu:** Kullanıcının "onlarca tablo olan yerde nasıl olacak" sorusu üzerine 12 ve 60 farklı yapıda sayfası olan iki dosya denendi. Program çökmedi (60 tablo 0,8 sn), her tabloyu ayrı pano yaptı. Ama panolar "Pano A, Pano B … Pano Z, Pano G27 … Pano G60" diye adlandırılıyor; sayfa adı (Randevu, Dolap, T45) seçim listesinde yok. Her tablonun yanında A'dan başlayıp bütün harfleri sıralayan bir açılır kutu duruyor: 60 tabloda 71 açılır kutu, telefonda sayfa 6.300 piksel. Ana sayı sorusu ise doğru davrandı: her tabloda yalnız o tabloya bakılınca soruluyor, seçim öteki tabloya taşınmıyor, geri dönünce hatırlanıyor (12 tabloda 11 soru).
**Kök neden:** Pano adı tablonun kaynağından değil gruplama harfinden üretiliyor; harf düzeni birkaç tabloyu elle birleştirmek için tasarlanmış, onlarca tablo düşünülmemiş.
**Nasıl yakalandı:** Elle, Playwright ile üretilmiş çok sayfalı dosyalarla.
**Düzeltme:** Açık (25 Aralık 2026). Öneri: pano adı sayfa ya da tablo adından gelsin ("Randevu", birleşikse "12 sayfa: Ocak–Aralık"); tablo sayısı belli bir eşiği geçince harf kutuları yerine aranabilir tek liste; ana sayı kararı sütun adına göre de hatırlansın ki aynı adlı sütun her tabloda yeniden sorulmasın.
**Kural:** Bir listeyi adlandıran şey kullanıcının tanıdığı ad olmalı (sayfa adı), programın iç sırası (harf) değil. Liste ekranı 3 öğeyle değil 60 öğeyle de denenir.
**Koruma:** yok: düzeltme henüz yapılmadı. Düzeltmeyle birlikte otopano `html/test` altına 60 sayfalı dosya ve pano adı denetimi eklenecek.
**Türdeş:** yok: henüz aranmadı. Çok dosya ya da çok sayfa alan Kıyas, ShiftFlow ve Bütçe Sapma düzeltme işinde 60 öğeyle denenecek.
**Anahtar:** çok tablo, çok sayfa, pano adı, kenar çubuğu, ölçek, liste, Otopano
