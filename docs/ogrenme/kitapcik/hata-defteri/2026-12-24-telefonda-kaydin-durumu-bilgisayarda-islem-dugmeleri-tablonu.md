<!-- bolum: Arayüz -->
### Telefonda kaydın durumu, bilgisayarda işlem düğmeleri tablonun kaydırılan kısmında
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** destek-merkezi `app/ui.tsx`, `app/globals.css`, `app/dashboard.tsx`, `app/report-center.tsx` (24 Aralık 2026)
**Ne oldu:** 390 pikselde Tür ve Durum sütunları ekranın dışındaydı; Gösterge paneli ve Raporlar'da ilk ekranın tamamı süzgeçti. 1280 pikselde Uyumsuz destekler satırındaki "Aç" ve "İptal et" kesiliyordu.
**Kök neden:** Bütün hücreler tek satırda kalmaya zorlanıyordu (`white-space:nowrap`); uzun uyumsuzluk cümlesi tabloyu genişletiyordu. "Yana kaydırma ipucu" eklenmiş, tablo telefona göre düzenlenmemişti.
**Nasıl yakalandı:** Denetimde telefon görüntüsü; 1280 pikseldeki kesilme önceki turda ekran çekerken.
**Düzeltme:** Telefonda satır karta döner, durum kayıt numarasının yanında. Süzgeçler `app/suzgec.tsx` ile "Süz" düğmesine toplandı (seçili sayısı düğmede yazar). Uyumsuzluk metni sarar.
**Kural:** Sahada bakılan listede "durumu ne" sorusunun cevabı 390 pikselde yana kaydırmadan görünür. Kaydırma ipucu düzenin yerine geçmez.
**Koruma:** tests/yuk/test_senaryo.py (test_telefonda_kart_ve_suzgec_1280de_islem_dugmeleri)
**Türdeş:** İvme'de telefonda kart görünümü zaten vardı; 1280 taşması ve Durum panosu süzgeci IVM-06 ile düzeltildi. Destek'teki "Tanımlar", "Puantaj" ve rapor tabloları telefonda hâlâ yana kayar.
**Anahtar:** telefon, kart görünümü, süzgeç, yatay kaydırma, durum sütunu, 390, 1280
