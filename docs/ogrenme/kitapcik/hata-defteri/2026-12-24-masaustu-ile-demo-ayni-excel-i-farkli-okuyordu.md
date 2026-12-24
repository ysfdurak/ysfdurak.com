<!-- bolum: Ürün ve iş mantığı -->
### Masaüstü ile demo aynı Excel'i farklı okuyordu
**Etiket:** proje=ShiftFlow · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=masaustu
**Nerede:** `shiftflow/engine/io.py` › `read_source`
**Ne oldu:** Üstünde "Aylık Depo Maliyeti" yazan raporu demo doğru okudu, masaüstü bu yazıyı sütun adı yaptı.
**Kök neden:** Başlık arama yalnız demonun kendi yolundaydı; eşitlik testinde rapor adı olan dosya yoktu.
**Nasıl yakalandı:** Portföy denetiminde aynı dosya iki sürüme verildi.
**Düzeltme:** İki sürüm tek okuma işlevini kullanır; eski sütun adlarını bekleyen akış eskisi gibi okunur (ShiftFlow PR #63).
**Kural:** Bir düzeltme tek sürümün kabuğuna değil ortak motora yazılır.
**Koruma:** Deponun dosya okuma testi, her PR'da.
**Türdeş:** Klasörden alma ve otomatik çalıştırma da aynı işlevi kullanıyor.
**Anahtar:** başlık satırı, masaüstü, demo, sürüm eşitliği
