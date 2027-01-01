<!-- bolum: Ürün ve iş mantığı -->
### Kendi yöneticisi olan kişi kazancın iki onayını tek başına verdi
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `app/api/command/route.ts` (importUsers), `lib/workflow.ts` (ikinciOnay, gainApprove)
**Ne oldu:** Dosyada yönetici sütununa kendi adı yazılan kişi kabul edildi; değerlendirici ve müdür onayı tek tıkla bitti. İlk düzeltmeden sonra önceden girmiş kayıt aynı açığı sürdürdü.
**Kök neden:** "Kişi kendi yöneticisi olamaz" kuralı yalnız formdaydı; toplu yükleme ayrı yoldan yazıyordu. Düzeltme de yalnız yeni veriye bakıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ivme-oneri-kaizen#159: içe aktarma aynı kuralla satırı reddeder; var olan kayıtta ikinci onay başka yetkiliye geçer, yoksa tek onay geçmişe yazılır ve kişi uyarıyla görünür.
**Kural:** Formdaki her iş kuralı aynı tabloya yazan toplu yükleme ve API yolunda da denenir. Girişi kapatan düzeltme, daha önce girmiş kaydı da işler.
**Koruma:** `ivme-oneri-kaizen/tests/round5.integration.cjs`, `ivme-oneri-kaizen/tests/dort-goz.test.ts`
**Türdeş:** yok: ikinci onaycıyı kişi kaydındaki yöneticiden bulan akış yalnız İvme'de
**Anahtar:** dört göz, kendi yöneticisi, iki onay, toplu kullanıcı yükleme, kazanç onayı
