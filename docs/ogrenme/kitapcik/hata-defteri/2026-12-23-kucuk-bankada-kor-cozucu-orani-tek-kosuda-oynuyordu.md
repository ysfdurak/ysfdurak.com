<!-- bolum: Ürün ve iş mantığı -->
### Küçük bankada kör çözücü oranı tek koşuda oynuyordu
**Etiket:** proje=ysfdurak.com, aday_atolyesi, kesit-excel, kesit-istatistik · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** `sablonlar/soru-denetimi/kor-cozucu.cjs` (23 Aralık 2026)
**Ne oldu:** Aday'da yalnız on sorunun son cümlesi değişti, ölçüm %49'dan %55'e çıktı. Kullanıcıya %56'dan %52'ye iniş diye bildirilen kazanç ölçüm gürültüsüydü.
**Kök neden:** Sorular tek bir karışımla beş parçaya bölünüyordu; 174 soruda karışım değişince sonuç ±5 puan kayıyor.
**Nasıl yakalandı:** Anlamsız büyüklükte bir değişim görülünce aynı banka on ayrı karışımla ölçüldü.
**Düzeltme:** Ölçüm artık 11 (büyük bankada 3) karışımın ortalaması.
**Kural:** Bir iyileşme bildirilmeden önce ölçümün kendi oynaklığı bilinir; fark ondan küçükse "değişmedi" denir.
**Koruma:** Ortalama ortak aracın içinde; kopyanın aynı kaldığını `tara.py` → `kopya-sapma` denetler.
**Türdeş:** On bankanın hepsi yeni ölçümle yeniden sayıldı.
**Anahtar:** ölçüm, gürültü, çapraz sınama, rastgelelik, küçük örneklem
