<!-- bolum: Arayüz -->
### Gecikme "1.029 dk" yazıyordu, ekranda "sen" ile "siz" karışıktı
**Etiket:** proje=warehouse-decision-lab · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** warehouse-decision-lab · `src/ui/dayViews.js`, `src/ui/flowViews.js`, `src/3b/sahne.js` (24 Aralık 2026)
**Ne oldu:** 17 saatlik gecikme dakika olarak yazıldı; üç metin "sen" dilinde kalmıştı.
**Kök neden:** Süre her yerde ayrı birleştiriliyordu ("n + dk"); hitabı denetleyen test yoktu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi. 3B görünümdeki metni yeni test buldu.
**Düzeltme:** Ortak `timeModel.fmtMinutes`: 120 dakikadan uzunu "17 sa 9 dk". Metinler "siz" dilinde.
**Kural:** Süre tek işlevden yazılır. Hitap testle denetlenir; yalnız görülen metin düzeltilip bırakılmaz.
**Koruma:** warehouse-decision-lab `tests/unit.test.js` ("uzun süre sa dk…")
**Türdeş:** WDL'de ui, core ve 3b klasörlerinin bütün metinleri taranır. Sorter Studio "sen" kullanıyor; portföyde tek hitap kararı kullanıcıda.
**Anahtar:** dakika, saat, süre biçimi, sen siz, hitap
