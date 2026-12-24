<!-- bolum: Arayüz -->
### Ana düğme yarım, grafik donmuş satırın üstünde: gerçek Windows'a kadar görülmedi
**Etiket:** proje=ShiftFlow, butce-sapmasi-rapor-otomasyonu · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=masaustu, excel-uretici
**Nerede:** ShiftFlow 3.16.0 üst şeridi ve Excel çıktısı, Bütçe Sapma'nın Pano sayfası (24 Aralık 2026)
**Ne oldu:** "Rapor oluştur" düğmesinin yazısı alttan kesikti. Excel çıktısında bölme çizgisi grafiğin başlığının üstünden geçiyordu; sayfa kayınca grafik ikiye bölünüyordu.
**Kök neden:** Qt, sekme satırının köşesine konan parçaları sekme yüksekliğine kırpar (32 yerine 22 piksel). Grafik, dondurulan başlık satırının içinden başlatılıyordu.
**Nasıl yakalandı:** Yeni paket gerçek Windows'ta İngilizce baştan sona gezilirken. Birim testleri pencereyi programın biçimi olmadan açtığı için kırpılma orada görünmüyordu.
**Düzeltme:** ShiftFlow #69: sekmeler köşedeki düğme kadar yüksek, grafik ilk veri satırından başlar. Bütçe #77: Pano grafikleri donmuş yedi satırın altında (Python, makro 5.11.5).
**Kural:** Arayüz ölçüsünü denetleyen test programın gerçek biçimiyle açılır. Grafik, dondurulan satırların altından başlar.
**Koruma:** `ShiftFlow/tests/test_ui_view.py` ve `ShiftFlow/tests/test_stage2_4.py`; `butce-sapmasi-rapor-otomasyonu/python/tests/test_analiz.py`.
**Türdeş:** Köşe düğmesi yalnız ShiftFlow'da var. Bütçe'nin Power Query Pano'su satır dondurmuyor. Kalem ayrıntısı (Trend) sayfasındaki grafik hâlâ 8. satır çizgisinden geçiyor: altındaki tablo taşınmadan düzelmez, açık bırakıldı.
**Anahtar:** kırpılan düğme, donmuş satır, bölme çizgisi, freeze panes, Qt köşe parçası
