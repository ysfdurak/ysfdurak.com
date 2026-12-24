<!-- bolum: Ürün ve iş mantığı -->
### Çakışma uyarısından sonra ekran kendiliğinden yeniden gönderip ötekinin düzeltmesini eziyordu
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Destek kayıt isteği (24 Aralık 2026)
**Ne oldu:** İki kişi aynı kaydı düzenleyince ikinci kayıt 409 alıyor, ekran yeni sürümü çekip aynı isteği tekrar yolluyordu. İlk kişinin düzeltmesi kimseye söylenmeden kayboluyordu. Ayrıca ayrı kayıtlara aynı anda yazan 10 kişiden 8'i hata alıyordu.
**Kök neden:** Bütün alan tek sürüm numarası taşıyordu; ilgisiz yazmalar da çakışma sayıldığı için yeniden deneme eklenmiş, gerçek çakışma da onunla gizlenmişti.
**Nasıl yakalandı:** 20 eş zamanlı kayıt denemesi.
**Düzeltme:** Sürüm kayıt başına. Ayrı kayıtlar birbirini engellemez, aynı kaydı eski hâliyle kaydeden uyarılır.
**Kural:** 409 kendiliğinden yeniden denenmez: ya sürüm daraltılır ya kullanıcıya sorulur.
**Koruma:** `destek-merkezi` tests/talep-ve-eszamanli.test.mjs.
**Türdeş:** Pusula ve İvme'nin kodunda çakışma kullanıcıya bildiriliyor.
**Anahtar:** 409, sürüm, eş zamanlı, son yazan kazanır
