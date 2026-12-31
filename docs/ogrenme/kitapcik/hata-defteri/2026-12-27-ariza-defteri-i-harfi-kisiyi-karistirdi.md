<!-- bolum: Ürün ve iş mantığı -->
### "Ali SIK"ın kaydı sessizce "Ali SİK"e yazıldı
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri, `server/toplu.js` (gecmisCsvIce)
**Ne oldu:** Geçmiş kayıt dosyasında adı yalnız I/İ ile ayrılan iki kişinin bütün kayıtları birine yazılıyordu. Arıza türü adında da aynıydı.
**Kök neden:** Başlık eşleştirmek için yazılan harf indirgemesi (I, İ, ı, i tek harf) kişi adında kullanılmıştı; aynı anahtara düşen iki kayıttan sonuncusu kalıyordu.
**Nasıl yakalandı:** Türdeş tarama (27 Aralık 2026), Otopano'daki kök nedenle.
**Düzeltme:** ariza-defteri #77, nabiz #103: birebir ad kazanır, sonra büyük küçük harf farkı; I/İ farkıyla bulunan tek aday önizlemede söylenir, birden çok aday reddedilir.
**Kural:** K3: başlık anahtarı kimlik eşleştirmede kullanılmaz; birden çok kayda uyan ad seçilmez, sorulur.
**Koruma:** ariza-defteri `tests/zor-veri.test.js`, `nabiz/tests/soylenmeyen-alan.test.js` (`npm test`) · ortak: yok: okuma ve yazma kapısı projenin kendi akışında.
**Türdeş:** Makine kodu zaten birebir. Nabız'da ekipman tipi adı ve kodsuz madde metni düzeltildi.
**Anahtar:** I, İ, ı, kişi adı, eşleştirme, K3
