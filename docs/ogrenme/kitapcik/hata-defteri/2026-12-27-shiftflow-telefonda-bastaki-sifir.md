<!-- bolum: Ürün ve iş mantığı -->
### Boşluklu telefon numarası sayıya çevrildi, baştaki sıfır sessizce gitti
**Etiket:** proje=ShiftFlow · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow · `shiftflow/engine/values.py` `infer_types`
**Ne oldu:** `0532 6763986` yazan sütun `5326763986` okundu; `+90 532 …` da `+` işaretini yitirdi. Uyarı yoktu, 450 denemelik CSV kümesinin 50'si yanlıştı.
**Kök neden:** Baştaki sıfır denetimi yalnız bitişik rakama bakıyordu, sayıya çeviren işlev ise önce boşlukları siliyordu.
**Nasıl yakalandı:** Eski/yeni sürüm yarışı (27 Aralık 2026): dosyayı yazan üreticinin kendi hücreleriyle karşılaştırıldı.
**Düzeltme:** ShiftFlow #73: sütunda baştan sıfırlı, en az iki haneli tam sayı görünümlü tek değer varsa sütun metindir; eski akışın filtre değeri çalışmaya devam eder. Son doğrulamada telefon eşitlemesinin cari ve stok kodunu da birleştirdiği görüldü; yalnız başlığı ve değerleri telefon olan sütuna daraltıldı, ötekilerde "aynı numara başka yazılmış" notu çıkar.
**Kural:** Tür tahmini, çeviricinin sildiği her işareti (boşluk, artı, bölünmez boşluk) silmeden önceki hâliyle denetler (K3). Yazım farkını gözetmeyen eşitleme yalnız türü kesin sütunda yapılır, kuşkuda birleştirilmez, söylenir.
**Koruma:** ShiftFlow `tests/test_zor_veri_27_ara.py` (`test_bastaki_sifir_korunur`) ve `tests/test_telefon_ve_serit.py` (`pytest`, her PR'da). ortak: yok: davranış kod kalıbından taranamaz.
**Türdeş:** Okuma, Sütunlara böl, Toplam satırını çıkar aynı işlevi kullanır; Eşleştir, Birleştir ve formül aramaları ayrıca düzeltildi. Öteki projelerde aranmadı.
**Anahtar:** baştaki sıfır, telefon, barkod, stok kodu, tür tahmini, bölünmez boşluk
