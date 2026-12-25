<!-- bolum: Ürün ve iş mantığı -->
### Tam karesi olmayan kayıt yeniden kaydedilince küçük fotoğrafı siliniyordu
**Etiket:** proje=durus-ergonomi · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=statik, masaustu
**Nerede:** durus-ergonomi · `kaydetDurus` (tools/i18n/source.html)
**Ne oldu:** Yalnız küçük resmi kalmış eski kayıt açılıp kaydedilince küçük resim de gidiyordu; kart fotoğrafsız kalıyordu.
**Kök neden:** Kaydederken küçük resim ekrandaki kareden yeniden üretiliyordu. Kare yoksa üretici `null` döndürüyor ve eldeki resmin üstüne yazılıyordu.
**Nasıl yakalandı:** İş türü düzeltmesi kullanıcının gerçek yedeğiyle denenirken ekran görüntüsünde fark edildi; testler yeşildi.
**Düzeltme:** Yeni resim üretilemezse eldeki korunur (durus-ergonomi #94).
**Kural:** Kaydederken yeniden üretilen alan (resim, özet, önbellek) üretilemediğinde eskisinin üstüne boş yazılmaz.
**Koruma:** durus-ergonomi/tools/e2e/arayuz-test.py (tam karesi olmayan kaydın küçük resmi korunuyor)
**Türdeş:** Otopano, ShiftFlow, Destek Merkezi ve Video İş Etüdü depolarında küçük resim saklayan kayıt yok. Fotoğraf saklayan öteki depolara bu oturumda bakılmadı.
**Anahtar:** küçük resim, thumb, veri kaybı, null, yeniden kaydetme
