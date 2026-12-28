<!-- bolum: Ürün ve iş mantığı -->
### OWAS sarkan kolu omuz düzeyinde sayıyordu (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=statik,masaustu
**Nerede:** durus-ergonomi, `tools/i18n/source.html` (OWAS kol kodu)
**Ne oldu:** Gövde yataya yakın eğikken aşağı sarkan kol "omuz düzeyinde" kodlanıyordu; iki uzman aynı kareyi "omuzun altında" kodlamış.
**Kök neden:** Kol yüksekliği gövdeye göre açıdan okunuyordu; OWAS kolun omuza göre yüksekliğini, yani düşeyi sorar.
**Nasıl yakalandı:** Kocaeli OWAS makalesinin uzman kodlu kareleri denenirken (28 Aralık 2026).
**Düzeltme:** durus-ergonomi #106: kol kodu, gövde eğimi çıkarılmış açıdan (düşeye göre) hesaplanır.
**Kural:** Bir yöntem açıyı neye göre istiyorsa (gövde ya da düşey) o kullanılır; başka yöntemin açısı aktarılmaz.
**Koruma:** `durus-ergonomi/tools/e2e/arayuz-test.py` (`test_makale_kareleri`, CI); eski formülle kırmızı.
**Türdeş:** RULA ve REBA üst kolu gövdeye göre ister, onlar doğru.
**Anahtar:** OWAS, kol, omuz düzeyi, gövde eğimi, düşey
