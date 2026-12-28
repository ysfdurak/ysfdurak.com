<!-- bolum: Ürün ve iş mantığı -->
### Otomatik nokta bulma önceki fotoğraftan devam ediyordu (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-28 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** durus-ergonomi, `tools/i18n/source.html` (`detectPose`, `pozBul`)
**Ne oldu:** Aynı fotoğraf, önünde başka fotoğraf açılınca farklı nokta veriyor ya da "kişi bulunamadı" diyordu; iki makale karesinde gövde ters yöne okundu.
**Kök neden:** MediaPipe modeli videodaki gibi önceki karenin izini sürüyordu. Koddaki `staticImageMode` seçeneği JavaScript sürümünde yok; sessizce yok sayılıyordu.
**Nasıl yakalandı:** Yayımlanmış makalelerin 13 karesi Duruş'tan geçirilirken (28 Aralık 2026).
**Düzeltme:** durus-ergonomi #99 (taslak): her kareden önce `pose.reset()`, noktalar oturana kadar en çok beş deneme, oturmazsa ve gövde 15°'den fazla geriye okunursa uyarı.
**Kural:** Hazır modele verilen her seçeneğin gerçekten işlediği, iki farklı sırayla aynı sonuç alınarak denenir.
**Koruma:** `durus-ergonomi/tools/e2e/arayuz-test.py` (`test_model_sifirlama`, CI); sıfırlama kaldırılınca kırmızı.
**Türdeş:** `staticImageMode` öteki depolarda arandı, yok.
**Anahtar:** MediaPipe, staticImageMode, reset, kişi bulunamadı, ters yön
