<!-- bolum: Ürün ve iş mantığı -->
### Geri alınan öneri raporda eski kapanış nedeninde sayıldı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `lib/report-builder.ts`
**Ne oldu:** "Uygulanamadı"dan geri alınıp süren öneri neden kırılımında eski nedeninin altında kaldı.
**Kök neden:** Kırılım saklanan nedene bakıyor, önerinin durumuna bakmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ivme-oneri-kaizen#160: durum "Uygulanamadı" değilse neden sayılmaz.
**Kural:** Kapanışa ait alan raporda ancak kayıt hâlâ o durumdaysa kullanılır.
**Koruma:** `ivme-oneri-kaizen/tests/siradaki-ocak.test.ts` (CI: scripts/test.sh).
**Türdeş:** yok: kapanış nedenine göre kırılım veren rapor yalnız İvme'de
**Anahtar:** rapor, kırılım, uygulanamama nedeni, rollback
