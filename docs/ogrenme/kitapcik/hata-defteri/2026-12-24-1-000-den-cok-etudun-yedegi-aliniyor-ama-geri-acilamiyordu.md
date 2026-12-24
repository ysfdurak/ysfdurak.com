<!-- bolum: Ürün ve iş mantığı -->
### 1.000'den çok etüdün yedeği alınıyor ama geri açılamıyordu
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** video-zaman-etudu, `Web/js/backup.js` ve `Core/StudyBackup.cs` (iki sürüm) (24 Aralık 2026)
**Ne oldu:** 1.001 etütle yedek sorunsuz alınıyor ("count 1001, skipped 0"), aynı dosya geri yüklenirken "Yedekte çok fazla dosya var." diye reddediliyordu.
**Kök neden:** Sınır (zip bombasına karşı 1.000 dosya) yalnız okuma tarafına konmuştu; yazma tarafı sınırdan habersizdi. Gidiş-dönüş testi 3 etütle yapılıyordu.
**Nasıl yakalandı:** Portföy denetiminde büyük veri denemesi. Test (1.001 etüt al ve aç) eski kodda kırmızı.
**Düzeltme:** Sınır 10.000'e çıktı ve iki yönde aynı sabitten okunuyor. Aşılırsa yedek hiç alınmaz, nedeni ve ne yapılacağı yazılır. Windows ve tarayıcıda aynı.
**Kural:** Okurken bir sınır varsa yazarken de aynı sabit denetlenir. Yedek testi sınırın bir fazlasıyla yapılır.
**Koruma:** `Web/tests/v31.test.mjs` (iki sürümdeki sayının eşitliği dahil), `Checks/V2Checks.cs` (Windows CI).
**Türdeş:** Aynı deponun iki sürümü arandı; ikisi de düzeltildi. Öteki depolara bakılmadı.
**Anahtar:** yedek, geri yükleme, sınır, zip, gidiş-dönüş, 1000
