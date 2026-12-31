<!-- bolum: Sunucu, yük ve yayın -->
### Süre testi üç kat yavaşlamayı ve beklemeyi yakalamadı
**Etiket:** proje=nabiz · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz `tests/yuk-olcegi.test.js`, ariza-defteri `tests/kuruma-hazir.test.js`
**Ne oldu:** Yüklü makinede yanlış kırmızı veren duvar saati testi işlemci süresine çevrildi; o zaman 60 ms'lik bekleme görünmez oldu. Arıza Defteri'nde sınır o kadar boldu ki üç kat yavaş kod yeşil kalıyordu.
**Kök neden:** Mutlak milisaniye sınırı makineye ve yüke bağlıdır; işlemci süresi de beklemeyi saymaz.
**Nasıl yakalandı:** Kapanış denetimi (27 Aralık 2026): kod bilerek yavaşlatılıp test koşuldu.
**Düzeltme:** nabiz #103, ariza-defteri #77: duvar süresinden işlemci sırasında bekleme düşülür, aynı anda koşan sabit işe bölünür; sınır orandır.
**Kural:** Süre testi, bilerek 3 kat yavaşlatılmış ve 200 ms bekletilmiş kodla kırmızı olduğu denenmeden eklenmez; sınır CI'daki orana göre konur.
**Koruma:** `nabiz/tests/yuk-olcegi.test.js` ve `ariza-defteri/tests/kuruma-hazir.test.js`, ortak ölçüm işlevi (tests/olcum.mjs) ile (`npm test`); testin kendisi `YAVASLAT=3` ve `BEKLET=200` ile sınanır, bu iki koşu elle yapılır. ortak: yok: süre sınırı her projenin kendi işine göre konur.
**Türdeş:** Öteki depolardaki süre testlerine bakılmadı.
**Anahtar:** süre testi, işlemci süresi, schedstat, yük, oran
