<!-- bolum: Belge ve içerik doğruluğu -->
### Verisi henüz gelmemiş günün ziyareti sıfır diye okundu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-26 · ciddiyet=orta · bulan=claude · uygulanir=vps
**Nerede:** `araclar/istatistik/arsiv.py` › `rapor` (istatistik arşivi, depo ziyaretleri)
**Ne oldu:** 24 Aralık 17:16’da alınan kayıtta 23 Aralık 34 deponun yalnız 8’inde vardı ve hepsi 0’dı; 24 Aralık için hiç kayıt yoktu. Arşivi okuyan hesap iki günü de “0 ziyaret” diye topladı. Önceki iki gün 10’ar tekil ziyaretçi vardı.
**Kök neden:** GitHub ziyaret sayısını gecikmeli verir ve günü sonradan günceller. Arşiv “kayıt yok” ile “sıfır”ı ayırmıyordu ve bir günün sayısının ne zaman okunduğunu saklamıyordu; kayıt o gün gece koşusu yerine öğleden sonra elle alınmıştı.
**Nasıl yakalandı:** Kullanıcı ziyaretleri sordu; sıfırın gerçek mi olduğuna bakarken 23 Aralık anahtarının 34 depodan 8’inde bulunduğu görüldü.
**Düzeltme:** Her kaydın toplama saati arşive yazılıyor (`toplama`). Rapora “Son günlerin ziyareti” tablosu eklendi: gün, bittikten en az 18 saat sonra okunmuşsa “kesin”; değilse ve kayıt yoksa `–` ve “veri bekleniyor”, sayı gelmeye başlamışsa “artabilir”.
**Kural:** Gecikmeli gelen bir sayı için “sıfır” yazmadan önce o günün kapandığı ve okunduğu saat bilinmelidir; bilinmiyorsa “veri yok” yazılır. (Aynı kural İvme raporunda “puan yokken 0 gösterme” olarak vardı.)
**Koruma:** `araclar/istatistik/test_arsiv.py` › `ZiyaretKesinligi` (yedi test; CI’da `python3 -m unittest`). ortak: yok: kural yalnız bu aracın raporunda.
**Türdeş:** Aynı arşivde klon sayıları da gecikmeli gelir ama günlük tablo olarak raporlanmıyor, 30 günlük toplamda görünüyor; paket günlük dökümü sayfadan okunuyor ve gün içinde güncel. Site ölçüm paneli (sunucu/olcum) kendi sayacını anlık yazar, gecikme yok. Bu yüzden başka yerde düzeltme gerekmedi.
**Anahtar:** istatistik arşivi, ziyaret, sıfır mı veri yok mu, gecikmeli veri, GitHub traffic, kesinleşme
