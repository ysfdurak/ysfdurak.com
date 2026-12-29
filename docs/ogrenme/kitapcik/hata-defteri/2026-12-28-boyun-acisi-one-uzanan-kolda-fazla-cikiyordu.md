<!-- bolum: Ürün ve iş mantığı -->
### Boyun açısı öne uzanan kolda fazla çıkıyordu (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=statik,masaustu
**Nerede:** durus-ergonomi, `tools/i18n/source.html` (otomatik açı, `autoAngles`)
**Ne oldu:** Yandan bakışta boyun yakın omuzdan ölçülüyordu. Kol öne uzanınca omuz da öne gidiyor, program bunu boyun eğilmesi sanıyordu; 20°'den büyük hata %23 karedeydi.
**Kök neden:** Doğru açı bilinmediği için otomatik açının hatası hiç ölçülmemişti; "yandan bakışta çizim yeterli" varsayılmıştı.
**Nasıl yakalandı:** Bilinen açıda pozlanan insan modelleriyle kurulan sınavda (648 kare, 28 Aralık 2026).
**Düzeltme:** durus-ergonomi #106: her açı, sınavda daha az şaşan okumadan alınır; boyun iki omuzun ortasından (3B).
**Kural:** Modelden okunan bir değer, doğrusu bilinen veriyle sınanmadan kullanıcıya puan olarak verilmez; doğrusu bilinen veri yoksa üretilir.
**Koruma:** `durus-ergonomi/tools/e2e/arayuz-test.py` (`test_acisi_bilinen_kareler`, CI).
**Türdeş:** Video İş Etüdü eklem okumaz. Nabız ve öteki projelerde görüntüden ölçüm yok.
**Anahtar:** boyun açısı, otomatik nokta, 3B, omuz, MediaPipe, doğruluk
