<!-- bolum: Güvenlik ve gizlilik -->
### Kuralı kapatan alan kuralın yetkisine bağlı değildi (tekrar)
**Etiket:** proje=pusula-is-takip,ivme-oneri-kaizen · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Pusula iş formu "doğrulama zorunlu" kutusu; İvme kazanç onayı devri (24 Aralık 2026)
**Ne oldu:** Pusula'da işi yapan, doğrulama zorunluluğunu kendisi kaldırıp işini onaysız bitiriyordu. İvme'de kazancı giren müdür, onay işini kendine devredip kendi kazancını onaylıyordu.
**Kök neden:** Yetki yalnız son adıma (doğrula, onayla) konmuştu. O adımı gereksiz kılan ya da kişiye taşıyan yol (kutu, devir) aynı kuralın parçası sayılmamıştı.
**Nasıl yakalandı:** Rol rol gezen denetim: "bunu yapamıyorum, peki engeli kaldırabiliyor muyum?" sorusu.
**Düzeltme:** Pusula'da zorunluluk ve ölçüt yalnız işi yönetenin. İvme'de kazancı giren onaylayamaz, ilk onayı veren ikincisini veremez; devirde de bakılır. Yetkili başka kimse yoksa süreç kilitlenmez.
**Kural:** Bir onayı atlatan her yol (kutuyu kapatmak, işi devretmek, kuralı değiştirmek) onayın kendisi kadar yetki ister. Yetki testine "engeli kaldır, sonra yap" adımı yazılır.
**Koruma:** `pusula-is-takip` tests/unit/yetkiAsma.test.js, `ivme-oneri-kaizen` tests/dort-goz.test.ts.
**Türdeş:** Kalkan'da DÖF'ü gönderen uzmanın kapatması kullanıcı kararıyla serbest; dokunulmadı.
**Anahtar:** dört göz, devir, kendi onayı, doğrulama zorunlu, yetki aşma
