<!-- bolum: Belge ve içerik doğruluğu -->
### Tek dosyayla dağıtılan programda sürüm yazmıyordu
**Etiket:** proje=otopano · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `html/package.json` (hep 1.0.0), Diğer menüsü, eklenti şeridi, depo kökü (DURUM.md yok) (24 Aralık 2026)
**Ne oldu:** E-postayla ya da ortak klasörle gezen dosyanın hangi sürüm olduğu anlaşılmıyordu; eski kopya kullanan düzeltmelerin kendisinde olmadığını bilemezdi.
**Kök neden:** Sürüm yalnız paket betiğinde elle soruluyordu, dosyanın içine girmiyordu.
**Nasıl yakalandı:** Portföy denetimi, tutarlılık gözü.
**Düzeltme:** Sürüm ve tarih `html/package.json`'da; iki derleme de oradan okuyup dosyanın içine yazar. DURUM.md eklendi. Paket betiği istenen sürüm dosyadakiyle aynı değilse durur.
**Kural:** Elden ele gezen dosya sürümünü ve tarihini kendi içinde taşır; dosya değişip numara artmazsa CI durur.
**Koruma:** `html/test/surum_ve_kart.js`, `otopano/tools/surum-kontrol.mjs`, `excel/test/ar/serit_kontrol.py`
**Türdeş:** Web ve eklenti birlikte. Öteki tek dosyalık araçlara bakılmadı.
**Anahtar:** sürüm, tek dosya, dağıtım, DURUM.md, şerit
