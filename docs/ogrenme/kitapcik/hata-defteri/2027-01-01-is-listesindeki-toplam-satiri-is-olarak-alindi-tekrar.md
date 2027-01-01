<!-- bolum: Ürün ve iş mantığı -->
### İş listesindeki TOPLAM satırı iş olarak alındı (tekrar)
**Etiket:** proje=termin-olasiligi · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** Termin Olasılığı · src/cekirdek/ice-aktar.ts
**Ne oldu:** Projeye bütün sürelerin toplamı kadar bir iş eklendi.
**Kök neden:** Kod sütunu olmayınca toplam satırı ayıklanmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** termin-olasiligi#78: son satırdaki toplam alınmaz, söylenir.
**Kural:** İçe aktarmada toplam satırı her düzende denenir.
**Koruma:** `termin-olasiligi/tests/risk-ve-liste.test.ts`
**Türdeş:** yok: aynı kök neden aynı günkü "Dökümde dakika saat, toplam satırı çalışan" kaydında bütün depolarda tarandı; Termin o taramanın desenine takılmamıştı, iş listesi elle denenince çıktı ve burada düzeltildi
**Anahtar:** TOPLAM, içe aktarma
