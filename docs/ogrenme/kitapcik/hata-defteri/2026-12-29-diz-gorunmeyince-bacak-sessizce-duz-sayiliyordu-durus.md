<!-- bolum: Ürün ve iş mantığı -->
### Diz görünmeyince bacak sessizce düz sayılıyordu (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-29 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** durus-ergonomi, `postureCompute` eksik açı listesi (`miss`), `recUyari`
**Ne oldu:** Bacağı kolilerin arkasında kalan kişide diz noktası bulunamıyor, REBA ve OWAS bacağı düz sayıyordu. Ekran da rapor da bunu söylemiyordu; dizi bükük kişide puan olduğundan düşük çıkabiliyordu.
**Kök neden:** Eksik açı listesi dizi bilerek dışarıda bırakıyordu; elle girişte boş diz "ayakta, düz" demekti. Otomatik okuma eklenince boş diz "bulunamadı" anlamına da gelmeye başladı, liste değişmedi.
**Nasıl yakalandı:** Çekim bilgisi için hazırlanan "önü kapalı" örnek resim programda okutulunca.
**Düzeltme:** durus-ergonomi #116 (2.0.28): otomatik okunan karede diz yoksa ekranda ve raporda uyarı.
**Kural:** Boş bırakılan alan varsayılan değer alıyorsa ve aynı alanı otomatik okuma da dolduruyorsa, "kullanıcı boş bıraktı" ile "bulunamadı" ayrılır; bulunamayan değer puana girerken söylenir.
**Koruma:** `test_cekim_bilgisi`: diz bulunamayınca uyarı var; diz görünürken, elle girilince ve oturan kişide yok. ortak: yok: başka projede otomatik okunan açı puana girmiyor.
**Türdeş:** Duruş'un öteki açıları (gövde, boyun, kol, bilek) eksik açı uyarısında zaten vardı.
**Anahtar:** eksik değer, sessiz varsayılan, diz, REBA, otomatik okuma
