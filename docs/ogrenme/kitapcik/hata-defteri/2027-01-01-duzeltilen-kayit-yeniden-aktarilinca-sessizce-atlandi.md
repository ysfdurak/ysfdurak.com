<!-- bolum: Ürün ve iş mantığı -->
### Düzeltilen kayıt yeniden aktarılınca sessizce atlandı
**Etiket:** proje=durus-ergonomi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik,masaustu
**Nerede:** Duruş · uygulama.js #ioLoad
**Ne oldu:** Ekran yalnız "0 kayıt içe aktarıldı" dedi, eski değer kaldı.
**Kök neden:** Kimliği var olan kaydın içeriği karşılaştırılmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** durus-ergonomi#131: farklı kayıt sayısı ve görevi söylenir, hangisinin kalacağı sorulur.
**Kural:** İçe aktarma atladığı her satırı nedeniyle söyler: aynı, farklı, bozuk ayrı sayılır.
**Koruma:** `durus-ergonomi/tools/e2e/arayuz-test.py` › test_yeniden_aktarma
**Türdeş:** yok: kendi dışa aktardığı kaydı kimliğiyle geri alan öteki statik proje Video İş Etüdü; orada farklı içerikli etüt yeni kayıt olarak eklenir, atlanmaz
**Anahtar:** içe aktarma, aynı kimlik
