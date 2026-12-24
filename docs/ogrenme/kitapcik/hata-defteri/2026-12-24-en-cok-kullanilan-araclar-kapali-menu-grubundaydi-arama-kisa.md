<!-- bolum: Arayüz -->
### En çok kullanılan araçlar kapalı menü grubundaydı, arama kısayolu yoktu
**Etiket:** proje=kesit-powerbi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-powerbi, kaynak dalı `app/app.js` (`renderNav`), `app/ara.js` (24 Aralık 2026)
**Ne oldu:** Playground'a gitmek için önce "Araçlar" grubunu açmak gerekiyordu; Ctrl+K ve "/" tepki vermiyordu.
**Kök neden:** Menü uzayınca bütün gruplar kapatılmıştı; kapalı gruptaki en sık işin adım sayısı yeniden ölçülmemişti.
**Nasıl yakalandı:** Beş uygulamada aynı işin adım sayısı karşılaştırıldı.
**Düzeltme:** DAX Playground ve Power Query Lab grup kapalıyken de görünür. Ctrl+K ve "/" sayfa, ders, DAX fonksiyonu ve terim arar; telefonda üst çubukta düğmesi var.
**Kural:** Menü kapatılırken en sık kullanılan iş açıkta bırakılır.
**Koruma:** kesit-powerbi `tests/tarayici_on_test.py`
**Türdeş:** kesit-python'da arama eksiği denetim bulgusunda yazılı; bakılmadı.
**Anahtar:** menü, kısayol, arama, adım sayısı
