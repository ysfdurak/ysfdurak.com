<!-- bolum: Ürün ve iş mantığı -->
### Aynı adlı bir kişi ayrılmış diye geçmiş dosyasının tamamı reddedildi
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri, `server/toplu.js` (gecmisCsvIce)
**Ne oldu:** İki "Hasan Demir"den biri kayıttan önce ayrılmışken dosya "birden çok kayda uyuyor" diye reddediliyordu; oysa o gün tek kişi çalışıyordu.
**Kök neden:** Ad eşleştirme yalnız ada bakıyordu; ayrılış tarihi ve pasiflik kullanılmıyordu. Bir satırın belirsizliği bütün dosyayı durduruyordu.
**Nasıl yakalandı:** Rövanş (27 Aralık 2026): hakemin elle yazdığı beklenen kişi.
**Düzeltme:** ariza-defteri #77: kaydın gününde çalışan tek kişi varsa ona yazılır ve önizlemede söylenir; ikisi de olabiliyorsa yalnız o satır yazılmaz.
**Kural:** Belirsiz satır tek başına kalır; ret kararından önce eldeki öteki alanlar (tarih, durum) kullanılır.
**Koruma:** ariza-defteri `tests/zor-veri.test.js` (`npm test`) · ortak: yok: okuma ve yazma kapısı projenin kendi akışında.
**Türdeş:** Arıza türü adı aynı işlevden geçer. Nabız dosyadan kişi adı okumaz; tip adının koda indirgenip başka tipe gitmesi nabiz #103'te düzeltildi.
**Anahtar:** eşadlı, ayrılış, pasif, belirsiz satır
