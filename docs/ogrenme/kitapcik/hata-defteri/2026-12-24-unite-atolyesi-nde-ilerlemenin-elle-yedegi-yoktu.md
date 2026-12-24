<!-- bolum: Ürün ve iş mantığı -->
### Ünite Atölyesi'nde ilerlemenin elle yedeği yoktu
**Etiket:** proje=unite-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** unite-atolyesi · `kaynak-kod/app.js` (24 Aralık 2026)
**Ne oldu:** Yapıt silinir ya da kopyalanırsa dönem boyunca biriken ilerleme taşınamıyordu.
**Kök neden:** Hesap kaydı yeterli sayılmıştı; hesap kaydı yalnız claude.ai içindeki o yapıta bağlı.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi.
**Düzeltme:** Dosyaya indir, birleştirerek yükle, bir kez geri al.
**Kural:** Kullanıcının emeği biriken her uygulamada dosya yedeği olur; geri yükleme cihazdaki yeni kaydı ezmez, dosyadan yalnız tanınan alanlar okunur.
**Koruma:** unite-atolyesi `testler/yedek_plan_test.py` (700 soru, birleşme, geri alma, bozuk ve zararlı dosya)
**Türdeş:** ingilizce-ogrenme-atolyesi yedek kodu örnek alındı. diyalog-atolyesi'ne bakılmadı.
**Anahtar:** yedek, ilerleme, geri yükleme, taşıma
