<!-- bolum: Güvenlik ve gizlilik -->
### Tam adın önündeki söz aynı kişiye ikinci numara verdi; sözcük listesiyle yapılan düzeltme bir sonraki turda yine kırıldı
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (tekilAdlar, onSozu, tagsFor, findCandidates)
**Ne oldu:** "Hasta Ayşe Kaya" ayrı numara aldı; rol sözcükleri listeye eklendi. Sonraki yarışta listede olmayan "Kasap Ayşe Kaya" maddeli listede yine bölündü (40 sözün 21'i).
**Kök neden:** Açık uçlu bir küme (her Türkçe isim) kapalı listeyle karşılandı; doğru kanıt (ad soyadın belgede kendi başına geçmesi) kullanılmıyordu. Test de aynı listedeki sözcüklerle yazılmıştı.
**Nasıl yakalandı:** Yarış hakeminin listede olmayan sözcükleri.
**Düzeltme:** sirdas #71: kendi başına geçen ad soyadla biten uzun yazılış aynı kişidir; öndeki söz adsa ayrılır ve bildirilir.
**Kural:** Açık uçlu küme listeyle değil ilkeyle çözülür. Sınama sözcükleri kodu yazanın listesinden değil, bağımsız bir kaynaktan rastgele çekilir.
**Koruma:** sirdas `test/kapanis-dort.test.js` (CI'da `npm test`; 500 rastgele isim) · ortak: yok: kural ürüne özgü
**Türdeş:** Metin, Word, tablo, JSON ve XML yolları aynı ilkeyi kullanıyor.
**Anahtar:** kişi bağı, rol sözcüğü, sözcük listesi, ilke, rastgele sınama, iki numara
