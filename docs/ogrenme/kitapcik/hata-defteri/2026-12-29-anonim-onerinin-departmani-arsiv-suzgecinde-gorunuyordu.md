<!-- bolum: Güvenlik ve gizlilik -->
### Anonim önerinin departmanı arşiv süzgecinde görünüyordu
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-29 · ciddiyet=orta · bulan=ci-test · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen · `lib/veri/arsiv.ts` › `arsivOzeti`, "Sıradaki sürüm" dalı; yayına çıkmadı
**Ne oldu:** Anonim öneride departmanı da gizleme kararı uygulandı. Öneri ayrıntısında ve listede departman kalktı, ama eski kayıtların süzgeç listesi anonim önerinin departmanını saymaya devam etti.
**Kök neden:** Gizleme tek öneriyi süzen fonksiyona yazıldı. Süzgeç seçeneklerini veritabanından toplayan sorgu aynı fonksiyondan geçmiyor.
**Nasıl yakalandı:** `tests/buyuk-veri.integration.cjs` iki yolu karşılaştırınca.
**Düzeltme:** Özet sorgusu anonim öneride departmanı boş sayar.
**Kural:** Bir alan gizlenince yalnız kaydın kendisine değil, o alandan üretilen süzgeç seçeneklerine, sayılara ve gruplara da bakılır.
**Koruma:** `ivme-oneri-kaizen/tests/buyuk-veri.integration.cjs` ve `tests/kararlar-29-aralik.test.ts` (test iş akışı, her PR). ortak: yok: hangi alanın gizli olduğu projeye özgü.
**Türdeş:** Anonim kayıt tutan başka portföy projesi bilinmiyor; depolar bu gözle aranmadı.
**Anahtar:** anonim, departman, süzgeç, arşiv, sızıntı
