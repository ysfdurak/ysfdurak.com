<!-- bolum: Ürün ve iş mantığı -->
### #YOK hücresi boş sayılıyor, toplam uyarısız eksik çıkıyordu
**Etiket:** proje=kiyas · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=statik
**Nerede:** `web/js/read.js`, Otopano `data.js`, ShiftFlow `io.py`
**Ne oldu:** İki tutarı #YOK ve #BAŞV! olan dosyada Kıyas "Tutar azaldı", Otopano "Sorun bulunmadı" dedi; toplam 21.000 yerine 19.500'dü.
**Kök neden:** Hata hücresi okurken boşa çevriliyordu; boş ile okunamayan ayrılmıyordu.
**Nasıl yakalandı:** Portföy denetiminde dosyaya bilerek hata hücresi kondu.
**Düzeltme:** Değer toplama girmez ama sütunu, sayısı ve satırı yazılır; Kıyas özeti "Kesin değil" diye başlar (kiyas PR #48, otopano PR #25, ShiftFlow PR #63).
**Kural:** Okunamayan hücre boş sayılmaz: sonuç eksikse sonucun yanında yazar.
**Koruma:** Üç deponun dosya okuma testleri, her PR'da.
**Türdeş:** LibreOffice eklentiye hata hücresini 0 verdiği için Otopano eklentisi gerçek Excel'de elle denenmeli. ShiftFlow `.xls` dosyada bakmıyor.
**Anahtar:** #YOK, #N/A, #BAŞV!, hata hücresi, eksik toplam
