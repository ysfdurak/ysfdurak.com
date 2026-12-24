<!-- bolum: Ürün ve iş mantığı -->
### Depo dolunca "Kaydedildi" yazıp saklamıyordu, fotoğraflar siliniyordu
**Etiket:** proje=durus-ergonomi · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=statik
**Nerede:** `tools/i18n/source.html` › `persist`
**Ne oldu:** 37. fotoğraflı kayıtta bütün tam kareler sessizce silindi. Depo doluyken iki yeni kayıt "Kaydedildi" göründü, yenileyince yoktu.
**Kök neden:** Kareler 5 milyon harflik localStorage'daydı. Yazma işlevi sonucu döndürmüyor, başarı iletisi hata iletisini eziyordu.
**Nasıl yakalandı:** Portföy denetiminde 45 gerçek kare kaydedildi ve depo bilerek dolduruldu.
**Düzeltme:** Kareler IndexedDB'ye taşındı; yazılamayan kayıtta kapanmayan uyarı ve yedek düğmesi çıkar (durus-ergonomi PR #88).
**Kural:** Kaydetme işlevi başarıyı döndürür; başarı iletisi ancak ondan sonra yazılır. Büyük veri localStorage'a konmaz.
**Koruma:** Deponun arayüz testi depoyu doldurup ekrandan kaydeder, her PR'da.
**Türdeş:** Kesit'lerde aynı kalıp bulundu (ayrı kayıt). localStorage'a yazan öteki projeler henüz taranmadı.
**Anahtar:** localStorage, kota, IndexedDB, kaydedildi, fotoğraf
