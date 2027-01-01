<!-- bolum: Ürün ve iş mantığı -->
### Aynı adlı iki sütun CSV ve Excel'de farklı okundu
**Etiket:** proje=termin-olasiligi · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** Termin Olasılığı · src/web/xlsx.js, src/cekirdek/ice-aktar.ts
**Ne oldu:** Aynı tablo iki ayrı süre verdi.
**Kök neden:** Biri ilk, öteki son sütunu alıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** termin-olasiligi#78: ikisi de ilkini alır ve söyler.
**Kural:** Aynı verinin iki okuyucusu aynı örnekle karşılaştırmalı denenir.
**Koruma:** `termin-olasiligi/tests/risk-ve-liste.test.ts`
**Türdeş:** yok: CSV'yi ve kendi .xlsx okuyucusunu ayrı başlık eşlemesinden geçiren tek proje Termin; kendi .xlsx okuyucusu olan öteki sunuculu proje Kalkan iki biçimi aynı denetimden (`listeDogrula`) geçirir
**Anahtar:** yinelenen başlık, CSV, Excel
