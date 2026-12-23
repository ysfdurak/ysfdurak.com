<!-- bolum: Ürün ve iş mantığı -->
### 1,46 milyonluk satış dosyasının özeti "toplam −20,5" yazdı
**Etiket:** proje=otopano · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Otopano `excel/src/Otooz.vba` › `OzRoles` ve `html/src/ozet.js` › `ozRoles` (23 Aralık 2026)
**Ne oldu:** 84.711 satırlık gerçek satış dosyası "durum listesi" (stok sayımı gibi) sanıldı. Özet yalnız son dakikanın 3 satırını topladı.
**Kök neden:** Tür, iki sayının yakınlığından çıkarılıyordu: gün başına satır ile kalem sayısı. Bu dosyada 3.258 ve 3.462 rastlantıyla tuttu; "StockCode" başlığı da stok sayıldı. Tarihte saat olduğu için "son rapor tarihi" son dakikaya indi.
**Nasıl yakalandı:** Eklenti gerçek Excel'de büyük dosyayla denendi, sonuç bağımsız toplamla karşılaştırıldı. Tarayıcıdaki büyük veri testi sütun toplamına bakıyordu, özetin seçtiği türe bakmıyordu.
**Düzeltme:** Durum listesi için farklı (gün, kalem) çifti satırların en az %90'ı olmalı. Saatli sayımda gün karşılaştırılır (otopano #22).
**Kural:** Veri türü adet benzerliğinden çıkarılıyorsa tanımın kendisi de denetlenir (kalem bir günde bir kez). Büyük veri testi ham toplama değil, ekranda yazan ana sayıya bakar.
**Koruma:** `html/test/gercek.js` ve `excel/test/ar/runduz.py`, her PR'da: `satis_fatura.xlsx`, `stok_saatli.xlsx`; eski kodda kırmızı.
**Türdeş:** Aynı karar tarayıcı sürümünde ve eklentide vardı, ikisi de düzeltildi. Dosya türünü kendisi seçen başka proje yok mu diye `ShiftFlow`, `kiyas` ve `sirdas` arandı; böyle bir karar bulunmadı.
**Anahtar:** durum listesi, stok, satış, OzSnap, saatli tarih, rapor tarihi, Otopano
