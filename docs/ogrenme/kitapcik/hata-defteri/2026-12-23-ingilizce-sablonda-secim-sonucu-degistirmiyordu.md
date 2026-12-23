<!-- bolum: Ürün ve iş mantığı -->
### İngilizce şablonda "Original budget" seçimi sonucu değiştirmiyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Bütçe Sapma, Power Query İngilizce şablonu (`tools/pq_dil.py`)
**Ne oldu:** Kontrol panelinde "Original budget" seçilince rapor yine güncel bütçeyi gösteriyordu. Onaylanan açıklamalar da rapora geçmiyordu, Trend sayfası boştu.
**Kök neden:** Çeviri hücre formüllerini çevirdi; tanımlı adların ve dizi formüllerinin içindeki Türkçe metni atladı. Bazı formüller metnin ilk 6 harfine bakıyordu ("Güncel" 6 harf, "Current" 7).
**Nasıl yakalandı:** İki şablon aynı veriyle hesaplanıp yaklaşık 470.000 formülün sonucu karşılaştırılınca ve seçimler değiştirilince.
**Düzeltme:** Tanımlı adlar ve dizi formülleri de çevriliyor; uzunluk sabit yazılmıyor (`LEN("Güncel")`) (Bütçe #69).
**Kural:** Çevrilen şablonda her seçim değiştirilir ve sonucun değiştiği, öteki dildeki sonuçla aynı olduğu görülür. Metin uzunluğu formüle sayı olarak yazılmaz.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/tools/pq_dil.py` › `verify` (SCENARIOS ve `leftovers`); CI'daki "Power Query şablonu" işinde koşar.
**Türdeş:** Otopano'nun Excel çıktısı ve eklentisi aynı gözle tarandı; tarih biçimleri düzeltildi (Otopano#20).
**Anahtar:** tanımlı ad, dizi formülü, LEFT, seçim etkisiz, şablon çevirisi
