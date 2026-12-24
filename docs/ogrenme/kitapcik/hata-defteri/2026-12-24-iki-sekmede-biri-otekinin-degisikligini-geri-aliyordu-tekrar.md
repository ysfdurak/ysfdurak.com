<!-- bolum: Ürün ve iş mantığı -->
### İki sekmede biri ötekinin değişikliğini geri alıyordu (tekrar)
**Etiket:** proje=warehouse-decision-lab · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=statik
**Nerede:** `src/storage/db.js` › `saveStock`, Sorter Studio `src/arayuz.js`
**Ne oldu:** A sekmesinde silinen palet, B sekmesinin kaydıyla geri geldi. Sorter'da 77.000'lik hacim 50.000'e döndü.
**Kök neden:** 20 Aralık'taki düzeltme yalnız plana uygulanmıştı; stok kaydı aynı kuralı kullanmıyordu. Sorter hiç taranmamıştı.
**Nasıl yakalandı:** Portföy denetiminde üç sekmeyle aynı kayıt değiştirildi.
**Düzeltme:** WDL'de eski hâli gösteren sekme üzerine yazmaz ve söyler (warehouse-decision-lab PR #41); Sorter'da değişiklik öbür sekmeye geçer (sorter-studio PR #2).
**Kural:** Düzeltme yapılan depoda aynı biçimde yazan bütün kayıtlar aranır, yalnız bulunan kayıt değil.
**Koruma:** Ekran testinin iki sekme bölümü, her PR'da.
**Türdeş:** Ortak ekran testindeki iki sekme denetimi olmayan depolar henüz listelenmedi.
**Anahtar:** iki sekme, storage, çakışma, updatedAt
