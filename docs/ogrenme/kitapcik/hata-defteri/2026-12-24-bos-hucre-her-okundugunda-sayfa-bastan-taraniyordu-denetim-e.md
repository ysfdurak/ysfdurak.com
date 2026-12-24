<!-- bolum: Ürün ve iş mantığı -->
### Boş hücre her okunduğunda sayfa baştan taranıyordu, denetim ekranı donduruyordu
**Etiket:** proje=kesit-excel · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-excel, `docs/motor/kitap.js` (`oncekiCapalar`), `docs/motor/formul.js` (`trBuyuk`) (24 Aralık 2026)
**Ne oldu:** m9-d7/a4 görevinde "Kontrol et"e basınca ekran boş makinede 1,6 saniye donuyordu (telefonda daha uzun).
**Kök neden:** Boş hücreyi taşmayla dolduracak formül aranırken yalnız formüllere değil sayfanın bütün hücrelerine bakılıyordu. Türkçe büyük harfe çevirme de aynı metin için binlerce kez yapılıyordu.
**Nasıl yakalandı:** Önceki turda süre ölçüldü; bu turda işlemci profili tek işlevi gösterdi.
**Düzeltme:** Hesaplanmamış formüller listede tutulur, hesaplandıkça düşer; büyük harf sonucu saklanır. Aynı yükte aynı makinede 2,7-4,5 sn → 0,5-0,9 sn (ilk ölçümler hariç).
**Kural:** Hücre başına çalışan kodda sayfanın tamamı gezilmez. Hız testi saniyeyle değil yapılan işin sayısıyla yazılır.
**Koruma:** kesit-excel `tests/metin-dili.test.mjs` ("boş hücre okumak sayfayı baştan taramaz")
**Türdeş:** Aynı motoru kullanan MCP sunucusu kendiliğinden düzeldi. Başka depoda bu motor yok.
**Anahtar:** donma, performans, formül motoru, taşma, tarama
