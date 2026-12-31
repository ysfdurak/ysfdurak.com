<!-- bolum: Ürün ve iş mantığı -->
### HAL eylem sınırı yanlış formülle hesaplanıyordu (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** durus-ergonomi, `tools/i18n/source.html` (`FORMS.hal.calc`)
**Ne oldu:** Eylem sınırı 0,36 × (10 − HAL) alınıyordu; ACGIH 2018'de TLV − 2, yani 3,6 − 0,56 × HAL. HAL 5'te 0,8 yerine 1,8 çıkıyor, sınırı aşan iş "altında" görünüyordu.
**Kök neden:** İki doğru HAL 0'da aynı noktadan başlar; eğim yanlış yazılmış, yalnız eşik değer (TLV) kaynakla karşılaştırılmıştı.
**Nasıl yakalandı:** Yöntemler yayımlanmış makale ve resmî formlarla karşılaştırılırken (28 Aralık 2026).
**Düzeltme:** durus-ergonomi #102: AL = TLV − 2 (en az 0); hesaplanan HAL belgede istendiği gibi tam sayıya yuvarlanır.
**Kural:** Bir yöntemin her sınırı ayrı ayrı asıl kaynaktan sınanır; biri tutuyor diye öteki doğru sayılmaz.
**Koruma:** `durus-ergonomi/tools/e2e/arayuz-test.py` (`test_yayimlanmis_yontemler`, CI); eski formülle kırmızı.
**Türdeş:** RSI, QEC, ROSA, KIM kaldırma ve itme-çekme, Liberty Mutual, OWAS ve DUET karşılaştırıldı; başka sapma yok.
**Anahtar:** HAL, TLV, AL, eylem sınırı, ACGIH, NPF
