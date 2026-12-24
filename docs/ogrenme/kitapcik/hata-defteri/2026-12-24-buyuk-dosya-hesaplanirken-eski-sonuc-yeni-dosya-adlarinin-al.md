<!-- bolum: Arayüz -->
### Büyük dosya hesaplanırken eski sonuç yeni dosya adlarının altında durdu
**Etiket:** proje=kiyas · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kiyas, `web/js/app.js` (`setBusy`, `run`, `load`), `web/js/core.js` (`profile`, `parseNumber`) (24 Aralık 2026)
**Ne oldu:** 300.000 satırlık iki CSV seçilince yaklaşık yarım dakika boyunca önceki dosyaların özeti soluk hâlde ekranda kaldı ("420.589.020 → 180"). Ne yapıldığı yazmıyordu, durdurulamıyordu. Hesap sürerken ikinci dosya okunamazsa eski hesabın sonucu sonradan ekrana geliyordu.
**Kök neden:** "Meşgul" durumu yalnız görünüşü soluklaştırıyordu; ekrandaki sonucun hangi dosyalara ait olduğu izlenmiyordu. Dosya okunamayan yolda koşu numarası artmadığı için geciken cevap geçerli sayılıyordu. Tablo adımı aynı değeri sütun başına beş altı kez yeniden okuyordu.
**Nasıl yakalandı:** Denetimde büyük veriyle deneme. Küçük örnekte hesap bir anda bittiği için görünmüyordu.
**Düzeltme:** 20.000 satırdan büyük işte (küçükte 0,4 sn sonra) sonuç gizlenir, satır sayısı ve Vazgeç düğmesi çıkar. Vazgeç Worker'ı kapatıp yeniden açar; aynı dosyalarda önceki sonuca ve ayara dönülür. Okunamayan dosyada süren hesap düşürülür. Sütun profili farklı değerler üzerinden tek geçişte çıkar (işlemci süresi 14,0/16,7 sn → 8,8/9,6 sn).
**Kural:** Uzun süren işte ekrandaki sonuç ya yeni girdiye aittir ya da görünmez. Geciken cevap, onu isteyen girdi değiştiyse atılır; hata yolları da buna dahildir.
**Koruma:** `tests/arayuz_test.py` ("Büyük dosya: hesap sürerken (KIY-06)" bölümü, CI'da)
**Türdeş:** Kıyas'ta Aylar ekranı (`aylar.js`: sonucu hesap başında siliyor, "Hesaplanıyor" yazıyor) ve bütün sayfalar tablosu (ilerleme yazıyor) bakıldı, sorun yok. Öbür depolara bakılmadı.
**Anahtar:** eski sonuç, bekleme, Vazgeç, Worker, büyük dosya, geciken cevap, sütun profili
