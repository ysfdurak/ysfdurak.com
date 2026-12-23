# ShiftFlow: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** shiftflow #52

**Kaynak:** 606 gerçek Excel dosyası, 1.017 sayfa.
**Bağımsız doğru:** ayrı yazılmış Excel okuyucusu ve dosyanın kendi toplamı.
**Bulunan:** 193 sayfada bölüm ortasındaki toplamlar ve bölge satırları uyarısız kalıyordu; başlıksız listede ilk veri satırı sütun adı oluyordu. Düzeltildi.
**Açık kalan:** Windows kurulumunda elle deneme.
**İngilizce ve masaüstü (22 Aralık 2026):** ABD kaynaklı 533 CSV (pandas ile karşılaştırma): farklı okunan sütun 638 → 2 (ikisi tek başına çözülemeyen tarih). Masaüstü penceresi İngilizcede 100 gerçek dosyayla sürüldü; sayı, tarih, başlık ve Excel çıktısındaki Türkçe kalıntılar düzeltildi (#55). Windows kurulumunda denenmedi.
