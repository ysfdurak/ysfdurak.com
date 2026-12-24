<!-- bolum: Ürün ve iş mantığı -->
### Hurdaya ayrılan ekipman için "bakım gecikti" uyarısı hiç kapanmıyordu
**Etiket:** proje=ariza-defteri · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri · `src/cekirdek/analiz.js` `bulgular()` (24 Aralık 2026)
**Ne oldu:** Pasife alınan FL-90 ekipman tablosundan çıktı, "Dikkat çekenler"de "planlı bakım 30 gündür gecikmede" kaldı.
**Kök neden:** Pasif süzgeci yalnız ekipman tablosuna yazılmıştı. Aynı listeyi (EKIPMANLAR) dolaşan bakım bulgusu pasifi elemiyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: 60 gün önce bakımı olan ekipman pasife alınıp pano okundu.
**Düzeltme:** Bakım bulgusunda `pasif` ekipman atlanır; yeniden kullanıma alınınca uyarı döner (0.7.1).
**Kural:** Bir kaydı pasife alan özellik eklenince o listeyi dolaşan her yer (tablo, uyarı, sayaç, hatırlatma, MCP) tek tek gezilir.
**Koruma:** ariza-defteri `tests/denetim-24.test.js` (AD-07)
**Türdeş:** ariza-defteri'nde EKIPMANLAR'ı dolaşan analiz ve servis yerleri. Tekrarlayan arıza/gün bulguları pasif ekipmanda dönem geçene kadar görünür (rapora yazıldı).
**Anahtar:** pasif, hurda, bakım gecikti, uyarı kapanmıyor
