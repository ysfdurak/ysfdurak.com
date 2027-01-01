<!-- bolum: Ürün ve iş mantığı -->
### Devri geri almak açık işleri pasif kişiye verdi
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `lib/workflow.ts` (undoTransfer)
**Ne oldu:** İşleri önce elle devredilip sonra pasife alınan kişinin devri geri alınınca 14 kayıt giriş yapamayan kişide kaldı.
**Kök neden:** Denetim devrin nedenine bakıyordu ("pasife alındı"), kişinin şu anki durumuna değil.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ivme-oneri-kaizen#160: eski sahibi pasif olan hiçbir devir geri alınmaz.
**Kural:** Geri alma, işlemin nasıl yapıldığına değil hedefin bugünkü durumuna bakar.
**Koruma:** `ivme-oneri-kaizen/tests/siradaki-ocak.test.ts`, `ivme-oneri-kaizen/tests/round3.test.ts` (CI: scripts/test.sh).
**Türdeş:** yok: toplu iş devrini geri alan akış yalnız İvme'de; Emanet'in devir görüşmesinde geri alma yok
**Anahtar:** devir, geri al, pasif kullanıcı, undoTransfer
