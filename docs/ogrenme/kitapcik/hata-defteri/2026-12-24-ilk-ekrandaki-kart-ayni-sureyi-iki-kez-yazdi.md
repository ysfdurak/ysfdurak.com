<!-- bolum: Arayüz -->
### İlk ekrandaki kart aynı süreyi iki kez yazdı
**Etiket:** proje=aday_atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** aday_atolyesi · `web/workspace-ux.js` (`home`, `refreshProgress`), önceden çizilmiş `web/index.html` (24 Aralık 2026)
**Ne oldu:** Kartın üstünde "yaklaşık 2 dakika", altında "2 dk çalışma bloğu" yazıyordu.
**Kök neden:** Hedefi olan kişi için yazılan alt satır, ilk adımda da koşulsuz çiziliyordu. Aynı kart iki işlevde ayrı ayrı yazılı.
**Nasıl yakalandı:** Yalın gözüyle ekran denetimi.
**Düzeltme:** Alt satır yalnız hedef varken çizilir; iki işlev ve önceden çizim birlikte değişti.
**Kural:** Bir kart birden çok yerde çiziliyorsa düzeltme hepsine uygulanır ve test hepsine bakar.
**Koruma:** `tests/check-hedef-tarihi.cjs` (npm test)
**Türdeş:** Günlük plan kartı (`web/app.js` `focusCard`) bakıldı: süre bir kez.
**Anahtar:** yinelenen bilgi, ilk ekran, önceden çizim, yalın
