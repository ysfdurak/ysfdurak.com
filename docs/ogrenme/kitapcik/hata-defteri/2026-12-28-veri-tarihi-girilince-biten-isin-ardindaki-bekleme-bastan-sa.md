<!-- bolum: Ürün ve iş mantığı -->
### Veri tarihi girilince biten işin ardındaki bekleme baştan sayıldı
**Etiket:** proje=termin-olasiligi · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=vps
**Nerede:** termin-olasiligi, `src/cekirdek/ag.ts`
**Ne oldu:** Öncül bitmiş ve veri tarihi girilmişken bekleme veri tarihinden yeniden sayıldı: 15 yerine 18-22 gün, uyarısız.
**Kök neden:** Veri tarihi alt sınırı, programın eklediği "Bekleme" ara satırına da uygulanıyordu; yalnız özet ucu dışlanmıştı.
**Nasıl yakalandı:** #66'nın bağımsız denemesinde durumlu ağlar elle hesaplanarak.
**Düzeltme:** termin-olasiligi #66 (0.5.0).
**Kural:** Programın eklediği ara satır gerçek iş gibi işlem görmez; her sınır ara satırla ayrıca denenir.
**Koruma:** termin-olasiligi `tests/ara-satir.test.ts` "bekleme öncülün bitişinden sayılır" (CI).
**Türdeş:** yok: ara satır üreten başka proje yok.
**Anahtar:** veri tarihi, bekleme, lag, ara satır, öncül bitmiş
