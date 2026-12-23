<!-- bolum: Güvenlik ve gizlilik -->
### Seçilmeyen telefon sütunu "açık değer yok" yazısıyla gidiyordu
**Etiket:** proje=sirdas · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=statik
**Nerede:** Sırdaş web denetimi (`src/app.js`), Excel eklentisi ve `mcp/islemler.mjs` › `maskeleDosya`
**Ne oldu:** Yalnız "Ad" sütunu seçilince "Telefon" ve "TC" sütunları açık kalıyor, ekranda yeşil "Açık kalan gizli değer bulunmadı" yazıyordu. Yerel MCP'de önizleme bu sütunlarla birlikte doğrudan yapay zekâya gidiyordu.
**Kök neden:** Denetim yalnız gizlenen değerlerin başka yerde kalıp kalmadığına bakıyordu. "Gizlenmesi gerekirken hiç seçilmeyen" sorusu sorulmuyordu, ama yazı onu da kapsıyor gibi okunuyordu.
**Nasıl yakalandı:** Portföy denetiminde dört sütunlu dosyada tek sütun seçilip sonuç okundu.
**Düzeltme:** `openPersonal` seçilmeyen sütunun başlığına ve değerlerine bakar. Web ve eklenti sorar; MCP `acik_birak` verilmeden dosya yazmaz. Yeşil yazı neye bakıldığını söyler (sirdas PR #63).
**Kural:** "Sorun yok" yazısı yalnız gerçekten bakılan şeyi söyler. Geri alınamayan yolda (yapay zekâya giden önizleme) şüphe varsa durulur.
**Koruma:** Sırdaş `mcp/sizinti.test.mjs`, `test/tarayici/duman_test.py` (TR ve EN), `test/eklenti/iki_bolme_test.py`, her PR'da.
**Türdeş:** Yeşil "temiz" yazısı veren öbür denetimler için otomatik tarama yok; ekran incelemesinde sorulur.
**Anahtar:** yeşil yazı, yanlış güven, MCP önizleme, acik_birak, sütun seçimi
