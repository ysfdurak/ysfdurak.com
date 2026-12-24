<!-- bolum: Ürün ve iş mantığı -->
### "Yazdır" diyen görev yazdırmadan geçiyordu
**Etiket:** proje=kesit-python · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-python · `kaynak/c_temel.js` (ilk-program-1, ilk-program-2, degiskenler-3) (24 Aralık 2026)
**Ne oldu:** `print` yazmayan kod "Tüm testler geçti" aldı.
**Kök neden:** Testler yalnız değişkene bakıyordu; metindeki "yazdır" isteğinin karşılığı yoktu.
**Nasıl yakalandı:** Çözümlerin print satırlarını silip yeniden göndererek.
**Düzeltme:** Teste ekran çıktısı (`__cikti__`) verildi; değer ekranda aranır. Birebir `expect` seçilmedi: `print(toplam)` yazan doğru cevabı reddederdi.
**Kural:** Metindeki her fiilin (yaz, yazdır, döndür) testte karşılığı olur; yazılış serbestse birebir çıktı istenmez.
**Koruma:** `tests/hazir_import.py`
**Türdeş:** Denetim 1.303 görevde print satırı silerek taradı, yalnız bu üçü çıktı; ben o taramayı yinelemedim.
**Anahtar:** print, expect, çıktı denetimi, başlangıç dersi
