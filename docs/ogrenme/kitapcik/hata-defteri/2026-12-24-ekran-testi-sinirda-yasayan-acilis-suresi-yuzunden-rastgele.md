<!-- bolum: Sunucu, yük ve yayın -->
### Ekran testi sınırda yaşayan açılış süresi yüzünden rastgele kırmızı oluyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-24 · ciddiyet=orta · bulan=ci-test · uygulanir=hepsi
**Nerede:** Bütçe Sapma yerel arayüzü, İngilizce telefon açılışı (PR #78)
**Ne oldu:** Arayüzü değişmeyen bir commit'te "Ortak ekran testi" kırmızı oldu: 2520 ms, sınır 2500. Son sekiz koşuda aynı ölçüm 2348–2636 ms arasındaydı ve daha önce bir kez daha kırmızı olmuştu.
**Kök neden:** `python/app.py` metin yanıtlarını sıkıştırmadan gönderiyordu. İngilizce sözlük (~75 KB) her açılışta tam boy iniyor, ölçüm sınırın dibinde kalıyordu; en küçük ek ya da yavaş makine sınırı aştırıyordu.
**Nasıl yakalandı:** Yeniden koşturmak yerine önceki koşuların ölçümleri yan yana kondu; ana dal ile dal dönüşümlü altışar kez ölçüldü ve fark çıkmadı.
**Düzeltme:** #78: 2 KB'tan büyük metin yanıtları isteyene gzip ile gider. Yerelde ortanca Türkçede ~2160'tan ~1380 ms'ye, İngilizcede ~2600'den ~2400 ms'ye indi.
**Kural:** Süre testi kırmızı olunca yeniden koşturmadan önce son koşuların değerlerine bakılır. Değer sınırın %5 yakınındaysa sınır değil açılış düzeltilir.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/python/tests/test_sikistirma.py` (sıkıştırılmış yanıt aynı içerik, en az yarı boy).
**Türdeş:** Kendi HTTP sunucusunu (`BaseHTTPRequestHandler`) yazan başka proje bulunmadı.
**Anahtar:** LCP, açılış süresi, sınırda test, rastgele kırmızı, gzip, sıkıştırma, ekran testi, kayma
