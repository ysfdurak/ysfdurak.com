<!-- bolum: Ürün ve iş mantığı -->
### Ödülü ödenmiş öneri iptal edilebiliyordu
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** İvme › Öneriyi iptal et (24 Aralık 2026)
**Ne oldu:** Geri alma "ödülü ödenmiş" diye reddedilirken iptal kabul ediliyordu: onaylı kazanç düşüyor, ödenmiş ödül dayanaksız kalıyor, geri dönüş de olmuyordu.
**Kök neden:** Koruma geri almaya yazılmış, aynı sonucu doğuran iptale yazılmamıştı.
**Nasıl yakalandı:** Aynı kayıtta iki işlem art arda denenince.
**Düzeltme:** Aynı koşul iptale de kondu.
**Kural:** Bir kaydı geçersiz kılan bütün yollar (sil, iptal, geri al, reddet) aynı korumadan geçer.
**Koruma:** `ivme-oneri-kaizen` tests/dort-goz.test.ts.
**Türdeş:** Zimmet ve Emanet'te ödenmiş ya da imzalı kayıt tutulmuyor.
**Anahtar:** iptal, geri alma, ödenmiş ödül
