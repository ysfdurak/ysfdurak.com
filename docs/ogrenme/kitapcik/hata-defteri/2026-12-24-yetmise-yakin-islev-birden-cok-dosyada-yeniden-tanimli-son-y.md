<!-- bolum: Ürün ve iş mantığı -->
### Yetmişe yakın işlev birden çok dosyada yeniden tanımlı, son yüklenen kazanıyor
**Etiket:** proje=kivilcim-zihin-oyunlari · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kivilcim-zihin-oyunlari · kökteki oyun dosyaları (24 Aralık 2026)
**Ne oldu:** Bir oyunun hangi sürümünün çalıştığı ancak bütün dosyalar okunarak bulunuyordu; dosya sırası değişse oyun hata vermeden eski hâline dönerdi.
**Kök neden:** Her yeni oyun ortak işlevi (`nextRound`, `art`, `difficultySummary`) sarmalayarak eklendi; sırayı koruyan bir denetim yoktu.
**Nasıl yakalandı:** Denetimde bütün dosyalardaki işlev tanımları sayıldı.
**Düzeltme:** `kayit.js`: yeni oyun tek nesneyle `oyunKaydet({…})`. Sözel üç oyun taşındı; eskiler dokunuldukça taşınacak. Yük sırası testi tanım zincirini kayıtla karşılaştırır.
**Kural:** Ortak işlev yeni oyun için sarmalanmaz; oyun kayıt nesnesiyle eklenir. Sırası önemli dosyaların sırası testle kilitlenir.
**Koruma:** `tests/yuk_sirasi_test.cjs` ve `tests/yuk-sirasi.json` (CI: Kontroller). `content.js` yeri değiştirilerek kırmızı olduğu görüldü.
**Türdeş:** Yalnız bu depoda bakıldı. Denetim aynı kalıbı Aday Atölyesi'nde de yazmıştı; orada değiştirilmedi.
**Anahtar:** sarmalama, yük sırası, monkey patch, kayıt nesnesi
