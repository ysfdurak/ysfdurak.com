<!-- bolum: Ürün ve iş mantığı -->
### İvme: benzer öneri araması ilgisiz öneri gösterdi, aynı konudakini kaçırdı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-27 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen › `lib/similar.ts`
**Ne oldu:** Kör testte “Toplama arabası” önerisine eldiven, rota ve dağılım önerileri çıktı; “Okutma masası” önerisine aynı bölümdeki masa önerisi hiç çıkmadı. “Süresinin azaltılması” ortak diye ilgisiz iki öneri %40 sınırını geçebiliyordu; bu, aynı bölümde kabulü durduruyor.
**Kök neden:** Her kelime eşit sayılıyordu: bölüm adı ve kalıp sözler konu kelimesi kadar puan getiriyordu. Kök olarak ilk 5 harf alındığı için “akü”, “aküler”, “aküsü” üç ayrı kelimeydi. Eş anlamlı listesi boş geliyordu. Yöntem yayına alınırken örneklerle ölçülmemişti.
**Nasıl yakalandı:** Kullanıcının 25 Aralık kör testi; 27 Aralık’ta yeniden söyledi. İlk bildirimde yalnız test tablosuna yazılmıştı.
**Düzeltme:** ivme-oneri-kaizen#132: az geçen kelimeye çok ağırlık, çekim eki ayırma, hazır eş anlamlılar. 100 örneklik sette karşılığı bulunan 32/60 → 56/60, boş uyarı 14/40 → 8/40.
**Kural:** Arama, eşleştirme ve sınıflama yöntemi, doğrusu işaretlenmiş en az 100 örnekle ölçülmeden yayına alınmaz; örneklerin yarısı ayarda kullanılmaz. Ölçüm, beklenen kayıt veri setinde yoksa durur.
**Koruma:** ivme-oneri-kaizen › `tests/benzer-oneri.test.ts` (her PR). ortak: yok: deneme seti projeye özgüdür, tarama bir yöntemin ölçülüp ölçülmediğini koddan göremez
**Türdeş:** Metin eşleştiren öteki proje Emanet: `emanet/ogrenme.py` TF-IDF ve 3–5 harflik parçalar kullanıyor, kelimeler eşit sayılmıyor; aynı kusur yok. Başka projede metin benzerliği hesabı bulunmadı.
**Anahtar:** benzer öneri, similar, Jaccard, TF-IDF, kök, ek ayırma, eş anlamlı, deneme seti, kalıp söz, ivme
