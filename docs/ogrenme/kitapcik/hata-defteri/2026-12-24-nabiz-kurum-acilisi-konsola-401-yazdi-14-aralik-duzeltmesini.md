<!-- bolum: Arayüz -->
### Nabız kurum açılışı konsola 401 yazdı, 14 Aralık düzeltmesinin türdeşi kaçmıştı
**Etiket:** proje=nabiz · tarih=2026-12-24 · ciddiyet=dusuk · bulan=claude · uygulanir=vps
**Nerede:** Nabız `server/app.js` (`/v1/baslangic`), `web/app.js` (`baslangicOku`) (24 Aralık 2026)
**Ne oldu:** Gece yük testinde nabiz-kurum yedi gecenin hepsinde yaklaşık 1000 hata verdi (%0,54-0,77), hepsi `GET /v1/baslangic` 401. Eşiğin (%1) altında kaldığı için hiç bildirilmedi ama hata bütçesinin yarısından fazlasını yiyordu. Gerçek kurum kullanıcısı da her açılışta konsolda "Failed to load resource … 401" görüyordu.
**Kök neden:** Kurum kipinde oturumsuz açılış 401 alıyor, arayüz giriş ekranını bu hataya bakarak açıyordu. Aynı kalıp 14 Aralık'ta Pusula ve Destek'te düzeltilmişti ("Oturumsuz ziyaretçinin açılışı konsola 401 yazdı"); türdeş taraması görsel fark testine dayanıyordu. O test herkese açık demoyu açar, kurum kipini görmez, Nabız da gözden kaçtı.
**Nasıl yakalandı:** Kullanıcı "benzer projelerde sıkıntı var mı" diye sordu. Yedi gecenin bütün hedefleri tabloya döküldü; her gece aynı sayıda tekrarlayan hata, kullanıcı sayısına eşit olduğu için dikkat çekti.
**Düzeltme:** Oturumsuz `/v1/baslangic` kurumda 200 ve `{giris: true, girisModu, mod}` döner, veri döndürmez. Arayüz bunu eskisi gibi "giriş gerekli" hatasına çevirir (`baslangicOku`, dört çağrı yeri). Korumalı uçlar 401 vermeye devam eder (nabiz, dal `acilis-401-yok`).
**Kural:** Bir kuralın türdeşi taranırken her kurulum kipine bakılır (demo, kurum, kendi veri); yalnız herkese açık demoyu açan test kurum kipindeki türdeşi göremez. Her gece aynı sayıda tekrarlayan eşik altı hata da okunur: sayı kullanıcı sayısına eşitse kayıttaki bir adım her kullanıcıda hata veriyordur.
**Koruma:** Nabız `tests/tarayici/giris_test.py` (CI'da `test.yml`): oturumsuz kurum açılışında 4xx yanıt ve konsol hatası yok, iki giriş kipinde de; eski kodda kırmızı. `tests/api.test.js`: oturumsuz açılış veri sızdırmaz, korumalı uçlar 401.
**Türdeş:** 23 Aralık gecesinin bütün kurum kayıtları (emanet-kurum, ivme-kurum, kalkan-kurum, zimmet-kurum) hatalı uçlar listesine göre tarandı; açılışta 401 dönen başka uç yok (Emanet oturumsuzda `GET /api/oturum` 200 ve `kim: null` döner).
**Anahtar:** 401, oturumsuz açılış, kurum kipi, Failed to load resource, /v1/baslangic, türdeş, hata bütçesi, Nabız
