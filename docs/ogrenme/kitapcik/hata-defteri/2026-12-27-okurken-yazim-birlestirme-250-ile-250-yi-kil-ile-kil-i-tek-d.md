<!-- bolum: Ürün ve iş mantığı -->
### Okurken yazım birleştirme 250 ile -250'yi, KIL ile KİL'i tek değere indirdi
**Etiket:** proje=otopano · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `html/src/data.js` (yazım kümeleri), `excel/src/Otooz.vba` (`OzVarScan`), sayı okuma `stripNum` ve `StripNumRaw`
**Ne oldu:** Metin sütununda `250`/`-250`, `C`/`C++`, `KIL`/`KİL` dosya okunurken tek yazıma iniyordu; eşleşme kontrolü farkı hiç görmedi. Zor kümede 318 kayıt (yanlış birleşen 405'in çoğu). Ayrıca sayı sütununda U+2212 eksili değer boş sayılıp toplamdan düştü.
**Kök neden:** Küme anahtarı Türkçe harfleri ASCII'ye indirip kenardaki işaretleri atıyordu. Güvenlik kuralları yalnız eşleşme kontrolüne yazılmış, okuma adımına uygulanmamıştı.
**Nasıl yakalandı:** Eski ve yeni sürüm yarışı (27 Aralık 2026), hakemin zor kümesi.
**Düzeltme:** otopano #35: küme içinde her çift `sameSpell` ile denetleniyor, ayrı kalanlar notta yazılıyor; tipografik eksi düz eksiye çevriliyor.
**Kural:** K3 eşleşme kadar okuma ve temizleme adımında da geçerlidir; "aynı mı" kararı tek işlevden verilir.
**Koruma:** otopano `html/test/eslesme/yazimlar.json` ve `eksi_sayi.json`: `html/test/eslesme.js` ve `excel/test/ar/eslesme.py` (CI: `derleme.yml`). ortak: yok: okuma adımı bu projeye özgü.
**Türdeş:** Otopano içinde web ve eklenti düzeltildi; öteki depolarda taranmadı.
**Anahtar:** yazım birleştirme, eksi işareti, U+2212, KIL KİL, mergeVariants, OzVarScan, sameSpell
