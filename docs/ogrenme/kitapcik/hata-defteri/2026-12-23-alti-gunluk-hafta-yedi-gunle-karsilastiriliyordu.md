<!-- bolum: Ürün ve iş mantığı -->
### Artan hafta "%8,2 düşük" yazıyordu: 6 gün 7 günle karşılaştırılmıştı
**Etiket:** proje=otopano · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Otopano `html/src/ozet.js` › `ozModelZaman`, `excel/src/Otooz.vba` (23 Aralık 2026)
**Ne oldu:** Son haftanın pazarı dosyada olmadığı hâlde hafta tam sayıldı. Günlük ortalama 44,7 binden 47,8 bine çıkmışken özet düşüş yazdı. Hafta sonu çalışılmayan veride ise cuma biten tam hafta atlanıyordu.
**Kök neden:** Eksik gün takvimden sayılıyor ve pazar kapalı işletmeler için bir gün hoş görülüyordu. Çalışma günü veriden çıkarılmıyordu.
**Nasıl yakalandı:** 116.517 satırlık dosya gerçek Excel'de açıldı; ekrandaki yüzde, dönemdeki gün sayısıyla birlikte okundu.
**Düzeltme:** Önceki haftaların en az %70'inde dolu olan gün çalışma günüdür; son haftada eksikse özet bir önceki haftadan kurulur (otopano #24).
**Kural:** Dönem kıyasında iki dönemin çalışma günü sayısı eşit olmalı; "tam dönem" kararı takvimden değil verinin alışkanlığından verilir.
**Koruma:** `html/test/gercek.js` ve `excel/test/ar/runduz.py`, her PR'da: `pazarsiz_hafta.xlsx`, `hafta_ici.xlsx`; eski kodda kırmızı.
**Türdeş:** Sekiz projede dönem kıyası metni arandı. Emanet eşit uzunlukta dönem kıyaslıyor, Bütçe Sapma kapanış dosyalarını; aynı kalıp bulunmadı. Otopano'da ay için 3 gün hoşgörü sürüyor.
**Anahtar:** yarım hafta, eksik gün, dönem kıyası, weekGap, OzWeekGap, Otopano
