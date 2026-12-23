<!-- bolum: Arayüz -->
### Gerçek Excel'de grafik eksen yazıları görünmüyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Bütçe Sapması `python/butce.py` › `grafik_yerlesimi`, Power Query şablonu (23 Aralık 2026)
**Ne oldu:** Gerçek Excel'de grafiklerde ay adları ve tutarlar hiç görünmedi; önceki yıl çizgisi boş aylarda sıfıra indi. LibreOffice ikisini de doğru gösterdi.
**Kök neden:** openpyxl eksende "delete" değerini yazmayınca Excel ekseni silinmiş sayar. Boş metin dönen hücreyi de sıfır çizer.
**Nasıl yakalandı:** Power Query şablonuna gerçek Excel'de veri yüklenip Pano sayfasına bakıldı.
**Düzeltme:** Eksenler açıkça görünür yazılır, boş aylar grafikte #YOK okur (butce-sapmasi-rapor-otomasyonu #67). Düzeltilmiş şablon aynı Excel'de denendi.
**Kural:** openpyxl ile grafik yazan kod x ve y ekseninde `delete = False` yazar.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/python/tests/test_grafik_yerlesimi.py` ve tarama kuralı `grafik-ekseni` (`araclar/guvenlik/tara.py`): openpyxl grafiği yazıp ekseni açmayan her depo bulgu verir.
**Türdeş:** openpyxl ile grafik yazan öteki depo ShiftFlow; orada eksenler zaten açık yazılıyor.
**Anahtar:** grafik, eksen, openpyxl, delete, Excel, LibreOffice, Power Query, sıfıra inen çizgi
