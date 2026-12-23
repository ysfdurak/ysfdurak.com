<!-- bolum: Ürün ve iş mantığı -->
### Başlıksız listede ilk satır başlık sanılıp kayboluyordu
**Etiket:** proje=kiyas · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=statik
**Nerede:** `web/js/core.js` › `findHeader`
**Ne oldu:** Tek fark ilk satırdayken "İki sürüm aynı" yazdı; Otopano eklentisi 59 yerine 58 satır topladı.
**Kök neden:** Başlık bulunamayınca ilk satır başlık sayılıyordu. ShiftFlow'daki eski düzeltme yalnız sayısı metninden çok listede çalışıyordu.
**Nasıl yakalandı:** Portföy denetiminde aynı 59 satırlık dosya dört projeye verildi, toplamlar karşılaştırıldı.
**Düzeltme:** Başlık sanılan satır alttaki satırlarla sütun sütun karşılaştırılır; sayı sütununda sayı varsa veridir (kiyas PR #48, otopano PR #25, ShiftFlow PR #63).
**Kural:** Dosyadan okunan satır sayısı ekranda yazar; "başlık" varsayımı alttaki veriyle doğrulanır.
**Koruma:** Üç deponun dosya okuma testleri, her PR'da.
**Türdeş:** Kural üç dilde ayrı yazılı (JS, VBA, Python); biri değişince ötekiler de değişmeli.
**Anahtar:** başlıksız liste, ilk satır, header, dosya okuma
