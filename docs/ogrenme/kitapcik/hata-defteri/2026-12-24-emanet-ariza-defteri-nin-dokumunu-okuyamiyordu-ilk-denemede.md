<!-- bolum: Ürün ve iş mantığı -->
### Emanet Arıza Defteri'nin dökümünü okuyamıyordu; ilk denemede bütün satırlar "örnek satır" diye elendi
**Etiket:** proje=emanet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** emanet · `emanet/ice_aktar.py`, `emanet/yerel.py`; ariza-defteri · `server/toplu.js` (ad sütunları) (24 Aralık 2026)
**Ne oldu:** Dosyada birim sütunu olmadığı için döküm reddediliyordu. Sütun eşlemesi eklenince de 246 satırın hepsi atlandı.
**Kök neden:** İki uygulama aynı sahibin olsa da biri ötekinin gerçek dosyasıyla hiç denenmemişti. Ortak içe aktarma paketi, hücresi "örnek" olan satırı şablon satırı sayar; Arıza Defteri demosunda "Kaynak" sütunu "örnek" yazar.
**Nasıl yakalandı:** 24 Aralık 2026: çalışan Arıza Defteri'nden indirilen dosya Emanet'e verildi.
**Düzeltme:** Döküm başlığından tanınır, örnek satır denetimi o dosyada kapanır, süren arıza ve çözeni olmayan dosya nedeniyle söylenir.
**Kural:** İki uygulama arasındaki dosya, elle yazılmış örnekle değil kaynağın ürettiği gerçek dosyayla test edilir.
**Koruma:** emanet `tests/test_kalan_24.py` ve `tests/veri/ariza_defteri_tr.csv`, `_en.csv`
**Türdeş:** Arıza Defteri'nin kendi içe aktarması (örnek denetimi zaten kapalı).
**Anahtar:** içe aktarma, örnek satır, CSV, iki uygulama, sessiz atlama
