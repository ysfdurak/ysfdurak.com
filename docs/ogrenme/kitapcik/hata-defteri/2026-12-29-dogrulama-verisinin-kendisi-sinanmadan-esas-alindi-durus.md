<!-- bolum: Claude'un çalışma ortamı -->
### Doğrulama verisinin kendisi sınanmadan esas alındı (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-29 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** durus-ergonomi, `tools/aci-sinavi/gercek.mjs`
**Ne oldu:** Gerçek videodaki referans gövde açısı, resimdeki kalça noktasından hesaplandı. Dik duran kişi 9° geriye yatık görünüyordu; buna göre yazılan kural çapraz çekimi 4,6°'den 8°'ye kötüleştirecekti. Yayından önce yakalandı.
**Kök neden:** Referans "doğru" kabul edildi; bilinen bir durumda (dik duruş) ne verdiğine bakılmadı.
**Nasıl yakalandı:** Referans kare fikri denenirken dik duruştaki değerler yan yana yazılınca.
**Düzeltme:** durus-ergonomi #106: anatomik kalça merkezi esas alındı, gövde payı eğilmeye göre değişiyor.
**Kural:** Doğrulama verisi kullanılmadan önce, cevabı bilinen bir durumda (dik duruş, sıfır yük, boş dosya) ne verdiğine bakılır.
**Koruma:** ortak: yok: veri kümesine özgü bir yargı, otomatik denetlenemez; adım `durus-ergonomi/tools/aci-sinavi/OKU.md` içinde yazılı.
**Türdeş:** Üretilmiş karelerde gerçek açı modelin kendi eklemlerinden; dik duruşta gövde 0–3°, sorun yok.
**Anahtar:** referans, doğrulama, kalça merkezi, OpenCap, gövde açısı
