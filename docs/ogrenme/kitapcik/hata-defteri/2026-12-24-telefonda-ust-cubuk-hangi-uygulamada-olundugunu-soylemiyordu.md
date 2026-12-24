<!-- bolum: Arayüz -->
### Telefonda üst çubuk hangi uygulamada olunduğunu söylemiyordu
**Etiket:** proje=kesit-excel,kesit-istatistik · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-excel `docs/index.html`, `docs/css/kesit.css`; kesit-istatistik `docs/index.html`, `docs/family.css` (24 Aralık 2026)
**Ne oldu:** 390 px'te üst çubukta yalnız "‹ Kesit" ve sayfa adı vardı; aramadan gelen kişi Excel'de mi İstatistik'te mi olduğunu göremiyordu.
**Kök neden:** Uygulama adı yalnız yan menüdeydi, yan menü telefonda kapalı.
**Nasıl yakalandı:** Beş uygulama 390 px'te yan yana açıldı.
**Düzeltme:** Üst çubuğa uygulama işareti ve adı kondu; yalnız dar ekranda görünür. "‹ Kesit" gizlenen kurum kurulumunda "Kesit Excel" diye tam ad yazar.
**Kural:** Dar ekranda gizlenen her parçanın taşıdığı bilgi başka yerde görünür olmalı.
**Koruma:** iki depoda `tests/tarayici_on_test.py`
**Türdeş:** kesit-sql, kesit-python, kesit-powerbi'da ad üst çubukta zaten var (denetim kanıtı).
**Anahtar:** telefon, üst çubuk, logo, uygulama adı
