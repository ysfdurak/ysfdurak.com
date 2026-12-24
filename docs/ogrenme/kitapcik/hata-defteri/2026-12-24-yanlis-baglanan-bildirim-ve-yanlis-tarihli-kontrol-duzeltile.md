<!-- bolum: Ürün ve iş mantığı -->
### Yanlış bağlanan bildirim ve yanlış tarihli kontrol düzeltilemiyordu
**Etiket:** proje=kalkan · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kalkan · `server/servis.js` bildirimIsle, kontrolEkle (24 Aralık 2026)
**Ne oldu:** Yanlış riske bağlama 409 ile geri alınamadı ve kapanmış DÖF'ü yeniden açtı. Yanlışlıkla bugünün tarihiyle girilen kontrol, doğru (eski) tarihli kayıttan yeni olduğu için bir yıl geçerli kaldı.
**Kök neden:** "Kayıt silinmez" kuralı vardı ama düzeltme yolu yoktu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: iki tek tıklama hatası bilerek yapıldı.
**Düzeltme:** Gerekçeli geri alma ve düzeltme (İSG uzmanı, depo müdürü). Eski kayıt durur, hesaba girmez; yeniden açılan DÖF eski kapanışına döner (0.7.0).
**Kural:** Silinemeyen her kaydın bir düzeltme yolu olur: gerekçe, iz, hesaptan çıkarma.
**Koruma:** kalkan `tests/duzeltme.test.js`, `tests/tarayici/duzeltme_test.py`
**Türdeş:** zimmet belge iptali (ZIM-02, #75'te düzelmiş). Zimmet'in periyodik kontrol tarihi düzeltilemiyor: rapora yazıldı.
**Anahtar:** geri al, düzelt, iptal, yanlış tıklama, denetim izi
