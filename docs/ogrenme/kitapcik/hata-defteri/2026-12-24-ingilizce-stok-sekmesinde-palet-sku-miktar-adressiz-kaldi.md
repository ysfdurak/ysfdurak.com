<!-- bolum: Arayüz -->
### İngilizce Stok sekmesinde "palet", "SKU × miktar", "adressiz" kaldı
**Etiket:** proje=warehouse-decision-lab · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** warehouse-decision-lab, `src/ui/stockViews.js` (taşıyıcı tablosu), `src/core/stock.js` (taşıma iletisi) (24 Aralık 2026)
**Ne oldu:** Adres Yönetimi › Stok ekranında İngilizcede tür "palet", başlık "SKU × miktar", adressiz taşıyıcı "adressiz" yazıyordu.
**Kök neden:** Metinler çeviri işlevinden geçmiyordu; Türkçe harf taşımadıkları için kod denetimi (`i18n_kontrol.py`) görmedi. Ekran testi Adres Yönetimi'nin yalnız ilk sekmesini açıyordu; alt sekmeler hiç gezilmiyordu.
**Nasıl yakalandı:** Portföy denetiminde İngilizce ekran gözle gezildi. Ekran testine sekmeler eklenince 2 bulgu verdi (kırmızı), düzeltmeden sonra 0.
**Düzeltme:** Üç metin `__()` içine alındı. `ekran.json › duzen` listesine Kapasite, Stok ve Kural profilleri sekmeleri eklendi. Aynı liste düzen testini de beslediği için 360 px'te 93 px'e sıkışan "Profil adı" kutusu çıktı; alanlar telefonda alt alta geliyor.
**Kural:** Alt sekmesi olan ekranda her sekme ekran testine ayrı satır olarak girer. Test listesinde olmayan ekran çeviri ve taşma açısından denenmemiş sayılır.
**Koruma:** `tests/ekran/ekran.json` (duzen: address-capacity, address-stock, address-profiles), `tests/ekran/ekran_testleri.py` CI'da `test (ekran)` işinde.
**Türdeş:** WDL `src/ui` ve `src/core` içinde 'palet', 'kutu', 'miktar', 'adressiz' dizeleri arandı: kalanlar CSV dosya biçimi (`stock.js` dışa aktarma) ve sütun eşleştirme adları, ekranda görünmez.
**Anahtar:** i18n, İngilizce, alt sekme, ekran testi kapsamı, Türkçe harfsiz sözcük, palet
