<!-- bolum: Sunucu, yük ve yayın -->
### Yıllar birikince bir çağrıyı kapatmak herkesi 23 saniye bekletiyordu
**Etiket:** proje=emanet · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=vps
**Nerede:** Emanet `emanet/ogrenme.py` (23 Aralık 2026)
**Ne oldu:** 30.000 çağrılık geçmişte çağrı kapatma 23 saniye sürdü; kilit tutulduğu için o sırada hiçbir istek yanıtlanmadı. Günlük ölçüm de 30 saniye tuttu.
**Kök neden:** Her kapanan çağrı modeli istek içinde yeniden eğitiyordu. Gece yük testi çok kullanıcıyla ama 900 çağrıyla koşuyor; süre kullanıcıyla değil geçmişle büyüyordu.
**Nasıl yakalandı:** Yük testi yerine veri büyütülerek (900 → 30.000 çağrı) her uç tek tek ölçüldü.
**Düzeltme:** Son eğitim 2 saniyeden uzun sürdüyse yenisi arkada yapılır, o sırada eski model yanıtlar (40 ms). Ölçüm toplu tahminle yapılır, sonuçlar aynı (emanet #91).
**Kural:** Yük testi iki eksende yapılır: kullanıcı sayısı ve birikmiş kayıt. İstek içinde yapılan iş geçmişle büyüyorsa arkaya alınır.
**Koruma:** `emanet/tests/test_buyuk_gecmis.py`, her PR'da: uzun eğitimde eski model hemen döner, eğitim arka iş parçacığında yapılır.
**Türdeş:** Zimmet (119 bin zimmet), Kalkan, Arıza Defteri (43 bin arıza) ve Nabız Analiz (28 bin kayıt) büyük geçmişle ölçüldü: en yavaş ekran 0,5 sn. Destek Merkezi her istekte bütün puantajı gönderiyordu (300 kişi, bir yıl: 24 MB); son 92 güne indirildi, `tests/buyuk-puantaj.test.mjs` korur (destek-merkezi #78).
**Anahtar:** model eğitimi, KILIT, geçmiş, birikmiş veri, yük testi, Emanet
